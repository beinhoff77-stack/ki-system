"""Test für HEFT7 (Vorrats-Runde rollend-heft7): tools/heft7_sql.py, Pakete tools/tests/aus/heft7_*.sql, Migration 20261216_heft7_vorrat.sql.

Teil 1 (immer): Dateien auf dem Stand; Migration = Einspiel-Paket; 63 Aufgaben, 27 Heft (zaehlt nein, form anwenden, f.heft, Zahl mit Toleranz);
  Plätze max_r + 51 000 + Platz (Runde heft7 = 51, frei neben 1–15 und formeln = 50, unter 80 000); kein DROP/DELETE-Befehl; übrige Pakete unverändert.
Teil 2 (lokales Postgres, NACHBAU – NICHT die echte Datenbank): RB-S-Nachbau (regelbezug_nachbau.sql, antwort_bewerten, Paket rb_s_einspielen.sql),
  Karte (karte_buchen H-Muss + FT-S-Filter aus regelbezug_sql_test.karte_sql), aufgaben_einfuegen (W150-F + FT-S); Auswahl (wdh_aufgabe_waehlen,
  mischkarten_waehlen, misch_gueltig) und Verstehens-Pflicht als ATTRAPPEN mit dem FT-S-Filter (aufgabe_zaehlt). Drei Kinder (eins Testkind).
  Fälle: Probe (execute und direkt) besteht und rollt zurück; Einspielen; Toleranz (innen/außen/Einheit/Punkt, Fehlbild) an echter antwort_bewerten;
  zweiter Lauf nichts; Abbruch bei belegtem Platz, bei Auswahl ohne Filter (Heft-Aufgabe gezogen), bei neuer Verstehens-Pflicht (Testkind-Schalter an),
  bei geändertem Bestand bis max_r.
Aufruf: python3 -I tools/tests/heft7_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools'))
import heft7_sql as H  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/heft7_sql.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'heft7_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'heft7_einspielen.sql').read_text(encoding='utf-8')
    assert H.MIGRATION.read_text(encoding='utf-8') == einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code)
        assert not re.search(r'(?i)(^|;)\s*(drop|delete|truncate\s+schule)\b', code, re.M)
        assert "set_config('lock_timeout', '3s', true)" in code
    z, weg = H.daten()
    assert len(z) == 63 and sum(x['heft'] for x in z) == 27 and not weg
    assert H.RUNDE == 51 and all(51000 < x['r'] - x['max_r'] < 52000 for x in z)
    for x in z:
        if x['heft']:
            a = x['a']
            assert a['zaehlt'] == 'nein' and a['form'] == 'anwenden' and a['f'].get('heft') is True and a['y'] == 'zahl' and a['o']['toleranz'] > 0, x['k']
    # übrige Pakete unverändert gegenüber origin/lernen-app
    namen = subprocess.run(['git', 'ls-tree', '--name-only', 'origin/lernen-app', 'tools/tests/aus/'], capture_output=True, text=True, cwd=str(WURZEL), check=True).stdout.split()
    for n in namen:
        if not (WURZEL / n).is_file(): continue
        alt = subprocess.run(['git', 'show', f'origin/lernen-app:{n}'], capture_output=True, cwd=str(WURZEL), check=True).stdout
        assert (WURZEL / n).read_bytes() == alt, n
    print(f'Teil 1 bestanden: 63 Aufgaben (27 Heft), {sum(len(x["fb"]) for x in z)} Fehlbilder, Plätze im Block 51 000, übrige Pakete unverändert')
    return probe, einsp, z


def auszug(datei, anfang, ende='$function$;'):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    j = re.compile(r'\bas \$').search(s, i).end()
    return s[i:s.index(ende, j) + len(ende)]


def nachbau(z):
    s = (MIG / '20261116_w150_r2_fehlermuster_zweiter_versuch.sql').read_text(encoding='utf-8')
    i = s.index('create or replace function schule.antwort_bewerten')
    ab = s[i:s.index('end $function$;', i) + len('end $function$;')]
    ae = auszug('20261118_w150_f_stufen_typ_bonus.sql', 'create or replace function schule.aufgaben_einfuegen(')
    ae = ae.replace('reihenfolge, pool, typ)', 'reihenfolge, pool, typ, form, zaehlt)').replace("x->>'g' from q", "x->>'g', x->>'form', x->>'zaehlt' from q")
    einh = sorted({(x['e'], x['t'], x['max_r']) for x in z})
    lz = {}
    for x in z: lz.setdefault(x['e'], []).append(x['lz']) if x['lz'] not in lz.get(x['e'], []) else None
    d = [(WURZEL / 'tools/tests/regelbezug_nachbau.sql').read_text(encoding='utf-8'), ab, ae, """
