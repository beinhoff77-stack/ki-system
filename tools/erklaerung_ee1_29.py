#!/usr/bin/env python3
"""Paket EE1-29: die 29 Erklärungs-Ergänzungen (Vorschlag Nr. 1-25, 27, 28, 30, 31; zurückgestellt: 26, 29, 32, 33) für schule.einheit.inhalt.

Nutzt die Daten und Wortlaute von tools/erklaerung_sql.py (unverändert, Vorschlag-JSON zweite Fassung). Unterschiede zum alten Paket (33):
  - Ausgangszustand wird am INHALT gebunden: md5 des jsonb-Textes des betroffenen Feldes (Wörterbuch bzw. Regel) vor (m_alt) und nach (m_neu) der Ergänzung,
    nicht mehr am Vergleich mit einer eingebetteten Kopie des Feldes. Das neue Feld wird in SQL aus dem Ist-Wert + Zusatz gebaut und muss m_neu ergeben.
  - Zweitlauf erkennt „schon eingespielt" per md5 (m_neu). Alle Vergleiche NULL-sicher.
  - Rest-Fingerabdrücke (Einheitszeilen außer inhalt, übrige Einheiten, übriger Inhalt der betroffenen Einheiten) vorher/nachher; keine Gesamtzählungen fremder Tabellen.
  - Eigene Rücknahme (stellt den Vorzustand md5-gleich her, prüft vorher den eingespielten Zustand).
Aufruf:  python3 -I tools/erklaerung_ee1_29.py                      -> Übersicht
         python3 -I tools/erklaerung_ee1_29.py --pakete [--pruefen]  -> schreibt/prüft tools/tests/aus/erklaerung_ee1_29_{probe,einspielen,ruecknahme}.sql
         python3 -I tools/erklaerung_ee1_29.py --themen [--pruefen]  -> Ergänzungen in inhalte/themen/*.json (Quelle für einheit_abgleichen; NACH dem Einspielen)
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import erklaerung_sql as E

AUS = E.AUS
OHNE = {'EE1-26', 'EE1-29', 'EE1-32', 'EE1-33'}      # Entscheidung des Nutzers: zurückgestellt
N = 29
PRUEF = {'woerter': 'woerter', 'woerter_ersetzen': 'woerter', 'regel': 'regel'}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def jtext(x):
    """Text, wie ihn jsonb::text liefert (für die hier vorkommenden Werte: Listen, Texte, Objekte mit einem Schlüssel)."""
    return json.dumps(x, ensure_ascii=False)


def daten():
    out = []
    for a in E.aenderungen():
        if a['k'] in OHNE: continue
        assert a['art'] in PRUEF, a['k']
        out.append(a)
    assert len(out) == N
    assert len({(a['thema'], a['lernziel']) for a in out}) == N
    return out


def zeile(a):
    ers = a['art'] == 'woerter_ersetzen'
    alt_paar = None
    if ers:
        alt_paar = [w for w in a['alt'] if w[0] == a['zusatz'][0]]
        assert len(alt_paar) == 1
        alt_paar = alt_paar[0]
    return (f"    ({E.q(a['k'][4:])}, {E.q(a['thema'])}, {E.q(a['lernziel'])}, {E.q(a['feld'])}, {'true' if ers else 'false'}, "
            f"{E.j(a['zusatz'])}, '{md5(jtext(a['alt']))}', '{md5(jtext(a['neu']))}', {E.j(alt_paar) if ers else 'null::jsonb'})")


KOPF = """-- Erklärungs-Ergänzungen EE1-29 ({modus}): 29 Etappen in schule.einheit.inhalt (Wörterbuch bzw. Regel); ohne Nr. 26, 29, 32, 33. Erzeugt von tools/erklaerung_ee1_29.py.
-- NICHT ohne den ausdrücklichen Satz des Nutzers einspielen. Ein do-Block, eine Transaktion, kein BEGIN/COMMIT. Bindung am Inhalt: md5 des Feldes (m_alt/m_neu).
{kopf2}
do $ee1$
declare
  v_probe boolean := {probe};
  z record; r record; tab text; cnt bigint; v_f text[] := '{{}}'; v_xid xid; v_cur jsonb; v_neu jsonb; v_pa jsonb; v_vor jsonb; v_nach jsonb; v_soll jsonb;
  v_sql text; v_ids bigint[]; v_fp_vor text[]; v_fp_nach text[]; v_audit jsonb := '{{}}'; v_n int := 0; v_fertig int := 0; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  v_xid := pg_current_xact_id()::xid;
  create temp table ee1_p on commit drop as select x.*, null::bigint e_id, null::int idx, null::bigint n, null::text zustand, null::jsonb neu from (values
{werte}
  ) x(k, th, lz, feld, ers, zus, m_alt, m_neu, alt_paar);
  v_sql := $q$select array[
    (select md5(coalesce(string_agg(md5((to_jsonb(e) - 'inhalt')::text), '|' order by e.id), '')) from schule.einheit e),
    (select md5(coalesce(string_agg(md5(e.inhalt::text), '|' order by e.id), '')) from schule.einheit e where e.id not in (select e_id from ee1_p)),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.id), '')) from schule.aufgabe x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
    (select md5(coalesce(string_agg(md5(x::text), '' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
    (select md5(coalesce(string_agg(md5((e.inhalt - 'etappen')::text), '|' order by e.id), '')) from schule.einheit e where e.id in (select e_id from ee1_p)),
    (select md5(coalesce(string_agg(md5(case when p.k is null then x.et::text else (x.et - p.feld)::text end), '|' order by e.id, x.o), ''))
       from schule.einheit e cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       left join ee1_p p on p.e_id = e.id and p.idx = x.o - 1 where e.id in (select e_id from ee1_p))]$q$;
  for i in 1..2 loop
    update ee1_p p set (n, e_id, idx) = (select count(*), min(e.id), min(x.o - 1) from schule.thema t join schule.einheit e on e.thema_id = t.id and e.status <> 'ersetzt'
       cross join lateral jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) with ordinality x(et, o)
       where t.schluessel in (p.th, p.th || '_teil2', p.th || '_teil3') and x.et->>'lernziel' = p.lz);
    if i = 1 then perform 1 from schule.einheit where id in (select e_id from ee1_p where e_id is not null) order by id for no key update;
      v_ids := array(select distinct e_id from ee1_p order by 1);
    elsif v_ids is distinct from array(select distinct e_id from ee1_p order by 1) then
      raise exception 'EE1-29 ABBRUCH, nichts geändert: Ziel-Einheiten nach dem Sperren andere als vorher (vorher %, jetzt %)', v_ids, array(select distinct e_id from ee1_p order by 1); end if;
  end loop;
  select array_agg(format('%s: %s Treffer für Etappe %s in %s, erwartet genau 1', k, n, lz, th) order by k) into v_f from ee1_p where n is distinct from 1;
  if v_f is not null then raise exception 'EE1-29 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_f := '{{}}';
{zustand}
  if array_length(v_f, 1) > 0 then raise exception 'EE1-29 ABBRUCH, nichts geändert (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
{vorspann}
  execute v_sql into v_fp_vor;
  for r in select distinct e_id from ee1_p where zustand = '{arbeit}' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    v_soll := v_vor->'inhalt';
    for z in select * from ee1_p where e_id = r.e_id and zustand = '{arbeit}' order by k loop
      v_soll := jsonb_set(v_soll, array['etappen', z.idx::text, z.feld], z.neu, false);
      v_n := v_n + 1;
    end loop;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = r.e_id; end if;
    update schule.einheit set inhalt = v_soll where id = r.e_id;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = r.e_id; end if;
    select to_jsonb(e) into v_nach from schule.einheit e where e.id = r.e_id;
    if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then v_f := v_f || format('Einheit %s: Zeile außer inhalt verändert', r.e_id); end if;
    if (v_nach->'inhalt') is distinct from v_soll then v_f := v_f || format('Einheit %s: inhalt nicht wie erwartet', r.e_id); end if;
  end loop;
  execute v_sql into v_fp_nach;
  if v_fp_vor is distinct from v_fp_nach then v_f := v_f || format('Fingerabdruck verändert: %s', (select string_agg((array['Einheitszeilen', 'übrige Einheiten', 'aufgabe', 'aufgabe_fehlbild', 'aufgabe_regel', 'Einheit ohne Etappen', 'Etappen-Rest'])[i], ', ') from generate_subscripts(v_fp_vor, 1) i where v_fp_vor[i] is distinct from v_fp_nach[i])); end if;
{ende}
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_audit is distinct from (case when v_n = 0 then '{{}}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from ee1_p where zustand = '{arbeit}')) end) then
    v_f := v_f || format('Schreibprüfung: %s (erwartet nur einheit)', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'EE1-29 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('ergaenzungen', (select count(*) from ee1_p), '{zaehl}', v_n, '{fertig}', v_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from ee1_p where zustand = '{arbeit}'), 'schreibzeilen_je_tabelle', v_audit, 'fehler', 0);
{schluss}end $ee1$;
"""

# ---- Einspielen: Zustand je Ergänzung (md5 des Ist-Feldes), Soll-Feld bauen und gegen m_neu prüfen
ZUSTAND_EIN = """  for z in select * from ee1_p order by k loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is not distinct from z.m_neu then update ee1_p set zustand = 'fertig' where k = z.k; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_alt then
      v_pa := case when z.feld = 'regel' then null when jsonb_typeof(z.zus->0) = 'string' then jsonb_build_array(z.zus) else z.zus end;
      v_neu := case when z.ers then (select jsonb_agg(case when w->>0 = z.zus->>0 then z.zus else w end order by o) from jsonb_array_elements(v_cur) with ordinality x(w, o))
                    when z.feld = 'regel' then to_jsonb((v_cur#>>'{}') || ' ' || (z.zus#>>'{}')) else v_cur || v_pa end;
      if md5(v_neu::text) is distinct from z.m_neu then v_f := v_f || format('%s: Soll-Feld ergibt nicht den erwarteten md5 (Wortlaut oder Aufbau weicht ab)', z.k);
      elsif not z.ers and z.feld = 'woerter' and exists (select 1 from jsonb_array_elements(v_cur) w, jsonb_array_elements(v_pa) n where w->>0 = n->>0) then
        v_f := v_f || format('%s: Wort schon im Wörterbuch (Kollision), nichts ersetzt', z.k);
      else update ee1_p set zustand = 'neu', neu = v_neu where k = z.k; end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s weicht vom erwarteten Ausgangszustand ab (md5 %s, erwartet %s oder %s): %s', z.k, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_alt, z.m_neu, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;"""

ENDE_EIN = """  for z in select * from ee1_p order by k loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    v_pa := case when z.feld = 'regel' then null when jsonb_typeof(z.zus->0) = 'string' then jsonb_build_array(z.zus) else z.zus end;
    if md5(v_cur::text) is distinct from z.m_neu then v_f := v_f || format('%s: Endzustand md5 stimmt nicht', z.k);
    elsif (case when z.feld = 'regel' then (length(v_cur#>>'{}') - length(replace(v_cur#>>'{}', z.zus#>>'{}', ''))) / length(z.zus#>>'{}')
           else (select count(*) from jsonb_array_elements(v_cur) w, jsonb_array_elements(v_pa) n where w->>0 = n->>0) end)
         is distinct from (case when z.feld = 'regel' then 1 else jsonb_array_length(v_pa) end) then v_f := v_f || format('%s: Ergänzung nicht genau einmal enthalten', z.k); end if;
  end loop;"""

# ---- Rücknahme: alle 29 müssen im eingespielten Zustand (m_neu) sein; alt wird aus Ist-Wert zurückgebaut und gegen m_alt geprüft
ZUSTAND_RUECK = """  for z in select * from ee1_p order by k loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is not distinct from z.m_alt then update ee1_p set zustand = 'vorher' where k = z.k; v_fertig := v_fertig + 1;
    elsif md5(v_cur::text) is not distinct from z.m_neu then
      v_pa := case when z.feld = 'regel' then null when jsonb_typeof(z.zus->0) = 'string' then jsonb_build_array(z.zus) else z.zus end;
      v_neu := case when z.ers then (select jsonb_agg(case when w->>0 = z.zus->>0 then z.alt_paar else w end order by o) from jsonb_array_elements(v_cur) with ordinality x(w, o))
                    when z.feld = 'regel' then to_jsonb(left(v_cur#>>'{}', length(v_cur#>>'{}') - length(' ' || (z.zus#>>'{}'))))
                    else (select coalesce(jsonb_agg(w order by o), '[]'::jsonb) from jsonb_array_elements(v_cur) with ordinality x(w, o) where o <= jsonb_array_length(v_cur) - jsonb_array_length(v_pa)) end;
      if md5(v_neu::text) is distinct from z.m_alt then v_f := v_f || format('%s: Rückbau ergibt nicht den erwarteten Vorzustand (md5)', z.k);
      else update ee1_p set zustand = 'zurueck', neu = v_neu where k = z.k; end if;
    else v_f := v_f || format('%s: Einheit %s, Etappe %s, Feld %s ist weder im Vorzustand noch im eingespielten Zustand (md5 %s, erwartet %s oder %s): %s', z.k, z.e_id, z.lz, z.feld,
         coalesce(md5(v_cur::text), 'NULL'), z.m_alt, z.m_neu, left(coalesce(v_cur::text, 'NULL'), 200)); end if;
  end loop;"""
VORSPANN_RUECK = """  if v_fertig > 0 and v_fertig < (select count(*) from ee1_p) then raise exception 'EE1-29 RÜCKNAHME ABBRUCH, nichts geändert: % Felder schon im Vorzustand, % im eingespielten Zustand (gemischt)', v_fertig, (select count(*) from ee1_p) - v_fertig; end if;"""
ENDE_RUECK = """  for z in select * from ee1_p order by k loop
    select e.inhalt->'etappen'->z.idx->z.feld into v_cur from schule.einheit e where e.id = z.e_id;
    if md5(v_cur::text) is distinct from z.m_alt then v_f := v_f || format('%s: Endzustand md5 ist nicht der Vorzustand', z.k); end if;
  end loop;"""


def paket(ae, art):
    werte = ',\n'.join(zeile(a) for a in ae)
    if art == 'ruecknahme':
        kw = dict(modus='RÜCKNAHME', kopf2="-- Stellt den Vorzustand her (md5-gleich). Vorher: alle 29 Felder müssen im eingespielten Zustand sein (m_neu); schon im Vorzustand = nichts zu tun; gemischt oder\n-- anders = Abbruch ohne Änderung. Probelauf gibt es für die Rücknahme nicht; Rest-Fingerabdrücke, Schreibprüfung und Endzustand wie beim Einspielen.",
                  probe='false', zustand=ZUSTAND_RUECK, vorspann=VORSPANN_RUECK, ende=ENDE_RUECK, arbeit='zurueck', zaehl='zurueckgenommen', fertig='schon_im_vorzustand',
                  schluss="  raise notice 'EE1-29 zurückgenommen: %', v_bericht::text;\n")
    else:
        probe = art == 'probe'
        kw = dict(modus='Probelauf (v_probe = true, rollt ALLES zurück) oder Einspielen (v_probe = false)',
                  kopf2="-- Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe (false/true). Zweiter Lauf: schon eingespielt (md5 m_neu) = nichts schreiben.\n-- Reihenfolge: Probe -> Einspielen -> danach python3 -I tools/erklaerung_ee1_29.py --themen (Themen-Dateien nachziehen).",
                  probe='true' if probe else 'false', zustand=ZUSTAND_EIN, vorspann='', ende=ENDE_EIN, arbeit='neu', zaehl='neu', fertig='schon_ergaenzt',
                  schluss="  if v_probe then raise exception 'PROBELAUF bestanden (EE1-29): alles zurückgerollt, nichts eingespielt. Bericht: %', v_bericht::text; end if;\n  raise notice 'EE1-29 eingespielt: %', v_bericht::text;\n")
    t = KOPF.format(werte=werte, **kw)
    if art == 'probe': pass
    return t


def pakete(ae):
    return [('erklaerung_ee1_29_probe.sql', paket(ae, 'probe')), ('erklaerung_ee1_29_einspielen.sql', paket(ae, 'einspielen')),
            ('erklaerung_ee1_29_ruecknahme.sql', paket(ae, 'ruecknahme'))]


def themen(ae, pruefen):
    offen, geschrieben = [], set()
    for a in ae:
        p = E.datei(a['thema'])
        d = E.lesen(p)
        e = E.etappe(d, a['lernziel'])
        import ee1_nacharbeit      # Wortlaut der EE1-Nacharbeit schon in der Datei: gilt als Stand EE1-29
        cur = ee1_nacharbeit.vorstand(a['thema'], a['lernziel'], a['feld'], e.get(a['feld']))
        if cur == a['neu']: continue
        assert cur == a['alt'], (a['k'], 'Themen-Datei weder alt noch neu')
        offen.append(a['k'])
        if not pruefen:
            e[a['feld']] = a['neu']
            ende = '\n' if p.read_text(encoding='utf-8').endswith('\n') else ''
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ende, encoding='utf-8')
            geschrieben.add(p.name)
    return offen, geschrieben


def main():
    ae = daten()
    if '--themen' in sys.argv:
        offen, geschrieben = themen(ae, '--pruefen' in sys.argv)
        if '--pruefen' in sys.argv:
            print(f'{len(ae) - len(offen)} von {len(ae)} Ergänzungen stehen in den Themen-Dateien' + (f'; offen: {", ".join(offen)}' if offen else ''))
            sys.exit(0 if not offen else 1)
        print(f'{len(offen)} Ergänzungen geschrieben in {", ".join(sorted(geschrieben)) or "keine Datei"}'); return
    if '--pakete' in sys.argv:
        E.schreiben([(AUS / n, t) for n, t in pakete(ae)], '--pruefen' in sys.argv); return
    for a in ae:
        print(f"{a['k']}  {a['thema']}/{a['lernziel']}  {a['art']}  m_alt={md5(jtext(a['alt']))}  m_neu={md5(jtext(a['neu']))}")


if __name__ == '__main__':
    main()
