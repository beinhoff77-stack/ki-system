"""STUFE3-REGEL – zu leichte Stufe-3-Aufgaben zählen nicht mehr als „schwere Aufgabe“ für die Landung einer Etappe (Entscheidung des Nutzers 3.12.).

Grundlage: inhalte/plan/stufe3-nicht-schwer.json (384 Aufgaben, davon 4 ausgenommen – live nicht eindeutig, siehe AUSGENOMMEN; die beide Leser der Zweitdurchsicht als zu leicht werten; Zweig helfer-stufe3-zweit).
Die Liste nennt keine Datenbank-IDs, sondern Register-Schlüssel, Thema, Teilfähigkeit und den Erkennungs-Hash md5(frage::text ␟ antworten::text) – denselben,
mit dem einheit_abgleichen/aufgaben_einfuegen Aufgaben wiederfinden. Der Erzeuger ergänzt je Eintrag das Lernziel aus dem Register
(tools/aufgaben_register.py) und schreibt inhalte/plan/stufe3-regel-liste.json.

Zuordnung in der Datenbank (Paket und Lese-Dateien gleich): Stufe-3-Aufgaben mit gleichem Erkennungs-Hash und gleichem Lernziel; ist das nicht genau eine,
dann nur die in der Einheit des Themas (schule.thema_einheit). Harte Prüfung: genau eine Aufgabe je Eintrag, keine Aufgabe doppelt.

Erzeugt
  supabase/migrations/20261223_stufe3_regel.sql = tools/tests/aus/stufe3_regel_einspielen.sql   Einspielen
  tools/tests/aus/stufe3_regel_probe.sql                Probelauf (rollt ALLES zurück, Meldung < 600 Zeichen)
  tools/tests/aus/stufe3_regel_zuordnung_lesen.sql      nur SELECT: Zuordnung der 384 Einträge an der echten Datenbank, Stand von karte_buchen
  tools/tests/aus/stufe3_regel_etappen_lesen.sql        nur SELECT: je Etappe schwere Aufgaben, davon zu leicht, verbleibend (Schutzregel)
  tools/tests/aus/stufe3_regel_karten_lesen.sql         nur SELECT: Karten, deren schwer_ok nur aus zu leichten Aufgaben stammt (gelandet / nicht gelandet)
  tools/tests/aus/stufe3_regel_zuruecksetzen.sql        GETRENNTES Paket Variante (b): schwer_ok nicht gelandeter Karten zurücksetzen (nur nach Entscheidung)
  tools/tests/aus/stufe3_regel_zuruecksetzen_probe.sql  dessen Probe
Aufruf:  python3 -I tools/tests/stufe3_regel_einspielen.py [--pruefen]
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261223_stufe3_regel.sql'
QUELLE = WURZEL / 'inhalte/plan/stufe3-nicht-schwer.json'
LISTE = WURZEL / 'inhalte/plan/stufe3-regel-liste.json'

SCHWER_TYPEN = "('rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung')"
# Stelle in schule.karte_buchen, an der schwer_ok gesetzt wird (H-Muss/W150-F, seither unverändert; NB-S2 und FT-S ändern andere Stellen)
ANKER = f"if a.stufe = 3 and (a.typ is null or a.typ in {SCHWER_TYPEN}) then k.schwer_ok := true; end if;"
NEU = (f"if a.stufe = 3 and (a.typ is null or a.typ in {SCHWER_TYPEN}) and schule.aufgabe_schwer_zaehlt(a) then k.schwer_ok := true; end if; "
       "-- STUFE3-REGEL")
KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
KB_LIVE_MD5 = '28265ece5fe8745fd0d985a1a4312488'   # karte_buchen live (Lese-Abfrage an der echten Datenbank, 03.12.; = NB-S2-Stand)
# Live nicht eindeutig zuzuordnen (je zwei wortgleiche Aufgaben, keine in der Einheit des Themas; Lese-Abfrage 03.12.): bleiben vorerst „schwer“
AUSGENOMMEN = {
    'T:mengen.grundbegriffe#35': 'zwei wortgleiche Aufgaben, keine in der Einheit des Themas',
    'T:mengen.grundbegriffe#71': 'zwei wortgleiche Aufgaben, keine in der Einheit des Themas',
    'T:funktionen.scharen#35': 'zwei wortgleiche Aufgaben, keine in der Einheit des Themas',
    'T:funktionen.umkehr#207': 'zwei wortgleiche Aufgaben, keine in der Einheit des Themas',
}
REGEL = ('stufe3_nicht_schwer_an', 1, 'STUFE3-REGEL: 1 = Aufgaben aus schule.aufgabe_nicht_schwer zählen nicht als schwere Aufgabe für die Landung (Schutzregel: '
         'hat eine Etappe keine verbleibende schwere Aufgabe, zählt dort jede); 0 = wie bisher')


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + str(s).replace("'", "''") + "'"


def liste_bauen():
    """Liste mit Lernziel aus dem Register (nur beim Erzeugen; prüft den Erkennungs-Hash gegen den Inhalt im Repo)."""
    sys.path.insert(0, str(WURZEL / 'tools'))
    import aufgaben_register as R
    reg = {z['schluessel']: z for z in R.lade(mit_aufgabe=True)}
    out = []
    for e in json.loads(QUELLE.read_text(encoding='utf-8')):
        if e['schluessel'] in AUSGENOMMEN:
            continue
        z = reg[e['schluessel']]
        assert R.frage_hash(z['_a']) == e['frage_register_hash'], e['schluessel']
        assert z['stufe'] == 3 and z['lernziel'], e['schluessel']
        out.append({'schluessel': e['schluessel'], 'thema': e['thema'], 'lernziel': z['lernziel'], 'pool': z['pool'], 'typ': z['typ'],
                    'frage_register_hash': e['frage_register_hash'], 'grund': e['grund']})
    return out


def liste_lesen():
    return json.loads(LISTE.read_text(encoding='utf-8'))


# ---------- gemeinsame SQL-Teile ----------
def werte(liste):
    return ',\n'.join(f"    ({i}, {sq(e['schluessel'])}, {sq(e['thema'])}, {sq(e['lernziel'])}, {sq(e['frage_register_hash'])}, {sq(e['grund'])})"
                      for i, e in enumerate(liste, 1))


def zuordnung(liste):
    """CTEs liste, kand, treffer, zu (je Eintrag: n_alle, n_einheit, aufgabe_id oder null)."""
    return f"""liste(nr, schluessel, thema, lz, h, grund) as (values
{werte(liste)}),
  kand as (select a.id, a.einheit_id, a.variante_gruppe lz, md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '')) h
             from schule.aufgabe a where a.stufe = 3),
  treffer as (select l.nr, k.id, k.einheit_id = schule.thema_einheit(t.id) eigene
                from liste l join kand k on k.h = l.h and k.lz = l.lz left join schule.thema t on t.schluessel = l.thema),
  zu as (select l.nr, l.schluessel, l.grund,
                (select count(*) from treffer x where x.nr = l.nr)::int n_alle,
                (select count(*) from treffer x where x.nr = l.nr and x.eigene)::int n_einheit,
                case when (select count(*) from treffer x where x.nr = l.nr) = 1 then (select x.id from treffer x where x.nr = l.nr)
                     when (select count(*) from treffer x where x.nr = l.nr and x.eigene) = 1 then (select x.id from treffer x where x.nr = l.nr and x.eigene) end aufgabe_id
           from liste l)"""


SCHWER_A = f"a.stufe = 3 and (a.typ is null or a.typ in {SCHWER_TYPEN})"   # wie die Stelle in karte_buchen

FUNKTION = ('schule.aufgabe_schwer_zaehlt(schule.aufgabe)',
            "create or replace function schule.aufgabe_schwer_zaehlt(a schule.aufgabe)\n returns boolean language sql stable set search_path to ''\n", f"""
  -- STUFE3-REGEL: zählt die (schon als Stufe 3 mit schwerem Typ erkannte) Aufgabe als „schwere Aufgabe“ für die Landung?
  -- Nein nur, wenn der Schalter an ist, die Aufgabe in schule.aufgabe_nicht_schwer steht UND ihre Etappe noch eine andere echte schwere Aufgabe hat
  -- (Übung, freigegeben, zählend, Stufe 3 mit schwerem Typ, nicht gelistet). Schutzregel: ohne verbleibende schwere Aufgabe zählt jede.
  select schule.wd_regel('stufe3_nicht_schwer_an', 1) <> 1
      or not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = a.id)
      or not exists (select 1 from schule.aufgabe b
                      where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung' and b.freigegeben
                        and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in {SCHWER_TYPEN})
                        and not exists (select 1 from schule.aufgabe_nicht_schwer n where n.aufgabe_id = b.id));
