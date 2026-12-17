#!/usr/bin/env python3
"""Abruf-Weg der Pakete Tranche 3/4 im Nachbau: Der Pakettext liegt wie nach net.http_get in einer Tabelle net._http_response (Spalten id, content) und wird in einer EIGENEN frischen Transaktion mit genau
diesem Rahmen ausgefuehrt:
  begin; set local statement_timeout='120s'; set local lock_timeout='3s';
  do $abs$ declare t text; begin select content into t from net._http_response where id = ID;
    if md5(t) is distinct from 'MD5' or octet_length(t) <> BYTES then raise exception 'RAHMEN: Text weicht ab'; end if;
    <Lernpause pruefen>; if pg_current_xact_id_if_assigned() is not null then raise exception 'RAHMEN: Transaktions-ID schon vergeben'; end if;
    execute t; end $abs$; commit;
Geprueft werden alle 36 Dateien (12 Probe, 12 Einspielen, 12 Ruecknahme) in der vorgesehenen Reihenfolge: erst alle U (Probe, Einspielen), dann alle S (Probe, Einspielen), zurueck alle S, dann alle U.
md5 und Bytegroesse kommen aus der Datei (octet_length des Textes in der UTF-8-Datenbank = Bytes der Datei, auch mit Umlauten) und werden gegen die Tabelle im Plan h3-luecken-t3.md verglichen.
Lernpause im Nachbau: lesende Abfrage "kein Versuch in den letzten 15 Minuten" (Platzhalter fuer die Pruefung des Projektleiters; entscheidend ist, dass sie nur liest).
Gegenproben: falscher md5, falsche Bytezahl, Schreiben vor dem Paket (Transaktions-ID vergeben), frische Antwort (Lernpause verletzt).
Lokales PostgreSQL 16 (PGHOST/PGPORT wie h3_luecken_t3_test.py). KEINE echte Datenbank. Aufruf: python3 -I tools/tests/h3_luecken_t3_rahmen_test.py [--netz]
  --netz: laedt zusaetzlich jede der 36 Dateien von raw.githubusercontent.com (Commit aus RAHMEN_COMMIT oder HEAD) und vergleicht md5/Bytes mit der Datei im Arbeitsverzeichnis."""
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t3_test as T  # noqa: E402
N_NEU = sum(len(T.G.use(k)["rows"]) for k in T.G.FERTIG)   # Zahl der neuen Aufgaben aus dem Erzeuger (bis 18.12.: 305, seither 304)
G, check, AUS = T.G, T.check, T.AUS
PAUSE = "if exists (select 1 from schule.versuch where am > now() - interval '15 minutes') then raise exception 'RAHMEN: Lernpause nicht eingehalten'; end if;"


def rahmen(i, md5, n, pause=PAUSE, vorab=''):
    return ("begin; set local statement_timeout='120s'; set local lock_timeout='3s'; " + vorab + "do $abs$ declare t text; begin select content into t from net._http_response where id = %d; "
            "if md5(t) is distinct from '%s' or octet_length(t) <> %d then raise exception 'RAHMEN: Text weicht ab'; end if; %s "
            "if pg_current_xact_id_if_assigned() is not null then raise exception 'RAHMEN: Transaktions-ID schon vergeben'; end if; execute t; end $abs$; commit;") % (i, md5, n, pause)


def plan_tabelle():
    t = (W / 'inhalte/plan/h3-luecken-t3.md').read_text(encoding='utf-8')
    return {m.group(1): (int(m.group(2)), m.group(3)) for m in re.finditer(r'(?m)^\| (h3_luecken_t3_e\d+_[us]_\w+\.sql) \| (\d+) \| ([0-9a-f]{32}) \|', t)}


