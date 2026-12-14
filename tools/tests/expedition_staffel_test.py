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
    psql('ex_vorlage', NB / 'nachbau_einst_setzen.sql', datei=True)
    psql('ex_vorlage', NB / 'nachbau_einst_api.sql', datei=True)
    tmp = Path('/tmp/ex_daten.sql'); tmp.write_text(daten_sql(), encoding='utf-8'); psql('ex_vorlage', tmp, datei=True)
    tmp.write_text(HILFEN, encoding='utf-8'); psql('ex_vorlage', tmp, datei=True)
    psql('ex_vorlage', "insert into schule.lernender (id, anzeigename, klasse, zeitzone) select i, 'Test ' || i, 5, 'UTC' from generate_series(11, 19) i")
    if ECHT:
        tmp.write_text(echt_sql(), encoding='utf-8'); psql('ex_vorlage', tmp, datei=True)


def db(name, vorlage='ex_vorlage'):
    psql('postgres', 'drop database if exists %s' % name); psql('postgres', 'create database %s template %s' % (name, vorlage))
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
    for f in ('expedition_zustand', 'expedition_stand'):   # neue Texte = alte mit genau den geplanten Ersetzungen
        a, b = E.ALT[f].split('\n'), E.NEU[f].split('\n')
        weg = [z for z in a if z not in b]   # nur die ersetzte Zeile darf aus dem alten Text verschwinden
        ok(len(weg) <= 2 and len(b) > len(a) - 1, (f, weg))
    ok('einst_lesen' not in E.NEU)
    for nm in ('regel', 'funktionen'):
        for m in ('probe', 'einspielen', 'ruecknahme'):
            ok('create or replace function schule.einst_lesen' not in lies(nm, m).lower(), 'einst_lesen wird nicht verändert')



# ---------------------------------------------------------------------------------------------------- Teil 2: Pakete
def fp(d, ohne=('regel_protokoll',)):
    return sc(d, "select t.fp(array[%s]::text[])" % ','.join(q(x) for x in ohne))


def paket_datei(d, text, ok_fehler=None):
    tmp = Path('/tmp/ex_mut_%s.sql' % d); tmp.write_text(text, encoding='utf-8')
    return psql(d, tmp, datei=True, ok_fehler=ok_fehler)


def lies(name, modus):
    return (AUS / ('ex_staffel_%s_%s.sql' % (name, modus))).read_text(encoding='utf-8')


def meldung(d, name, modus='einspielen'):
    """Lauf mit sichtbaren Hinweisen (RAISE NOTICE): liefert den Text 'EX-STAFFEL-...: <Ergebnis>'."""
    cmd = PSQL + ['-d', d, '-f', str(AUS / ('ex_staffel_%s_%s.sql' % (name, modus)))]
    p = subprocess.run(cmd, capture_output=True, text=True, env=dict(ENV, PGOPTIONS='-c client_min_messages=notice'))
    ok(p.returncode == 0, p.stderr)
    return p.stderr


def soll_regel(d):
    """Sollzustand auf anderem Weg: Zeilen direkt (ohne das Paket) anlegen; einst_lesen bleibt unverändert."""
    z = E.SOLL
    sql = ("insert into schule.regel (schluessel, wert, hinweis) values ('expedition_abstand_lerntage', '15'::jsonb, 'EX-STAFFEL: höchstens eine neue Expedition je so viele Lerntage des Kindes (0 = keine Staffelung)');"
           "insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar) values "
           "('expedition_abstand_lerntage', 'ueben', 'Expeditionen', 'ja', 1, null, 'zahl', null, '0', '40', '1', '15', null, false, 'niedrig', 'nächster Lerntag', '[]', %s::jsonb, true);" % q(json.dumps(z['info'], ensure_ascii=False)))
    psql(d, sql)


def soll_funktionen(d):
    for n in E.NEUE:
        psql(d, E.NF[n])
        psql(d, 'revoke all on function schule.%s(%s) from public' % (n, E.SIG[n]))
    for n in E.GEAENDERT:
        psql(d, E.ddl_neu(n))
    psql(d, E.TRIGGER)


