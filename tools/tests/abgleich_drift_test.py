"""Test für tools/abgleich_sql.py und die Drift-Funktionen (lokale Postgres-Instanz in /tmp, nie die echte Datenbank).

Nachbau: schule.thema/einheit/aufgabe (nur benötigte Spalten), schule.aufgaben_einfuegen und schule.einheit_abgleichen wie live (Stand 19.12.2026),
ohne die Schutz-Trigger. Prüft: Messung bei gleichem Stand = kein Verlust; jeder Verlust-Code einzeln; Erlaubnis (--erlaube); Inline-Messung = Funktion;
Familien (Teil-Einheiten) erkennen doppelte Etappen/Aufgaben; Sperre (einheit_abgleichen nur über die geschützte Funktion); Migrationsdateien = Werkzeug-Ausgabe.
Aufruf: python3 -I tools/tests/abgleich_drift_test.py   (endet mit OK; ohne lokale Postgres-Programme nur der Teil ohne Datenbank)
"""
import glob
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import abgleich_sql as T  # noqa: E402

FIXTURE = r"""
create role anon; create role authenticated;
create schema schule;
create table schule.thema (id bigint primary key, schluessel text, teil_stamm bigint);
create table schule.einheit (id bigint primary key, thema_id bigint, version int default 1, status text default 'entwurf', inhalt jsonb);
create table schule.aufgabe (id bigserial primary key, einheit_id bigint, thema_id bigint, teilfaehigkeit text, art text, stufe smallint, variante_gruppe text,
  antworttyp text, frage jsonb, antworten jsonb, loesung jsonb, tipp text, loesungsweg text, punkte_max numeric, reihenfolge int, pool text,
  freigegeben boolean not null default true, typ text, expedition_id bigint, teil text, form text, zaehlt text);
create or replace function schule.aufgaben_einfuegen(p_e bigint, p jsonb) returns integer language sql set search_path to '' as $$
with q as (select value x from jsonb_array_elements(p)), ins as (
insert into schule.aufgabe(einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, punkte_max, reihenfolge, pool, typ, form, zaehlt)
select p_e, (select thema_id from schule.einheit where id = p_e), x->>'t', case x->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end,
  (x->>'s')::smallint, x->>'l', x->>'y', x->'f', case when x ? 'a' then x->'a' end, x->'o', x->>'h', x->>'w', 1, (x->>'r')::int, x->>'p', x->>'g', x->>'form', x->>'zaehlt' from q
where not exists (select 1 from schule.aufgabe b where b.einheit_id = p_e and b.frage = x->'f' and b.antworten is not distinct from (case when x ? 'a' then x->'a' end))
returning 1) select count(*)::int from ins $$;
create or replace function schule.einheit_abgleichen(p jsonb, p_fehlende text default 'lassen') returns jsonb
language plpgsql security definer set search_path to '' as $$
declare v_t bigint := (p->>'thema_id')::bigint; v_e bigint; v_status text; v_neu int; v_geaendert int; v_fehlend int; v_weg int := 0; v_auf jsonb; v_max int;
begin
  if p_fehlende not in ('lassen', 'sperren', 'loeschen') then raise exception 'p_fehlende: lassen, sperren oder loeschen'; end if;
  select e.id, e.status into v_e, v_status from schule.einheit e join schule.thema t on t.id = e.thema_id
   where e.thema_id = v_t and t.schluessel = p->>'thema_schluessel' and e.status <> 'ersetzt' order by e.version desc limit 1;
  if v_e is null then raise exception 'Keine Einheit für Thema %', p->>'thema_schluessel'; end if;
  if jsonb_array_length(coalesce(p->'inhalt'->'etappen', '[]'::jsonb)) < 3 then raise exception 'Datei unvollständig'; end if;
  update schule.einheit e set inhalt = (e.inhalt - 'etappen' - 'abschnitte' - 'merke' - 'ziel' - 'teilfaehigkeiten') || ((p->'inhalt') - 'quellen' - 'bewertung')
    || jsonb_build_object('bewertung', coalesce(e.inhalt->'bewertung', '{}'::jsonb) || coalesce(p->'inhalt'->'bewertung', '{}'::jsonb))
   where e.id = v_e;
  with q as (select a from jsonb_array_elements(p->'aufgaben') a)
  update schule.aufgabe b set loesung = q.a->'o', tipp = q.a->>'h', loesungsweg = q.a->>'w', stufe = (q.a->>'s')::smallint,
         variante_gruppe = q.a->>'l', teilfaehigkeit = q.a->>'t', pool = q.a->>'p', typ = q.a->>'g',
         art = case q.a->>'p' when 'uebung' then 'uebung' when 'bonus' then 'uebung' when 'test' then 'blocktest' else 'nachtest' end
    from q where b.einheit_id = v_e and b.pool is distinct from 'expedition' and b.frage = q.a->'f' and b.antworten is not distinct from (case when q.a ? 'a' then q.a->'a' end)
     and (b.loesung, b.tipp, b.loesungsweg, b.stufe, b.variante_gruppe, b.pool, b.typ) is distinct from (q.a->'o', q.a->>'h', q.a->>'w', (q.a->>'s')::smallint, q.a->>'l', q.a->>'p', q.a->>'g');
  get diagnostics v_geaendert = row_count;
  select coalesce(max(reihenfolge), 0) into v_max from schule.aufgabe where einheit_id = v_e;
  select jsonb_agg((x.a - 'c' - 'zahl') || jsonb_build_object('r', v_max + x.nr)) into v_auf from (
    select a, row_number() over (order by ord) nr from jsonb_array_elements(p->'aufgaben') with ordinality q(a, ord)
     where not exists (select 1 from schule.aufgabe b where b.einheit_id = v_e and b.pool is distinct from 'expedition' and b.frage = a->'f' and b.antworten is not distinct from (case when a ? 'a' then a->'a' end))) x;
  v_neu := case when v_auf is null then 0 else schule.aufgaben_einfuegen(v_e, v_auf) end;
  select count(*) into v_fehlend from schule.aufgabe b where b.einheit_id = v_e and b.pool is distinct from 'expedition'
     and not exists (select 1 from jsonb_array_elements(p->'aufgaben') a where b.frage = a->'f' and b.antworten is not distinct from (case when a ? 'a' then a->'a' end));
  if p_fehlende = 'sperren' and v_fehlend > 0 then
    update schule.aufgabe b set freigegeben = false where b.einheit_id = v_e and b.pool is distinct from 'expedition'
       and not exists (select 1 from jsonb_array_elements(p->'aufgaben') a where b.frage = a->'f' and b.antworten is not distinct from (case when a ? 'a' then a->'a' end));
  elsif p_fehlende = 'loeschen' and v_fehlend > 0 then
    if v_status <> 'entwurf' then raise exception 'Löschen nur bei Entwürfen (Einheit % ist %)', v_e, v_status; end if;
    delete from schule.aufgabe b where b.einheit_id = v_e and b.pool is distinct from 'expedition'
       and not exists (select 1 from jsonb_array_elements(p->'aufgaben') a where b.frage = a->'f' and b.antworten is not distinct from (case when a ? 'a' then a->'a' end));
    get diagnostics v_weg = row_count;
  end if;
  return jsonb_build_object('einheit_id', v_e, 'thema', p->>'thema_schluessel', 'aufgaben_geaendert', v_geaendert, 'aufgaben_neu', v_neu, 'nicht_mehr_in_datei', v_fehlend, 'entfernt', v_weg);
end $$;
"""


