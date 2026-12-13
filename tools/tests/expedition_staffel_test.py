"""Test der Expeditions-Staffelung (Pakete tools/tests/aus/ex_staffel_*.sql, Generator tools/expedition_staffel.py).
Lokales PostgreSQL 16 (Server wird NICHT gestartet: PGHOST/PGPORT müssen laufen; Standard: Socket /tmp, Port 5499, Benutzer postgres).
Nachbau: ECHTE Funktionstexte (tools/tests/expedition_staffel/nachbau_schema.sql), echte Inhalts- und Regelzeilen (daten.txt); Kinderdaten NUR aus dem Verzeichnis in EX_ECHT (nicht im Repo), sonst ersatzlos übersprungen.
Aufruf: python3 -I tools/tests/expedition_staffel_test.py [--rot]   (--rot: zeigt, dass ein kaputter psql-Aufruf das Werkzeug rot macht)  Ende: OK"""
import json
import os
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import expedition_staffel as E  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
NB = WURZEL / 'tools/tests/expedition_staffel'
ECHT = Path(os.environ['EX_ECHT']) if os.environ.get('EX_ECHT') else None
PSQL = ['psql', '-h', os.environ.get('PGHOST', '/tmp'), '-p', os.environ.get('PGPORT', '5499'), '-U', 'postgres', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1']
ENV = dict(os.environ, PGTZ='UTC', PGOPTIONS='-c client_min_messages=warning')
N = {'ok': 0}


class PsqlFehler(Exception):
    pass


def psql(db, sql, ok_fehler=None, datei=False):
    """Führt SQL aus. Rückgabewert von psql wird IMMER geprüft: Fehler -> PsqlFehler (Werkzeug rot), außer erwartete Fehler (ok_fehler = Teiltext der Meldung)."""
    cmd = PSQL + ['-d', db] + (['-f', str(sql)] if datei else ['-c', sql])
    p = subprocess.run(cmd, capture_output=True, text=True, env=ENV)
    if ok_fehler is not None:
        if p.returncode == 0 or ok_fehler not in p.stderr:
            raise PsqlFehler('erwarteter Fehler "%s" blieb aus (rc=%s): %s' % (ok_fehler, p.returncode, p.stderr[-400:]))
        return p.stderr
    if p.returncode != 0:
        raise PsqlFehler('psql rc=%s: %s' % (p.returncode, p.stderr[-600:]))
    return p.stdout.strip()


def sc(db, sql):
    return psql(db, sql)


def ok(b, m=''):
    N['ok'] += 1
    assert b, m


def gleich(a, b, m=''):
    N['ok'] += 1
    assert a == b, '%s: %r != %r' % (m, a, b)


def q(s):
    return "'" + str(s).replace("'", "''") + "'"


# ---------------------------------------------------------------------------------------------------- Nachbau
HILFEN = """
create schema t;
create function t.fp(p_excl text[] default '{}') returns text language plpgsql as $$ declare r record; s text := ''; v text; begin
  for r in select c.relname from pg_class c where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname <> all(p_excl) order by 1 loop
    execute format('select coalesce(md5(string_agg(md5(x::text), ''|'' order by x::text collate "C")), '''') from schule.%I x', r.relname) into v; s := s || r.relname || v; end loop;
  s := s || (select coalesce(string_agg(p.oid::regprocedure::text || md5(p.prosrc) || p.provolatile::text || p.prosecdef::text || coalesce(p.proconfig::text, '') || coalesce(p.proacl::text, ''), '|' order by p.oid::regprocedure::text collate "C"), '') from pg_proc p where p.pronamespace in ('schule'::regnamespace, 'api'::regnamespace));
  s := s || (select coalesce(string_agg(pg_get_triggerdef(t.oid) || t.tgenabled::text, '|' order by t.tgname), '') from pg_trigger t join pg_class c on c.oid = t.tgrelid where c.relnamespace = 'schule'::regnamespace and not t.tgisinternal);
  return md5(s); end $$;
create function t.tage(p_tage int) returns void language plpgsql as $$ begin   -- die Zeit läuft: alles Bisherige rückt p_tage in die Vergangenheit
  update schule.lerntag set datum = datum - 1000000; update schule.lerntag set datum = datum + 1000000 - p_tage;
  update schule.expedition_angebot set angeboten_am = angeboten_am - make_interval(days => p_tage), spaeter_am = spaeter_am - make_interval(days => p_tage), spaeter_bis = spaeter_bis - p_tage;
  update schule.karte_stand set sitzt_am = sitzt_am - make_interval(days => p_tage); update schule.versuch set am = am - make_interval(days => p_tage); end $$;
create function t.lerne(p_l bigint) returns void language sql as $$ insert into schule.lerntag values (p_l, 'Mathematik', current_date, 'UTC') on conflict do nothing $$;
create function t.lande(p_l bigint, p_z text) returns void language sql as $$ insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (p_l, 1, p_z, true, now())
  on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true, sitzt_am = now() $$;
create function t.sicht(p_l bigint) returns text language sql as $$ select coalesce(string_agg((e->>'id') || ':' || (e->>'zustand'), ',' order by (e->>'angeboten_am') nulls last, (e->>'id')::int), '') from jsonb_array_elements(schule.expeditionen_kind(p_l)) e $$;
"""


def daten_sql():
    teile = {}
    k = None
    for z in (NB / 'daten.txt').read_text(encoding='utf-8').split('\n'):
        if z.startswith('#') or not z.strip():
            continue
        if z.startswith('['):
            k = z.split()[0]; teile[k] = []; continue
        teile[k].append(z)
    s = ['set session_replication_role = replica;']
    for z in teile['[THEMA]'][0].split(','):
        i, st = z.split('|'); s.append('insert into schule.thema (id, teil_stamm) values (%s, %s);' % (i, st or 'null'))
    for z in teile['[EINHEIT]'][0].split(','):
        i, th = z.split('|'); s.append('insert into schule.einheit (id, thema_id) values (%s, %s);' % (i, th))
    for z in teile['[EXPEDITION]']:
        i, sl, stt, v = z.split('|')
        vs = [{'thema_id': int(a.split(':')[0]), 'lernziel': a.split(':')[1]} for a in v.split(';')]
        kl = 5 if sl.startswith('5-') else 8
        s.append('insert into schule.expedition (id, schluessel, klasse, titel, voraussetzungen, status) values (%s, %s, %s, %s, %s, %s);' % (i, q(sl), q(json.dumps({'gym_by': kl})), q(sl), q(json.dumps(vs)), q(stt)))
        for j in range(4):
            s.append('insert into schule.aufgabe (id, einheit_id, thema_id, variante_gruppe, expedition_id, teil, reihenfolge) values (%s, 1, %s, %s, %s, %s, %s);' % (1000 + int(i) * 10 + j, vs[0]['thema_id'], q('teil'), i, q('abcd'[j]), j))
    for z in teile['[REGEL]']:
        a, w = z.split('|', 1); s.append('insert into schule.regel (schluessel, wert) values (%s, %s::jsonb);' % (q(a), q(w)))
    for z in teile['[KATALOG]']:
        f = z.split('|')
        v = lambda x: 'null' if x == '~' else q(x)
        s.append('insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, typ, min, max, schritt, standard, risiko, wirkung_ab, schreibbar, hat_aus, revision) values (%s, %s, %s, %s, %s, %s, %s::jsonb, %s::jsonb, %s::jsonb, %s::jsonb, %s, %s, %s, %s, %s);' % (
            q(f[0]), q(f[1]), v(f[2]), q(f[3]), 'null' if f[4] == '~' else f[4], q(f[5]), v(f[6]), v(f[7]), v(f[8]), v(f[9]), q(f[10]), v(f[11]), f[12], f[13], f[14]))
    s.append("insert into schule.aufgabe (id, einheit_id, thema_id, pool, expedition_id) values (9001, 1, 15, 'uebung', null);")   # Übungsaufgabe für Versuche
    s.append("insert into schule.sterne values (1, 'x', 'y', 1);")
    s.append('set session_replication_role = origin;')
    return '\n'.join(s)


def echt_sql():
    s = ['set session_replication_role = replica;']
    for z in (ECHT / 'lernender.txt').read_text().split():
        i, kl, t = z.split('|'); s.append("insert into schule.lernender (id, anzeigename, klasse, ist_test, zeitzone) values (%s, 'Kind %s', %s, %s, 'Australia/Adelaide');" % (i, i, kl, t))
    for z in (ECHT / 'karte.txt').read_text().split('\n'):
        if z: l, e, lz, am = z.split('|'); s.append("insert into schule.karte_stand values (%s, %s, %s, true, %s);" % (l, e, q(lz), q(am)))
    for z in (ECHT / 'lerntag.txt').read_text().split('\n'):
        if z: l, d, tz = z.split('|'); s.append("insert into schule.lerntag values (%s, 'Mathematik', %s, %s);" % (l, q(d), q(tz)))
    for z in (ECHT / 'angebot.txt').read_text().split('\n'):
        if z: l, x, a, sa, sb = z.split('|'); s.append("insert into schule.expedition_angebot values (%s, %s, %s, %s, %s);" % (l, x, q(a), q(sa), q(sb)))
    s.append('set session_replication_role = origin;')
    return '\n'.join(s)


def vorlage_bauen():
    psql('postgres', 'drop database if exists ex_vorlage'); psql('postgres', 'create database ex_vorlage')
    psql('ex_vorlage', NB / 'nachbau_schema.sql', datei=True)
    tmp = Path('/tmp/ex_daten.sql'); tmp.write_text(daten_sql(), encoding='utf-8'); psql('ex_vorlage', tmp, datei=True)
    tmp.write_text(HILFEN, encoding='utf-8'); psql('ex_vorlage', tmp, datei=True)
    psql('ex_vorlage', "insert into schule.lernender (id, anzeigename, klasse, zeitzone) select i, 'Test ' || i, 5, 'UTC' from generate_series(11, 19) i")
    if ECHT:
        tmp.write_text(echt_sql(), encoding='utf-8'); psql('ex_vorlage', tmp, datei=True)


def db(name):
    psql('postgres', 'drop database if exists %s' % name); psql('postgres', 'create database %s template ex_vorlage' % name)
    return name


def paket(d, name, modus='einspielen', ok_fehler=None):
    return psql(d, AUS / ('ex_staffel_%s_%s.sql' % (name, modus)), datei=True, ok_fehler=ok_fehler) if ok_fehler else psql(d, AUS / ('ex_staffel_%s_%s.sql' % (name, modus)), datei=True)


# ---------------------------------------------------------------------------------------------------- Teil 1: Dateien
def teil1():
    p = subprocess.run([sys.executable, '-I', str(WURZEL / 'tools/expedition_staffel.py'), '--schreiben'], capture_output=True, text=True, cwd=str(WURZEL))
    ok(p.returncode == 0, p.stderr)
    for nm in ('regel', 'funktionen'):
        pr, ei, rk = [(AUS / ('ex_staffel_%s_%s.sql' % (nm, m))).read_text(encoding='utf-8') for m in ('probe', 'einspielen', 'ruecknahme')]
        ok(max(len(x.encode()) for x in (pr, ei, rk)) < 20000, 'unter 20 000 Bytes')
        ok(pr.replace('v_probe boolean := true;', 'v_probe boolean := false;') == ei, 'Probe = Einspielen bis auf v_probe')
        ok(pr.count('v_probe boolean := true;') == 1)
        for t in (pr, ei, rk):
            c = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
            ok(c.strip().startswith('do $ex$') and c.strip().endswith('$ex$;') and c.count('do $ex$') == 1, 'genau eine do-Anweisung')
            ok(not re.search(r'(?im)^\s*(begin|commit|rollback)\s*;', c) and 'truncate' not in c.lower(), 'kein BEGIN/COMMIT/TRUNCATE')
            ok(re.search(r"PROBELAUF bestanden – alles zurückgerollt", t) is not None)
        ok(re.search(r'(?i)\bdelete\s+from', ei) is None and re.search(r'(?i)\bdrop\s', ei) is None, 'Einspielen löscht nichts')
    ok(re.findall(r'(?i)\bdelete\s+from\s+(\S+)', (AUS / 'ex_staffel_regel_ruecknahme.sql').read_text(encoding='utf-8')) == ['schule.regel_katalog', 'schule.regel'])
    ok(E.ALT_MD5['expedition_zustand'] != E.NEU_MD5['expedition_zustand'])
    for f in E.GEAENDERT + ['einst_lesen']:   # neue Texte = alte mit genau den geplanten Ersetzungen
        a, b = E.ALT[f].split('\n'), E.NEU[f].split('\n')
        weg = [z for z in a if z not in b]   # nur die ersetzte Zeile darf aus dem alten Text verschwinden
        ok(len(weg) <= 2 and len(b) > len(a) - 1, (f, weg))



if __name__ == '__main__':
    if '--rot' in sys.argv:   # Beweis: ein kaputter Aufruf macht das Werkzeug rot
        try:
            psql('postgres', 'select * from gibt_es_nicht')
        except PsqlFehler as e:
            print('ROT wie erwartet:', str(e)[:80].replace('\n', ' ')); sys.exit(0)
        print('FEHLER: kaputter Aufruf blieb unbemerkt'); sys.exit(1)
    teil1()
    vorlage_bauen()
    print('Teil 1 ok:', N['ok'])
