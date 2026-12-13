-- Nachbau der echten Schreibfunktion der Einstellungsseite (schule.einst_setzen, prosrc md5 63e29f2396333868e9c554d7776b6a6c, nur gelesen aus der echten Datenbank)
-- und der Anfragetabelle. Berechtigung (einst_berechtigt) und die api-Hülle sind nicht nachgebaut: getestet wird ab der internen Funktion.
create table schule.regel_anfrage (nr bigint generated always as identity primary key, anfrage_id text not null unique, daten_md5 text not null, antwort jsonb not null, am timestamptz not null default now());
CREATE OR REPLACE FUNCTION schule.einst_setzen(p_wer_tn bigint, p_wer text, p_daten jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SET search_path TO ''
 SET jit TO 'off'
AS $function$
-- EINST-S1: Werte setzen – eine Liste {schluessel, wert, revision} in EINEM Aufruf, alles oder nichts. Berechtigung prüft die api-Funktion.
-- Ablauf: Eingabe -> gemeinsame Sperre (Transaktionssperre, dann Zeilen von schule.regel und schule.regel_katalog in fester Reihenfolge; höchstens 3 s
-- warten, sonst EINST_BESETZT) -> gleiche anfrage_id? -> je Schlüssel Katalog, Freigabe, Typ/Bereich, Revision, Bestätigung -> harte Abhängigkeiten am ganzen
-- Zielzustand -> je Schlüssel Schreibauftrag (txid, Anfrage, Akteur, alt -> neu) in schule.regel_schreibauftrag, dann ändern. Revision und Protokoll schreibt
-- der Trigger auf schule.regel; er ordnet die Änderung nur über den Schreibauftrag der Seite zu. EINST_BESETZT gilt für den GANZEN Schreibweg (Sperren,
-- Wiederanlegen einer extern gelöschten Zeile, Verklemmung): je Sperrwartezeit höchstens 3 s, dann nichts geändert.
declare v_ae jsonb := p_daten->'aenderungen'; v_anfrage text := p_daten->>'anfrage_id'; v_best boolean; v_md5 text; v_a schule.regel_anfrage; v_nr bigint;
  v_fehler jsonb := '[]'::jsonb; v_hinw jsonb := '[]'::jsonb; v_erg jsonb := '[]'::jsonb; x record; b record; k schule.regel_katalog; v_ziel jsonb := '{}'::jsonb;
  v_stand jsonb; v_code text; v_l jsonb; v_r jsonb; v_ok boolean; v_ant jsonb; v_keys text[]; n int := 0; v_rev int;
begin
  -- Eingabe (Fehler hier: Ausnahme, die Seite schickt so etwas nie)
  if v_anfrage is null or v_anfrage !~ '^[A-Za-z0-9_.:-]{8,100}$' then
    raise exception 'EINST_EINGABE: anfrage_id 8–100 Zeichen (Buchstaben, Ziffern, _ . : -)' using errcode = 'P0001'; end if;
  if jsonb_typeof(v_ae) is distinct from 'array' or jsonb_array_length(v_ae) = 0 or jsonb_array_length(v_ae) > 64 then
    raise exception 'EINST_EINGABE: aenderungen = Liste mit 1–64 Einträgen' using errcode = 'P0001'; end if;
  if p_daten ? 'bestaetigt' and jsonb_typeof(p_daten->'bestaetigt') <> 'boolean' then raise exception 'EINST_EINGABE: bestaetigt: true oder false' using errcode = 'P0001'; end if;
  v_best := coalesce((p_daten->>'bestaetigt')::boolean, false);
  if exists (select 1 from jsonb_array_elements(v_ae) e where jsonb_typeof(e) <> 'object' or jsonb_typeof(e->'schluessel') is distinct from 'string'
               or not (e ? 'wert') or jsonb_typeof(e->'revision') is distinct from 'number' or (e->>'revision') !~ '^[0-9]{1,9}$'
               or exists (select 1 from jsonb_object_keys(e) o where o not in ('schluessel', 'wert', 'revision'))) then
    raise exception 'EINST_EINGABE: jeder Eintrag {schluessel (Text), wert (auch null), revision (ganze Zahl)}' using errcode = 'P0001'; end if;
  if (select count(distinct e->>'schluessel') from jsonb_array_elements(v_ae) e) <> jsonb_array_length(v_ae) then
    raise exception 'EINST_EINGABE: ein Schlüssel kommt mehrfach vor' using errcode = 'P0001'; end if;
  v_keys := array(select e->>'schluessel' from jsonb_array_elements(v_ae) e order by 1);
  -- normalisierte Nutzlast (sortiert, nur die drei Felder, bestaetigt) + Kennung
  v_md5 := md5(coalesce(p_wer_tn::text, '-') || '|' || jsonb_build_object('bestaetigt', v_best,
             'aenderungen', (select jsonb_agg(jsonb_build_object('schluessel', e->>'schluessel', 'wert', e->'wert', 'revision', (e->>'revision')::int)
                                              order by e->>'schluessel') from jsonb_array_elements(v_ae) e))::text);
  -- gemeinsame Sperre: alle Einstellungs-Aufrufe nacheinander; dazu die betroffenen Zeilen in fester Reihenfolge (schule.regel, dann Katalog – dieselbe
  -- Reihenfolge wie der Trigger). Ein Paket, das gleichzeitig dieselben Regeln in anderer Reihenfolge ändert, lässt höchstens 3 s warten (lock_timeout);
  -- eine Verklemmung bricht die Datenbank ab; ein gleichzeitiges Wiederanlegen einer extern gelöschten Zeile scheitert erst beim INSERT. Alles: klare
  -- Meldung EINST_BESETZT statt Hänger, nichts geändert (der Handler umfasst den ganzen Weg bis zur Antwort).
  perform set_config('lock_timeout', '3s', true);
  begin
    perform pg_advisory_xact_lock(hashtext('schule.regel_einstellungen'));
    perform 1 from schule.regel r where r.schluessel = any(v_keys) order by r.schluessel for update;
    perform 1 from schule.regel_katalog c where c.schluessel = any(v_keys) order by c.schluessel for update;
  select * into v_a from schule.regel_anfrage q where q.anfrage_id = v_anfrage;
  if v_a.nr is not null then
    if v_a.daten_md5 <> v_md5 then
      return jsonb_build_object('ok', false, 'geaendert', false, 'anfrage_id', v_anfrage,
        'fehler', jsonb_build_array(jsonb_build_object('code', 'EINST_ANFRAGE_ANDERS', 'text', 'Diese Anfrage-Nummer wurde schon für andere Werte verwendet.')));
    end if;
    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);
  end if;
  -- je Schlüssel
  for x in select e->>'schluessel' s, e->'wert' w, (e->>'revision')::int rev from jsonb_array_elements(v_ae) e order by e->>'schluessel' loop
    select * into k from schule.regel_katalog c where c.schluessel = x.s;
    select case when r.schluessel is not null then jsonb_build_object('w', r.wert) end into v_stand from schule.regel r where r.schluessel = x.s;
    v_code := case when k.schluessel is null then 'EINST_UNBEKANNT'
                   when k.einstellbar <> 'ja' then 'EINST_GESPERRT'
                   when not k.schreibbar then 'EINST_STUFE_NICHT_FREIGEGEBEN'
                   else schule.einst_wert_fehler(k, x.w) end;
    if v_code is null then
      if x.rev <> k.revision then v_code := 'EINST_STAND_VERALTET';
      elsif k.risiko = 'hoch' and not v_best then v_code := 'EINST_BESTAETIGUNG_FEHLT'; end if;
    end if;
    if v_code is not null then
      v_fehler := v_fehler || jsonb_build_object('code', v_code, 'schluessel', x.s,
        'aktuell', case when k.schluessel is not null then jsonb_build_object('wert', v_stand->'w', 'wert_vorhanden', v_stand is not null, 'revision', k.revision) end);
    end if;
    v_ziel := v_ziel || jsonb_build_object(x.s, x.w);
  end loop;
  -- harte Abhängigkeiten am ganzen Zielzustand (neue Werte + unveränderte Partner; fehlende Zeile = Standard des Katalogs); weiche nur als Hinweis
  if jsonb_array_length(v_fehler) = 0 then
    for b in select distinct on (c->>'bedingung') c from schule.regel_katalog kk, jsonb_array_elements(kk.bedingungen) c
              where c->>'links' = any(v_keys) or c->>'rechts' = any(v_keys) or (c->>'unterstuetzt' = 'false' and kk.schluessel = any(v_keys)) loop
      if b.c->>'unterstuetzt' = 'false' then
        if b.c->>'art' = 'hart' then v_fehler := v_fehler || jsonb_build_object('code', 'EINST_BEDINGUNG_UNBEKANNT', 'bedingung', b.c->>'bedingung'); end if;
        continue;
      end if;
      v_l := coalesce(v_ziel->(b.c->>'links'), (select r.wert from schule.regel r where r.schluessel = b.c->>'links'),
                      (select c2.standard from schule.regel_katalog c2 where c2.schluessel = b.c->>'links'));
      v_r := coalesce(v_ziel->(b.c->>'rechts'), (select r.wert from schule.regel r where r.schluessel = b.c->>'rechts'),
                      (select c2.standard from schule.regel_katalog c2 where c2.schluessel = b.c->>'rechts'));
      v_ok := case when v_l is null or v_r is null or jsonb_typeof(v_l) = 'null' or jsonb_typeof(v_r) = 'null' then true
                   when jsonb_typeof(v_l) = 'number' and jsonb_typeof(v_r) = 'number' then
                     case b.c->>'op' when '<=' then (v_l #>> '{}')::numeric <= (v_r #>> '{}')::numeric else (v_l #>> '{}')::numeric >= (v_r #>> '{}')::numeric end
                   when jsonb_typeof(v_l) = 'string' and jsonb_typeof(v_r) = 'string' then
                     case b.c->>'op' when '<=' then (v_l #>> '{}')::date + (b.c->>'links_tage')::int <= (v_r #>> '{}')::date + (b.c->>'rechts_tage')::int
                                     else (v_l #>> '{}')::date + (b.c->>'links_tage')::int >= (v_r #>> '{}')::date + (b.c->>'rechts_tage')::int end
                   else false end;
      if not v_ok then
        if b.c->>'art' = 'hart' then
          v_fehler := v_fehler || jsonb_build_object('code', 'EINST_ABHAENGIGKEIT', 'bedingung', b.c->>'bedingung', 'text', b.c->>'text',
                                                     'schluessel', jsonb_build_array(b.c->>'links', b.c->>'rechts'));
        else
          v_hinw := v_hinw || jsonb_build_object('bedingung', b.c->>'bedingung', 'text', b.c->>'text');
        end if;
      end if;
    end loop;
  end if;
  if jsonb_array_length(v_fehler) > 0 then
    return jsonb_build_object('ok', false, 'geaendert', false, 'anfrage_id', v_anfrage, 'fehler', v_fehler);
  end if;
  -- ändern: nur schule.regel; Revision und Protokoll schreibt der Trigger (als Seite, nur für die Schlüssel dieser Anfrage)
  insert into schule.regel_anfrage (anfrage_id, daten_md5, antwort) values (v_anfrage, v_md5, '{}'::jsonb) returning nr into v_nr;
  for x in select e->>'schluessel' s, e->'wert' w from jsonb_array_elements(v_ae) e order by e->>'schluessel' loop
    select * into k from schule.regel_katalog c where c.schluessel = x.s;
    select case when r.schluessel is not null then jsonb_build_object('w', r.wert) end into v_stand from schule.regel r where r.schluessel = x.s;
    if v_stand is not distinct from jsonb_build_object('w', x.w) then   -- gleicher Wert: keine Änderung, keine neue Revision
      v_erg := v_erg || jsonb_build_object('schluessel', x.s, 'alt', v_stand->'w', 'neu', x.w, 'revision_vorher', k.revision, 'revision', k.revision, 'unveraendert', true,
                                           'wirkung_ab', k.wirkung_ab);
      continue;
    end if;
    -- Schreibauftrag: nur diese Funktion schreibt ihn; der Trigger erkennt daran (Transaktion, Schlüssel, alt -> neu) die Seite
    insert into schule.regel_schreibauftrag (txid, anfrage_id, gruppe_nr, schluessel, alt, neu, wer_tn, wer, bestaetigt)
    values (txid_current(), v_anfrage, v_nr, x.s, v_stand, jsonb_build_object('w', x.w), p_wer_tn, p_wer, v_best);
    if v_stand is null then
      insert into schule.regel (schluessel, wert, hinweis) values (x.s, x.w, 'EINST-S1: ' || coalesce(k.info->>'titel', x.s));
    else
      update schule.regel set wert = x.w where schluessel = x.s;
    end if;
    select c.revision into v_rev from schule.regel_katalog c where c.schluessel = x.s;
    if v_rev <> k.revision + 1 then raise exception 'EINST-S1: Revision von % nicht fortgeschrieben (Trigger fehlt?)', x.s; end if;
    n := n + 1;
    v_erg := v_erg || jsonb_build_object('schluessel', x.s, 'alt', v_stand->'w', 'alt_vorhanden', v_stand is not null, 'neu', x.w, 'revision_vorher', k.revision,
                                         'revision', v_rev, 'wirkung_ab', k.wirkung_ab);
  end loop;
  if exists (select 1 from schule.regel_schreibauftrag a where a.txid = txid_current() and a.anfrage_id = v_anfrage and a.verbraucht_am is null) then
    raise exception 'EINST-S1: Schreibauftrag nicht verbraucht (Trigger fehlt oder Wert abweichend)'; end if;
  v_ant := jsonb_build_object('ok', true, 'geaendert', n > 0, 'anfrage_id', v_anfrage, 'gruppe_nr', v_nr, 'am', now(), 'aenderungen', v_erg, 'hinweise', v_hinw);
  update schule.regel_anfrage set antwort = v_ant where nr = v_nr;
  return v_ant;
  exception when lock_not_available or deadlock_detected or unique_violation or serialization_failure then
    raise exception 'EINST_BESETZT: Die Regeln werden gerade anderweitig geändert – bitte gleich noch einmal senden (gleiche anfrage_id)' using errcode = 'P0001';
  end;
end $function$;
