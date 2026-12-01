#!/usr/bin/env python3
"""Nachbau-Test für das TYP1-Paket (tools/typ1_sql.py). Aufruf: python3 -I tools/tests/typ1_sql_test.py [--csv DATEI]
Lokales Postgres (wie tools/tests/regelbezug_sql_test.py): alle Themen- und Expeditions-Aufgaben des Registers eingespielt (typ = g laut Repo VOR TYP1, also ohne
die Paket-Arten), Trigger und Karten-Funktionen aus den Migrationen; dazu Sonderfälle: gesperrtes Doppel, live andere Art, fehlende Zeile, zwei freigegebene,
Stufe live 3, Aufgaben in einer Teil-Einheit (TL-S). Geprüft: Probelauf rollt zurück, Einspielen setzt genau die erwarteten Zeilen, an ihnen ändert sich nur typ,
alles andere byte-gleich; zweiter Lauf „schon eingetragen, nichts geändert“; ein fremder Trigger bricht ab.
Ohne CSV (/home/claude/arbeit/typen/zuordnung.csv fehlt) wird übersprungen.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import aufgaben_register as AR  # noqa: E402
import typ1_sql as T  # noqa: E402
import regelbezug_sql_test as RT  # noqa: E402

MIG = WURZEL / 'supabase/migrations'


def fn(datei, name):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(f'create or replace function schule.{name}(')
    j = s.index('$function$', s.index('$function$', i) + 10) + len('$function$')
    return s[i:j] + ';\n'


SCHEMA = """
create schema schule;
create table schule.thema (id bigint primary key, schluessel text not null, teil_stamm bigint);
create table schule.einheit (id bigint generated always as identity primary key, thema_id bigint, status text, version int default 1);
create table schule.expedition (id bigint generated always as identity primary key, schluessel text unique);
create table schule.aufgabe (id bigint generated always as identity primary key, einheit_id bigint, thema_id bigint, pool text, variante_gruppe text, stufe smallint,
  typ text, form text, zaehlt text, reihenfolge int, freigegeben boolean not null default true, antworttyp text, frage jsonb, antworten jsonb, loesung jsonb, tipp text,
  loesungsweg text, expedition_id bigint, teil text);
alter table schule.aufgabe add constraint aufgabe_typ_check check (typ is null or typ in ('direkt', 'erkennen', 'mehrschritt', 'einkleidung', 'umkehr', 'darstellung',
  'rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer', 'parameter', 'pruefung', 'knobel'));