""", 'STUFE3-REGEL: zählt eine Stufe-3-Aufgabe als schwere Aufgabe für die Landung (Liste zu leichter Aufgaben, Schalter, Schutzregel) – nur lesen')

TABELLE = ("""create table schule.aufgabe_nicht_schwer (
  aufgabe_id bigint primary key references schule.aufgabe(id),
  schluessel text not null,          -- Register-Schlüssel (T:/R:/B:) der Zweitdurchsicht
  grund text,
  quelle text not null,
  am timestamptz not null default now())""",
           'aufgabe_id:bigint:NO,schluessel:text:NO,grund:text:YES,quelle:text:NO,am:timestamp with time zone:NO')
QUELL_TEXT = 'stufe3-zweitdurchsicht 03.12.2026 (beide Leser: zu leicht)'


def stand(liste):
    t = FUNKTION[2]
    return {'liste': md5(json.dumps(liste, ensure_ascii=False, sort_keys=True)), 'funktion': md5(t), 'n': len(liste)}


def paket(probe, liste=None, kb_md5=KB_LIVE_MD5):
    liste = liste or liste_lesen()
    st = stand(liste)
    f, kopf, body, kommentar = FUNKTION
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- STUFE3-REGEL – zu leichte Stufe-3-Aufgaben zählen nicht als „schwere Aufgabe“ für die Landung ({titel}).
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py – nicht von Hand ändern. Test: tools/tests/stufe3_regel_test.py. Plan: inhalte/plan/stufe3-regel.md.
-- Neu: Tabelle schule.aufgabe_nicht_schwer ({st['n']} Aufgaben aus inhalte/plan/stufe3-regel-liste.json, Zuordnung über Erkennungs-Hash + Lernziel, sonst
--      zusätzlich die Einheit des Themas; genau eine Aufgabe je Eintrag), Funktion {f} (md5 {st['funktion']}), Regel {REGEL[0]} = {REGEL[1]}.
-- Geändert: {KB} an GENAU EINER Stelle (dort, wo schwer_ok gesetzt wird):
--   alt: {ANKER}
--   neu: {NEU}
--   karte_landet, etappen_stand und alle übrigen Funktionen bleiben unverändert. Aufgaben werden nicht geändert. Bestehende Karten bleiben, wie sie sind.
-- Weiche: Tabelle, Funktion, Stelle alle alt -> anlegen/ändern; alle neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
-- Kein DROP, kein DELETE, kein Trigger.
do $s3r$
declare
  fehler text[] := '{{}}'; z text[] := '{{}}'; d text; d_kb_alt text; d_kb_neu text; n int; n_alt int; n_neu int; v_kurz text; r record; v_l bigint; v_a bigint;
  v_b bigint; v_ok boolean; v_nicht text := '';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array['{KB}', 'schule.aufgabe_zaehlt(schule.aufgabe)', 'schule.wd_regel(text, integer)', 'schule.thema_einheit(bigint)'] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  if to_regclass('schule.regel') is null then fehler := fehler || text 'Voraussetzung fehlt: schule.regel'; end if;
  if cardinality(fehler) > 0 then raise exception 'STUFE3-REGEL ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Zustand
  d_kb_alt := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{KB}'));
  z := z || case when {zahl('d_kb_alt', NEU)} = 1 and position({sq(ANKER)} in d_kb_alt) = 0 then 'neu'
                 when {zahl('d_kb_alt', ANKER)} = 1 and position('STUFE3-REGEL' in d_kb_alt) = 0 then 'alt'
                 else 'sonst' end;
  if z[1] = 'sonst' then fehler := fehler || format('karte_buchen: Stelle „%s“ nicht genau einmal (md5 %s)', left({sq(ANKER)}, 60), md5(d_kb_alt)); end if;
  -- harte Bindung an den geprüften Stand: vorher genau {kb_md5}; nachher (Zweitlauf) muss das Zurückersetzen der einen Stelle genau diesen Stand ergeben
  if z[1] = 'alt' and md5(d_kb_alt) <> {sq(kb_md5)} then
    fehler := fehler || format('karte_buchen hat nicht den geprüften Stand (md5 %s, erwartet {kb_md5})', md5(d_kb_alt)); end if;
  if z[1] = 'neu' and md5(replace(d_kb_alt, {sq(NEU)}, {sq(ANKER)})) <> {sq(kb_md5)} then
    fehler := fehler || format('karte_buchen: neuer Stand passt nicht zum geprüften (md5 %s)', md5(d_kb_alt)); end if;
  z := z || case when to_regclass('schule.aufgabe_nicht_schwer') is null then 'alt'
                 when (select string_agg(c.column_name || ':' || c.data_type || ':' || c.is_nullable, ',' order by c.ordinal_position) from information_schema.columns c
                        where c.table_schema = 'schule' and c.table_name = 'aufgabe_nicht_schwer') = {sq(TABELLE[1])} then 'neu' else 'sonst' end;
  if z[2] = 'sonst' then fehler := fehler || text 'schule.aufgabe_nicht_schwer vorhanden, aber anders gebaut'; end if;
  z := z || case when to_regprocedure({sq(f)}) is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(st['funktion'])} then 'neu' else 'sonst' end;
  if z[3] = 'sonst' then fehler := fehler || text '{f} vorhanden, aber nicht im geprüften Stand'; end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  -- Zuordnung: genau eine Aufgabe je Eintrag, keine doppelt
  for r in with {zuordnung(liste)}
           select count(*) filter (where zu.aufgabe_id is null) fehlt, count(distinct zu.aufgabe_id) verschieden, count(*) alle,
                  string_agg(case when zu.aufgabe_id is null then zu.schluessel || ' (' || zu.n_alle || '/' || zu.n_einheit || ')' end, ', ') liste_fehlt
             from zu loop
    if r.fehlt > 0 or r.verschieden <> r.alle or r.alle <> {st['n']} then
      fehler := fehler || format('Zuordnung: %s von %s ohne genau eine Aufgabe, %s verschieden: %s', r.fehlt, r.alle, r.verschieden, left(coalesce(r.liste_fehlt, '–'), 300)); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'STUFE3-REGEL ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  insert into schule.regel (schluessel, wert, hinweis) values ({sq(REGEL[0])}, {sq(REGEL[1])}::jsonb, {sq(REGEL[2])}) on conflict (schluessel) do nothing;
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $s3x${TABELLE[0]}$s3x$;
    execute 'alter table schule.aufgabe_nicht_schwer enable row level security';
    execute 'revoke all on table schule.aufgabe_nicht_schwer from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.aufgabe_nicht_schwer from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.aufgabe_nicht_schwer from authenticated'; end if;
    execute $s3x$comment on table schule.aufgabe_nicht_schwer is 'STUFE3-REGEL: Stufe-3-Aufgaben, die nicht als schwere Aufgabe für die Landung zählen (Aufgaben selbst bleiben unverändert)'$s3x$;
    execute $s3x${kopf}as $function${body}$function$
$s3x$;
    execute $s3x$revoke all on function {f} from public$s3x$;
    execute $s3x$comment on function {f} is {sq(kommentar)}$s3x$;
    with {zuordnung(liste)}
    insert into schule.aufgabe_nicht_schwer (aufgabe_id, schluessel, grund, quelle) select zu.aufgabe_id, zu.schluessel, zu.grund, {sq(QUELL_TEXT)} from zu;
    d := pg_get_functiondef(to_regprocedure('{KB}'));
    execute replace(d, {sq(ANKER)}, {sq(NEU)});
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung
  d_kb_neu := (select p.prosrc from pg_proc p where p.oid = to_regprocedure('{KB}'));
  if (select count(*) from schule.aufgabe_nicht_schwer) <> {st['n']} or position({sq(NEU)} in d_kb_neu) = 0 or position({sq(ANKER)} in d_kb_neu) > 0
     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st['funktion'])}
     or exists (select 1 from schule.aufgabe_nicht_schwer n join schule.aufgabe a on a.id = n.aufgabe_id where a.stufe <> 3) then
    raise exception 'STUFE3-REGEL ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  -- gelistete Aufgaben in Etappen mit verbleibender schwerer Aufgabe zählen nicht mehr, Schutzregel-Etappen weiter
  select count(*) filter (where not schule.aufgabe_schwer_zaehlt(a)), count(*) filter (where schule.aufgabe_schwer_zaehlt(a))
    into n, n_neu from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id where {SCHWER_A};
  v_kurz := format('%s; karte_buchen md5 %s -> %s; %s Aufgaben gelistet, davon zählen %s nicht mehr als schwer, %s weiter (Schutzregel oder kein schwerer Typ/Übung); '
                   '%s in nicht freigegebener Einheit (eingetragen, wirken ab Freigabe)',
                   v_kurz, md5(d_kb_alt), md5(d_kb_neu), (select count(*) from schule.aufgabe_nicht_schwer), n, n_neu,
                   (select count(*) from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id join schule.einheit e on e.id = a.einheit_id
                     where e.status not in ('geprueft', 'freigegeben')));
"""
    if probe:
        s += f"""
  -- nur Probelauf: karte_buchen beim Testkind (Untertransaktion): gelistete Aufgabe setzt schwer_ok nicht, eine verbleibende schwere Aufgabe schon
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select x.aufgabe_id, (select b.id from schule.aufgabe b where b.einheit_id = a.einheit_id and b.variante_gruppe = a.variante_gruppe and b.pool = 'uebung'
                          and b.freigegeben and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in {SCHWER_TYPEN})
                          and not exists (select 1 from schule.aufgabe_nicht_schwer m where m.aufgabe_id = b.id) order by b.id limit 1)
    into v_a, v_b
    from schule.aufgabe_nicht_schwer x join schule.aufgabe a on a.id = x.aufgabe_id join schule.einheit e on e.id = a.einheit_id
   where v_l is not null and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and {SCHWER_A} and not schule.aufgabe_schwer_zaehlt(a)
     and e.status in ('geprueft', 'freigegeben')
   order by x.aufgabe_id limit 1;
  if v_a is null then v_nicht := 'karte_buchen (kein Testkind oder keine passende Aufgabe)';
  else
    begin
      insert into schule.karte_stand (lernender_id, einheit_id, lernziel) select v_l, a.einheit_id, a.variante_gruppe from schule.aufgabe a where a.id = v_a
        on conflict (lernender_id, einheit_id, lernziel) do nothing;
      update schule.karte_stand k set sitzt = false, schwer_ok = false, gezaehlt = '{{}}'::jsonb from schule.aufgabe a
       where a.id = v_a and k.lernender_id = v_l and k.einheit_id = a.einheit_id and k.lernziel = a.variante_gruppe;
      perform schule.karte_buchen(v_l, v_a, true, 0::smallint, clock_timestamp());
      if (select k.schwer_ok from schule.karte_stand k join schule.aufgabe a on a.id = v_a where k.lernender_id = v_l and k.einheit_id = a.einheit_id
            and k.lernziel = a.variante_gruppe) then raise exception 'S3_FALSCH|gelistete Aufgabe % hat schwer_ok gesetzt', v_a; end if;
      perform schule.karte_buchen(v_l, v_b, true, 0::smallint, clock_timestamp());
      v_ok := (select k.schwer_ok from schule.karte_stand k join schule.aufgabe a on a.id = v_a where k.lernender_id = v_l and k.einheit_id = a.einheit_id
                 and k.lernziel = a.variante_gruppe);
      raise exception 'S3_OK|%', case when v_ok then 'ja' else 'nein' end;
    exception when others then
      if sqlerrm like 'S3_FALSCH|%' then raise exception 'STUFE3-REGEL PROBELAUF ABBRUCH: %', sqlerrm;
      elsif sqlerrm = 'S3_OK|ja' then null;
      elsif sqlerrm = 'S3_OK|nein' then v_nicht := 'karte_buchen setzte schwer_ok auch mit der verbleibenden schweren Aufgabe nicht (Karte im Probe-Fall nicht offen?)';
      else v_nicht := 'karte_buchen: ' || left(sqlerrm, 100); end if;
    end;
  end if;
  raise exception '%', left(format('STUFE3-REGEL PROBELAUF %s – %s – ALLES zurückgerollt (nichts eingespielt)',
    case when v_nicht = '' then 'bestanden' else 'NICHT vollständig (nicht geprüft: ' || v_nicht || ')' end, v_kurz), 590);
"""
    else:
        s += "  raise notice 'STUFE3-REGEL %', v_kurz;\n"
    return s + 'end $s3r$;\n'


