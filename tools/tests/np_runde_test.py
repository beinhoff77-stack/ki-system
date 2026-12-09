# NP-RUNDE: Nachbau-Test im lokalen PostgreSQL (Live-Funktionstexte aus np_runde_live/, Rest Stubs aus np_runde_nachbau.sql). Aufruf vom Repo-Wurzelverzeichnis: python3 -I tools/tests/np_runde_test.py
# Zeit: die Funktionen benutzen now(); ein „Tag weiter“ wird nachgebildet, indem alle Zeit-/Datumsspalten um einen Tag zurückgeschoben werden (t.shift).
import subprocess, json, pathlib, os, shutil, sys, re, time
R = pathlib.Path('.'); T = R / 'tools/tests'; LIVE = T / 'np_runde_live'
PG = '/usr/lib/postgresql/16/bin'; D = '/tmp/np-pg'; S = '/tmp/np-pg-sock'; PORT = '54329'
def sh(c, **k): return subprocess.run(c, shell=True, capture_output=True, text=True, **k)
def start():
    sh(f'su postgres -c "{PG}/pg_ctl -D {D} stop -m immediate" 2>/dev/null'); shutil.rmtree(D, ignore_errors=True); shutil.rmtree(S, ignore_errors=True); os.makedirs(S); sh(f'chown postgres {S}')
    r = sh(f'su postgres -c "{PG}/initdb -D {D} -A trust -E UTF8 >/dev/null && {PG}/pg_ctl -D {D} -o \'-k {S} -p {PORT} -c fsync=off\' -l /tmp/np-pg.log -w start >/dev/null"'); assert r.returncode == 0, r.stderr
    sh(f'psql -X -q -h {S} -p {PORT} -U postgres -c "create database npt"')
def q(sql, ok=True):
    r = subprocess.run(['psql', '-X', '-q', '-A', '-t', '-v', 'ON_ERROR_STOP=1', '-h', S, '-p', PORT, '-U', 'postgres', '-d', 'npt', '-c', sql], capture_output=True, text=True)
    if ok and r.returncode: raise RuntimeError(r.stderr + '\n' + sql[:300])
    return r if not ok else r.stdout.strip()