def etappe(lz, text='x'):
    return {'lernziel': lz, 'titel': lz, 'regel': text, 'schritte': ['a'], 'fehler': 'f'}


def aufg(lz, n, loesung=1, pool='uebung'):
    return {'l': lz, 't': lz, 'p': pool, 's': 1, 'y': 'zahl', 'f': {'text': f'{lz} Aufgabe {n}'}, 'o': {'wert': loesung}, 'h': 'Tipp', 'w': 'Weg', 'g': 'direkt'}


def datei(schl, tid, lzs, n=3, **kw):
    return {'thema_schluessel': schl, 'thema_id': tid, 'block_id': 1, 'klasse': 7, 'autor': 'test',
            'inhalt': {'ziel': 'Z', 'merke': ['m'], 'abschnitte': [{'titel': 'A', 'lernziele': list(lzs)}],
                       'etappen': [etappe(l) for l in lzs], 'teilfaehigkeiten': [{'k': l, 'text': l, 'lernziele': [l]} for l in lzs]},
            'aufgaben': [aufg(l, i) for l in lzs for i in range(n)]}


class PG:
    def __init__(self, bindir):
        self.bin, self.dir = bindir, tempfile.mkdtemp(prefix='abgpg-')
        self.root = os.geteuid() == 0
        if self.root: shutil.chown(self.dir, 'nobody')
        self.port = '55437'
        self.als(f'{bindir}/initdb -D {self.dir}/d -U postgres -E UTF8 --locale=C.UTF-8 -A trust > {self.dir}/init.log 2>&1')
        self.als(f"{bindir}/pg_ctl -D {self.dir}/d -o '-k {self.dir} -p {self.port} -c listen_addresses=' -l {self.dir}/log -w start > /dev/null")

    def als(self, cmd):
        subprocess.run(['su', 'nobody', '-s', '/bin/bash', '-c', cmd] if self.root else ['bash', '-c', cmd], check=True)

    def sql(self, text, fehler=None):
        f = Path(self.dir) / 'x.sql'
        f.write_text(text, encoding='utf-8')
        os.chmod(f, 0o644)
        p = subprocess.run([f'{self.bin}/psql', '-h', self.dir, '-p', self.port, '-U', 'postgres', '-X', '-q', '-A', '-t', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                           capture_output=True, text=True)
        if fehler is None:
            assert p.returncode == 0, p.stderr[-3000:]
        else:
            assert p.returncode != 0 and fehler in p.stderr, (fehler, p.stderr[-1500:])
        return p.stdout.strip()

    def json(self, text):
        return json.loads(self.sql(text))

    def ende(self):
        self.als(f'{self.bin}/pg_ctl -D {self.dir}/d -m immediate stop > /dev/null 2>&1 || true')
        shutil.rmtree(self.dir, ignore_errors=True)


def pg_bin():
    for d in sorted(glob.glob('/usr/lib/postgresql/*/bin'), reverse=True):
        if os.path.exists(d + '/initdb'): return d
    w = shutil.which('initdb')
    return os.path.dirname(w) if w else None


def einspielen(pg, dateien):
    """Bildet 'DB = Datei' nach: Einheit mit Inhalt und Aufgaben aus der Datei (nur Datei-Felder)."""
    for d, eid, stamm in dateien:
        tid = d['thema_id']
        pg.sql(f"insert into schule.thema values ({tid}, '{d['thema_schluessel']}', {stamm or 'null'}) on conflict do nothing;"
               f"insert into schule.einheit (id, thema_id, inhalt) values ({eid}, {tid}, $x${json.dumps(d['inhalt'], ensure_ascii=False)}$x$::jsonb);"
               f"select schule.aufgaben_einfuegen({eid}, $x${json.dumps([dict(a, r=i + 1) for i, a in enumerate(d['aufgaben'])], ensure_ascii=False)}$x$::jsonb);")


def schreibe(tmp, d, name='t.json'):
    p = Path(tmp) / name
    p.write_text(json.dumps(d, ensure_ascii=False), encoding='utf-8')
    return str(p)


def messen(pg, tmp, d, mode='lassen'):
    return pg.json(T.messen_sql(schreibe(tmp, d), mode))


def teil_ohne_datenbank():
    assert T.erlaubt_json('etappen_nur_db=2,aufgaben_geaendert=alle') == '{"etappen_nur_db": 2, "aufgaben_geaendert": "alle"}'
    try:
        T.erlaubt_json('quatsch=1'); assert False
    except SystemExit as e:
        assert 'unbekannter Code' in str(e)
    for art, name in (('drift', '20261219_abgleich_drift.sql'), ('sperre', '20261219_abgleich_sperre.sql')):
        f = WURZEL / 'supabase/migrations' / name
        assert f.read_text(encoding='utf-8') == T.migration(art), f'{name} weicht von tools/abgleich_sql.py --migration {art} ab (neu erzeugen)'
    s = T.messen_sql(str(WURZEL / 'inhalte/themen/zahlen.natuerlich.json'))
    assert s.count('$abgl$') == 2 and 'update ' not in s.lower().replace('-- ', '') and 'insert ' not in s.lower() and 'delete ' not in s.lower(), 'Messung muss reiner SELECT sein'
    print('Teil ohne Datenbank: Erlaubnis-Parser, Migrationsdateien = Werkzeug-Ausgabe, Messung ist reiner SELECT')


def main():
    teil_ohne_datenbank()
    b = pg_bin()
    if not b:
        print('keine lokalen Postgres-Programme: Datenbankteil übersprungen'); print('OK'); return
    pg, tmp = PG(b), tempfile.mkdtemp(prefix='abgtmp-')
    try:
        pg.sql(FIXTURE)
        pg.sql(T.migration('drift'))
        # Familie: Stamm (Thema 10, Einheit 1) mit a,b,c,d; Teil 2 (Thema 11, Einheit 2) mit e,f,g. Ein Fremdthema (Thema 20, Einheit 3).
        stamm = datei('x.stamm', 10, ['a', 'b', 'c', 'd'])
        teil = datei('x.stamm_teil2', 11, ['e', 'f', 'g'])
        fremd = datei('y.fremd', 20, ['p', 'q', 'r'])
        einspielen(pg, [(stamm, 1, 10), (teil, 2, 10), (fremd, 3, None)])
        pg.sql("insert into schule.aufgabe (einheit_id, thema_id, pool, frage, freigegeben) values (1, 10, 'expedition', '{\"text\":\"E\"}', true)")

        # 1. Datei = DB: kein Verlust, Zahlen stimmen
        m = messen(pg, tmp, stamm)
        assert m['verlust'] == {}, m
        assert m['etappen'] == {'datei': 4, 'db': 4, 'nur_db': [], 'geaendert': [], 'in_anderer_einheit': []}, m['etappen']
        assert (m['aufgaben']['datei'], m['aufgaben']['db'], m['aufgaben']['gleicher_schluessel'], m['aufgaben']['geaendert'], m['aufgaben']['neu'], m['aufgaben']['nur_db']) == (12, 12, 12, 0, 0, 0), m['aufgaben']
        assert m['inhalt']['abschnitte_anders'] is False and m['inhalt']['schluessel_fehlen'] == []
        print('1 Datei = DB: kein Verlust (4 Etappen, 12 Aufgaben; Expeditions-Aufgabe zählt nicht)')

        # 2. Etappe d fehlt in der Datei (Altdrift: per Paket nur in der DB)
        d2 = json.loads(json.dumps(stamm)); d2['inhalt']['etappen'].pop(); d2['inhalt']['abschnitte'][0]['lernziele'].pop(); d2['inhalt']['teilfaehigkeiten'].pop()
        d2['aufgaben'] = [a for a in d2['aufgaben'] if a['l'] != 'd']
        m = messen(pg, tmp, d2)
        assert m['etappen']['nur_db'] == ['d'] and m['inhalt']['teilfaehigkeiten_nur_db'] == ['d'] and m['inhalt']['abschnitte_anders'] is True, m
        assert m['verlust'] == {'etappen_nur_db': 1, 'teilfaehigkeiten_nur_db': 1}, m['verlust']
        assert m['aufgaben']['nur_db'] == 3 and m['aufgaben']['nur_db_frei'] == 3 and m['aufgaben']['nur_db_frei_je_lernziel'] == {'d': 3}
        p = schreibe(tmp, d2)
        pg.sql(T.abgleich_sql(p), fehler='Drift etappen_nur_db')
        assert pg.sql("select jsonb_array_length(inhalt->'etappen') from schule.einheit where id = 1") == '4', 'Abbruch: Inhalt unverändert'
        # 'sperren' zählt zusätzlich die freien Aufgaben von d
        assert messen(pg, tmp, d2, 'sperren')['verlust']['aufgaben_nur_db_frei'] == 3
        # Erlaubnis nur in der genannten Höhe
        pg.sql(T.abgleich_sql(p, erlaubt='etappen_nur_db=1'), fehler='Drift teilfaehigkeiten_nur_db')
        pg.sql(T.abgleich_sql(p, 'sperren', 'etappen_nur_db=1,teilfaehigkeiten_nur_db=1,aufgaben_nur_db_frei=2'), fehler='Drift aufgaben_nur_db_frei')
        assert pg.sql("select count(*) from schule.aufgabe where einheit_id = 1 and not freigegeben") == '0', 'Abbruch: nichts gesperrt'
        print('2 DB-Etappe fehlt in der Datei: Abbruch ohne Änderung; Erlaubnis zählt je Code, sperren zählt freie Aufgaben mit')

        # 3. Erlaubt -> Abgleich läuft (alter Zustand: Etappe d weg, Aufgaben von d gesperrt)
        r = pg.json(T.abgleich_sql(p, 'sperren', 'etappen_nur_db=1,teilfaehigkeiten_nur_db=alle,aufgaben_nur_db_frei=3'))
        assert r['nicht_mehr_in_datei'] == 3 and r['drift']['verlust']['etappen_nur_db'] == 1, r
        assert pg.sql("select jsonb_array_length(inhalt->'etappen') from schule.einheit where id = 1") == '3'
        assert pg.sql("select count(*) from schule.aufgabe where einheit_id = 1 and not freigegeben") == '3'
        print('3 mit Erlaubnis läuft der Abgleich wie bisher (das ist der Altdrift-Verlust, jetzt nur noch bewusst)')

        # 4. Familie: Teil-Etappe und Teil-Aufgaben in der Stamm-Datei -> doppelt
        pg.sql("delete from schule.aufgabe where einheit_id = 1 and pool is distinct from 'expedition'; delete from schule.einheit where id in (1,2,3); delete from schule.aufgabe where einheit_id in (2,3)")
        einspielen(pg, [(stamm, 1, 10), (teil, 2, 10), (fremd, 3, None)])
        voll = datei('x.stamm', 10, ['a', 'b', 'c', 'd', 'e'])      # e gehört in Teil 2
        m = messen(pg, tmp, voll)
        assert m['etappen']['in_anderer_einheit'] == ['e'] and m['aufgaben']['in_anderer_einheit'] == 3 and m['aufgaben']['neu'] == 3, m
        assert m['verlust'] == {'etappen_in_anderer_einheit': 1, 'aufgaben_in_anderer_einheit': 3}, m['verlust']
        fremd_et = json.loads(json.dumps(stamm)); fremd_et['inhalt']['etappen'].append(etappe('p'))      # p gehört zu einem anderen Thema: keine Familie
        assert 'etappen_in_anderer_einheit' not in messen(pg, tmp, fremd_et)['verlust']
        print('4 Teil-Einheiten: Etappe und Aufgaben, die schon in der Teil-Einheit stehen, würden in den Stamm doppelt kommen -> Abbruch')

        # 5. Geänderte Aufgabe / geänderte Etappe
        d5 = json.loads(json.dumps(stamm)); d5['aufgaben'][0]['o'] = {'wert': 99}; d5['inhalt']['etappen'][1]['regel'] = 'neuer Text'
        m = messen(pg, tmp, d5)
        assert m['verlust'] == {'aufgaben_geaendert': 1, 'etappen_geaendert': 1}, m['verlust']
        assert m['aufgaben']['geaendert_lernziele'] == ['a'] and m['etappen']['geaendert'] == ['b']
        pg.sql(T.abgleich_sql(schreibe(tmp, d5)), fehler='Drift')
        r = pg.json(T.abgleich_sql(schreibe(tmp, d5), erlaubt='aufgaben_geaendert=1,etappen_geaendert=1'))
        assert r['aufgaben_geaendert'] == 1
        assert messen(pg, tmp, d5)['verlust'] == {}, 'danach gleicher Stand'
        print('5 geänderte Aufgabe/Etappe: Abbruch ohne Erlaubnis, mit Erlaubnis übernommen, danach Messung sauber')

        # 6. Inline-Messung = Funktion
        f = pg.json(f"select schule.abgleich_drift($x${json.dumps(d5, ensure_ascii=False)}$x$::jsonb, 'lassen')")
        assert f == messen(pg, tmp, d5)
        print('6 Messung per Inline-SELECT = Funktion schule.abgleich_drift')

        # 7. Sperre
        pg.sql(T.migration('sperre'))
        pg.sql(f"select schule.einheit_abgleichen($x${json.dumps(d5)}$x$::jsonb)", fehler='nur über einheit_abgleichen_geschuetzt')
        assert pg.json(T.abgleich_sql(schreibe(tmp, d5)))['nicht_mehr_in_datei'] == 0
        pg.sql(f"select schule.einheit_abgleichen($x${json.dumps(d5)}$x$::jsonb)", fehler='nur über einheit_abgleichen_geschuetzt')   # Schalter wurde zurückgesetzt
        pg.sql("begin; select schule.einheit_abgleichen_geschuetzt('{}'::jsonb); commit;", fehler='')   # leere Datei: Fehler, nicht stillschweigend
        pg.sql(T.migration('sperre'), fehler='schon gesperrt')
        print('7 Sperre: direkter Aufruf bricht ab, geschützter geht, Schalter wird zurückgesetzt, doppeltes Einspielen der Migration wird abgelehnt')
    finally:
        pg.ende()
        shutil.rmtree(tmp, ignore_errors=True)
    print('OK')


if __name__ == '__main__':
    main()