def zahl(ausdruck, text):
    """SQL: wie oft kommt text in ausdruck vor."""
    return f"((length({ausdruck}) - length(replace({ausdruck}, {sq(text)}, ''))) / {len(text)})"


def lesen_zuordnung(liste=None):
    liste = liste or liste_lesen()
    return f"""-- STUFE3-REGEL: Zuordnung der {len(liste)} Einträge (inhalte/plan/stufe3-regel-liste.json) an der Datenbank zählen – REINE SELECT-Abfrage, ändert nichts.
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py. Regel wie im Paket: Stufe-3-Aufgabe mit gleichem Erkennungs-Hash md5(frage::text ␟ antworten::text)
-- und gleichem Lernziel; mehrere -> nur die in der Einheit des Themas. Ergebnis: ein JSON mit Zahlen, den nicht eindeutigen Einträgen, Eigenschaften der
-- zugeordneten Aufgaben und dem Stand von schule.karte_buchen (md5, Stelle genau einmal?).
with {zuordnung(liste)}
select jsonb_build_object(
  'eintraege', (select count(*) from zu),
  'eindeutig', (select count(*) from zu where zu.aufgabe_id is not null),
  'eindeutig_ueber_hash_und_lernziel', (select count(*) from zu where zu.n_alle = 1),
  'eindeutig_erst_mit_einheit', (select count(*) from zu where zu.n_alle <> 1 and zu.n_einheit = 1),
  'aufgabe_doppelt', (select count(*) - count(distinct zu.aufgabe_id) from zu where zu.aufgabe_id is not null),
  'nicht_eindeutig', (select coalesce(jsonb_agg(jsonb_build_object('schluessel', zu.schluessel, 'treffer', zu.n_alle, 'in_einheit', zu.n_einheit) order by zu.nr), '[]')
                        from zu where zu.aufgabe_id is null),
  'zugeordnet', (select jsonb_build_object('nicht_freigegeben', count(*) filter (where not a.freigegeben), 'nicht_uebung', count(*) filter (where a.pool <> 'uebung'),
                                           'zaehlt_nein', count(*) filter (where not schule.aufgabe_zaehlt(a)),
                                           'kein_schwerer_typ', count(*) filter (where not ({SCHWER_A})), 'einheit_nicht_freigegeben', count(*) filter (where e.status not in ('geprueft', 'freigegeben')))
                   from zu join schule.aufgabe a on a.id = zu.aufgabe_id join schule.einheit e on e.id = a.einheit_id),
  'karte_buchen', (select jsonb_build_object('md5', md5(p.prosrc), 'stelle_alt', {zahl('p.prosrc', ANKER)},
                                             'stelle_neu', {zahl('p.prosrc', NEU)})
                     from pg_proc p where p.oid = to_regprocedure('{KB}')),
  'eingespielt', jsonb_build_object('tabelle', to_regclass('schule.aufgabe_nicht_schwer') is not null, 'funktion', to_regprocedure('{FUNKTION[0]}') is not null,
                                    'regel', (select r.wert from schule.regel r where r.schluessel = {sq(REGEL[0])})))::text zuordnung;
"""