def main():
    T.vorlage()
    keys = list(G.FERTIG); plan = plan_tabelle()
    dateien = [(k, p, m) for k in keys for p in ('u', 's') for m in ('probe', 'einspielen', 'ruecknahme')]
    db = T.neu('h3t3_rahmen')
    T.psql_ok(db, "update schule.versuch set am = now() - interval '2 hours'; create schema net; create table net._http_response (id bigint primary key, content text);")
    info = {}; info_nb = {}
    for i, (k, p, m) in enumerate(dateien, 1):
        f = T.Z(k, p, m); b = f.read_bytes(); info[(k, p, m)] = (i + 100, hashlib.md5(b).hexdigest(), len(b))
        bn = T.nb_text(db, b.decode('utf-8')).encode('utf-8'); info_nb[(k, p, m)] = (i, hashlib.md5(bn).hexdigest(), len(bn))   # Nachbau-Fassung: nur die Zeile der Funktionsbindung ersetzt
        check(f'{f.name}: md5 und Bytes wie in der Tabelle des Plans', plan.get(f.name) == (len(b), hashlib.md5(b).hexdigest()), plan.get(f.name))
        check(f'{f.name}: enthaelt die Rahmen-Kennung $abs$ nicht und ist gueltiges UTF-8', b'$abs$' not in b and b.decode('utf-8').encode('utf-8') == b)
        lade = Path(f'/tmp/h3t3_rahmen_{os.getpid()}.sql')
        lade.write_bytes(b"insert into net._http_response values (%d, $h3rahmenlade$" % (i + 100) + b + b"$h3rahmenlade$); insert into net._http_response values (%d, $h3rahmenlade$" % i + bn + b"$h3rahmenlade$);"); assert b'$h3rahmenlade$' not in b
        T.psql_ok(db, f=lade); lade.unlink()
    ist = dict(x.split('|') for x in T.psql_ok(db, "select id || '|' || md5(content) || ',' || octet_length(content) || ',' || length(content) from net._http_response order by id").split('\n'))
    umlaut = 0
    for (k, p, m), (i, h, n) in info.items():
        mm, oo, ll = ist[str(i)].split(','); umlaut += int(ll) < int(oo)
        check(f'e{k}_{p}_{m}: Text in der Tabelle hat md5 und octet_length der Datei', (mm, int(oo)) == (h, n), ist[str(i)])
    for (k, p, m), (i, h, n) in info_nb.items():
        mm, oo, ll = ist[str(i)].split(',')
        check(f'e{k}_{p}_{m} (Nachbau-Fassung): Text in der Tabelle hat md5 und octet_length der Fassung', (mm, int(oo)) == (h, n), ist[str(i)])
    check(f'alle 36 Dateien enthalten Nicht-ASCII-Zeichen (Zeichenzahl kleiner als Bytezahl): octet_length ist das richtige Mass, length waere falsch', umlaut == 36, umlaut)
    f0 = T.fp(db)
    ruf = lambda k, p, m, **kw: T.psql_rc(db, rahmen(*info_nb[(k, p, m)], **kw))
    for k0_ in keys[:1]:
        for p_, m_ in (('u', 'probe'), ('u', 'einspielen')):
            rc, t = T.psql_rc(db, rahmen(*info[(k0_, p_, m_)]))
            check(f'e{k0_} {p_.upper()} {m_}: UNVERAENDERTE Datei im Rahmen am Nachbau bricht an der Funktionsbindung ab (Nachbau hat andere Funktionen als die Datenbank), nichts geaendert',
                  rc != 0 and 'Funktionen, die Aufgaben lesen' in t and T.fp(db) == f0, t)
    # Gegenproben am ersten Paket: der Rahmen lehnt ab, nichts geaendert
    k0 = keys[0]; i0, h0, n0 = info_nb[(k0, 'u', 'einspielen')]
    rc, t = T.psql_rc(db, rahmen(i0, '0' * 32, n0)); check('Gegenprobe falscher md5: RAHMEN: Text weicht ab, nichts geaendert', rc != 0 and 'RAHMEN: Text weicht ab' in t and T.fp(db) == f0, t)
    rc, t = T.psql_rc(db, rahmen(i0, h0, n0 + 1)); check('Gegenprobe falsche Bytezahl: RAHMEN: Text weicht ab, nichts geaendert', rc != 0 and 'RAHMEN: Text weicht ab' in t and T.fp(db) == f0, t)
    rc, t = T.psql_rc(db, rahmen(i0, h0, n0, vorab="create temp table rahmen_x (a int) on commit drop; "))
    check('Gegenprobe Schreiben vor dem Paket: RAHMEN: Transaktions-ID schon vergeben, nichts geaendert', rc != 0 and 'RAHMEN: Transaktions-ID schon vergeben' in t and T.fp(db) == f0, t)
    T.psql_ok(db, "insert into schule.versuch (lernender_id, aufgabe_id, richtig, am) select 3, min(id), true, now() from schule.aufgabe")
    f1 = T.fp(db)
    rc, t = T.psql_rc(db, rahmen(i0, h0, n0)); check('Gegenprobe frische Antwort: RAHMEN: Lernpause nicht eingehalten, nichts geaendert', rc != 0 and 'Lernpause' in t and T.fp(db) == f1, t)
    T.psql_ok(db, "delete from schule.versuch where am > now() - interval '15 minutes'")
    check('Ausgangszustand wieder hergestellt', T.fp(db) == f0)
    # Reihenfolge wie vorgesehen: erst alle U, dann alle S
    for p in ('u', 's'):
        for k in keys:
            vor = T.fp(db)
            rc, t = ruf(k, p, 'probe'); check(f'e{k} {p.upper()} Probe im Rahmen: PROBELAUF bestanden, nichts geaendert', T.probe_ok(rc, t) and 'RAHMEN' not in t and T.fp(db) == vor, t)
            rc, t = ruf(k, p, 'einspielen'); check(f'e{k} {p.upper()} Einspielen im Rahmen: laeuft durch (commit)', T.ok(rc, t) and 'RAHMEN' not in t and T.fp(db) != vor, t)
            nach = T.fp(db)
            rc, t = ruf(k, p, 'einspielen'); check(f'e{k} {p.upper()} Einspielen im Rahmen, zweiter Lauf: aendert nichts mehr', T.fp(db) == nach and 'RAHMEN' not in t, t)
        if p == 'u':
            check(f'nach allen U: {N_NEU} neue Aufgaben, alle unsichtbar; Inhalt aller sechs Einheiten unveraendert',
                  T.psql_ok(db, "select count(*) || ',' || count(*) filter (where freigegeben) from schule.aufgabe where reihenfolge < 800 and einheit_id in (25,60,85,307,17,33) and frage->>'text' not like 'synthetisch%'") == f'{N_NEU},0'
                  and all(T.psql_ok(db, f"select md5(inhalt::text) from schule.einheit where id = {k}") == G.DB[k]['md5_inhalt'] for k in keys))
    check(f'nach allen S: {N_NEU} neue Aufgaben sichtbar', T.psql_ok(db, "select count(*) filter (where freigegeben) from schule.aufgabe where reihenfolge < 800 and einheit_id in (25,60,85,307,17,33) and frage->>'text' not like 'synthetisch%'") == str(N_NEU))
    for p in ('s', 'u'):
        for k in keys:
            rc, t = ruf(k, p, 'ruecknahme'); check(f'e{k} {p.upper()} Ruecknahme im Rahmen: laeuft durch (commit)', T.ok(rc, t) and 'RAHMEN' not in t, t)
    check('nach allen Ruecknahmen: Ausgangszustand md5-gleich (alle Tabellen)', T.fp(db) == f0, T.anders(T.fp(db), f0))
    T.sh(['dropdb'] + T.PG + T.SU + [db])
    if '--netz' in sys.argv:
        commit = os.environ.get('RAHMEN_COMMIT') or subprocess.run(['git', '-C', str(W), 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
        for (k, p, m), (i, h, n) in info.items():
            url = f'https://raw.githubusercontent.com/beinhoff77-stack/ki-system/{commit}/tools/tests/aus/{T.Z(k, p, m).name}'
            r = subprocess.run(['curl', '-fsSL', '--max-time', '60', url], capture_output=True)
            check(f'Netz e{k}_{p}_{m}: Abruf von raw.githubusercontent.com (Commit {commit[:8]}) liefert md5 und Bytes der Datei', r.returncode == 0 and hashlib.md5(r.stdout).hexdigest() == h and len(r.stdout) == n, (r.returncode, len(r.stdout)))
    print(f"ERGEBNIS Rahmen: {T.N['ok']} OK, {T.N['bad']} Fehler")
    sys.exit(1 if T.N['bad'] else 0)


if __name__ == '__main__':
    main()