insert into schule.thema (id, schluessel) values (4, 'bestand'); insert into schule.einheit (id, thema_id, status) values (4, 4, 'freigegeben');
insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge) values
  (4, 'teiler', 'zahl', '{"text": "Bestand zahl"}', null, '{"wert": 12}', 't', 'w', 1),
  (4, 'teiler', 'auswahl', '{"text": "Bestand auswahl"}', '["a", "b", "c"]', '{"index": 1}', 't', 'w', 2),
  (4, 'teiler', 'luecken', '{"text": "Bestand luecken"}', null, '{"werte": [3, 4, 5]}', 't', 'w', 3);
"""]
    for e, t, mr in einh:
        et = json.dumps({'etappen': [{'lernziel': l} for l in lz[e] + ['andere']]})
        d.append(f"insert into schule.thema (id, schluessel) values ({e}, '{t}'); insert into schule.einheit (id, thema_id, status, inhalt) values ({e}, {e}, 'freigegeben', '{et}');")
        # Bestand: je Etappe drei Übungen (eine mit Verstehens-Form nur in der ersten Etappe), letzte bei max_r; eine Test-Aufgabe weit oben (Verstehens-Platz)
        for i, l in enumerate(lz[e]):
            form = "'fehler_detektiv'" if i == 0 else 'null'
            d.append(f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, stufe, typ, form) values "
                     f"({e}, '{l}', 'zahl', '{{\"text\": \"B {e} {l} 1\"}}', '{{\"wert\": 1}}', {mr - 30 + 3 * i}, 1, 'direkt', null), "
                     f"({e}, '{l}', 'zahl', '{{\"text\": \"B {e} {l} 2\"}}', '{{\"wert\": 2}}', {mr - 29 + 3 * i}, 2, 'mehrschritt', {form}), "
                     f"({e}, '{l}', 'zahl', '{{\"text\": \"B {e} {l} 3\"}}', '{{\"wert\": 3}}', {mr - 28 + 3 * i}, 3, 'direkt', null)"
                     + ''.join(f", ({e}, '{l}', 'zahl', '{{\"text\": \"C {e} {l} {j}\"}}', '{{\"wert\": {j}}}', {mr - 60 + 3 * i + j}, 1, 'direkt', null)" for j in range(3)) + ';')
        d.append(f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, stufe) values ({e}, 'andere', 'zahl', '{{\"text\": \"max {e}\"}}', '{{\"wert\": 0}}', {mr}, 1),"
                 f" ({e}, '{lz[e][0]}', 'zahl', '{{\"text\": \"oben {e}\"}}', '{{\"wert\": 0}}', {mr + 80001}, 2);")
    d.append(T.karte_sql())
    d.append("""create or replace function schule.karte_ziel(p_einheit bigint, p_lz text) returns int language sql stable set search_path to '' as $$
  select least(6, greatest(2, count(*)))::int from schule.aufgabe a where schule.aufgabe_zaehlt(a) and a.einheit_id = p_einheit and a.pool = 'uebung' and a.variante_gruppe = p_lz and a.freigegeben $$;   -- wie live (FT-S)""")
    d.append("""
insert into schule.lernender (id, ist_test) values (1, false), (2, false), (3, true) on conflict (id) do update set ist_test = excluded.ist_test;
insert into schule.regel (schluessel, wert) values ('verstehen_landung_an', '0') on conflict (schluessel) do update set wert = excluded.wert;
-- ATTRAPPEN mit dem FT-S-Filter (live: wdh_aufgabe_waehlen/mischkarten_waehlen/misch_gueltig; hier vereinfacht)
create function schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean) returns bigint language sql volatile set search_path to '' as $f$
  select a.id from schule.aufgabe a where a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) order by random() limit 1 $f$;
create function schule.mischkarten_waehlen(p_lernender bigint, p_einheit bigint, p_anzahl integer default 8) returns jsonb language sql volatile set search_path to '' as $f$
  select coalesce(jsonb_agg(jsonb_build_object('id', q.id)), '[]') from (select a.id from schule.aufgabe a where a.einheit_id = p_einheit and a.pool = 'uebung' and a.freigegeben
     and schule.aufgabe_zaehlt(a) order by random() limit p_anzahl) q $f$;
create function schule.misch_gueltig(p_lernender bigint, a schule.aufgabe, p jsonb) returns boolean language sql stable set search_path to '' as $f$
  select coalesce((p->>'misch')::boolean, false) and schule.aufgabe_zaehlt(a) and false $f$;