def lesen_etappen(liste=None):
    liste = liste or liste_lesen()
    return f"""-- STUFE3-REGEL: je Etappe die schweren Aufgaben (Übung, freigegeben, zählend, Stufe 3 mit schwerem Typ – die Menge, die schwer_ok setzen kann),
-- davon zu leicht (Liste), verbleibend. Verbleibend 0 = Schutzregel greift (dort zählt weiter jede). REINE SELECT-Abfrage. Ein JSON.
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py. Zuordnung wie im Paket (vor dem Einspielen) bzw. aus schule.aufgabe_nicht_schwer (danach).
with {zuordnung(liste)},
  gel as (select zu.aufgabe_id from zu where zu.aufgabe_id is not null),
  et as (select a.einheit_id, a.variante_gruppe lz, count(*)::int schwer, count(*) filter (where a.id in (select gel.aufgabe_id from gel))::int zu_leicht
           from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
          where a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and {SCHWER_A} and e.status in ('geprueft', 'freigegeben')
          group by 1, 2)
select jsonb_build_object(
  'etappen_mit_schwerer_aufgabe', (select count(*) from et),
  'etappen_mit_zu_leichter', (select count(*) from et where et.zu_leicht > 0),
  'verbleibend_0_schutzregel', (select count(*) from et where et.zu_leicht > 0 and et.schwer = et.zu_leicht),
  'verbleibend_unter_4', (select count(*) from et where et.schwer - et.zu_leicht < 4),
  'gelistet_ausserhalb_dieser_menge', (select count(*) from gel where gel.aufgabe_id not in (select a.id from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
                                         where a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and {SCHWER_A} and e.status in ('geprueft', 'freigegeben'))),
  'schutzregel', (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', et.einheit_id, 'lernziel', et.lz, 'schwer', et.schwer, 'zu_leicht', et.zu_leicht)
                                            order by et.einheit_id, et.lz), '[]') from et where et.zu_leicht > 0 and et.schwer = et.zu_leicht),
  'knapp', (select coalesce(jsonb_agg(jsonb_build_object('einheit_id', et.einheit_id, 'lernziel', et.lz, 'schwer', et.schwer, 'zu_leicht', et.zu_leicht)
                                      order by et.einheit_id, et.lz), '[]') from et where et.zu_leicht > 0 and et.schwer > et.zu_leicht and et.schwer - et.zu_leicht < 4))::text etappen;
"""