create table schule.aufgabe_regel (aufgabe_id bigint primary key, regel text);
create table schule.aufgabe_fehlbild (aufgabe_id bigint, nr smallint, wert text, primary key (aufgabe_id, nr));
create table schule.aufgabe_vtest (aufgabe_id bigint primary key, schema boolean, ersetzt_test bigint);
create table schule.regel (schluessel text primary key, wert jsonb);
insert into schule.regel values ('verstehen_test_an', '0'), ('verstehen_landung_an', '0');
create table schule.testsitzung (id bigint primary key, lernender_id bigint, einheit_id bigint, status text, aufgaben bigint[], abgeschlossen_am timestamptz);
create table schule.versuch (id bigint generated always as identity primary key, lernender_id bigint, aufgabe_id bigint, testsitzung_id bigint, richtig boolean, am timestamptz default now());
create table schule.lernziel_stand (lernender_id bigint, einheit_id bigint, lernziel text, status text);
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text);
create function schule.einheit_schutz() returns trigger language plpgsql as $f$ begin return new; end $f$;
create function schule.leer_schutz() returns trigger language plpgsql as $f$ begin return coalesce(new, old); end $f$;
create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();
create trigger aufgabe_regel_schutz before update or delete on schule.aufgabe_regel for each row execute function schule.leer_schutz();
create trigger aufgabe_fehlbild_schutz before update or delete on schule.aufgabe_fehlbild for each row execute function schule.leer_schutz();
"""


def main(argv):
    csvp = Path(argv[argv.index('--csv') + 1]) if '--csv' in argv else T.CSV_VORGABE
    if not csvp.exists(): print('CSV fehlt – übersprungen'); return 0
    b = RT.pg_bin()
    if not b: print('Postgres fehlt – übersprungen'); return 0
    zeilen, aus, sicher, quellen = T.daten(csvp)
    soll = {z['k'][0]: z['art'] for z in zeilen}
    paket_k = {k for z in zeilen for k in z['k']}      # live vor TYP1 ohne Art (auch wenn das Repo g schon nachgetragen hat)
    reg = [z for z in AR.lade(mit_aufgabe=True) if z['quelle'] in ('thema', 'expedition') and z['freigabe'] == 'ja']
    pg = RT.PG(b)
    try:
        sql = SCHEMA
        sql += fn('20261118_w176_t4_expeditionen.sql', 'aufgabe_schutz').replace('create or replace function schule.aufgabe_schutz()', 'create function schule.aufgabe_schutz()')
        sql += 'create trigger aufgabe_schutz before update or delete on schule.aufgabe for each row execute function schule.aufgabe_schutz();\n'
        s = (MIG / '20261202_bd_s2_bedingung_ausgabe.sql').read_text(encoding='utf-8')
        i = s.index('create or replace function schule.aufgabe_bedingung_schutz()'); sql += s[i:s.index('end $$;', i) + 7] + '\n'
        sql += 'create trigger aufgabe_bedingung_schutz before update on schule.aufgabe for each row execute function schule.aufgabe_bedingung_schutz();\n'
        for d, n in (('20261116_w150_sitzt_regel_6_mit_schwer.sql', 'karte_ziel'), ('20261116_w150_sitzt_regel_6_mit_schwer.sql', 'karte_schwer_noetig'),
                     ('20261118_w176_t1_punkteregel.sql', 'karte_typen_noetig'), ('20261203_ft_s_form_takt.sql', 'aufgabe_zaehlt'),
                     ('20261203_ft_s_form_takt.sql', 'aufgabe_anwenden'), ('20261203_ft_s_form_takt.sql', 'karte_anwenden_noetig'),
                     ('20261212_vtest_s.sql', 'aufgabe_verstehen'), ('20261212_vtest_s.sql', 'verstehen_korrektur_art')):
            sql += fn(d, n)
        themen = sorted({AR.gruppe(z) for z in reg if z['quelle'] == 'thema'})
        tid = {t: i + 1 for i, t in enumerate(themen)}
        sql += 'insert into schule.thema values ' + ', '.join(f"({i}, '{t}', null)" for t, i in tid.items()) + f", (9999, 'funktionen.linear_teil2', {tid['funktionen.linear']});\n"
        sql += "insert into schule.einheit (thema_id, status) select id, 'freigegeben' from schule.thema order by id;\n"
        exps = sorted({z['schluessel'].split(':')[1] for z in reg if z['quelle'] == 'expedition'})
        sql += 'insert into schule.expedition (schluessel) values ' + ', '.join(f"('{e}')" for e in exps) + ';\n'
        rows = []
        for n, z in enumerate(reg):
            a = z['_a']
            rows.append({'f': a.get('f'), 'a': a.get('a'), 'o': a.get('o'), 'h': a.get('h'), 'w': a.get('w'), 'y': a.get('y'), 's': a.get('s'), 'g': None if z['schluessel'] in paket_k else a.get('g'),
                         'p': z['pool'], 'l': z['lernziel'], 'k': z['schluessel'],
                         'th': ('funktionen.linear_teil2' if z['thema'] == 'funktionen.linear' and n % 2 else z['thema']) if z['quelle'] == 'thema' else (z['thema'] or themen[0]),
                         'ex': z['schluessel'].split(':')[1] if z['quelle'] == 'expedition' else None, 'teil': z['kennung'] if z['quelle'] == 'expedition' else None})
        js = json.dumps(rows, ensure_ascii=False)
        sql += f"""create table public.k (k text, id bigint);
with x as (select value v, ordinality o from jsonb_array_elements($j${js}$j$::jsonb) with ordinality),
ins as (insert into schule.aufgabe (einheit_id, pool, variante_gruppe, stufe, typ, antworttyp, frage, antworten, loesung, tipp, loesungsweg, expedition_id, teil)
  select (select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id where t.schluessel = coalesce(v->>'th', '')),
         v->>'p', v->>'l', (v->>'s')::smallint, v->>'g', v->>'y', v->'f', case when v ? 'a' and v->'a' <> 'null' then v->'a' end, v->'o', v->>'h', v->>'w',
         (select id from schule.expedition where schluessel = v->>'ex'), v->>'teil'
  from x order by o returning id)
select 1;
insert into public.k select v->>'k', o from jsonb_array_elements($j${js}$j$::jsonb) with ordinality q(v, o);
"""
        pg.sql(sql)
        idk = lambda k: f"(select id from public.k where k = '{k}')"
        # Sonderfälle an Paketzeilen (je eine andere)
        ziele = [z['k'][0] for z in zeilen if z['k'][0].startswith('T:') and z['p'] != 'expedition'][:5]
        teil_ziel = next(z['k'][0] for z in zeilen if z['k'][0].startswith('T:funktionen.linear#') and
                         int(z['k'][0].split('#')[1]) in [i for i, x in enumerate(r for r in reg if r['thema'] == 'funktionen.linear')])
        gesp, anders, weg, doppelt, stufe3 = ziele
        sql = f"""alter table schule.aufgabe disable trigger user;
insert into schule.aufgabe (einheit_id, pool, variante_gruppe, stufe, typ, antworttyp, frage, antworten, loesung, tipp, loesungsweg, freigegeben)
  select einheit_id, pool, variante_gruppe, stufe, typ, antworttyp, frage, antworten, loesung, tipp, loesungsweg, false from schule.aufgabe where id = {idk(gesp)};
