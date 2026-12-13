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
    for f in E.GEAENDERT + ['einst_lesen']:   # neue Texte = alte mit genau den geplanten Ersetzungen
        a, b = E.ALT[f].split('\n'), E.NEU[f].split('\n')
        weg = [z for z in a if z not in b]   # nur die ersetzte Zeile darf aus dem alten Text verschwinden
        ok(len(weg) <= 2 and len(b) > len(a) - 1, (f, weg))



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
    """Sollzustand auf anderem Weg: Zeilen und Funktion direkt (ohne das Paket) anlegen."""
    sql = ("insert into schule.regel (schluessel, wert, hinweis) values ('expedition_abstand_lerntage', '15'::jsonb, 'EX-STAFFEL: höchstens eine neue Expedition je so viele Lerntage des Kindes (0 = keine Staffelung)');"
           "insert into schule.regel_katalog (schluessel, gruppe, untergruppe, einstellbar, stufe, block, typ, json_typ, min, max, schritt, standard, aus_wert, hat_aus, risiko, wirkung_ab, bedingungen, info, schreibbar) values "
           "('expedition_abstand_lerntage', 'expedition', 'Staffelung', 'ja', 1, null, 'zahl', null, '0', '40', '1', '15', null, false, 'niedrig', 'nächster Lerntag', '[]', %s::jsonb, true);" % q(json.dumps(E.INFO, ensure_ascii=False)))
    psql(d, sql)
    psql(d, E.KOEPFE['einst_lesen'] + E.NEU['einst_lesen'] + '$function$')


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
    for nm in ('regel', 'funktionen'):
        e = paket(vor, nm, 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt')
        gleich(fp(vor, ()), f0p, 'Probe ändert nichts (%s, %s)' % (nm, tag))
    # --- Einspielen = Soll (P1 und P2 in beiden Reihenfolgen), Zweitlauf, Rücknahme
    soll = db('ex_psoll', vor); soll_regel(soll); soll_funktionen(soll)
    for reihenfolge in (('regel', 'funktionen'), ('funktionen', 'regel')):
        d = db('ex_p1', vor); 
        for nm in reihenfolge:
            paket(d, nm)
        ok(int(sc(d, "select count(*) from schule.expedition_angebot")) >= int(sc(vor, "select count(*) from schule.expedition_angebot")))
        gleich(fp(d, ('regel_protokoll', 'expedition_angebot')), fp(soll, ('regel_protokoll', 'expedition_angebot')), 'Einspielen = Soll (%s, %s)' % (reihenfolge, tag))
        gleich(sc(d, "select (select md5(prosrc) from pg_proc where proname = 'einst_lesen') || count(*) from schule.regel_katalog"), sc(soll, "select (select md5(prosrc) from pg_proc where proname = 'einst_lesen') || count(*) from schule.regel_katalog"))
        n_kat = sc(d, "select count(*) || '/' || count(*) filter (where schreibbar) from schule.regel_katalog")
        a, b = kat0.split('/'); gleich(n_kat, '%d/%d' % (int(a) + 1, int(b) + 1), 'Katalog relativ n+1/m+1')
        # Zweitlauf
        f1 = fp(d, ()); gleich(meldung(d, 'regel').count('schon eingespielt'), 1); gleich(meldung(d, 'funktionen').count('schon eingespielt'), 1)
        gleich(fp(d, ()), f1, 'Zweitlauf ändert nichts')
        for nm in ('regel', 'funktionen'):
            paket(d, nm, 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt')
        gleich(fp(d, ()), f1, 'Probe im eingespielten Zustand ändert nichts')
        # Rücknahme
        for nm in reversed(reihenfolge):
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
        ('regel', 'einst_lesen verändert', "update pg_proc set prosrc = prosrc || ' ' where proname = 'einst_lesen'"),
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
        d = db('ex_ab', vor); psql(d, mut)
        f = fp(d, ())
        paket(d, nm, 'einspielen', ok_fehler='ABBRUCH – nichts geändert')
        gleich(fp(d, ()), f, 'Abbruch ändert nichts: ' + was)
        paket(d, nm, 'probe', ok_fehler='ABBRUCH – nichts geändert')
    # Abbruch bei verändertem eingespieltem Zustand (Rücknahme) und ungültigem Wert (inkl. JSON-null)
    for was, mut in (('Wert 41 (außerhalb)', "update schule.regel set wert = '41' where schluessel = 'expedition_abstand_lerntage'"), ('Wert JSON-null', "update schule.regel set wert = 'null' where schluessel = 'expedition_abstand_lerntage'"),
                     ('Wert Text', "update schule.regel set wert = '\"7\"' where schluessel = 'expedition_abstand_lerntage'"), ('Wert 2.5', "update schule.regel set wert = '2.5' where schluessel = 'expedition_abstand_lerntage'")):
        d = db('ex_ab', vor); paket(d, 'regel'); psql(d, mut); f = fp(d, ())
        paket(d, 'regel', 'einspielen', ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, was)
    d = db('ex_ab', vor); paket(d, 'funktionen'); psql(d, "update pg_proc set prosrc = prosrc || ' ' where proname = 'expedition_staffel'"); f = fp(d, ())
    paket(d, 'funktionen', 'ruecknahme', ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'Rücknahme bricht bei verändertem Zustand ab')
    # --- Löschungs- und Nebenwirkungs-Negativtests (das Paket wird absichtlich um eine Nebenwirkung ergänzt; sie MUSS auffallen)
    ein = lies('funktionen', 'einspielen'); rk = lies('funktionen', 'ruecknahme'); R_ein = lies('regel', 'einspielen')
    anker = 'get diagnostics v_bf = row_count;'
    ok(ein.count(anker) == 1)
    for tab in ('aufgabe', 'sterne', 'karte_stand', 'versuch', 'lerntag', 'regel', 'regel_katalog', 'thema', 'einheit', 'expedition'):
        d = db('ex_neg', vor); psql(d, "insert into schule.versuch (lernender_id, aufgabe_id) values (11, 9001)") if tab == 'versuch' else None
        f = fp(d, ())
        ok(int(sc(d, 'select count(*) from schule.%s' % tab)) > 0, 'Tabelle %s hat Zeilen' % tab)
        try:
            wo = "(select ctid from schule.einheit e where not exists (select 1 from schule.karte_stand k where k.einheit_id = e.id) and not exists (select 1 from schule.aufgabe a where a.einheit_id = e.id) limit 1)" if tab == 'einheit' else '(select ctid from schule.%s limit 1)' % tab
            paket_datei(d, ein.replace(anker, anker + ' delete from schule.%s where ctid = %s;' % (tab, wo)), ok_fehler='ABBRUCH – nichts geändert')
        except PsqlFehler as e:
            if tab != 'thema' or 'foreign key' not in str(e): raise PsqlFehler(tab + ': ' + str(e))   # thema: Fremdschlüssel verhindert die Löschung schon selbst
        gleich(fp(d, ()), f, 'Löschung in %s erkannt, nichts geändert' % tab)
    d = db('ex_neg', vor); f = fp(d, ())
    paket_datei(d, ein.replace(anker, anker + " insert into schule.sterne values (1, 'neu', 'neu', 1);"), ok_fehler='Fingerabdruck geändert bei: sterne'); gleich(fp(d, ()), f)
    paket_datei(d, ein.replace(anker, anker + " insert into schule.regel_schreibauftrag (txid, anfrage_id, gruppe_nr, schluessel, wer) values (1, 'x', 1, 'x', 'x');"), ok_fehler='Zeilen in schule.regel_schreibauftrag neu oder geändert'); gleich(fp(d, ()), f, 'xmin-Prüfung: Zeile in Tabelle ohne Fingerabdruck')
    paket_datei(d, ein.replace(anker, anker + " update schule.expedition_angebot set angeboten_am = angeboten_am + interval '1 second';"), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f)
    paket(d, 'funktionen')
    f = fp(d, ())
    paket_datei(d, rk.replace('drop trigger expedition_lerntag_angebot on schule.lerntag;', 'drop trigger expedition_lerntag_angebot on schule.lerntag; delete from schule.sterne;'), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'Löschung in der Rücknahme erkannt')
    d = db('ex_neg', vor); f = fp(d, ())
    paket_datei(d, R_ein.replace("v_m := 'Regel, Katalogzeile", "delete from schule.aufgabe where ctid = (select ctid from schule.aufgabe limit 1); delete from schule.regel where schluessel = 'cockpit_fehler'; v_m := 'Regel, Katalogzeile"), ok_fehler='ABBRUCH – nichts geändert'); gleich(fp(d, ()), f, 'fremde Regel gelöscht: erkannt')
    # alte Angebotszeile löschen (nur mit Zeile vorhanden)
    d = db('ex_neg', vor); psql(d, "set session_replication_role = replica; insert into schule.expedition_angebot values (11, 4, now(), null, null)"); f = fp(d, ())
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
            psql(d, "do $x$ begin execute replace(pg_get_functiondef('schule.expedition_staffel_nachziehen(bigint)'::regprocedure), 'perform pg_advisory_xact_lock(hashtext(''schule.expedition_staffel''), (p_l % 2000000000)::int);', 'perform pg_sleep(0.8);'); end $x$")
        a = subprocess.Popen(PSQL + ['-d', d, '-c', "begin; select t.lande(13, 'ls_c'); select pg_sleep(2); commit;"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=ENV)
        time.sleep(0.5)
        b = subprocess.run(PSQL + ['-d', d, '-c', "begin; select t.lande(13, 'ls_d'); commit;"], capture_output=True, text=True, env=ENV)
        a.wait(); ok(a.returncode == 0 and b.returncode == 0, (a.stderr.read(), b.stderr))
        gleich(int(sc(d, "select count(*) from schule.expedition_angebot where lernender_id = 13")), erwartet, 'gleichzeitige Landungen, Sperre=%s' % lock)
    # 9. Einstellungsseite sieht die Regel (Gruppe, Texte, schreibbar)
    d = szenario('ex_f9'); y = json.loads(sc(d, 'select schule.einst_lesen()::text'))
    r = [x for x in y['regeln'] if x['schluessel'] == 'expedition_abstand_lerntage'][0]
    gleich((r['gruppe'], r['typ'], r['min'], r['max'], r['schritt'], r['wert'], r['standard'], r['schreibbar'], r['risiko']), ('expedition', 'zahl', 0, 40, 1, 15, 15, True, 'niedrig'))
    ok(r['titel'] and r['erklaerung'] and r['risiko_grund'] and r['wirkung_hinweis'] and y['gruppen']['expedition'] == 'Expeditionen')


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
    for echt in ((False, True) if ECHT else (False,)):
        teil2(echt); print('Teil 2 ok (%s):' % ('echt' if echt else 'syn'), N['ok'])
    teil3(); print('Teil 3 ok:', N['ok'])
    print('OK', N['ok'], 'Prüfungen')