# Karten, deren schwer_ok nur aus zu leichten Aufgaben stammen kann: schwer_ok wahr, unter den als Nachweis gezählten Aufgaben (karte_stand.gezaehlt)
# mindestens eine gelistete und keine, die nach der Regel als schwer zählt (schwere Aufgabe, nicht gelistet; Schutzregel-Etappen ausgenommen)
def karten_sql(gel_quelle):
    return f"""kk as (select k.lernender_id, k.einheit_id, k.lernziel, k.sitzt, k.gesetzt_am is not null gesetzt,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where {SCHWER_A}
                          and a.id in (select gel.aufgabe_id from {gel_quelle} gel)) mit_zu_leichter,
                 exists (select 1 from jsonb_object_keys(k.gezaehlt) g join schule.aufgabe a on a.id = g::bigint where {SCHWER_A}
                          and a.id not in (select gel.aufgabe_id from {gel_quelle} gel)) mit_echter,
                 not exists (select 1 from schule.aufgabe b where b.einheit_id = k.einheit_id and b.variante_gruppe = k.lernziel and b.pool = 'uebung' and b.freigegeben
                              and schule.aufgabe_zaehlt(b) and b.stufe = 3 and (b.typ is null or b.typ in {SCHWER_TYPEN})
                              and b.id not in (select gel.aufgabe_id from {gel_quelle} gel)) schutzregel
            from schule.karte_stand k where k.schwer_ok),
  nur as (select * from kk where kk.mit_zu_leichter and not kk.mit_echter and not kk.schutzregel)"""