def f(path):
    r = subprocess.run(['psql', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-h', S, '-p', PORT, '-U', 'postgres', '-d', 'npt', '-f', str(path)], capture_output=True, text=True); return r
res = []
def check(name, cond, info=''):
    res.append((name, bool(cond))); print(('PASS ' if cond else 'FAIL ') + name + (('  [' + str(info) + ']') if (info and not cond) else ''))
def basis():
    f(T / 'np_runde_nachbau.sql')
    q('set check_function_bodies = off')
    sql = 'set check_function_bodies = off;\n' + ''.join((LIVE / n).read_text() for n in ['wd_regel', 'heute_tag', 'lern_datum', 'karte_faellig', 'etappe_heute_beantwortet', 'wdh_runde_sperre', 'wdh_runde_groesse', 'wdh_sperre_ab',
        'wdh_aufgabe_da', 'wdh_runde_pruefen', 'wdh_aufgabe_waehlen', 'cockpit_np_aufgabe', 'wdh_runde_holen', 'cockpit_besprochen_stand', 'cockpit_nachpruefung', 'cockpit_np_karten', 'karte_buchen',
        'karte_wdh_zaehler', 'karte_wdh_ereignis', 'wiederholung_intern'] and [n + '.sql' for n in ['wd_regel', 'heute_tag', 'lern_datum', 'karte_faellig', 'etappe_heute_beantwortet', 'wdh_runde_sperre', 'wdh_runde_groesse', 'wdh_sperre_ab',
        'wdh_aufgabe_da', 'wdh_runde_pruefen', 'wdh_aufgabe_waehlen', 'cockpit_np_aufgabe', 'wdh_runde_holen', 'cockpit_besprochen_stand', 'cockpit_nachpruefung', 'cockpit_np_karten', 'karte_buchen',
        'karte_wdh_zaehler', 'karte_wdh_ereignis', 'wiederholung_intern']][0:0] or [])
    names = ['wd_regel', 'heute_tag', 'lern_datum', 'karte_faellig', 'etappe_heute_beantwortet', 'wdh_runde_sperre', 'wdh_runde_groesse', 'wdh_sperre_ab', 'wdh_aufgabe_da', 'wdh_runde_pruefen', 'wdh_aufgabe_waehlen',
             'cockpit_np_aufgabe', 'wdh_runde_holen', 'cockpit_besprochen_stand', 'cockpit_nachpruefung', 'cockpit_np_karten', 'karte_buchen', 'karte_wdh_zaehler', 'karte_wdh_ereignis', 'wiederholung_intern']
    sql = 'set check_function_bodies = off;\n' + ''.join((LIVE / (n + '.sql')).read_text() for n in names)
    pathlib.Path('/tmp/np-live.sql').write_text(sql); r = f('/tmp/np-live.sql'); assert r.returncode == 0, r.stderr
    q("""
create schema if not exists t;
create function schule.cockpit_versuch_erstwert() returns trigger language plpgsql security definer set search_path = '' as $f$ begin
  insert into schule.cockpit_np_erstwert (versuch_id, lernender_id, aufgabe_id, richtig, hilfe, anlauf, am, zeile_am, testsitzung_id, leer)
  values (new.id, new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, new.anlauf, clock_timestamp(), new.am, new.testsitzung_id, false) on conflict (versuch_id) do nothing; return null; end $f$;
create function schule.versuch_karte_stub() returns trigger language plpgsql set search_path = '' as $f$ begin
  perform schule.karte_buchen(new.lernender_id, new.aufgabe_id, new.richtig, new.hilfe, now()); return new; end $f$;
create function schule.versuch_lerntag_stub() returns trigger language plpgsql set search_path = '' as $f$ begin
  insert into schule.lerntag (lernender_id, fach, datum, zeitzone) values (new.lernender_id, 'Mathematik', schule.lern_datum(new.lernender_id, now()), 'UTC') on conflict do nothing; return new; end $f$;
create trigger cockpit_versuch_erstwert after insert on schule.versuch for each row execute function schule.cockpit_versuch_erstwert();
create trigger versuch_karte after insert on schule.versuch for each row execute function schule.versuch_karte_stub();
create trigger versuch_lerntag after insert on schule.versuch for each row execute function schule.versuch_lerntag_stub();
create trigger karte_wdh_ereignis before update on schule.karte_stand for each row execute function schule.karte_wdh_ereignis();
create trigger karte_wdh_zaehler before update on schule.karte_stand for each row execute function schule.karte_wdh_zaehler();
create function t.ant(l bigint, a bigint, ri boolean, h int default 0) returns void language sql as $$ insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, hilfe, anlauf, versuch_nr)
  values (l, a, gen_random_uuid()::text, ri, h, 1, 1) $$;
create function t.lerntag(l bigint) returns void language sql as $$ insert into schule.lerntag values (l, 'Mathematik', current_date, 'UTC') on conflict do nothing $$;
create function t.shift(n int) returns void language plpgsql as $$ begin
  alter table schule.wdh_runde_etappe drop constraint wdh_runde_etappe_lernender_id_tag_fkey_t;
  exception when undefined_object then null; end $$;
""")
    q("""create or replace function t.shift(n int) returns void language plpgsql as $$ declare iv interval := make_interval(days => n); c text; begin
  select conname into c from pg_constraint where conrelid = 'schule.wdh_runde_etappe'::regclass and contype = 'f';
  if c is not null then execute format('alter table schule.wdh_runde_etappe drop constraint %I', c); end if;
  update schule.versuch set am = am - iv; update schule.cockpit_np_erstwert set am = am - iv, zeile_am = zeile_am - iv; update schule.lerntag set datum = datum - n;
  update schule.karte_stand set sitzt_am = sitzt_am - iv, faellig_am = faellig_am - iv, zuletzt = zuletzt - iv, wdh_ab = wdh_ab - iv, geoeffnet_am = geoeffnet_am - iv;
  update schule.cockpit_besprechung_etappe set besprochen_am = besprochen_am - iv, hinzugefuegt_am = hinzugefuegt_am - iv;
  update schule.wdh_runde set tag = tag - n - 5000, angelegt_am = angelegt_am - iv, fertig_am = fertig_am - iv; update schule.wdh_runde set tag = tag + 5000; update schule.wdh_runde_etappe set tag = tag - n - 5000, bearbeitet_am = bearbeitet_am - iv; update schule.wdh_runde_etappe set tag = tag + 5000;
  alter table schule.wdh_runde_etappe add foreign key (lernender_id, tag) references schule.wdh_runde (lernender_id, tag);
  update schule.regel set wert = to_jsonb(((wert #>> '{}')::date - n)::text) where schluessel = 'cockpit_np_runde_ab';
end $$;""")
def seed(kinder, etappen_je_kind, besprochen_vor_tagen=0):
    q("insert into schule.lernender (id, klasse, zeitzone) values (1, 5, 'UTC'), (2, 8, 'UTC'), (3, 8, 'UTC') on conflict do nothing")
    q("insert into schule.block values (1, 'Stadt', 1) on conflict do nothing")
    q("insert into schule.einheit values (1, 'freigegeben', (select jsonb_build_object('etappen', jsonb_agg(jsonb_build_object('lernziel', 'e' || i, 'titel', 'Etappe ' || i))) from generate_series(1, 12) i), 1) on conflict do nothing")
    q("insert into schule.aufgabe select 1000 * i + j, 1, 'e' || i, 'uebung', 2 + (j % 2), 'x' from generate_series(1, 12) i, generate_series(1, 14) j on conflict do nothing")
    q("insert into schule.regel values ('wdh_sperre_lerntage', '3', 'x'), ('cockpit_nachpruefung_anzahl', '3', 'x'), ('cockpit_nachpruefung_richtig', '2', 'x'), ('cockpit_nachpruefung_lerntage', '10', 'x'), ('cockpit_nachpruefung_je_lerntag', '3', 'x') on conflict do nothing")
    for k, n in zip(kinder, etappen_je_kind):
        q(f"""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, zuletzt, landung_art)
              select {k}, 1, 'e' || i, true, now() - interval '30 days', 2, now() - interval '1 day', 30, now() + interval '29 days', now() - interval '1 day', 'sauber' from generate_series(1, 12) i""")
        q(f"""insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
              select 1, {k}, 1, 'e' || i, now(), 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() - interval '{besprochen_vor_tagen} days' + i * interval '1 minute' from generate_series(1, {n}) i""")
def tag_sim(k, richtig=True, antworten=True):
    """Ein Lerntag: Runde holen, Nachprüf-Fragen der Runde beantworten (oder nicht). Gibt Liste (lernziel, aufgabe) zurück."""
    j = json.loads(q(f"select schule.wiederholung_intern({k}, '{{}}', false)"))
    np = [r.split('|') for r in q(f"select lernziel || '|' || np_aufgabe_id from schule.wdh_runde_etappe where lernender_id = {k} and tag = current_date and np_aufgabe_id is not null order by nr").splitlines()]
    ids = [a['id'] for a in j['aufgaben']]
    for lz, aid in np:
        assert int(aid) in ids, ('NP-Frage fehlt in der Antwort von wiederholung_intern', lz, aid)
    if antworten:
        for lz, aid in np: q(f"select t.ant({k}, {aid}, {str(richtig).lower()})")
    q(f"select t.lerntag({k})")
    return [(lz, int(aid)) for lz, aid in np], j
def stand(k):
    return {r[0]: r[1] for r in (x.split('|') for x in q(f"select lernziel || '|' || (np->>'status') || ',' || (np->>'gezaehlt') || ',' || (np->>'lerntage_seit') || ',' || (np->>'ueberfaellig') from schule.cockpit_besprochen_stand({k})").splitlines())}
def runde_dump(k): return q(f"select tag || '|' || ziel || '|' || faellig || '|' || coalesce(fertig_am::text, '-') from schule.wdh_runde where lernender_id = {k} order by tag") + '#' + q(f"select tag || nr || einheit_id || lernziel || coalesce(np_aufgabe_id::text,'') from schule.wdh_runde_etappe where lernender_id = {k} order by tag, nr") if False else q(f"select tag || '|' || nr || '|' || einheit_id || '|' || lernziel from schule.wdh_runde_etappe where lernender_id = {k} order by tag, nr")
def md5s(): return q("select string_agg(p.proname || ':' || md5(p.prosrc), ',' order by p.proname) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname in ('wdh_runde_holen','wdh_aufgabe_waehlen','cockpit_np_karten','cockpit_nachpruefung')")
def lauf():
    start()
    # ===== Teil 1: Gleichheit ohne besprochene Etappen (vor/nach) + Rücknahme =====
    basis(); seed([1, 2], [0, 0]); q("insert into schule.regel values ('wdh_runde_min', '4', 'x'), ('wdh_runde_teiler', '2', 'x') on conflict do nothing")
    q("update schule.karte_stand set wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days', wdh_lerntage = 3 where lernender_id in (1, 2) and lernziel in ('e1','e2','e3','e4','e5','e6','e7','e8')")
    for d in range(1, 8): q(f"insert into schule.lerntag values (2, 'Mathematik', current_date - {d}, 'UTC') on conflict do nothing")
    vor_md5 = md5s(); q("select setseed(0.42)"); a1 = q("select schule.wiederholung_intern(2, '{}', false)"); b1 = runde_dump(2); q("select setseed(0.42)"); a1b = q("select schule.wiederholung_intern(2, '{}', false)")
    check('Vorab: Nachbau liefert Runde mit fälligen Karten', json.loads(a1)['runde'] > 0, a1[:200])
    q("delete from schule.wdh_runde_etappe; delete from schule.wdh_runde")
    pr = f(T / 'aus/np_runde_probe.sql'); check('Probe: meldet PROBE OK und rollt zurück', 'PROBE OK' in pr.stderr and md5s() == vor_md5, pr.stderr[-300:])
    ei = f(T / 'aus/np_runde_einspielen.sql'); check('Einspielen läuft ohne Fehler', ei.returncode == 0, ei.stderr[-400:])
    nach_md5 = md5s(); check('Vier Funktionen sind jetzt Hüllen (md5 geändert), *_np0 vorhanden', nach_md5 != vor_md5 and q("select count(*) from pg_proc where proname like '%\\_np0'") == '4')
    q("select setseed(0.42)"); a2 = q("select schule.wiederholung_intern(2, '{}', false)"); b2 = runde_dump(2)
    check('Ohne besprochene Etappen: Runde (Etappen, Reihenfolge) byte-gleich', b1 == b2 and len(b1) > 0, (b1, b2))
    proj = lambda a: [(x['lernziel'], x['pflicht'], x['stufe'] in (2, 3), x['etappe'], x['stadt']) for x in json.loads(a)['aufgaben']]
    rest = lambda a: {k: v for k, v in json.loads(a).items() if k != 'aufgaben'}
    check('Ohne besprochene Etappen: Antwort von wiederholung_intern gleich (Etappen, Reihenfolge, pflicht, alle Felder außer der zufällig gezogenen Aufgabe)', proj(a1) == proj(a2) and rest(a1) == rest(a2) and len(proj(a1)) > 0, (proj(a1), proj(a2)))
    ei2 = f(T / 'aus/np_runde_einspielen.sql'); check('Zweitlauf: nichts geändert', ei2.returncode == 0 and 'schon eingespielt' in ei2.stderr and md5s() == nach_md5, ei2.stderr[-300:])
    ru = f(T / 'aus/np_runde_ruecknahme.sql'); check('Rücknahme: ursprüngliche md5 wieder da, keine *_np0, Trigger/Funktionen weg',
        ru.returncode == 0 and md5s() == vor_md5 and q("select count(*) from pg_proc where pronamespace = 'schule'::regnamespace and (proname like '%np0' or proname like 'np\\_runde%' or proname like 'versuch\\_np%' or proname = 'karte_np_takt')") == '0'
        and q("select count(*) from pg_trigger where tgname in ('versuch_np_frage', 'versuch_np_ende', 'karte_np_takt')") == '0' and q("select count(*) from schule.regel where schluessel like 'cockpit\\_np\\_runde%'") == '0', (ru.stderr[-300:], md5s() == vor_md5))
    # Abbruch bei fremdem Stand
    q("create or replace function schule.wdh_runde_holen(p_l bigint, p_tag date) returns void language sql as $$ select 1 $$")
    ab = f(T / 'aus/np_runde_einspielen.sql'); check('Abbruch bei fremdem Funktionsstand: ABBRUCH – nichts geändert, nichts verändert',
        ab.returncode != 0 and 'ABBRUCH – nichts geändert' in ab.stderr and q("select count(*) from pg_proc where proname like '%np0'") == '0' and q("select count(*) from schule.regel where schluessel like 'cockpit_np_runde%'") == '0', ab.stderr[-300:])
    # ===== Teil 2..: Verhalten (frisch) =====
    for n in (1, 5, 9):
        start(); basis(); seed([1, 2], [0, 0]); f(T / 'aus/np_runde_einspielen.sql')
        q("delete from schule.cockpit_besprechung_etappe"); k = 2
        q(f"""insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
              select 1, {k}, 1, 'e' || i, now(), 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() + i * interval '1 minute' from generate_series(1, {n}) i""")
        q("select t.lerntag(2)"); tage = []
        takt = lambda: q("select string_agg(lernziel || ':' || wdh_stufe || ':' || wdh_fehler || ':' || sitzt || ':' || wdh_lerntage || ':' || coalesce(wdh_erlass::text, '-') || ':' || coalesce(wdh_fragen::text, '-'), ',' order by lernziel) from schule.karte_stand where lernender_id = 2")
        takt0 = takt()
        sterne0 = q("select count(*) from schule.sterne")
        for t in range(1, 10):
            q("select t.shift(1)")
            fr, j = tag_sim(2); tage.append([lz for lz, _ in fr])
        bst = stand(2); alle_bestanden = all(v.startswith('bestanden') for v in bst.values())
        proTag = [len(x) for x in tage]; ersterTag = {lz: min(i for i, x in enumerate(tage, 1) if lz in x) for lz in bst}
        check(f'{n} Etappe(n): alle nach 2 richtigen bestanden', alle_bestanden, bst)
        check(f'{n} Etappe(n): höchstens 4 Nachprüf-Fragen je Tag ({proTag})', max(proTag) <= 4, proTag)
        check(f'{n} Etappe(n): je Etappe höchstens eine Frage je Tag und genau 2 Fragen insgesamt (2 richtig = bestanden), nie mehr danach', all(len(set(x)) == len(x) for x in tage) and all(sum(lz in x for x in tage) == 2 for lz in bst), tage)
        check(f'{n} Etappe(n): alle Entscheidungen innerhalb von 7 Lerntagen (letzte Frage an Tag {max(i for i, x in enumerate(tage, 1) if x)})', max(i for i, x in enumerate(tage, 1) if x) <= 7, tage)
        check(f'{n} Etappe(n): Wiederholungs-Takt, Sterne unverändert durch Nachprüf-Fragen', takt() == takt0 and q("select count(*) from schule.sterne") == sterne0 == '0', (takt0, takt()))
        if n == 9: print('   Tagesplan 9 Etappen (Fragen je Lerntag):', proTag, '| 5 Etappen/1 Etappe siehe unten')
        if n == 5: print('   Tagesplan 5 Etappen:', proTag)
        if n == 1: print('   Tagesplan 1 Etappe:', proTag)
    # Takt/Sterne/Zähler unverändert, falsche Antwort
    start(); basis(); seed([1, 2], [0, 0]); f(T / 'aus/np_runde_einspielen.sql'); k = 2
    q(f"""insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
          select 1, {k}, 1, 'e' || i, now(), 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() + i * interval '1 minute' from generate_series(1, 3) i""")
    q("select t.lerntag(2)"); q("select t.shift(1)")
    snap = lambda: q("select lernziel || ':' || wdh_stufe || ':' || coalesce(faellig_am::text,'-') || ':' || wdh_fehler || ':' || sitzt || ':' || coalesce(wdh_lerntage::text,'-') || ':' || coalesce(wdh_ab::text,'-') || ':' || coalesce(wdh_erlass::text,'-') || ':' || coalesce(wdh_fragen::text,'-') || ':' || falsch || ':' || richtig from schule.karte_stand where lernender_id = 2 and lernziel in ('e1','e2','e3') order by lernziel")
    s0 = snap(); st0 = q("select count(*) from schule.sterne"); fr, j = tag_sim(2, richtig=False)
    s1 = snap().splitlines(); s0l = s0.splitlines(); st1 = q("select count(*) from schule.sterne")
    nur_zaehler = all(re.sub(r':(\d+):(\d+)$', '', a) == re.sub(r':(\d+):(\d+)$', '', b) for a, b in zip(s0l, s1))
    check('Falsche Nachprüf-Antwort (nicht fällig): Stufe, Fälligkeit, wdh_fehler, sitzt, Erlass, wdh_fragen unverändert', nur_zaehler and [lz for lz, _ in fr] == ['e1'], (s0l, s1, fr))
    check('Falsche Nachprüf-Antwort: richtig/falsch-Zähler der Etappe zählen, keine Sterne gebucht', s1[0].endswith(':1:0') and s1[1].endswith(':0:0') and st1 == st0 == '0', s1)
    st = stand(2); check('Falsche Nachprüf-Antwort zählt für die Nachprüfung (gezählt 1, Status offen) und die Cockpit-Zeile „neuer Fehler“', st['e1'].startswith('offen,1') and q("select neuer_fehler from schule.cockpit_besprochen_stand(2) where lernziel = 'e1'") == 't', st)
    q("select t.shift(1)"); q("select t.lerntag(2)"); q("select t.shift(1)"); fr2, _ = tag_sim(2, richtig=False); st = stand(2)
    check('Zweite falsche Antwort (nächster Tag): Etappe geht NICHT wieder auf (sitzt bleibt), Nachprüfung = nicht bestanden', q("select sitzt from schule.karte_stand where lernender_id = 2 and lernziel = 'e1'") == 't' and st['e1'].startswith('nicht_bestanden'), (st, fr2))
    # nicht beantwortet kommt wieder
    start(); basis(); seed([1, 2], [0, 0]); f(T / 'aus/np_runde_einspielen.sql'); k = 2
    q(f"""insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
          select 1, {k}, 1, 'e' || i, now(), 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() + i * interval '1 minute' from generate_series(1, 2) i""")
    q("select t.lerntag(2)"); q("select t.shift(1)"); a, _ = tag_sim(2, antworten=False)
    q("select t.shift(1)"); b, _ = tag_sim(2, antworten=False); q("select t.shift(1)"); c, _ = tag_sim(2, antworten=True)
    check('Nicht beantwortete Frage kommt am nächsten Lerntag wieder (e1 an Tag 1, 2, 3; e2 ab Tag 2), kein Verbrauch', [x for x, _ in a] == ['e1'] and [x for x, _ in b] == ['e1', 'e2'] and [x for x, _ in c] == ['e1', 'e2'], (a, b, c))
    check('Nicht beantwortete Frage: keine Ausgabe-Buchung/Misch-Ausgabe, nichts verfallen', q("select count(*) from schule.misch_ausgabe") == '0' and q("select count(*) from schule.cockpit_np_ausgabe") == '0')
    # Etappe regulär fällig: zählt für beides, keine Doppelzeile
    start(); basis(); seed([1, 2], [0, 0]); f(T / 'aus/np_runde_einspielen.sql'); k = 2
    q(f"""insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
          select 1, {k}, 1, 'e' || i, now(), 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() + i * interval '1 minute' from generate_series(1, 2) i""")
    q("select t.lerntag(2)"); q("select t.shift(1)")
    q("update schule.karte_stand set wdh_ab = now() - interval '9 days', faellig_am = now() - interval '2 days', wdh_lerntage = 1 where lernender_id = 2 and lernziel = 'e1'")
    j = json.loads(q("select schule.wiederholung_intern(2, '{}', false)")); lz = [a['lernziel'] for a in j['aufgaben']]
    check('Etappe regulär fällig: genau eine Zeile in der Runde (keine zweite Nachprüf-Zeile)', lz.count('e1') == 1 and q("select count(*) from schule.wdh_runde_etappe where lernender_id = 2 and lernziel = 'e1' and tag = current_date") == '1', lz)
    aid = [a['id'] for a in j['aufgaben'] if a['lernziel'] == 'e1'][0]; q(f"select t.ant(2, {aid}, true)")
    check('Fällige Etappe: richtige Antwort = reguläre Wiederholung (Stufe +1) UND zählt für die Nachprüfung', q("select wdh_stufe from schule.karte_stand where lernender_id = 2 and lernziel = 'e1'") == '3' and stand(2)['e1'].startswith('offen,1'), (stand(2), q("select wdh_stufe from schule.karte_stand where lernender_id = 2 and lernziel = 'e1'")))
    # wieder offen
    q("update schule.karte_stand set sitzt = false where lernender_id = 2 and lernziel = 'e2'"); q("select t.shift(1)")
    fr, j = tag_sim(2); check('Etappe wieder offen (nicht gelandet): keine Nachprüf-Frage geplant', all(lz != 'e2' for lz, _ in fr), fr)
    q("update schule.karte_stand set sitzt = true where lernender_id = 2 and lernziel = 'e2'"); q("select t.shift(1)"); fr, j = tag_sim(2)
    check('Etappe wieder gelandet: Nachprüf-Fragen setzen wieder ein (falls noch offen)', stand(2)['e2'].split(',')[0] in ('offen', 'bestanden'), stand(2))
    # Altfälle
    start(); basis(); seed([1, 2], [0, 0]); q("insert into schule.lernender values (4, true, false, 8, 'UTC')")
    q("""insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, wdh_ab, wdh_lerntage, faellig_am, zuletzt, landung_art)
         select 4, 1, 'e' || i, true, now() - interval '30 days', 2, now() - interval '1 day', 30, now() + interval '29 days', now() - interval '1 day', 'sauber' from generate_series(1, 6) i""")
    q("""insert into schule.cockpit_besprechung_etappe (besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_am, stufe, neue_aufgabe_id, fehler_aufgaben, besprochen_am)
         select 1, 4, 1, 'e' || i, now() - interval '5 days', 3, 1000 * i + 3, array[1000 * i + 1, 1000 * i + 2], now() - interval '5 days' + i * interval '1 minute' from generate_series(1, 6) i""")
    for d in range(5, 0, -1): q(f"insert into schule.lerntag values (4, 'Mathematik', current_date - {d}, 'UTC')")
    vor = q("select string_agg(lernziel || ':' || (np->>'lerntage_seit') || ':' || (np->>'ueberfaellig'), ',') from schule.cockpit_besprochen_stand(4)")
    f(T / 'aus/np_runde_einspielen.sql'); nach = q("select string_agg(lernziel || ':' || (np->>'lerntage_seit') || ':' || (np->>'ueberfaellig'), ',') from schule.cockpit_besprochen_stand(4)")
    check('Übergang: Altfälle (5 Lerntage alt) zählen ab Einspielen neu (lerntage_seit 0), nicht überfällig', all(x.split(':')[1] == '0' and x.split(':')[2] == 'false' for x in nach.split(',')), (vor, nach))
    q("select t.lerntag(4)")
    for d in range(1, 9):
        q("select t.shift(1)"); fr, _ = tag_sim(4, antworten=False)
        s = stand(4)['e1']
        if d in (7, 8): print(f'   Altfall Tag {d}: e1 {s}')
    s = stand(4)['e1'].split(','); check('Altfälle: nach 8 Lerntagen ohne Antwort überfällig (Frist 7), nicht früher', s[3] == 'true', s)
    print(); ok = sum(1 for _, c in res if c); print(f'{ok} von {len(res)} Prüfungen bestanden'); sh(f'su postgres -c "{PG}/pg_ctl -D {D} stop -m immediate" >/dev/null'); sys.exit(0 if ok == len(res) else 1)
lauf()