create function schule.karte_verstehen_noetig(p_einheit bigint, p_lz text) returns boolean language sql stable set search_path to '' as $f$
  select exists (select 1 from schule.aufgabe a where a.einheit_id = p_einheit and a.variante_gruppe = p_lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a)
     and a.form in ('fehler_detektiv', 'verfahren_waehlen', 'zwei_wege', 'bruecke', 'umkehren', 'viele_antworten')) $f$;
create function schule.karte_verstehen_pflicht(k schule.karte_stand, p_l bigint, p_einheit bigint, p_lz text) returns boolean language sql stable set search_path to '' as $f$
  select case when coalesce((select (r.wert #>> '{}')::int from schule.regel r where r.schluessel = 'verstehen_landung_an'), 0) = 0 then false
              when (select not l.ist_test from schule.lernender l where l.id = p_l) and (select (r.wert #>> '{}')::int from schule.regel r where r.schluessel = 'verstehen_landung_an') = 2 then false
              when k.sitzt_am is not null or coalesce(k.sitzt, false) then false else schule.karte_verstehen_noetig(p_einheit, p_lz) end $f$;
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, eigene_loesungen) values (1, 57, 'gleichschenklig', false, 2), (3, 58, 'thales', true, 6);
""")
    return '\n'.join(d)


def w(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def fehler(out):
    z = [x for x in out.splitlines() if 'ERROR:' in x]
    assert z, out[-600:]
    return z[0]


ZAEHLEN = ("select (select count(*) from schule.aufgabe) || '/' || (select count(*) from schule.aufgabe_fehlbild) || '/' || (select count(*) from schule.aufgabe_regel) || '/' "
           "|| (select md5(string_agg(k::text, '|' order by k::text)) from schule.karte_stand k);")


def teil2(probe, einsp, z):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        pg.sql(nachbau(z))
        pg.paket((AUS / 'rb_s_einspielen.sql').read_text(encoding='utf-8'))
        z0 = w(pg, ZAEHLEN)
        m = fehler(pg.paket(probe, 'HEFT7 PROBELAUF bestanden'))
        pg.sql(probe, 'HEFT7 PROBELAUF bestanden')
        assert w(pg, ZAEHLEN) == z0
        assert '"heft_gezogen": 0' in m and '"aufgaben": 63' in m and '"heft": 27' in m, m[:2000]
        k = json.loads(m[m.index('{'):m.rindex('}') + 1])
        assert len(k['toleranz']) == 27 and all(t['punkt_ok'] is False for t in k['toleranz']), k['toleranz'][:2]
        assert k['ziehung']['wiederholung_misch_zuege'] == 3 * 9 * 2 * H.ZIEHEN
        assert sorted(k['verstehen_noetig_geaendert']) == sorted(f'{e}:{l}' for e, l in {(x['e'], x['lz']) for x in z} if l not in ('mittelsenkrechte', 'gleichschenklig', 'thales')), k['verstehen_noetig_geaendert']
        print(f'Probe: bestanden, rollt zurück; {k["ziehung"]["wiederholung_misch_zuege"]} Ziehungen ohne Heft-Aufgabe; Toleranz aller 27 geprüft; '
              f'verstehen_noetig neu bei {len(k["verstehen_noetig_geaendert"])} Etappen (ohne neue Pflicht, Schalter aus)')
        # Abbruchfälle (je eine Transaktion, die abbricht)
        e57 = [x for x in z if x['e'] == 57][0]
        for vor, meldung in (
                (f"insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, loesung, reihenfolge, pool) values (57, 'x', 'zahl', '{{\"text\": \"im Weg\"}}', '{{\"wert\": 1}}', {e57['r']}, 'test');", 'schon belegt'),
                ("update schule.einheit set status = 'geprueft' where id = 58; update schule.aufgabe set reihenfolge = reihenfolge + 1 where einheit_id = 58 and variante_gruppe = 'andere';", 'Bestand bis max_r'),
                ("create or replace function schule.wdh_aufgabe_waehlen(p_l bigint, p_e bigint, p_lz text, p_misch boolean) returns bigint language sql volatile set search_path to '' as $f$"
                 " select a.id from schule.aufgabe a where a.einheit_id = p_e and a.variante_gruppe = p_lz and a.pool = 'uebung' and coalesce((a.frage->>'heft')::boolean, false) limit 1 $f$;", 'Heft-Aufgabe')):
            for paket in (einsp, probe):
                o = fehler(pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;', 'HEFT7 ABBRUCH'))
                assert meldung in o, (meldung, o[:500])
        vp = "update schule.regel set wert = '2' where schluessel = 'verstehen_landung_an';"
        o = fehler(pg.sql(vp + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${probe}$rbpaketinhalt$; end $rbpaket$;', 'HEFT7 PROBELAUF NICHT bestanden'))
        assert 'Verstehens-Pflicht ändert sich' in o and '"kind": 3' in o, o[:800]
        o = fehler(pg.sql(vp + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', 'HEFT7 ABBRUCH'))
        assert w(pg, ZAEHLEN) == z0
        print('Abbruch: belegter Platz, Bestand bis max_r geändert, Auswahl zieht Heft-Aufgabe, neue Verstehens-Pflicht (Testkind-Schalter an) – nichts geändert')
        # Gegenprobe: die Standard-Pakete der Runde (rollend_paket_sql.py) schreiben dieselben Zeilen – danach meldet HEFT7 „schon eingespielt“
        std = [(AUS / n).read_text(encoding='utf-8') for n in ('rollend_heft7_einspielen.sql', 'rb_nachtrag_heft7.sql')]
        o = pg.sql(''.join(f'do $p{i}$ begin execute $x{i}${t}$x{i}$; end $p{i}$;\n' for i, t in enumerate(std + [einsp])) + 'rollback;')
        assert 'HEFT7 schon eingespielt, nichts geändert' in o, o[-800:]
        assert w(pg, ZAEHLEN) == z0
        print('Gegenprobe: Standard-Pakete rollend_heft7_einspielen + rb_nachtrag_heft7 ergeben denselben Stand (HEFT7 danach „schon eingespielt“)')
        out = pg.paket(einsp)
        assert 'HEFT7 eingespielt' in out, out[-600:]
        n_fb = sum(len(x['fb']) for x in z)
        assert w(pg, "select count(*) from schule.aufgabe where reihenfolge between 51000 and 52700;") == '63'
        assert w(pg, "select count(*) from schule.aufgabe where zaehlt = 'nein' and form = 'anwenden' and (frage->>'heft')::boolean and not schule.aufgabe_zaehlt(aufgabe);") == '27'
        assert w(pg, "select count(*) from schule.aufgabe_fehlbild f join schule.aufgabe a on a.id = f.aufgabe_id where a.reihenfolge > 51000;") == str(n_fb)
        # (2) Toleranz an der echten antwort_bewerten: eine Heft-Aufgabe mit Dezimal-Sollwert
        h = [x for x in z if x['heft'] and x['a']['o']['wert'] != int(x['a']['o']['wert'])] or [x for x in z if x['heft']]
        h = h[0]
        o = h['a']['o']
        aid = w(pg, f"select id from schule.aufgabe where einheit_id = {h['e']} and reihenfolge = {h['r']};")
        def bew(ant):
            return json.loads(w(pg, f"select schule.antwort_bewerten(a, '{json.dumps({'wert': ant})}'::jsonb) from schule.aufgabe a where a.id = {aid};"))
        komma = lambda v: (f'{v:.2f}'.rstrip('0').rstrip('.')).replace('.', ',')
        assert bew(komma(o['wert'] + o['toleranz']))['richtig'] is True
        assert bew(komma(o['wert'] - o['toleranz'] + 0.05))['richtig'] is True
        assert bew(komma(o['wert'] + o['toleranz'] + 0.05))['richtig'] is False
        assert bew(komma(o['wert']) + ' ' + o.get('einheit', ''))['richtig'] is True
        assert bew(f"{o['wert'] + 0.1:.1f}")['format_ok'] is False                              # Punkt statt Komma
        fb = h['fb'][0]
        nr = w(pg, f"select schule.fehlbild_finden(a, '{json.dumps({'wert': fb['wert'].replace('.', ',')})}'::jsonb) from schule.aufgabe a where a.id = {aid};")
        assert nr == str(fb['nr']), (nr, fb)
        print(f"Toleranz {h['k']}: wert {o['wert']} ± {o['toleranz']} {o.get('einheit')}: Grenze innen richtig, 0,05 außerhalb falsch, mit Einheit richtig, Punkt = Formfehler, Fehlbild erkannt")
        z1 = w(pg, ZAEHLEN)
        out = pg.paket(einsp)
        assert 'HEFT7 schon eingespielt, nichts geändert' in out and w(pg, ZAEHLEN) == z1, out[-500:]
        pg.paket(probe, '"zustand": "schon eingespielt, nichts geändert"')
        print('Einspielen: 63 Aufgaben, 27 Heft nicht zählend, Fehlbilder/Regeln; zweiter Lauf und Probe danach: nichts geändert')
    finally:
        pg.ende()


def main():
    probe, einsp, z = teil1()
    teil2(probe, einsp, z)
    print('OK')


if __name__ == '__main__':
    main()