def lesen_karten(liste=None):
    liste = liste or liste_lesen()
    return f"""-- STUFE3-REGEL: Karten mit schwer_ok, die ihre schwere Aufgabe NUR mit zu leichten Aufgaben erfüllt haben (Nachweise aus karte_stand.gezaehlt;
-- Schutzregel-Etappen ausgenommen). Getrennt: gelandet (bleiben, nichts wird aberkannt) und nicht gelandet (Variante b: zurücksetzen). Nur Kind-IDs.
-- REINE SELECT-Abfrage. Ein JSON. Erzeugt von tools/tests/stufe3_regel_einspielen.py.
-- Grenze: gezaehlt enthält je Aufgabe nur die erste eigene Lösung; schwer_ok aus der Zeit vor H3 (ohne gezaehlt) erscheint hier nicht.
with {zuordnung(liste)},
  gel as (select zu.aufgabe_id from zu where zu.aufgabe_id is not null),
  {karten_sql('gel')}
select jsonb_build_object(
  'karten_mit_schwer_ok', (select count(*) from kk),
  'nur_zu_leichte_gelandet', (select count(*) from nur where nur.sitzt),
  'nur_zu_leichte_nicht_gelandet', (select count(*) from nur where not nur.sitzt),
  'je_kind', (select coalesce(jsonb_object_agg(q.l, q.j), '{{}}') from (select nur.lernender_id l, jsonb_build_object('gelandet', count(*) filter (where nur.sitzt),
                'nicht_gelandet', count(*) filter (where not nur.sitzt)) j from nur group by nur.lernender_id) q),
  'nicht_gelandet', (select coalesce(jsonb_agg(jsonb_build_object('lernender_id', nur.lernender_id, 'einheit_id', nur.einheit_id, 'lernziel', nur.lernziel)
                                               order by nur.lernender_id, nur.einheit_id, nur.lernziel), '[]') from nur where not nur.sitzt))::text karten;
"""