def teil2(echt):
    tag = 'echt' if echt else 'syn'
    vor = db('ex_p0')
    if not echt:   # synthetischer Stand: zwei Kinder mit schon sichtbaren, aber zeilenlosen Expeditionen (z. B. nach Import) -> Bestandsangebote
        psql(vor, "set session_replication_role = replica; insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) select l, 1, z, true, now() - interval '3 days' from unnest(array[11, 12]) l, unnest(array['roemisch_system', 'laenge_x']) z; "
                  "insert into schule.expedition (id, schluessel, titel, voraussetzungen, status) values (201, 'x-a', 'x', '[{\"thema_id\": 15, \"lernziel\": \"roemisch_system\"}]', 'freigegeben'), (202, 'x-b', 'x', '[{\"thema_id\": 15, \"lernziel\": \"laenge_x\"}]', 'freigegeben'); "
                  "insert into schule.aufgabe (id, einheit_id, thema_id, expedition_id, teil) values (2011, 1, 15, 201, 'a'), (2021, 1, 15, 202, 'a'); "
                  "insert into schule.expedition_angebot values (12, 202, now() - interval '9 days', null, null); insert into schule.versuch (lernender_id, aufgabe_id) values (11, 9001); set session_replication_role = origin;")
        psql(vor, "insert into schule.lerntag values (11, 'Mathematik', current_date - 3, 'UTC')")
    psql(vor, "insert into schule.versuch (lernender_id, aufgabe_id) values (%s, 9001)" % (1 if echt else 12)) if echt else None
    f0 = fp(vor); f0p = fp(vor, ())
    kat0 = sc(vor, "select count(*) || '/' || count(*) filter (where schreibbar) from schule.regel_katalog")
    # --- Probe ändert nichts
    e = paket(vor, 'regel', 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt'); gleich(fp(vor, ()), f0p, 'Probe ändert nichts (regel, %s)' % tag)
    paket(vor, 'funktionen', 'probe', ok_fehler='zuerst ex_staffel_regel_einspielen'); gleich(fp(vor, ()), f0p, 'Funktionen-Probe ohne Regel: Abbruch, nichts geändert')
    dr = db('ex_pr', vor); paket(dr, 'regel'); fr = fp(dr, ()); vorR = db('ex_pvr', vor); paket(vorR, 'regel')
    paket(dr, 'funktionen', 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt'); gleich(fp(dr, ()), fr, 'Probe ändert nichts (funktionen, %s)' % tag)
    # --- Einspielen = Soll (P1 und P2 in beiden Reihenfolgen), Zweitlauf, Rücknahme
    soll = db('ex_psoll', vor); soll_regel(soll); soll_funktionen(soll)
    paket_datei(db('ex_ord', vor), lies('funktionen', 'einspielen'), ok_fehler='zuerst ex_staffel_regel_einspielen')   # Funktionen ohne Regel: Abbruch
    for reihenfolge in (('regel', 'funktionen'),):
        d = db('ex_p1', vor)
        for nm in reihenfolge:
            paket(d, nm)
        ok(int(sc(d, "select count(*) from schule.expedition_angebot")) >= int(sc(vor, "select count(*) from schule.expedition_angebot")))
        gleich(fp(d, ('regel_protokoll', 'expedition_angebot')), fp(soll, ('regel_protokoll', 'expedition_angebot')), 'Einspielen = Soll (%s, %s)' % (reihenfolge, tag))
        gleich(sc(d, "select md5(prosrc) from pg_proc where proname = 'einst_lesen'"), E.ALT_MD5['einst_lesen'], 'einst_lesen bleibt unverändert (md5 5f28b575…)')
        n_kat = sc(d, "select count(*) || '/' || count(*) filter (where schreibbar) from schule.regel_katalog")
        a, b = kat0.split('/'); gleich(n_kat, '%d/%d' % (int(a) + 1, int(b) + 1), 'Katalog relativ n+1/m+1')
        # Zweitlauf
        f1 = fp(d, ()); gleich(meldung(d, 'regel').count('schon eingespielt'), 1); gleich(meldung(d, 'funktionen').count('schon eingespielt'), 1)
        gleich(fp(d, ()), f1, 'Zweitlauf ändert nichts')
        for nm in ('regel', 'funktionen'):
            paket(d, nm, 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt')
        gleich(fp(d, ()), f1, 'Probe im eingespielten Zustand ändert nichts')
        # Rücknahme
        paket(d, 'regel', 'ruecknahme', ok_fehler='zuerst ex_staffel_funktionen_ruecknahme'); gleich(fp(d, ()), f1, 'Regel-Rücknahme vor Funktions-Rücknahme: Abbruch, nichts geändert')
        for nm in ('funktionen', 'regel'):
            paket(d, nm, 'ruecknahme')
        gleich(fp(d, ('regel_protokoll', 'expedition_angebot')), fp(vor, ('regel_protokoll', 'expedition_angebot')), 'Rücknahme = Vorzustand (md5-gleich, %s, %s)' % (reihenfolge, tag))
        alt_rows = sc(vor, "select coalesce(string_agg(x::text, '|' order by x::text), '') from schule.expedition_angebot x")
        gleich(sc(d, "select coalesce(string_agg(x::text, '|' order by x::text), '') from schule.expedition_angebot x where (lernender_id, expedition_id) in (%s)" % (sc(vor, "select coalesce(string_agg('(' || lernender_id || ',' || expedition_id || ')', ','), '(0,0)') from schule.expedition_angebot"))), alt_rows, 'alte Angebotszeilen nach Rücknahme unverändert')
        gleich(sc(d, "select md5(prosrc) from pg_proc where proname = 'expedition_zustand'"), E.ALT_MD5['expedition_zustand'])
        gleich(sc(d, "select md5(prosrc) from pg_proc where proname = 'einst_lesen'"), E.ALT_MD5['einst_lesen'])
        f2 = fp(d, ()); gleich(meldung(d, 'regel', 'ruecknahme').count('schon zurückgenommen'), 1); gleich(meldung(d, 'funktionen', 'ruecknahme').count('schon zurückgenommen'), 1)
        gleich(fp(d, ()), f2, 'Zweitlauf der Rücknahme')
        for nm in reihenfolge:
            paket(d, nm)   # wieder einspielen
        gleich(fp(d, ('regel_protokoll', 'expedition_angebot')), fp(soll, ('regel_protokoll', 'expedition_angebot')), 'Wiedereinspielen = Soll')
    # --- Abbruchfälle: Ausgangszustand verändert -> Abbruch ohne Änderung
    faelle = [
        ('regel', 'Katalogzeile schon da, anders als Soll, Regelzeile da', "insert into schule.regel (schluessel, wert) values ('expedition_abstand_lerntage', '15'); insert into schule.regel_katalog (schluessel, gruppe, einstellbar, typ, risiko) values ('expedition_abstand_lerntage', 'x', 'ja', 'zahl', 'niedrig')"),
        ('regel', 'einst_wert_fehler verändert', "update pg_proc set prosrc = replace(prosrc, 'EINST_BEREICH', 'EINST_BEREICH2') where proname = 'einst_wert_fehler'"),
        ('regel', 'einst_regel_geaendert gelöscht (md5 NULL)', "drop function schule.einst_regel_geaendert() cascade"),
        ('regel', 'Trigger regel_einst_revision ausgeschaltet', "alter table schule.regel disable trigger regel_einst_revision"),
        ('regel', 'Regelzeile schon da, Katalogzeile fehlt', "insert into schule.regel (schluessel, wert) values ('expedition_abstand_lerntage', '3')"),
        ('regel', 'Katalogzeile schon da, Regelzeile fehlt', "insert into schule.regel_katalog (schluessel, gruppe, einstellbar, typ, risiko) values ('expedition_abstand_lerntage', 'x', 'ja', 'zahl', 'niedrig')"),
        ('regel', 'fremder Trigger auf regel_katalog', "create function public.nix() returns trigger language plpgsql as $$ begin return null; end $$; create trigger fremd after insert on schule.regel_katalog for each row execute function public.nix()"),
        ('funktionen', 'expedition_zustand verändert', "update pg_proc set prosrc = prosrc || ' ' where proname = 'expedition_zustand'"),
        ('funktionen', 'expedition_angebot_pruefen verändert', "update pg_proc set prosrc = replace(prosrc, 'row_count', 'row_count ') where proname = 'expedition_angebot_pruefen'"),
        ('funktionen', 'expedition_stand gelöscht (md5 NULL)', "drop function schule.expedition_stand(bigint)"),
        ('funktionen', 'Hilfsfunktion expedition_sichtbar verändert', "update pg_proc set prosrc = prosrc || ' ' where proname = 'expedition_sichtbar'"),
        ('funktionen', 'wd_regel verändert', "update pg_proc set prosrc = replace(prosrc, 'coalesce', 'coalesce ') where proname = 'wd_regel'"),
        ('funktionen', 'Landungs-Trigger ausgeschaltet', "alter table schule.karte_stand disable trigger karte_expedition_angebot"),
        ('funktionen', 'fremder Trigger auf schule.lerntag', "create function public.nix() returns trigger language plpgsql as $$ begin return null; end $$; create trigger fremd after insert on schule.lerntag for each row execute function public.nix()"),
        ('funktionen', 'Trigger auf expedition_angebot', "create function public.nix() returns trigger language plpgsql as $$ begin return null; end $$; create trigger fremd after insert on schule.expedition_angebot for each row execute function public.nix()"),
        ('funktionen', 'halb eingespielt: expedition_wartend schon da', "create function schule.expedition_wartend(p_l bigint) returns table(id bigint) language sql as 'select 1::bigint'"),
    ]
    for nm, was, mut in faelle:
        d = db('ex_ab', vorR if nm == 'funktionen' else vor); psql(d, mut)
        f = fp(d, ())
        paket(d, nm, 'einspielen', ok_fehler='ABBRUCH – nichts geändert')
        gleich(fp(d, ()), f, 'Abbruch ändert nichts: ' + was)
        paket(d, nm, 'probe', ok_fehler='ABBRUCH – nichts geändert')
    # Abbruch bei verändertem eingespieltem Zustand (Rücknahme) und ungültigem Wert (inkl. JSON-null)
    for was, mut in (('Wert 41 (außerhalb)', "update schule.regel set wert = '41' where schluessel = 'expedition_abstand_lerntage'"), ('Wert JSON-null', "update schule.regel set wert = 'null' where schluessel = 'expedition_abstand_lerntage'"),
                     ('Wert Text', "update schule.regel set wert = '\"7\"' where schluessel = 'expedition_abstand_lerntage'"), ('Wert 2.5', "update schule.regel set wert = '2.5' where schluessel = 'expedition_abstand_lerntage'")):
        d = db('ex_ab', vor); paket(d, 'regel'); psql(d, mut); f = fp(d, ())
        paket(d, 'regel', 'einspielen', ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, was)
    d = db('ex_ab', vorR); paket(d, 'funktionen'); psql(d, "update pg_proc set prosrc = prosrc || ' ' where proname = 'expedition_staffel'"); f = fp(d, ())
    paket(d, 'funktionen', 'ruecknahme', ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'Rücknahme bricht bei verändertem Zustand ab')
    # --- Löschungs- und Nebenwirkungs-Negativtests (das Paket wird absichtlich um eine Nebenwirkung ergänzt; sie MUSS auffallen)
    ein = lies('funktionen', 'einspielen'); rk = lies('funktionen', 'ruecknahme'); R_ein = lies('regel', 'einspielen')
    rk_regel = lies('regel', 'ruecknahme')
    anker = 'get diagnostics v_bf = row_count;'
    ok(ein.count(anker) == 1)
    ALLE = sc(vor, "select string_agg(relname, ',' order by relname) from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r'").split(',')
    FUELL = {'lern_login': "insert into schule.lern_login (id, name, rolle) values (1, 'E', 'eltern')", 'lern_sitzung': "insert into schule.lern_sitzung (token_hash, login_id, laeuft_ab) values ('x', 1, now())",
             'regel_anfrage': "insert into schule.regel_anfrage (anfrage_id, daten_md5, antwort) values ('x', 'x', '{}')",
             'regel_schreibauftrag': "insert into schule.regel_schreibauftrag (txid, anfrage_id, gruppe_nr, schluessel, wer) values (1, 'x', 1, 'x', 'x')",
             'regel_protokoll': "insert into schule.regel_protokoll (wer, schluessel, art, im_katalog, db_nutzer) values ('x', 'x', 'x', false, 'x')",
             'expedition_angebot': "set session_replication_role = replica; insert into schule.expedition_angebot values (11, 4, now(), null, null)",
             'versuch': "insert into schule.versuch (lernender_id, aufgabe_id) values (11, 9001)"}
    gepr = []
    for tab in ALLE:   # JEDE Tabelle des Schemas: Löschung im Paket muss auffallen (Funktionen-Paket; Angebote getrennt)
        d = db('ex_neg', vorR)
        if tab in FUELL: psql(d, FUELL[tab])
        f = fp(d, ())
        ok(int(sc(d, 'select count(*) from schule.%s' % tab)) > 0, 'Tabelle %s hat Zeilen' % tab)
        wo = "(select ctid from schule.einheit e where not exists (select 1 from schule.karte_stand k where k.einheit_id = e.id) and not exists (select 1 from schule.aufgabe a where a.einheit_id = e.id) limit 1)" if tab == 'einheit' else '(select ctid from schule.%s limit 1)' % tab
        try:
            paket_datei(d, ein.replace(anker, anker + ' delete from schule.%s where ctid = %s;' % (tab, wo)), ok_fehler='ABBRUCH – nichts geändert')
            gepr.append(tab)
        except PsqlFehler as e:
            if 'foreign key' not in str(e): raise PsqlFehler(tab + ': ' + str(e))   # Fremdschlüssel verhindert die Löschung schon selbst
        gleich(fp(d, ()), f, 'Löschung in %s erkannt, nichts geändert' % tab)
        if tab not in ('regel', 'regel_katalog', 'regel_protokoll'):   # dasselbe für das Regel-Paket
            d = db('ex_neg', vor)
            if tab in FUELL: psql(d, FUELL[tab])
            f = fp(d, ())
            try:
                paket_datei(d, R_ein.replace("v_m := 'Regel und Katalogzeile angelegt", "delete from schule.%s where ctid = %s; v_m := 'Regel und Katalogzeile angelegt" % (tab, wo)), ok_fehler='ABBRUCH – nichts geändert')
            except PsqlFehler as e:
                if 'foreign key' not in str(e): raise PsqlFehler('regel/' + tab + ': ' + str(e))
            gleich(fp(d, ()), f, 'Regel-Paket: Löschung in %s erkannt' % tab)
    ok(len(gepr) >= len(ALLE) - 3, ('geprüft', gepr))
    d = db('ex_neg', vorR); f = fp(d, ())
    paket_datei(d, ein.replace(anker, anker + " insert into schule.sterne values (1, 'neu', 'neu', 1);"), ok_fehler='Tabellen verändert (Einfügen, Ändern oder Löschen): sterne'); gleich(fp(d, ()), f)
    paket_datei(d, ein.replace(anker, anker + " insert into schule.regel_schreibauftrag (txid, anfrage_id, gruppe_nr, schluessel, wer) values (1, 'x', 1, 'x', 'x');"), ok_fehler='Tabellen verändert (Einfügen, Ändern oder Löschen): regel_schreibauftrag'); gleich(fp(d, ()), f, 'Einfügen in früher ungeschützter Tabelle erkannt')
    paket_datei(d, ein.replace(anker, anker + " update schule.expedition_angebot set angeboten_am = angeboten_am + interval '1 second';"), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f)
    paket(d, 'funktionen')
    f = fp(d, ())
    paket_datei(d, rk.replace('drop trigger expedition_lerntag_angebot on schule.lerntag;', 'drop trigger expedition_lerntag_angebot on schule.lerntag; delete from schule.sterne;'), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'Löschung in der Rücknahme erkannt')
    d = db('ex_neg', vor); f = fp(d, ())
    paket_datei(d, R_ein.replace("v_m := 'Regel und Katalogzeile angelegt", "delete from schule.aufgabe where ctid = (select ctid from schule.aufgabe limit 1); delete from schule.regel where schluessel = 'cockpit_fehler'; v_m := 'Regel und Katalogzeile angelegt"), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'fremde Regel gelöscht: erkannt')
    # alte Angebotszeile löschen (nur mit Zeile vorhanden)
    d = db('ex_neg', vorR); psql(d, "set session_replication_role = replica; insert into schule.expedition_angebot values (11, 4, now(), null, null)"); f = fp(d, ())
    paket_datei(d, ein.replace(anker, anker + ' delete from schule.expedition_angebot;'), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'gelöschte Angebotszeile erkannt')


# ---------------------------------------------------------------------------------------------------- Teil 3: Fachfälle
def szenario(name, mit_pakete=True, extra=''):
    d = db(name)
    psql(d, "set session_replication_role = replica; "
            "insert into schule.expedition (id, schluessel, titel, voraussetzungen, status) select i, 'z-' || i, 'Z' || i, "
            "case when i <= 103 then '[{\"thema_id\": 15, \"lernziel\": \"ls_a\"}, {\"thema_id\": 15, \"lernziel\": \"ls_b\"}]'::jsonb when i = 104 then '[{\"thema_id\": 15, \"lernziel\": \"ls_c\"}]'::jsonb else '[{\"thema_id\": 15, \"lernziel\": \"ls_d\"}]'::jsonb end, 'freigegeben' from generate_series(101, 105) i; "
            "insert into schule.aufgabe (id, einheit_id, thema_id, expedition_id, teil) select 5000 + i * 10 + j, 1, 15, i, 'a' from generate_series(101, 105) i, generate_series(1, 2) j; set session_replication_role = origin;")
    if mit_pakete:
        paket(d, 'regel'); paket(d, 'funktionen')
    if extra:
        psql(d, extra)
    return d


def sicht(d, l):
    return sc(d, 'select t.sicht(%d)' % l)


def stand(d, l):
    return json.loads(sc(d, 'select schule.expedition_stand(%d)' % l))


def sichtbar_ids(d, l):
    return [int(x.split(':')[0]) for x in sicht(d, l).split(',') if x]


def setze_n(d, n):
    psql(d, "update schule.regel set wert = '%s'::jsonb where schluessel = 'expedition_abstand_lerntage'" % n)


def teil3():
    # 1. drei Expeditionen werden am selben Tag bereit -> genau eine sichtbar; die nächste nach N Lerntagen, die dritte nach 2N (N = 15)
    d = szenario('ex_f1')
    psql(d, 'select t.lerne(11); select t.lande(11, \'ls_a\')')
    gleich(sichtbar_ids(d, 11), [], 'eine Voraussetzung von zwei: nichts')
    psql(d, "select t.lande(11, 'ls_b')")
    gleich(sichtbar_ids(d, 11), [101], 'drei bereit am selben Tag: genau eine sichtbar, die mit der kleinsten Nummer')
    s = stand(d, 11); gleich((s['wartend'], s['bald_lerntage'], s['abstand_lerntage'], s['angeboten'], s['oben_id']), (['z-102', 'z-103'], 15, 15, 1, 101))
    for tag in range(1, 15):
        psql(d, 'select t.tage(1); select t.lerne(11)')
        gleich(sichtbar_ids(d, 11), [101], 'Tag %d: noch eine' % tag); gleich(stand(d, 11)['bald_lerntage'], 15 - tag, 'Tage bis zur nächsten, Tag %d' % tag)
    psql(d, 'select t.tage(1); select t.lerne(11)')
    gleich(sichtbar_ids(d, 11), [101, 102], 'nach N = 15 Lerntagen die zweite'); gleich(stand(d, 11)['wartend'], ['z-103']); gleich(stand(d, 11)['bald_lerntage'], 15)
    for tag in range(1, 15):
        psql(d, 'select t.tage(1); select t.lerne(11)')
    gleich(sichtbar_ids(d, 11), [101, 102], 'Tag 29: noch zwei')
    psql(d, 'select t.tage(1); select t.lerne(11)')
    gleich(sichtbar_ids(d, 11), [101, 102, 103], 'nach 2N die dritte'); s = stand(d, 11); gleich((s['wartend'], s['bald_lerntage']), ([], None))
    gleich(int(sc(d, "select count(*) from schule.expedition_angebot where lernender_id = 11")), 3)
    # 2. Tage ohne Lernen zählen nicht (Lerntage, nicht Kalendertage); „später“ ändert nichts an der Zählung
    d = szenario('ex_f2')
    psql(d, "select t.lerne(12); select t.lande(12, 'ls_a'); select t.lande(12, 'ls_b'); select t.tage(40); select t.lerne(12)")
    gleich(sichtbar_ids(d, 12), [101], '40 Kalendertage, aber nur 1 Lerntag: noch keine zweite'); gleich(stand(d, 12)['bald_lerntage'], 14)
    psql(d, 'select t.tage(5); select t.lerne(12); select t.tage(5); select t.lerne(12)')
    gleich(stand(d, 12)['bald_lerntage'], 12)
    psql(d, 'select schule.expedition_spaeter(12, 101)')
    s = stand(d, 12); gleich((s['vorn'], s['angeboten'], s['bald_lerntage']), (0, 1, 12), '„später“: ausgeblendet, aber angeboten; Zählung unverändert')
    psql(d, "select schule.expedition_spaeter(12, 102)", ok_fehler='Expedition ist nicht angeboten')   # wartende hat keine Zeile: wie früher eine nicht angebotene
    for _ in range(12):
        psql(d, 'select t.tage(1); select t.lerne(12)')
    gleich(sichtbar_ids(d, 12), [101, 102], 'trotz „später“ kommt die nächste nach N Lerntagen')
    # 3. N wird geändert: nimmt nichts zurück, wirkt beim nächsten Anstoß
    d = szenario('ex_f3')
    psql(d, "select t.lerne(13); select t.lande(13, 'ls_a'); select t.lande(13, 'ls_b')")
    for _ in range(3):
        psql(d, 'select t.tage(1); select t.lerne(13)')
    setze_n(d, 5); gleich(stand(d, 13)['abstand_lerntage'], 5); gleich(stand(d, 13)['bald_lerntage'], 2, 'neuer Wert gilt sofort in der Anzeige (5 - 3)')
    psql(d, 'select t.tage(1); select t.lerne(13)'); gleich(sichtbar_ids(d, 13), [101])
    psql(d, 'select t.tage(1); select t.lerne(13)'); gleich(sichtbar_ids(d, 13), [101, 102], 'N 15 -> 5: die zweite kommt am 5. Lerntag')
    setze_n(d, 40); gleich(sichtbar_ids(d, 13), [101, 102], 'höheres N nimmt kein sichtbares Angebot zurück'); gleich(stand(d, 13)['bald_lerntage'], 40)
    for _ in range(20):
        psql(d, 'select t.tage(1); select t.lerne(13)')
    gleich(sichtbar_ids(d, 13), [101, 102]); setze_n(d, 3); psql(d, 'select t.tage(1); select t.lerne(13)'); gleich(sichtbar_ids(d, 13), [101, 102, 103], 'N gesenkt unter die vergangenen Tage: nächster Anstoß gibt frei')
    gleich(int(sc(d, "select revision from schule.regel_katalog where schluessel = 'expedition_abstand_lerntage'")), 3, 'Revision zählt die drei Änderungen')
    # 4. N = 0 verhält sich wie heute: gleiche Abläufe in alter und neuer Datenbank, Sicht und Stand (ohne neue Felder) gleich
    alt = szenario('ex_f4a', mit_pakete=False); neu = szenario('ex_f4b'); setze_n(neu, 0)
    for dd in (alt, neu):
        psql(dd, "select t.lerne(14); select t.lande(14, 'ls_a'); select t.lande(14, 'ls_c')")
    def kern(dd):
        s = stand(dd, 14)
        for k in ('abstand_lerntage', 'wartend', 'bald_lerntage', 'angebote'): s.pop(k, None)
        return (sicht(dd, 14), s)
    gleich(kern(alt), kern(neu), 'N=0: nach 1. Landung gleich'); gleich(sichtbar_ids(neu, 14), [104])
    for dd in (alt, neu):
        psql(dd, "select t.lande(14, 'ls_b'); select t.lande(14, 'ls_d')")
    gleich(kern(alt), kern(neu), 'N=0: nach weiteren Landungen gleich (alles sofort)'); gleich(sorted(sichtbar_ids(neu, 14)), [101, 102, 103, 104, 105])
    for dd in (alt, neu):
        psql(dd, 'select t.tage(1); select t.lerne(14)')
    gleich(kern(alt), kern(neu), 'N=0: nächster Tag gleich'); gleich(stand(neu, 14)['wartend'], []); gleich(stand(neu, 14)['bald_lerntage'], None)
    # 5. bestehendes Angebot bleibt (auch bei N-Änderung); begonnene Expedition bremst nicht
    d = szenario('ex_f5', extra="set session_replication_role = replica; insert into schule.karte_stand values (15, 1, 'ls_c', true, now() - interval '20 days'), (15, 1, 'ls_a', true, now() - interval '3 days'), (15, 1, 'ls_b', true, now() - interval '3 days');"
                                "insert into schule.expedition_angebot values (15, 104, now() - interval '20 days', null, null);"
                                "insert into schule.lerntag select 15, 'Mathematik', current_date - i, 'UTC' from generate_series(1, 20) i; set session_replication_role = origin;")
    gleich(sichtbar_ids(d, 15), [104], 'altes Angebot sichtbar'); gleich(stand(d, 15)['wartend'], ['z-101', 'z-102', 'z-103'])
    gleich(stand(d, 15)['bald_lerntage'], 1, '20 Lerntage seit dem alten Angebot, N = 15: nächster Anstoß gibt frei')
    psql(d, 'select t.lerne(15)')
    gleich(sorted(sichtbar_ids(d, 15)), [101, 104]); setze_n(d, 40); gleich(sorted(sichtbar_ids(d, 15)), [101, 104], 'N=40: nichts zurückgenommen')
    psql(d, "insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 15, a.id, true, now() from schule.aufgabe a where a.expedition_id = 101 order by a.id limit 1")
    gleich(dict(x.split(':') for x in sicht(d, 15).split(',')).get('101'), 'begonnen'); setze_n(d, 3)
    for _ in range(3):
        psql(d, 'select t.tage(1); select t.lerne(15)')
    gleich(sorted(sichtbar_ids(d, 15)), [101, 102, 104], 'begonnene Expedition hält die nächste nicht auf')
    # 6. Kind ohne Lerntage: erste Expedition sofort, weitere warten (bald = N)
    d = szenario('ex_f6')
    psql(d, "select t.lande(16, 'ls_c'); select t.lande(16, 'ls_d')")
    gleich(sichtbar_ids(d, 16), [104]); s = stand(d, 16); gleich((s['wartend'], s['bald_lerntage']), (['z-105'], 15))
    gleich(sc(d, "select schule.expedition_staffel(17)::text"), '{"wartend": [], "bald_lerntage": null, "abstand_lerntage": 15}', 'Kind ohne irgendetwas')
    # 7. erster Versuch eines Lerntags (echter Weg über schule.versuch) stößt an; Fehler im Staffel-Teil verliert die Antwort nicht
    d = szenario('ex_f7')
    psql(d, "select t.lande(18, 'ls_c'); select t.lande(18, 'ls_d')"); setze_n(d, 1)
    gleich(sichtbar_ids(d, 18), [104]); psql(d, 'select t.tage(1)')
    psql(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (18, 9001, now())")
    gleich(sorted(sichtbar_ids(d, 18)), [104, 105], 'erster Versuch des Tages gibt die wartende frei (Landung gab es an diesem Tag nicht)')
    psql(d, "insert into schule.regel (schluessel, wert) values ('x', '1') on conflict do nothing; update schule.regel set wert = '\"kaputt\"' where schluessel = 'expedition_abstand_lerntage'")
    psql(d, 'select t.tage(1)'); psql(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (18, 9001, now())")   # darf nicht scheitern
    gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = 18")), 2, 'Antwort bleibt trotz Fehler in der Staffel')
    # 8. Nebenläufigkeit: zwei gleichzeitige Landungen -> keine zwei Angebote im selben Fenster
    for lock, erwartet in ((True, 1), (False, 2)):
        d = szenario('ex_f8')
        if not lock:   # Gegenprobe: ohne Sperre würde der Test den Fehler zeigen
            psql(d, "do $x$ begin execute replace(pg_get_functiondef('schule.expedition_staffel_nachziehen(bigint)'::regprocedure), 'if not pg_try_advisory_xact_lock(hashtext(''schule.expedition_staffel''), (p_l % 2000000000)::int) then return 0; end if;', 'perform pg_sleep(0.8);'); end $x$")
        a = subprocess.Popen(PSQL + ['-d', d, '-c', "begin; select t.lande(13, 'ls_c'); select pg_sleep(2); commit;"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)
        time.sleep(0.5)
        b = subprocess.run(PSQL + ['-d', d, '-c', "begin; select t.lande(13, 'ls_d'); commit;"], capture_output=True, text=True, env=ENV)
        a.wait(); ok(a.returncode == 0 and b.returncode == 0, (a.stderr.read(), b.stderr))
        gleich(int(sc(d, "select count(*) from schule.expedition_angebot where lernender_id = 13")), erwartet, 'gleichzeitige Landungen, Sperre=%s' % lock)


def bg(d, sql, env=None):
    return subprocess.Popen(PSQL + ['-d', d, '-c', sql], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=env or ENV)


def lauf(d, sql, env=None):
    t0 = time.time(); p = subprocess.run(PSQL + ['-d', d, '-c', sql], capture_output=True, text=True, env=env or ENV); return p, time.time() - t0


def einst(d, wert, rev, aid):
    daten = {'anfrage_id': aid, 'aenderungen': [{'schluessel': E.KEY, 'wert': wert, 'revision': rev}]}
    return json.loads(sc(d, "select schule.einst_setzen(1, 'test', %s::jsonb)::text" % q(json.dumps(daten))))


def anzahl_angebote(d, l):
    return int(sc(d, 'select count(*) from schule.expedition_angebot where lernender_id = %d' % l))


def teil4():
    # ---- F: Schreibweg über die echte Einstellungs-Funktion (schule.einst_setzen, md5 wie live)
    d = szenario('ex_g1')
    gleich(sc(d, "select md5(prosrc) from pg_proc where proname = 'einst_setzen'"), '63e29f2396333868e9c554d7776b6a6c', 'Nachbau von einst_setzen = echte Quelle')
    rev = lambda: int(sc(d, "select revision from schule.regel_katalog where schluessel = '%s'" % E.KEY))
    wert = lambda: sc(d, "select schule.wd_regel('%s', 99)" % E.KEY)
    gleich(rev(), 0)
    for n, (w, aid) in enumerate([(20, 'anfrage-0001'), (0, 'anfrage-0002'), (40, 'anfrage-0003'), (15, 'anfrage-0004')]):
        r = einst(d, w, n, aid); ok(r['ok'] and r['geaendert'], r); gleich(r['aenderungen'][0]['revision'], n + 1); gleich(wert(), str(w)); gleich(rev(), n + 1)
        gleich(stand(d, 11)['abstand_lerntage'], w, 'Stand zeigt den neuen Wert sofort')
        y = json.loads(sc(d, 'select schule.einst_lesen()::text')); r2 = [x for x in y['regeln'] if x['schluessel'] == E.KEY][0]
        gleich((r2['wert'], r2['revision'], r2['gruppe'], r2['untergruppe'], r2['schreibbar'], r2['typ'], r2['min'], r2['max'], r2['standard']), (w, n + 1, 'ueben', 'Expeditionen', True, 'zahl', 0, 40, 15), 'Seite liest den neuen Wert')
        ok(r2['titel'] and r2['erklaerung'] and r2['risiko_grund'] and r2['wirkung_hinweis'] and y['gruppen']['ueben'] == 'Üben und Landung')
    for w, code in ((41, 'EINST_BEREICH'), (-1, 'EINST_BEREICH'), (2.5, 'EINST_GANZZAHL'), ('3', 'EINST_TYP'), (None, 'EINST_NULL_NICHT_ERLAUBT')):
        r = einst(d, w, 4, 'anfrage-x-%s' % abs(hash(str(w)) % 1000000)); ok(not r['ok'] and r['fehler'][0]['code'] == code, (w, r)); gleich(wert(), '15'); gleich(rev(), 4)
    r = einst(d, 20, 3, 'anfrage-0009'); ok(not r['ok'] and r['fehler'][0]['code'] == 'EINST_STAND_VERALTET', r)
    r = einst(d, 15, 4, 'anfrage-0004'); ok(r.get('wiederholt') is True or r['fehler'][0]['code'] == 'EINST_ANFRAGE_ANDERS', r)   # Wiederholung: andere Revision -> "anders"; gleiche Nutzlast -> wiederholt
    r = einst(d, 15, 3, 'anfrage-0004'); ok(r.get('wiederholt') is True, r)
    gleich(sc(d, "select string_agg(art || ':' || revision_nachher, ',' order by id) from schule.regel_protokoll where schluessel = '%s' and im_katalog" % E.KEY), 'seite:1,seite:2,seite:3,seite:4', 'Protokoll: vier Änderungen über die Seite')
    # ---- D(i): 15 -> 0 -> 15 ohne Anstoß dazwischen; ein einheitlicher Zeitanker
    d = szenario('ex_d1')
    psql(d, "select t.lerne(11); select t.lande(11, 'ls_a'); select t.lande(11, 'ls_b')")
    gleich(sichtbar_ids(d, 11), [101]); ok(sc(d, "select bool_and(angeboten_am > now() - interval '1 minute') from schule.expedition_angebot where lernender_id = 11") == 't', 'Anstoß Landung setzt jetzt'); setze_n(d, 0); gleich(sichtbar_ids(d, 11), [101], 'N=0 ohne Anstoß: nichts wird sichtbar'); setze_n(d, 15)
    gleich(sichtbar_ids(d, 11), [101], '15 -> 0 -> 15: die sichtbare verschwindet nicht')
    setze_n(d, 0); psql(d, 'select t.tage(1); select t.lerne(11)')
    gleich(sorted(sichtbar_ids(d, 11)), [101, 102, 103], 'N=0 und nächster Lerntag: alle Bereiten (Anstoß Lerntag)')
    ok(sc(d, "select bool_and(angeboten_am > now() - interval '1 minute') from schule.expedition_angebot where lernender_id = 11 and expedition_id in (102, 103)") == 't', 'Anstoß Lerntag setzt jetzt (derselbe Zeitanker wie die Landung)')
    setze_n(d, 15); gleich(sorted(sichtbar_ids(d, 11)), [101, 102, 103], 'zurück auf 15: nichts verschwindet')
    d = szenario('ex_d1b'); setze_n(d, 0)
    psql(d, "select t.lande(12, 'ls_a'); select t.lande(12, 'ls_b'); select t.lande(12, 'ls_c')")
    gleich(sorted(sichtbar_ids(d, 12)), [101, 102, 103, 104], 'N=0: Landung gibt sofort alle Bereiten frei')
    # ---- D(ii): abgesenktes N und Inhaltsfreigabe lösen selbst nichts aus; Lesen schreibt nichts
    d = szenario('ex_d2', extra="update schule.expedition set status = 'entwurf' where id = 102")
    psql(d, "select t.lerne(13); select t.lande(13, 'ls_a'); select t.lande(13, 'ls_b')")
    gleich(sichtbar_ids(d, 13), [101]); gleich(stand(d, 13)['wartend'], ['z-103'])
    psql(d, "select t.tage(20); select t.lerne(13)")   # 1 Lerntag seit dem Angebot (alle Tage verschoben, heute neu)
    n0 = anzahl_angebote(d, 13); setze_n(d, 1); sicht(d, 13); stand(d, 13); gleich(anzahl_angebote(d, 13), n0, 'N gesenkt + Lesen: kein Angebot (Lesen schreibt nichts)')
    psql(d, "update schule.expedition set status = 'freigegeben' where id = 102"); sicht(d, 13)
    gleich(anzahl_angebote(d, 13), n0, 'Statuswechsel auf freigegeben allein erzeugt kein Angebot'); gleich(stand(d, 13)['wartend'], ['z-102', 'z-103'], 'sie wartet aber sichtbar als „bald“')
    psql(d, 'select t.tage(1); select t.lerne(13)'); gleich(sorted(sichtbar_ids(d, 13)), [101, 102], 'der nächste Lerntag-Anstoß vergibt')
    # ---- H: Rücknahme einer Expedition löscht ihre Angebotszeile -> Zeitanker fällt auf das vorherige Angebot zurück
    d = szenario('ex_h1')
    anst = lambda l: psql(d, 'select schule.expedition_staffel_nachziehen(%d)' % l)
    psql(d, "select t.lerne(14); select t.lande(14, 'ls_a'); select t.lande(14, 'ls_b'); select t.tage(16); set session_replication_role = replica; "
            "insert into schule.lerntag select 14, 'Mathematik', current_date - i, 'UTC' from generate_series(0, 15) i on conflict do nothing; set session_replication_role = origin")
    anst(14); gleich(sorted(sichtbar_ids(d, 14)), [101, 102]); gleich(stand(d, 14)['wartend'], ['z-103']); gleich(stand(d, 14)['bald_lerntage'], 15, 'nach dem zweiten Angebot zählt der Abstand neu')
    psql(d, "delete from schule.expedition_angebot where lernender_id = 14 and expedition_id = 102")   # Rücknahme der jüngsten Expedition (löscht ihre Zeile)
    gleich(stand(d, 14)['bald_lerntage'], 1, 'Zeitanker = vorheriges Angebot (16 Lerntage her): die nächste ist fällig'); anst(14)
    gleich(sorted(sichtbar_ids(d, 14)), [101, 102], 'beim nächsten Anstoß kommt die kleinste Wartende (auch die zurückgenommene, falls wieder bereit)')
    psql(d, "delete from schule.expedition_angebot where lernender_id = 14"); gleich(stand(d, 14)['bald_lerntage'], 1, 'ohne irgendein Angebot: das erste sofort'); anst(14); gleich(sichtbar_ids(d, 14), [101])
    # ---- D(iii): Zeitzone und Datumsgrenze (lerntage_seit zählt Tage, deren Mitternacht in der gespeicherten Zone nach dem Angebot liegt)
    d = szenario('ex_z1')
    psql(d, "insert into schule.lerntag values (19, 'Mathematik', '2026-12-02', 'Australia/Adelaide'), (19, 'Mathematik', '2026-12-03', 'Australia/Adelaide'), (19, 'Mathematik', '2026-12-04', 'Australia/Adelaide')")
    zs = lambda ts: int(sc(d, "select schule.lerntage_seit(19, '%s'::timestamptz)" % ts))
    gleich(zs('2026-12-02 23:50:00+10:30'), 2, 'Angebot 23:50: der Angebotstag zählt nicht, die zwei folgenden schon')
    gleich(zs('2026-12-03 00:10:00+10:30'), 1, 'Angebot 00:10: der Angebotstag (3.12.) zählt nicht')
    gleich(zs('2026-12-02 23:59:59+10:30'), 2); gleich(zs('2026-12-03 00:00:00+10:30'), 1, 'Angebot genau um Mitternacht: der neue Tag zählt nicht (Mitternacht > Angebot ist falsch)')
    psql(d, "insert into schule.lerntag values (19, 'Mathematik', '2026-12-05', 'Europe/Berlin')")   # Zonenwechsel: Berlin
    gleich(zs('2026-12-04 08:00:00+10:30'), 1, 'Zonenwechsel: Angebot 4.12. 08:00 Adelaide (3.12. 21:30 UTC), Tag 5.12. Berlin: zählt einen (Mitternacht Berlin = 4.12. 23:00 UTC)')
    psql(d, "insert into schule.lerntag values (18, 'Mathematik', '2026-12-03', 'Europe/Berlin')")   # Kind reist: Angebot in Adelaide am 3.12. 08:00, Lerntag am selben Datum in Berlin
    gleich(int(sc(d, "select schule.lerntage_seit(18, '2026-12-03 08:00:00+10:30'::timestamptz)")), 1, 'Zonenwechsel, ungünstigster Fall: der Tag des Angebots, in der neuen Zone gelernt, zählt einen Lerntag früher (höchstens 1 je Wechsel)')
    # ---- E: Zielzeile verändert -> Abbruch (Zweitlauf und Rücknahme)
    d = szenario('ex_e1', mit_pakete=False); paket(d, 'regel'); psql(d, "update schule.regel_katalog set max = '99'::jsonb where schluessel = '%s'" % E.KEY); f = fp(d, ())
    paket(d, 'regel', 'einspielen', ok_fehler='WEICHT VOM SOLL AB'); paket(d, 'regel', 'ruecknahme', ok_fehler='WEICHT VOM SOLL AB'); gleich(fp(d, ()), f, 'fremde Änderung an der Zielbeschreibung: nichts überschrieben, nichts gelöscht')
    psql(d, "update schule.regel_katalog set max = '40'::jsonb where schluessel = '%s'" % E.KEY)
    einst(d, 20, 0, 'anfrage-e-0001')   # Seite ändert Wert und Revision: erlaubt
    m = meldung(d, 'regel', 'ruecknahme'); ok('der Wert war 20, die Revision 1' in m, m)
    # ---- B: Rücknahme der Funktionen mit wartenden Expeditionen (1 und 2 Wartende; offen / begonnen / später), danach Zweitlauf
    FAELLE = [('eine wartende', "select t.lande(15, 'ls_c'); select t.lande(15, 'ls_d')", 1), ('zwei wartende', "select t.lande(15, 'ls_a'); select t.lande(15, 'ls_b')", 2),
              ('zwei wartende, sichtbare begonnen und später', "select t.lande(15, 'ls_a'); select t.lande(15, 'ls_b'); insert into schule.versuch (lernender_id, aufgabe_id, am) select 15, a.id, now() from schule.aufgabe a where a.expedition_id = 101 order by a.id limit 1; select schule.expedition_spaeter(15, 101)", 2),
              ('zwei wartende bei N = 40', "select t.lande(15, 'ls_a'); select t.lande(15, 'ls_b'); update schule.regel set wert = '40' where schluessel = 'expedition_abstand_lerntage'", 2),
              ('zwei wartende bei N = 0 davor (alles schon sichtbar)', "update schule.regel set wert = '0' where schluessel = 'expedition_abstand_lerntage'; select t.lande(15, 'ls_a'); select t.lande(15, 'ls_b')", 0)]
    for fall, setup, nw in FAELLE:
        d = szenario('ex_b1')
        psql(d, 'select t.lerne(15); select t.lerne(11); ' + setup)
        vor_k = json.loads(sc(d, 'select schule.expeditionen_kind(15)::text'))
        w = [int(x) for x in sc(d, "select coalesce(string_agg(id::text, ',' order by id), '') from schule.expedition_wartend(15)").split(',') if x]
        gleich(len(w), nw, 'Fall %s: Zahl der Wartenden' % fall)
        zust = {e['id']: e['zustand'] for e in vor_k}
        if 'begonnen' in fall: ok('begonnen' in zust.values(), zust)
        erwartet = dict(zust); erwartet.update({i: 'angeboten' for i in w})
        angebote0 = sc(d, "select coalesce(string_agg(x::text, '|' order by x::text), '') from schule.expedition_angebot x")
        if w:   # Gegenprobe: ohne die Berechnung des erwarteten alten Stands bräche die Rücknahme ab (der gemeldete Widerspruch)
            paket_datei(d, lies('funktionen', 'ruecknahme').replace("and not (v_z = 'C' and v_nm[i] in ('sichtbar', 'zaehl'))", ''), ok_fehler='Fingerabdruck geändert bei: sichtbar, zaehl')
        paket(d, 'funktionen', 'ruecknahme')
        nach = {e['id']: e['zustand'] for e in json.loads(sc(d, 'select schule.expeditionen_kind(15)::text'))}
        gleich(nach, erwartet, 'Rücknahme (%s): Sichtbarkeit = Vorzustand + Wartende' % fall)
        st = stand(d, 15); off = [i for i, z in erwartet.items() if z in ('angeboten', 'begonnen')]
        gleich(st['angeboten'], len(off), 'Zähler angeboten (%s)' % fall); ok('wartend' not in st and 'abstand_lerntage' not in st)
        gleich(sc(d, "select coalesce(string_agg(x::text, '|' order by x::text), '') from schule.expedition_angebot x"), angebote0, 'Angebotszeilen unverändert')
        gleich(sicht(d, 11), '', 'anderes Kind unverändert')
        f2 = fp(d, ()); gleich(meldung(d, 'funktionen', 'ruecknahme').count('schon zurückgenommen'), 1); gleich(fp(d, ()), f2, 'Zweitlauf der Rücknahme')
        paket(d, 'regel', 'ruecknahme')
    # ---- C: nicht blockierend, Nachholen, Zeitgrenze, Abbruch durch Nutzer
    d = szenario('ex_c1')
    psql(d, "select t.lerne(16); select t.lande(16, 'ls_a'); select t.lande(16, 'ls_b')"); gleich(sichtbar_ids(d, 16), [101]); setze_n(d, 1)
    psql(d, 'select t.tage(2)')
    a = bg(d, "begin; select pg_advisory_xact_lock(hashtext('schule.expedition_staffel'), 16); select pg_sleep(3); commit;"); time.sleep(0.7)
    p, dauer = lauf(d, "set statement_timeout = '1500ms'; insert into schule.versuch (lernender_id, aufgabe_id, am) values (16, 9001, now())")
    ok(p.returncode == 0 and dauer < 1.4, ('erster Versuch wartet nicht auf die Sperre', dauer, p.stderr))
    gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = 16")), 1, 'Antwort gespeichert'); gleich(sichtbar_ids(d, 16), [101], 'verpasst: noch nichts vergeben')
    p, dauer = lauf(d, "set statement_timeout = '1500ms'; select t.lande(16, 'ls_c')")
    ok(p.returncode == 0 and dauer < 1.4, ('Landung wartet nicht auf die Sperre', dauer, p.stderr)); a.wait()
    psql(d, 'select t.tage(1); select t.lerne(16)')
    ok(len(sichtbar_ids(d, 16)) == 2, 'verpasster Anstoß wird beim nächsten Lerntag nachgeholt (genau eine neue)')
    # Zeitgrenze im schweren Pfad: Antwort bleibt, Warnung, Nachholen
    d = szenario('ex_c2')
    psql(d, "select t.lerne(17); select t.lande(17, 'ls_a'); select t.lande(17, 'ls_b')"); setze_n(d, 1); psql(d, 'select t.tage(2)')
    psql(d, "create function public.langsam() returns trigger language plpgsql as $$ begin perform pg_sleep(1.5); return new; end $$; create trigger langsam before insert on schule.expedition_angebot for each row execute function public.langsam()")
    p, dauer = lauf(d, "set statement_timeout = '400ms'; insert into schule.versuch (lernender_id, aufgabe_id, am) values (17, 9001, now())", env=dict(ENV, PGOPTIONS='-c client_min_messages=warning'))
    ok(p.returncode == 0 and 'Zeitgrenze erreicht' in p.stderr, ('Zeitgrenze: Antwort bleibt, Warnung', p.returncode, p.stderr))
    gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = 17")), 1); gleich(sichtbar_ids(d, 17), [101], 'nichts vergeben')
    psql(d, "drop trigger langsam on schule.expedition_angebot"); psql(d, 'select t.tage(1); select t.lerne(17)'); gleich(sorted(sichtbar_ids(d, 17)), [101, 102], 'nachgeholt')
    # Abbruch durch Nutzer läuft durch (wird nicht verschluckt)
    d = szenario('ex_c3')
    psql(d, "select t.lerne(18); select t.lande(18, 'ls_a'); select t.lande(18, 'ls_b')"); setze_n(d, 1); psql(d, 'select t.tage(2)')
    psql(d, "create function public.langsam() returns trigger language plpgsql as $$ begin perform pg_sleep(3); return new; end $$; create trigger langsam before insert on schule.expedition_angebot for each row execute function public.langsam()")
    b = bg(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (18, 9001, now())"); time.sleep(0.8)
    psql(d, "select pg_cancel_backend(pid) from pg_stat_activity where datname = '%s' and query like 'insert into schule.versuch%%' and pid <> pg_backend_pid()" % d)
    b.wait(); ok(b.returncode != 0 and 'user request' in b.stderr.read(), 'Abbruch durch Nutzer wird nicht verschluckt')
    gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = 18")), 0, 'dann ist alles zurückgerollt')
    # Landung und erster Versuch gleichzeitig: höchstens ein Angebot im Fenster
    d = szenario('ex_c4')
    psql(d, "select t.lerne(19); select t.lande(19, 'ls_a'); select t.lande(19, 'ls_b')"); setze_n(d, 1); psql(d, 'select t.tage(2)')
    a = bg(d, "begin; select t.lande(19, 'ls_c'); select pg_sleep(1.5); commit;"); time.sleep(0.5)
    p, dauer = lauf(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (19, 9001, now())"); a.wait()
    ok(p.returncode == 0 and a.returncode == 0 and dauer < 1.2, (p.stderr, dauer)); ok(anzahl_angebote(d, 19) <= 2, 'höchstens ein neues Angebot im Fenster'); gleich(anzahl_angebote(d, 19), 2)


ENTWURF = ("set session_replication_role = replica; insert into schule.expedition (id, schluessel, titel, voraussetzungen, status) values (106, 'z-106', 'Z106', "
           "'[{\"thema_id\": 15, \"lernziel\": \"ls_a\"}, {\"thema_id\": 15, \"lernziel\": \"ls_b\"}]', 'entwurf'); insert into schule.aufgabe (id, einheit_id, thema_id, expedition_id, teil) values (5601, 1, 15, 106, 'a'); "
           "update schule.lernender set ist_test = true where id = 18; set session_replication_role = origin;")


def zustaende(d, l):
    return {e['id']: e['zustand'] for e in json.loads(sc(d, 'select schule.expeditionen_kind(%d)::text' % l))}


def teil5():
    # ---- 1. Entwürfe: Paare, die nur Testkonten sehen (Entwurf mit erfüllten Voraussetzungen, normales Kind: alt „angeboten“, neu NULL)
    for tk in (11, 18):   # normales Konto / Testkonto
        # a) Installation, wenn der bereite Entwurf schon da ist
        d = szenario('ex_w1', mit_pakete=False); psql(d, ENTWURF); psql(d, "select t.lerne(%d); select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b')" % (tk, tk, tk))
        gleich(sc(d, "select schule.expedition_zustand(%d, x)" % tk + " from schule.expedition x where id = 106"), 'angeboten', 'alte Funktion: Entwurf für normales Konto „angeboten“ (kein Statusfilter)')
        paket(d, 'regel'); paket(d, 'funktionen')   # darf nicht an der Sichtbarkeits-Prüfung scheitern
        gleich(sc(d, "select schule.expedition_zustand(%d, x)" % tk + " from schule.expedition x where id = 106"), 'angeboten' if tk == 18 else '', 'neu: normales Konto NULL (unsichtbar), Testkonto angeboten (Rückfüllung)')
        ok((106 in zustaende(d, tk)) == (tk == 18), 'nur das Testkonto sieht den Entwurf')
        gleich(sc(d, "select count(*) from schule.expedition_angebot where expedition_id = 106"), '1' if tk == 18 else '0', 'Angebotszeile für den Entwurf nur beim Testkonto (sichtbar, Rückfüllung); nie für unsichtbare')
        # b) Rücknahme und Zweitlauf VOR der Statusfreigabe
        f1 = fp(d, ())
        paket(d, 'funktionen', 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt'); gleich(fp(d, ()), f1)
        paket(d, 'funktionen', 'ruecknahme'); gleich(meldung(d, 'funktionen', 'ruecknahme').count('schon zurückgenommen'), 1)
        gleich(sc(d, "select schule.expedition_zustand(%d, x)" % tk + " from schule.expedition x where id = 106"), 'angeboten', 'nach der Rücknahme wie vor dem Einspielen')
        paket(d, 'funktionen'); paket(d, 'funktionen', 'ruecknahme')
        # c) Entwurf entsteht erst nach der Installation (Rücknahme erwartet NULL, findet „angeboten“)
        d = szenario('ex_w2', mit_pakete=False); paket(d, 'regel'); paket(d, 'funktionen'); psql(d, ENTWURF)
        psql(d, "select t.lerne(%d); select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b')" % (tk, tk, tk))
        paket(d, 'funktionen', 'ruecknahme'); gleich(meldung(d, 'funktionen', 'ruecknahme').count('schon zurückgenommen'), 1)
        # d) Statusfreigabe: danach erscheint der Entwurf als Wartender, nie ohne Anstoß als Angebot
        d = szenario('ex_w3'); psql(d, ENTWURF); psql(d, "select t.lerne(%d); select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b')" % (tk, tk, tk))
        n0 = anzahl_angebote(d, tk); psql(d, "update schule.expedition set status = 'freigegeben' where id = 106")
        gleich(anzahl_angebote(d, tk), n0, 'Statusfreigabe allein: kein Angebot'); ok('z-106' in stand(d, tk)['wartend'], 'wartet sichtbar als „bald“')
    # ---- 2. Funktionen-Paket prüft die Regel auch im Zustand C
    for was, mut in (('Wert Text', "update schule.regel set wert = '\"x\"' where schluessel = 'expedition_abstand_lerntage'"), ('Wert 99', "update schule.regel set wert = '99' where schluessel = 'expedition_abstand_lerntage'"),
                     ('Regelzeile fehlt', "delete from schule.regel where schluessel = 'expedition_abstand_lerntage'"), ('Katalog: max geändert', "update schule.regel_katalog set max = '99'::jsonb where schluessel = 'expedition_abstand_lerntage'"),
                     ('Katalog: nicht schreibbar', "update schule.regel_katalog set schreibbar = false where schluessel = 'expedition_abstand_lerntage'")):
        d = szenario('ex_r2'); psql(d, mut); f = fp(d, ())
        paket(d, 'funktionen', 'einspielen', ok_fehler='fehlt oder ist ungültig'); paket(d, 'funktionen', 'probe', ok_fehler='fehlt oder ist ungültig'); gleich(fp(d, ()), f, 'Zustand C mit ungültiger Regel: ' + was)
        if was == 'Wert Text':   # kaputter Regelwert: auch der Rückbau bricht (Fingerabdruck liest die Regel) – ohne Änderung, vorher/nachher gleich
            paket(d, 'funktionen', 'ruecknahme', ok_fehler='invalid input syntax'); gleich(fp(d, ()), f, 'Rückbau bei Textwert: abgebrochen, nichts geändert')
        else:
            paket(d, 'funktionen', 'ruecknahme')   # Rückbau bleibt möglich
    # ---- 3. Zeitgrenze erkennen ohne Meldungstext (Zustand: so lange gelaufen wie erlaubt); Nutzerabbruch läuft durch (Teil 4); keine deutsche Locale im Nachbau
    d = szenario('ex_t1'); psql(d, "select t.lerne(17); select t.lande(17, 'ls_a'); select t.lande(17, 'ls_b')"); setze_n(d, 1); psql(d, 'select t.tage(2)')
    psql(d, "create function public.langsam() returns trigger language plpgsql as $$ begin perform pg_sleep(1.5); return new; end $$; create trigger langsam before insert on schule.expedition_angebot for each row execute function public.langsam()")
    for grenze in ('400ms', '1s'):
        dd = db('ex_t1b', d)
        p, dauer = lauf(dd, "set statement_timeout = '%s'; insert into schule.versuch (lernender_id, aufgabe_id, am) values (17, 9001, now())" % grenze)
        ok(p.returncode == 0 and 'Zeitgrenze erreicht' in p.stderr, (grenze, p.returncode, p.stderr)); gleich(int(sc(dd, "select count(*) from schule.versuch where lernender_id = 17")), 1)
    ok('statement timeout' not in sc(d, "select prosrc from pg_proc where proname = 'expedition_staffel_nachziehen'"), 'Erkennung ohne Meldungstext')
    # ---- 4. Zeitgrenze im Paket: Dauer wird gemeldet; zu knapp -> Abbruch ohne Änderung; echte Zeitgrenze der Sitzung -> nichts geändert
    d = szenario('ex_t2', mit_pakete=False); paket(d, 'regel'); f = fp(d, ())
    env = dict(ENV, PGOPTIONS='-c statement_timeout=600000')
    p = subprocess.run(PSQL + ['-d', d, '-f', str(AUS / 'ex_staffel_funktionen_probe.sql')], capture_output=True, text=True, env=env); ok('PROBELAUF bestanden' in p.stderr and 'Dauer' in p.stderr and 'Zeitgrenze 600000' in p.stderr, p.stderr[-300:])
    knapp = lies('funktionen', 'einspielen').replace('v_fp * 3 > v_lim * 0.7', 'true')
    tmp = Path('/tmp/ex_knapp.sql'); tmp.write_text(knapp, encoding='utf-8')
    p = subprocess.run(PSQL + ['-d', d, '-f', str(tmp)], capture_output=True, text=True, env=env); ok('Zeitgrenze zu knapp' in p.stderr, p.stderr[-300:]); gleich(fp(d, ()), f, 'zu knapp: nichts geändert')
    p = subprocess.run(PSQL + ['-d', d, '-f', str(AUS / 'ex_staffel_funktionen_einspielen.sql')], capture_output=True, text=True, env=dict(ENV, PGOPTIONS='-c statement_timeout=3')); ok(p.returncode != 0, 'echte Zeitgrenze bricht ab'); gleich(fp(d, ()), f, 'abgebrochen: nichts geändert')
    # ---- 5a. Einstellungsseite über die api-Hülle (Lern-Anmeldung, Eltern ohne Kindbindung)
    d = szenario('ex_a1')
    psql(d, "insert into schule.lern_login (id, name, rolle, lernender_id) values (1, 'E', 'eltern', null), (2, 'K', 'kind', 11), (3, 'L', 'lehrer', 12); "
            "insert into schule.lern_sitzung (token_hash, login_id, laeuft_ab) values ('tok1', 1, now() + interval '1 hour'), ('tok2', 2, now() + interval '1 hour'), ('tok3', 1, now() - interval '1 hour'), ('tok4', 3, now() + interval '1 hour')")
    api = lambda tok, w, rev, aid: json.loads(sc(d, "select api.schule_einstellungen_setzen(%s, %s::jsonb)::text" % (q('lern:' + tok), q(json.dumps({'anfrage_id': aid, 'aenderungen': [{'schluessel': E.KEY, 'wert': w, 'revision': rev}]})))))
    wert = lambda: sc(d, "select schule.wd_regel('%s', 99)" % E.KEY)
    for n, w in enumerate((0, 15, 40, 15)):
        r = api('tok1', w, n, 'api-anfrage-%02d' % n); ok(r['ok'] and r['geaendert'], r); gleich(wert(), str(w)); gleich(stand(d, 11)['abstand_lerntage'], w)
    for w, code in ((41, 'EINST_BEREICH'), (-5, 'EINST_BEREICH'), ('x', 'EINST_TYP'), (1.5, 'EINST_GANZZAHL'), (None, 'EINST_NULL_NICHT_ERLAUBT')):
        r = api('tok1', w, 4, 'api-fehler-%s' % abs(hash(str(w)) % 99999)); ok(not r['ok'] and r['fehler'][0]['code'] == code, (w, r)); gleich(wert(), '15')
    r = api('tok1', 20, 1, 'api-alt-0001'); ok(not r['ok'] and r['fehler'][0]['code'] == 'EINST_STAND_VERALTET', r)   # Revisionskonflikt
    r = api('tok1', 15, 4, 'api-anfrage-03'); ok(r['fehler'][0]['code'] == 'EINST_ANFRAGE_ANDERS' or r.get('wiederholt'), r)
    for tok, text in (('tok2', 'EINST_NICHT_BERECHTIGT'), ('tok4', 'EINST_NICHT_BERECHTIGT'), ('tok3', 'Nicht angemeldet'), ('gibtsnicht', 'Nicht angemeldet')):
        pr = subprocess.run(PSQL + ['-d', d, '-c', "select api.schule_einstellungen_setzen('lern:%s', '{}'::jsonb)" % tok], capture_output=True, text=True, env=ENV); ok(pr.returncode != 0 and text in pr.stderr, (tok, pr.stderr))
    gleich(wert(), '15'); y = json.loads(sc(d, "select api.schule_einstellungen_lesen('lern:tok1')::text")); ok([x for x in y['regeln'] if x['schluessel'] == E.KEY][0]['revision'] == 4)
    # ---- 5b. Stand-In für misch_buchen: gleiche Sperrfolge (karte_stand FOR UPDATE, Änderung ohne Spalte sitzt) parallel zu Landung und erstem Versuch
    d = szenario('ex_m1')
    psql(d, "select t.lerne(11); select t.lande(11, 'ls_a'); select t.lande(11, 'ls_b'); select t.lande(11, 'ls_c')"); setze_n(d, 1); psql(d, 'select t.tage(2)')
    a = bg(d, "begin; select 1 from schule.karte_stand where lernender_id = 11 and lernziel = 'ls_a' for update; update schule.karte_stand set sitzt_am = sitzt_am where lernender_id = 11 and lernziel = 'ls_a'; select pg_sleep(2); commit;"); time.sleep(0.5)
    p, d1 = lauf(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (11, 9001, now())")
    p2, d2 = lauf(d, "select t.lande(11, 'ls_d')")
    ok(p.returncode == 0 and p2.returncode == 0 and d1 < 1.2 and d2 < 1.2, (p.stderr, p2.stderr, d1, d2)); a.wait(); ok(a.returncode == 0)
    ok(anzahl_angebote(d, 11) >= 2, 'Anstoß wurde ausgeführt'); a = bg(d, "begin; select 1 from schule.karte_stand where lernender_id = 11 and lernziel = 'ls_a' for update; select pg_sleep(1.5); commit;"); time.sleep(0.4)
    p, d1 = lauf(d, "select t.lande(11, 'ls_a')"); ok(p.returncode == 0 or 'canceling' not in p.stderr, p.stderr); a.wait()   # Landung auf DIESELBE Zeile wartet auf die Zeile (wie im Live-Weg), nicht auf die Staffel
    # ---- 6. N = 0: Wartende (Inhaltsfreigabe) stehen unter „bald“ (nächster Lerntag)
    d = szenario('ex_n0', extra="update schule.expedition set status = 'entwurf' where id = 102"); setze_n(d, 0)
    psql(d, "update schule.lernender set ist_test = false"); psql(d, "select t.lerne(12); select t.lande(12, 'ls_a'); select t.lande(12, 'ls_b')")
    gleich(sorted(sichtbar_ids(d, 12)), [101, 103]); psql(d, "update schule.expedition set status = 'freigegeben' where id = 102")
    s_ = stand(d, 12); gleich((s_['wartend'], s_['bald_lerntage']), (['z-102'], 1), 'N=0: wartet sichtbar unter „bald“, nächster Lerntag'); gleich(sorted(sichtbar_ids(d, 12)), [101, 103])
    psql(d, 'select t.tage(1); select t.lerne(12)'); gleich(sorted(sichtbar_ids(d, 12)), [101, 102, 103]); gleich(stand(d, 12)['wartend'], [])


def zeiten():
    """Laufzeit (nur Bericht): Nachbau mit realistischer Datenmenge (aufgabe 33 000, versuch 2 100 Zeilen, Indexe wie live)."""
    d = db('ex_zeit')
    kind = 1 if ECHT else 11
    psql(d, "set session_replication_role = replica; insert into schule.aufgabe (id, einheit_id, thema_id, pool, loesungsweg) select 100000 + i, 1, 15, 'uebung', repeat(md5(i::text), 25) from generate_series(1, 33000) i;"
            "insert into schule.versuch (lernender_id, aufgabe_id, am) select %d, 100000 + (i %% 33000) + 1, now() - (i || ' minutes')::interval from generate_series(1, 2100) i;"
            "create index zz1 on schule.aufgabe (einheit_id, pool, variante_gruppe); create unique index zz2 on schule.aufgabe (expedition_id, teil) where expedition_id is not null; create index zz3 on schule.versuch (lernender_id, aufgabe_id); analyze; set session_replication_role = origin;" % kind)
    psql(d, "insert into schule.lerntag values (%d, 'Mathematik', current_date, 'UTC') on conflict do nothing" % kind)
    alt = db('ex_zeit_alt', d)
    z = {}
    for nm in ('regel', 'funktionen'):
        if nm == 'funktionen': paket(d, 'regel')
        pr = subprocess.run(PSQL + ['-d', d, '-f', str(AUS / ('ex_staffel_%s_probe.sql' % nm))], capture_output=True, text=True, env=ENV)
        z['Probe Paket %s (Nachbau mit 33 000 Zeilen à rd. 800 Byte in aufgabe)' % nm] = re.search(r'\[(Dauer.*?)\]', pr.stderr).group(1)
    paket(d, 'funktionen')
    def messen(db_, ausdruck, n=1000, vorher=''):
        sql = ("do $$ declare t0 timestamptz; a numeric[] := '{}'; begin %s for i in 1..%d loop t0 := clock_timestamp(); perform %s; a := a || (extract(epoch from clock_timestamp() - t0) * 1000)::numeric; end loop; "
               "raise notice '%%', (select round((percentile_cont(0.5) within group (order by x))::numeric, 2) || ' / ' || round((percentile_cont(0.95) within group (order by x))::numeric, 2) || ' / ' || round(max(x), 2) from unnest(a) x); end $$;") % (vorher, n, ausdruck)
        p = subprocess.run(PSQL + ['-d', db_, '-c', sql], capture_output=True, text=True, env=dict(ENV, PGOPTIONS='-c client_min_messages=notice')); ok(p.returncode == 0, p.stderr)
        return re.search(r'NOTICE:\s+(.*)', p.stderr).group(1)
    psql(d, "select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b')" % (kind, kind))
    z['alt: expedition_angebot_pruefen (volle Suche, wie heute bei jeder Landung)'] = messen(alt, "schule.expedition_angebot_pruefen(%d)" % kind)
    z['neu: Nachziehen, nicht fällig (häufiger Fall)'] = messen(d, "schule.expedition_staffel_nachziehen(%d)" % kind)
    psql(d, "update schule.expedition_angebot set angeboten_am = angeboten_am - interval '40 days'; update schule.lerntag set datum = datum - 30 where lernender_id = %d" % kind)
    psql(d, "insert into schule.lerntag select %d, 'Mathematik', current_date - i, 'UTC' from generate_series(0, 20) i on conflict do nothing" % kind)
    z['neu: Nachziehen, fällig, nichts wartet (volle Suche)'] = messen(d, "schule.expedition_staffel_nachziehen(%d)" % kind, vorher="delete from schule.expedition_angebot where lernender_id = %d and false;" % kind)
    z['neu: expedition_stand (Lesen, mit Staffel-Feldern)'] = messen(d, "schule.expedition_stand(%d)" % kind, n=300)
    z['alt: expedition_stand'] = messen(alt, "schule.expedition_stand(%d)" % kind, n=300)
    return z


if __name__ == '__main__':
    if '--rot' in sys.argv:   # Beweis: ein kaputter Aufruf macht das Werkzeug rot
        try:
            psql('postgres', 'select * from gibt_es_nicht')
        except PsqlFehler as e:
            print('ROT wie erwartet:', str(e)[:80].replace('\n', ' ')); sys.exit(0)
        print('FEHLER: kaputter Aufruf blieb unbemerkt'); sys.exit(1)
    if '--nur-zeit' in sys.argv:
        vorlage_bauen()
        for k, v in zeiten().items(): print('ZEIT (Median / p95 / Max in ms) %-75s %s' % (k, v))
        sys.exit(0)
    teil1()
    vorlage_bauen()
    if '--nur5' in sys.argv:
        teil5(); print('OK Teil 5', N['ok']); sys.exit(0)
    print('Teil 1 ok:', N['ok'])
    for echt in ((False, True) if ECHT else (False,)):
        teil2(echt); print('Teil 2 ok (%s):' % ('echt' if echt else 'syn'), N['ok'])
    teil3(); print('Teil 3 ok:', N['ok'])
    teil4(); print('Teil 4 ok:', N['ok'])
    teil5(); print('Teil 5 ok:', N['ok'])
    if '--zeit' in sys.argv:
        for k, v in zeiten().items(): print('ZEIT (Median / p95 / Max in ms) %-75s %s' % (k, v))
    print('OK', N['ok'], 'Prüfungen')