insert into schule.aufgabe (einheit_id, pool, variante_gruppe, stufe, typ, antworttyp, frage, antworten, loesung, tipp, loesungsweg, freigegeben)
  select einheit_id, pool, variante_gruppe, stufe, typ, antworttyp, frage, antworten, loesung, tipp, loesungsweg, true from schule.aufgabe where id = {idk(doppelt)};
update schule.aufgabe set typ = 'umkehr' where id = {idk(anders)} and true;
update schule.aufgabe set freigegeben = false where id = {idk(weg)};
update schule.aufgabe set stufe = 3 where id = {idk(stufe3)};
alter table schule.aufgabe enable trigger user;
"""
        if soll[anders] == 'umkehr': sql = sql.replace("typ = 'umkehr'", "typ = 'darstellung'")
        pg.sql(sql)
        dump = lambda: RT_dump(pg)
        vor = dump()
        probe, ein = T.paket(zeilen, probe=True), T.paket(zeilen)
        out = pg.paket(probe, 'TYP1 PROBELAUF bestanden')
        assert dump() == vor, 'Probelauf hat etwas verändert'
        m = re.search(r'PROBELAUF bestanden, ALLES zurückgerollt \(nichts eingespielt\): (\{.*\})', out)
        bericht = json.loads(m.group(1))
        out = pg.sql(f'do $w$ begin execute $i${ein}$i$; end $w$;\nselect current_setting(\'typ1.bericht\', true);')
        nach = dump()
        b2 = bericht
        aus_k = {k for ks in b2['ausgelassen_kennungen'].values() for k in ks}
        assert {anders, weg, doppelt, stufe3} <= aus_k, (b2['ausgelassen'],)
        assert b2['ausgelassen'] == {'aus: live andere Art': 1, 'aus: keine freigegebene Zeile': 1, 'aus: mehrere freigegebene Zeilen': 1, 'aus: Stufe live nicht 2': 1}, b2['ausgelassen']
        assert b2['gesetzt'] == len(zeilen) - 4 and b2['schon'] == 0 and b2['gesperrte_doppel_unberuehrt'] == 2, b2   # gesperrt: gesp-Doppel + weg
        # nur typ geändert, genau an den gesetzten Zeilen, mit der Soll-Art
        geaendert = {i for i in vor if vor[i] != nach[i]}
        assert all({k: v for k, v in vor[i].items() if k != 'typ'} == {k: v for k, v in nach[i].items() if k != 'typ'} for i in geaendert)
        assert len(geaendert) == b2['gesetzt'], (len(geaendert), b2['gesetzt'])
        kz = {int(r.split('|')[1]): r.split('|')[0] for r in jsonzeilen(pg, "select k || '|' || id from public.k;")}
        for i in geaendert: assert nach[i]['typ'] == soll[kz[i]], (kz[i], nach[i]['typ'])
        assert kz[[i for i in geaendert if kz[i] == teil_ziel][0]] == teil_ziel     # Teil-Einheit erkannt
        # zweiter Lauf
        b3 = json.loads(pg.paket(probe, 'PROBELAUF bestanden').split('nichts eingespielt): ', 1)[1].split('\n')[0].strip().rstrip('"'))
        assert b3['zustand'] == 'schon eingetragen, nichts geändert' and b3['gesetzt'] == 0 and b3['schon'] == len(zeilen) - 4, b3
        # fremder Trigger -> Abbruch
        pg.sql("alter table schule.aufgabe disable trigger user; update schule.aufgabe set typ = null where id = (select min(id) from schule.aufgabe where typ = 'mehrschritt' and pool = 'sicherung'); alter table schule.aufgabe enable trigger user;"
               "create trigger fremd after update on schule.aufgabe for each row execute function schule.leer_schutz();")
        pg.paket(probe, 'weichen von der Soll-Liste ab')
        print(f'TYP1 Nachbau: Paketzeilen {len(zeilen)}; Probelauf rollt zurück; gesetzt {b2["gesetzt"]} ({b2["gesetzt_je_art"]}), ausgelassen {b2["ausgelassen"]}; '
              f'nur typ geändert; Teil-Einheit erkannt; zweiter Lauf: {b3["zustand"]}; fremder Trigger bricht ab; Einheiten umgeschaltet {b2["einheiten_umgeschaltet"]}')
    finally:
        pg.ende()
    print('OK'); return 0


def jsonzeilen(pg, q):
    f = Path(pg.dir) / 'q.sql'; f.write_text(q, encoding='utf-8'); os.chmod(f, 0o644)
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-f', str(f)], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr[-2000:]
    return [x for x in p.stdout.splitlines() if x.strip()]


def RT_dump(pg):
    return {int(json.loads(x)['id']): json.loads(x) for x in jsonzeilen(pg, 'select to_jsonb(a)::text from schule.aufgabe a;')} | \
           {-int(json.loads(x)['id']): json.loads(x) for x in jsonzeilen(pg, 'select to_jsonb(e)::text from schule.einheit e;')}


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