def zuruecksetzen(probe):
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    return f"""-- STUFE3-REGEL Variante (b) – schwer_ok nicht gelandeter Karten zurücksetzen, deren schwere Aufgabe NUR mit zu leichten Aufgaben erfüllt war ({titel}).
-- NUR nach Entscheidung des Nutzers; Voraussetzung: STUFE3-REGEL eingespielt. Gelandete Karten bleiben unberührt (nichts wird aberkannt).
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py. Jede zurückgesetzte Karte wird in schule.stufe3_regel_zurueck festgehalten (Rücknahme möglich).
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s. Zweitlauf: nichts mehr zu tun.
do $s3z$
declare n int := 0; n_vor int; v_kurz text;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.aufgabe_nicht_schwer') is null or to_regprocedure('{FUNKTION[0]}') is null then
    raise exception 'STUFE3-REGEL ZURÜCKSETZEN ABBRUCH – nichts geändert: STUFE3-REGEL ist nicht eingespielt'; end if;
  if to_regclass('schule.stufe3_regel_zurueck') is null then
    execute 'create table schule.stufe3_regel_zurueck (lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, am timestamptz not null default now(), '
            'primary key (lernender_id, einheit_id, lernziel, am))';
    execute 'alter table schule.stufe3_regel_zurueck enable row level security';
    execute 'revoke all on table schule.stufe3_regel_zurueck from public';
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on table schule.stufe3_regel_zurueck from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on table schule.stufe3_regel_zurueck from authenticated'; end if;
    execute $s3x$comment on table schule.stufe3_regel_zurueck is 'STUFE3-REGEL Variante b: zurückgesetztes schwer_ok nicht gelandeter Karten (zur Rücknahme)'$s3x$;
  end if;
  with gel as (select n.aufgabe_id from schule.aufgabe_nicht_schwer n),
  {karten_sql('gel')}
  select count(*) into n_vor from nur where not nur.sitzt;
  with gel as (select n.aufgabe_id from schule.aufgabe_nicht_schwer n),
  {karten_sql('gel')},
  w as (update schule.karte_stand k set schwer_ok = false from nur
         where not nur.sitzt and k.lernender_id = nur.lernender_id and k.einheit_id = nur.einheit_id and k.lernziel = nur.lernziel and not k.sitzt and k.schwer_ok
        returning k.lernender_id, k.einheit_id, k.lernziel)
  insert into schule.stufe3_regel_zurueck (lernender_id, einheit_id, lernziel) select w.lernender_id, w.einheit_id, w.lernziel from w;
  get diagnostics n = row_count;
  if n <> n_vor then raise exception 'STUFE3-REGEL ZURÜCKSETZEN ABBRUCH – nichts geändert: % statt % Karten', n, n_vor; end if;
  if exists (with gel as (select n.aufgabe_id from schule.aufgabe_nicht_schwer n), {karten_sql('gel')} select 1 from nur where not nur.sitzt) then
    raise exception 'STUFE3-REGEL ZURÜCKSETZEN ABBRUCH – nichts geändert: danach noch Karten übrig'; end if;
  v_kurz := format('%s nicht gelandete Karten zurückgesetzt (je Kind: %s)', n,
                   (select coalesce(string_agg(q.l || ':' || q.n, ', '), '–') from (select z.lernender_id l, count(*) n from schule.stufe3_regel_zurueck z
                     where z.am = now() group by 1 order by 1) q));
""" + (("  raise exception 'STUFE3-REGEL ZURÜCKSETZEN PROBELAUF bestanden – % – ALLES zurückgerollt (nichts eingespielt)', v_kurz;\n") if probe
        else "  raise notice 'STUFE3-REGEL ZURÜCKSETZEN %', v_kurz;\n") + 'end $s3z$;\n'


def dateien(liste=None, kb_md5=KB_LIVE_MD5):
    e = paket(False, liste, kb_md5)
    return {MIGRATION: e, AUS / 'stufe3_regel_einspielen.sql': e, AUS / 'stufe3_regel_probe.sql': paket(True, liste, kb_md5),
            AUS / 'stufe3_regel_zuordnung_lesen.sql': lesen_zuordnung(liste), AUS / 'stufe3_regel_etappen_lesen.sql': lesen_etappen(liste),
            AUS / 'stufe3_regel_karten_lesen.sql': lesen_karten(liste), AUS / 'stufe3_regel_zuruecksetzen.sql': zuruecksetzen(False),
            AUS / 'stufe3_regel_zuruecksetzen_probe.sql': zuruecksetzen(True)}


def main():
    if '--variante' in sys.argv:   # nur für Tests: alle Dateien mit einer anderen Liste (JSON-Datei) in ein temporäres Verzeichnis, nie nach aus/
        i = sys.argv.index('--variante')
        liste = json.loads(Path(sys.argv[i + 1]).read_text(encoding='utf-8'))
        ziel = Path(sys.argv[i + 2]).resolve()
        kb_md5 = sys.argv[i + 3] if len(sys.argv) > i + 3 else KB_LIVE_MD5
        assert ziel != AUS.resolve()
        ziel.mkdir(parents=True, exist_ok=True)
        for pfad, inhalt in dateien(liste, kb_md5).items():
            if pfad != MIGRATION:
                (ziel / pfad.name).write_text(inhalt, encoding='utf-8')
        return 0
    pruefen = '--pruefen' in sys.argv
    falsch = 0
    if '--liste' in sys.argv:      # Liste aus Quelle + Register neu bauen
        LISTE.write_text(json.dumps(liste_bauen(), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print(f'{LISTE.relative_to(WURZEL)} geschrieben')
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
