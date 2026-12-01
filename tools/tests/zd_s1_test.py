"""Test für ZD-S1 „Zieldatum je Kind“: tools/tests/zd_s1_einspielen.py, Migration 20261213_zd_s1_zieldatum.sql, Pakete tools/tests/aus/zd_s1_*.sql.

Teil 1 (immer): Pakete auf dem Stand, Migration = Einspiel-Datei, eine do-Anweisung, kein DROP/DELETE/BEGIN/COMMIT, md5-Lese-Datei nur SELECT.
Teil 2 (nur mit lokalem Postgres; NACHBAU, NICHT die echte Datenbank, erfundene Daten: Kind 1 … Testkind):
  Nachbau von SJ-S3 (sj_s3_test) + SJ-S3-Paket eingespielt, dazu Pausen, Lerntage, Landungen, Konto/Übersicht als Stubs mit den echten Ankern.
  Abbruch ohne SJ-S3; Probelauf (execute und direkt) rollt alles zurück; Einspielen; zweiter Lauf ändert nichts; Probelauf danach;
  Rechte (Kind kann nicht schreiben, Eltern/Lehrer schon, Prüfungen der Eingaben); Rechenregeln unabhängig in Python nachgerechnet
  (Bedingungen, offene Etappen mit Überschneidung, Tempo beider Arten, Kalender mit Pausen, Lage, nötig je Lerntag); Cache; Laufzeit.
Aufruf: python3 -I tools/tests/zd_s1_test.py   (endet mit OK)
"""
import datetime as dt
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import os
import re
import subprocess
import sys
import time
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import zd_s1_einspielen as E  # noqa: E402
import sj_s3_test as SJT  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/tests/zd_s1_einspielen.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'zd_s1_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'zd_s1_einspielen.sql').read_text(encoding='utf-8')
    assert E.MIGRATION.read_text(encoding='utf-8') == einsp
    assert 'PROBELAUF bestanden' in probe and 'PROBELAUF' not in einsp and 'ZD-S1 eingespielt' in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code)
        code2 = code.replace('after insert or update or delete or truncate on', 'after (Trigger-Ereignisse) on')   # Trigger-Ereignisliste, keine Anweisung
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code2), 'kein DROP/DELETE'
        assert code.strip().startswith('do $zd1$') and code.strip().endswith('end $zd1$;')
        assert "perform set_config('lock_timeout', '3s', true)" in code
    code = '\n'.join(z for z in (AUS / 'zd_s1_md5_lesen.sql').read_text(encoding='utf-8').split('\n') if not z.lstrip().startswith('--'))
    assert code.strip().startswith('select') and not re.search(r'(?i)\b(insert|update|delete|drop|create|alter|perform)\b', code)
    alles = einsp + probe + (WURZEL / 'tools/tests/zd_s1_einspielen.py').read_text(encoding='utf-8')
    assert not re.search(r'(?i)(eyJ[a-z0-9]{20}|sk-[a-z0-9]{20}|service_role)', alles)
    print('Teil 1 bestanden: Pakete auf dem Stand, eine do-Anweisung, kein DROP/DELETE, md5-Lese-Datei nur SELECT')
    return probe, einsp


HEUTE = "(now() at time zone 'Europe/Berlin')::date"

EXTRA = """
alter table schule.karte_stand add column landung_art text, add column landung jsonb;
create table schule.pause (id bigint generated always as identity primary key, lernender_id bigint not null, von date not null, bis date not null,
  grund text, wer text not null default 'test', am timestamptz not null default now(), geaendert_am timestamptz, geloescht_am timestamptz);
create function schule.kind_heute(p_l bigint) returns date language sql stable set search_path to ''
as $$ select (now() at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = p_l), 'UTC'))::date $$;
-- Anmeldung (Nachbau): 'leiter' = Eltern/Lehrer, 'kind:<id>' = Kind
create function schule.wer_tn(p_schluessel text) returns bigint language sql stable as $$ select 7::bigint $$;
create function schule.ist_leiter(p_schluessel text) returns boolean language sql stable as $$ select p_schluessel = 'leiter' $$;
create function schule.sieht(p_schluessel text, p_l bigint) returns boolean language sql stable as $$ select p_schluessel = 'leiter' or p_schluessel = 'kind:' || p_l $$;
create function schule.zugriff(p_schluessel text, p_l bigint) returns bigint language plpgsql as $$
begin if schule.sieht(p_schluessel, p_l) then return 7; end if; raise exception 'Kein Zugriff auf diesen Lernenden' using errcode = 'P0001'; end $$;
create function schule.konto_wd(p_l bigint) returns jsonb language sql stable as $$ select jsonb_build_object('karten', (select count(*) from schule.karte_stand k where k.lernender_id = p_l)) $$;
create function schule.expedition_stand(p_l bigint) returns jsonb language sql stable as $$ select jsonb_build_object('n', p_l) $$;
create schema api;
-- Konto/Übersicht als Stubs mit denselben Ankern wie die echten Funktionen (SJ-S); stable = schwerster Fall für das Ablegen im Cache
create function api.schule_konto(p_schluessel text, p_daten jsonb) returns jsonb language plpgsql stable security definer set search_path to ''
as $function$
declare v_l bigint := (p_daten->>'lernender_id')::bigint;
begin
  perform schule.zugriff(p_schluessel, v_l);
  return jsonb_build_object('ok', true, 'konto', schule.konto_wd(v_l), 'schuljahr_stand', schule.schuljahr_stand(v_l), /* SJ-S */ 'heute', schule.kind_heute(v_l));
end $function$;
create function api.schule_uebersicht(p_schluessel text, p_daten jsonb) returns jsonb language plpgsql stable security definer set search_path to ''
as $function$
declare v_tn bigint; v_leiter boolean; v_l jsonb;
begin
  v_tn := schule.wer_tn(p_schluessel);
  v_leiter := schule.ist_leiter(p_schluessel);
  select coalesce(jsonb_agg(jsonb_build_object('id', l.id, 'klasse', l.klasse,
           'expeditionen_stand', schule.expedition_stand(l.id), /* EX-S */ 'schuljahr_stand', schule.schuljahr_stand(l.id), /* SJ-S */ 'ende', true) order by l.id), '[]'::jsonb)
    into v_l from schule.lernender l where schule.sieht(p_schluessel, l.id);
  return jsonb_build_object('ok', true, 'leitung', v_leiter, 'lernende', v_l);
end $function$;
"""


def landungen():
    """Lerntage und eigene Landungen (erfunden): sitzende Karten bekommen landung_art und landung.am = sitzt_am auf Lerntagen der letzten Wochen."""
    return f"""
update schule.karte_stand set sitzt_am = date_trunc('day', now()) - ((abs(hashtext(einheit_id || lernziel)) % 40) || ' days')::interval + interval '10 hours'
 where sitzt;
update schule.karte_stand set landung_art = 'sauber', landung = jsonb_build_object('am', sitzt_am) where sitzt and abs(hashtext(lernziel)) % 5 <> 0;
update schule.karte_stand set gesetzt_am = sitzt_am where sitzt and abs(hashtext(lernziel)) % 11 = 0;
insert into schule.lerntag (lernender_id, fach, datum, zeitzone)
  select distinct k.lernender_id, 'Mathematik', (k.sitzt_am at time zone 'Europe/Berlin')::date, 'Europe/Berlin' from schule.karte_stand k where k.sitzt and k.lernender_id <> 6;
insert into schule.lerntag (lernender_id, fach, datum, zeitzone)   -- Lerntage ohne Landung
  select l.id, 'Mathematik', {HEUTE} - d, 'Europe/Berlin' from schule.lernender l, generate_series(1, 30, 4) d
   where l.id <> 6 and not exists (select 1 from schule.lerntag x where x.lernender_id = l.id and x.datum = {HEUTE} - d);
-- Kind 6: nur zwei Lerntage
insert into schule.lerntag values (6, 'Mathematik', {HEUTE} - 1, 'Europe/Berlin'), (6, 'Mathematik', {HEUTE} - 2, 'Europe/Berlin');
insert into schule.pause (lernender_id, von, bis) values (1, {HEUTE} + 10, {HEUTE} + 20), (1, {HEUTE} - 12, {HEUTE} - 9), (2, {HEUTE} + 3, {HEUTE} + 4);
insert into schule.pause (lernender_id, von, bis, geloescht_am) values (1, {HEUTE} + 30, {HEUTE} + 60, now());
analyze;
"""


def text(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def j(pg, sql):
    return json.loads(text(pg, sql).split('\n')[-1])


def nachbau(pg, mit_sj=True):
    pg.sql(SJT.nachbau_schema())
    pg.sql(SJT.daten())
    if mit_sj:
        pg.paket((AUS / 'sj_s3_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql(EXTRA)
    pg.sql(landungen())


FN = list(E.KOERPER) + [E.KO, E.UE]


def katalog(pg):
    return text(pg, ' union all '.join(f"select coalesce((select md5(prosrc) || '|' || coalesce(proacl::text, '') from pg_proc where oid = to_regprocedure('{f}')), 'fehlt')"
                                       for f in FN) + " union all select coalesce(to_regclass('schule.ziel')::text, 'fehlt');")


def setzen(pg, schl, daten, fehler=None):
    return pg.sql(f"select api.schule_ziel_setzen('{schl}', {E.sq(json.dumps(daten))}::jsonb);", fehler)


# ---------- unabhängige Nachrechnung (Python) ----------
def nachrechnen(pg, l):
    z = j(pg, f"select to_jsonb(z) from schule.ziel z where lernender_id = {l} and status <> 'abgeloest';")
    heute = dt.date.fromisoformat(text(pg, f'select schule.kind_heute({l});'))
    zeilen = text(pg, f"select schulart, klasse, thema_id, etappen, gelandet from schule.schuljahr_fluege_alle({l}, false) where mit_einheit and pflicht;")
    x = [(a, int(b), int(c), int(d), int(e)) for a, b, c, d, e in (r.split('|') for r in zeilen.split('\n') if r)]
    offen_t = {t: max(0, e - g) for _, _, t, e, g in x}
    bed = []
    for b in z['bedingungen']:
        rows = [r for r in x if r[0] == b['schulart'] and r[1] == b['klasse']]
        e = sum(r[3] for r in rows); g = sum(r[4] for r in rows)
        ziel = math.ceil(b['prozent'] * e / 100)
        bed.append({'sa': b['schulart'], 'kl': b['klasse'], 'soll': b['prozent'], 'e': e, 'g': g, 'fehlt': max(0, ziel - g),
                    'themen': {r[2] for r in rows}, 'ist': round(100 * g / e) if e else None})
    U = set().union(*[b['themen'] for b in bed if b['soll'] == 100 and b['fehlt'] > 0]) if bed else set()
    voll = sum(offen_t[t] for t in U)
    teil_b = [b for b in bed if b['soll'] < 100 and b['fehlt'] > 0]
    r = sum(max(0, b['fehlt'] - sum(offen_t[t] for t in b['themen'] & U)) for b in teil_b)
    rest = sum(offen_t[t] for t in set().union(*[b['themen'] for b in teil_b]) - U) if teil_b else 0
    offen = voll + min(r, rest)
    pausen = [(dt.date.fromisoformat(a), dt.date.fromisoformat(b)) for a, b in
              (q.split('|') for q in text(pg, f"select von, bis from schule.pause where lernender_id = {l} and geloescht_am is null;").split('\n') if q)]
    frei = lambda d: not any(a <= d <= b for a, b in pausen)  # noqa: E731
    n7 = Decimal(z['lerntage_woche']) / 7
    r1 = lambda x: float(Decimal(x).quantize(Decimal('0.1'), ROUND_HALF_UP))  # noqa: E731
    zd = dt.date.fromisoformat(z['zieldatum'])
    nfrei = sum(1 for i in range((zd - heute).days + 1) if frei(heute + dt.timedelta(i)))
    verbl = r1(nfrei * n7)
    lt = sorted({dt.date.fromisoformat(d) for d in text(pg, f"select datum from schule.lerntag where lernender_id = {l} and datum <= '{heute}';").split('\n') if d})
    land = [dt.date.fromisoformat(d) for d in text(pg, f"""select (sitzt_am at time zone 'Europe/Berlin')::date from schule.karte_stand
        where lernender_id = {l} and sitzt and gesetzt_am is null and landung_art is not null and (landung->>'am')::timestamptz = sitzt_am;""").split('\n') if d]
    erg = {}
    for art in ('lerntag', 'woche'):
        if art == 'lerntag':
            fenster = lt[-z['tempo_lerntage']:]
            je_lt = sum(1 for d in land if d in fenster) / len(fenster) if fenster else None
            n_land = sum(1 for d in land if d in fenster)
        else:
            von = heute - dt.timedelta(7 * z['tempo_wochen'] - 1)
            tage = [von + dt.timedelta(i) for i in range(7 * z['tempo_wochen'])]
            ohne = [d for d in tage if frei(d)]
            fenster = [d for d in lt if von <= d <= heute and frei(d)]
            n_land = sum(1 for d in land if d in fenster)
            je_wo = n_land / (len(ohne) / 7) if ohne else None
        prog = None
        jemals = bool(lt) or text(pg, f"select exists (select 1 from schule.lerntag where lernender_id = {l});") == 't'
        ohne_tempo = offen > 0 and jemals and (len(fenster) < z['mindest_lerntage'] or n_land == 0)
        erreicht = offen == 0 or z['status'] == 'erreicht'
        ohne_tempo = ohne_tempo and nfrei > 0
        if not erreicht and nfrei > 0 and jemals and len(fenster) >= z['mindest_lerntage'] and n_land > 0:
            wo = Decimal(n_land) / len(fenster) * z['lerntage_woche'] if art == 'lerntag' else Decimal(n_land) / (Decimal(len(ohne)) / 7)
            n = math.ceil(Decimal(offen) / (wo / 7))
            d = heute; k = 0
            while d <= heute + dt.timedelta(1500):
                if frei(d):
                    k += 1
                    if k == n: prog = d; break
                d += dt.timedelta(1)
        if erreicht: lage = 'geschafft'
        elif nfrei == 0: lage = 'hinterher'
        elif prog is None: lage = 'hinterher' if ohne_tempo else 'keine_prognose'
        else:
            a = (prog - zd).days
            lage = 'schneller' if a < -z['schwelle_tage'] else 'hinterher' if a > z['schwelle_tage'] else 'im_plan'
        erg[art] = {'prognose': prog.isoformat() if prog else None, 'lage': lage, 'landungen': n_land}
    erreicht = offen == 0 or z['status'] == 'erreicht'
    return {'offen': offen, 'bed': bed, 'verbl': verbl, 'noetig': r1(offen / (nfrei * n7)) if offen and nfrei and not erreicht else None, 'prognosen': erg}


def pruefen_gegen(pg, l):
    z = j(pg, f"select schule.ziel_pflegen({l});")                     # frisch rechnen (der Abruf liefert nur den gepflegten Stand)
    n = nachrechnen(pg, l)
    assert z['offene_etappen'] == n['offen'], (l, z['offene_etappen'], n['offen'])
    for a, b in zip(z['bedingungen'], n['bed']):
        assert (a['schulart'], a['klasse'], a['etappen_gesamt'], a['etappen_gelandet'], a['etappen_fehlen'], a['ist_prozent']) == \
               (b['sa'], b['kl'], b['e'], b['g'], b['fehlt'], b['ist']), (l, a, b)
        assert a['erfuellt'] == (b['fehlt'] == 0) and a['ohne_pflicht'] == (b['e'] == 0)
    assert float(z['verbleibende_lerntage']) == n['verbl'], (l, z['verbleibende_lerntage'], n['verbl'])
    assert (None if z['noetig_je_lerntag'] is None else float(z['noetig_je_lerntag'])) == n['noetig'], (l, z['noetig_je_lerntag'], n['noetig'])
    for art in ('lerntag', 'woche'):
        p = z['prognosen'][art]
        assert p['prognose_datum'] == n['prognosen'][art]['prognose'] and p['lage'] == n['prognosen'][art]['lage'], (l, art, p, n['prognosen'][art])
        if p['lage'] in ('geschafft',) or p['grund'] == 'keine_lerntage_mehr': assert p['prognose_datum'] is None and p['tage_abstand'] is None
        assert p['tempo']['landungen'] == n['prognosen'][art]['landungen']
    assert z['lage'] == z['prognosen'][z['tempo_art']]['lage']
    # Ist-Prozent = schuljahr_stand.schularten
    s = j(pg, f"select schule.schuljahr_stand({l});")
    for b in z['bedingungen']:
        k = next(k for k in s['schularten'][b['schulart']]['klassen'] if k['klasse'] == b['klasse'])
        assert k['prozent'] == b['ist_prozent'] and k['etappen']['gesamt'] == b['etappen_gesamt']
    return z


def regeln(pg):
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(1);'))
    # Kind 1 (Beispiel des Nutzers): Klasse 5 je 100 % Gym und RS, Klasse 6 je 50 %
    setzen(pg, 'leiter', {'lernender_id': 1, 'tempo_art': 'lerntag', 'zieldatum': (h + dt.timedelta(60)).isoformat(), 'bedingungen': [
        {'schulart': 'gym_by', 'klasse': 5, 'prozent': 100}, {'schulart': 'rs_by', 'klasse': 5, 'prozent': 100},
        {'schulart': 'gym_by', 'klasse': 6, 'prozent': 50}, {'schulart': 'rs_by', 'klasse': 6, 'prozent': 50}]})
    # Kind 2: Klassen 5–8 je 100 % in allen Schularten (IB ab Klasse 6), Tempo je Woche
    setzen(pg, 'leiter', {'lernender_id': 2, 'zieldatum': (h + dt.timedelta(200)).isoformat(), 'tempo_art': 'woche', 'bedingungen':
        [{'schulart': sa, 'klasse': k, 'prozent': 100} for sa in ('gym_by', 'rs_by', 'ib_myp') for k in range(5, 9) if not (sa == 'ib_myp' and k == 5)]})
    # Testkind (RS Zweig II/III): Teilziele mit Überschneidung, 6 Lerntage je Woche
    setzen(pg, 'leiter', {'lernender_id': 3, 'zieldatum': (h + dt.timedelta(30)).isoformat(), 'lerntage_woche': 6, 'bedingungen': [
        {'schulart': 'rs_by', 'klasse': 7, 'prozent': 60}, {'schulart': 'gym_by', 'klasse': 7, 'prozent': 80}, {'schulart': 'ib_myp', 'klasse': 7, 'prozent': 30}]})
    # Kind 4 (IB): Zieldatum gestern -> keine Lerntage mehr -> hinterher
    setzen(pg, 'leiter', {'lernender_id': 4, 'zieldatum': (h + dt.timedelta(1)).isoformat(), 'bedingungen': [{'schulart': 'ib_myp', 'klasse': 9, 'prozent': 100}]})
    pg.sql(f"update schule.ziel set zieldatum = '{h - dt.timedelta(1)}', geaendert_am = now() where lernender_id = 4 and status <> 'abgeloest';")   # abgelaufen
    # Kind 6: zu wenige Lerntage -> keine Prognose
    setzen(pg, 'leiter', {'lernender_id': 6, 'zieldatum': (h + dt.timedelta(90)).isoformat(), 'bedingungen': [{'schulart': 'rs_by', 'klasse': 9, 'prozent': 100}]})
    lagen = {}
    for l in (1, 2, 3, 4, 6):
        z = pruefen_gegen(pg, l)
        lagen[l] = (z['lage'], z['offene_etappen'], z['prognose_datum'], z['noetig_je_lerntag'], z['tempo'])
    z4 = j(pg, 'select schule.ziel_pflegen(4)')
    assert z4['lage'] == 'hinterher' and z4['grund'] == 'keine_lerntage_mehr' and z4['prognose_datum'] is None
    assert all(z4['prognosen'][a]['grund'] == 'keine_lerntage_mehr' and z4['prognosen'][a]['prognose_datum'] is None for a in ('lerntag', 'woche'))
    assert j(pg, 'select schule.ziel_pflegen(4)')['noetig_je_lerntag'] is None
    # Kind 6: schon gelernt, aber zu wenige Lerntage -> hinterher ohne Prognose-Datum (Entscheidung 4)
    assert lagen[6][0] == 'hinterher' and j(pg, 'select schule.ziel_pflegen(6)')['grund'] == 'zu_wenig_lerntage' and lagen[6][2] is None
    # ganz neues Kind ohne Lerntag: keine Prognose
    pg.sql("insert into schule.lernender (id, schulart, klasse) values (7, 'rs_by', 6);")
    setzen(pg, 'leiter', {'lernender_id': 7, 'zieldatum': (h + dt.timedelta(90)).isoformat(), 'bedingungen': [{'schulart': 'rs_by', 'klasse': 6, 'prozent': 100}]})
    z7 = pruefen_gegen(pg, 7)
    assert z7['lage'] == 'keine_prognose' and z7['grund'] == 'noch_kein_lerntag' and z7['tempo_art'] == 'woche' and z7['wieder_offen'] == 0
    z1 = j(pg, 'select schule.ziel_pflegen(1)')
    assert z1['status'] == 'aktiv' and z1['offene_etappen_teile']['voll'] + z1['offene_etappen_teile']['teilweise'] == z1['offene_etappen']
    # Bedingung erfüllt -> geschafft; Ziel ohne Pflicht-Etappen (Klasse ohne Flüge) gilt als erfüllt
    setzen(pg, 'leiter', {'lernender_id': 5, 'titel': 'Klasse 5 anfangen', 'zieldatum': (h + dt.timedelta(10)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 1}]})
    z5 = pruefen_gegen(pg, 5)
    assert z5['bedingungen'][0]['etappen_gelandet'] > 0, 'Nachbau: Kind 5 soll Klasse 5 begonnen haben'
    if True:
        assert z5['lage'] == 'geschafft' and z5['geschafft_am'] == h.isoformat() and z5['alle_erfuellt'] and z5['status'] == 'erreicht' and z5['erreicht_gesichert']
        assert text(pg, "select status, erreicht_am from schule.ziel where lernender_id = 5 and status <> 'abgeloest';") == f'erreicht|{h}'
        # erreicht bleibt „geschafft“, auch wenn danach Etappen wieder offen sind; Ändern geht nicht mehr, nur ein neues Ziel
        pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 5;")
        z5b = j(pg, 'select schule.ziel_pflegen(5)')
        assert z5b['lage'] == 'geschafft' and z5b['geschafft_am'] == h.isoformat() and z5b['offene_etappen'] > 0 and z5b['prognose_datum'] is None
        assert all(z5b['prognosen'][a]['prognose_datum'] is None for a in ('lerntag', 'woche')) and z5b['noetig_je_lerntag'] is None
        assert z5b['wieder_offen'] == z5b['offene_etappen'] > 0                                       # Lehrer-Feld: wieder offen
        k5 = j(pg, "select api.schule_konto('kind:5', '{\"lernender_id\": 5}');")['ziel']
        assert k5['lage'] == 'geschafft' and 'wieder_offen' not in k5 and 'prognosen' not in k5     # Kind-Feld: bleibt geschafft
        setzen(pg, 'leiter', {'lernender_id': 5, 'ziel_id': z5['ziel_id'], 'zieldatum': h.isoformat()}, 'schon erreicht')
        pg.sql("select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({'lernender_id': 5, 'ziel_id': z5['ziel_id'], 'zieldatum': h.isoformat()})) + "::jsonb);", 'schon erreicht')
        # Ablegen eines ERREICHTEN Ziels ohne neues: Anzeige sofort weg, Verlauf bleibt
        pg.sql("select api.schule_ziel_abloesen('leiter', '{\"lernender_id\": 5}');")
        assert j(pg, "select api.schule_konto('kind:5', '{\"lernender_id\": 5}');")['ziel'] is None
        assert next(x for x in j(pg, "select api.schule_uebersicht('leiter', '{}');")['lernende'] if x['id'] == 5)['ziel'] is None
        v5 = j(pg, "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 5}');")['verlauf'][0]
        assert v5['status'] == 'abgeloest' and v5['erreicht_am'] == h.isoformat() and v5['abgeloest_am']
        r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 5, 'titel': 'Nächstes Ziel', 'zieldatum': (h + dt.timedelta(50)).isoformat(),
                  'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]})) + "::jsonb);")
        assert r['abgeloest'] is None and r['ziel']['status'] == 'aktiv' and r['ziel']['titel'] == 'Nächstes Ziel'
        assert text(pg, f"select status, erreicht_am from schule.ziel where id = {z5['ziel_id']};") == f'abgeloest|{h}'
    # Lage-Schwelle: Zieldatum = Prognose ± 5 -> im_plan; ± 6 -> schneller/hinterher (Standard 5)
    p = j(pg, 'select schule.ziel_pflegen(1)')['prognosen']['lerntag']['prognose_datum']
    if p:
        pd = dt.date.fromisoformat(p)
        for verschub, erwartet in ((0, 'im_plan'), (5, 'im_plan'), (-5, 'im_plan'), (6, 'schneller'), (-6, 'hinterher')):
            if pd + dt.timedelta(verschub) < h: continue
            setzen(pg, 'leiter', {'lernender_id': 1, 'ziel_id': z1['ziel_id'], 'zieldatum': (pd + dt.timedelta(verschub)).isoformat()})
            z = j(pg, 'select schule.ziel_pflegen(1)')
            if float(z['verbleibende_lerntage']) > 0:
                assert z['lage'] == erwartet, (verschub, z['lage'], z['tage_abstand'])
    # Pause wirkt: neue Pause in der Prognose-Zeit verschiebt die Prognose (lerntag) nach hinten
    vor = j(pg, 'select schule.ziel_pflegen(2)')['prognosen']['lerntag']['prognose_datum']
    if vor:
        pg.sql(f"insert into schule.pause (lernender_id, von, bis) values (2, '{h}', '{dt.date.fromisoformat(vor)}');")
        nach = j(pg, 'select schule.ziel_pflegen(2)')['prognosen']['lerntag']['prognose_datum']
        assert nach is None or nach > vor, (vor, nach)
        pruefen_gegen(pg, 2)
    print('Regeln bestanden (unabhängig nachgerechnet):', {l: v[:2] for l, v in lagen.items()})
    return lagen


def rechte(pg):
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(1);'))
    gut = {'lernender_id': 1, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 100}]}
    setzen(pg, 'kind:1', gut, 'Nur Eltern oder Lehrer')
    pg.sql("select api.schule_ziel_lesen('kind:1', '{\"lernender_id\": 1}');", 'Nur Eltern oder Lehrer')
    for falsch, meldung in (({'bedingungen': [{'schulart': 'xx', 'klasse': 5, 'prozent': 100}]}, 'Unbekannte Schulart'),
                            ({'bedingungen': [{'schulart': 'ib_myp', 'klasse': 5, 'prozent': 100}]}, 'gibt es in ib_myp nicht'),
                            ({'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 0}]}, 'prozent muss'),
                            ({'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 100}] * 2}, 'doppelt'),
                            ({'bedingungen': []}, 'bedingungen'), ({'zieldatum': 'morgen'}, 'kein Datum'),
                            ({'tempo_art': 'monat'}, 'tempo_art'), ({'lerntage_woche': 0}, 'lerntage_woche'), ({'lerntage_woche': 8}, 'lerntage_woche'), ({'schwelle_tage': 99}, 'schwelle_tage'),
                            ({'lernender_id': 999}, 'Kind nicht gefunden'), ({'ziel_id': 99999}, 'nicht das aktuelle Ziel'), ({'titel': 'x' * 81}, 'titel'),
                            ({'zieldatum': 'infinity'}, 'kein Datum'), ({'zieldatum': (h - dt.timedelta(1)).isoformat()}, 'zwischen heute und 5 Jahren'),
                            ({'zieldatum': (h + dt.timedelta(5 * 366 + 2)).isoformat()}, 'zwischen heute und 5 Jahren'), ({'zieldatum': '2027-02-30'}, 'kein Datum')):
        setzen(pg, 'leiter', {**gut, **falsch}, meldung)
    r = j(pg, "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 1}');")
    assert r['verlauf'][0]['status'] == 'aktiv' and r['verlauf'][0]['schwelle_tage'] == 5 and r['verlauf'][0]['lerntage_woche'] == 5
    assert r['standard']['tempo_wochen'] == 4 and r['standard']['lerntage_woche'] == 5 and r['standard']['tempo_art'] == 'woche' and len(r['pausen']) == 2 and r['ziel']['ziel_id'] == r['verlauf'][0]['ziel_id']
    assert [v['status'] for v in r['verlauf'][1:]] == ['abgeloest'] * (len(r['verlauf']) - 1)   # Ändern via ziel_id legt nichts Neues an
    assert text(pg, "select count(*) from schule.ziel where status <> 'abgeloest' group by lernender_id having count(*) > 1;") == ''
    pg.sql("insert into schule.ziel (lernender_id, zieldatum, bedingungen, wer) values (1, current_date, '[{}]', 'x');", 'ziel_ein_aktuelles')
    # Konto (Kind): nur die eingestellte Prognose; Übersicht (Lehrer): beide
    k = j(pg, "select api.schule_konto('kind:2', '{\"lernender_id\": 2}');")
    assert 'prognosen' not in k['ziel'] and 'wieder_offen' not in k['ziel'] and k['ziel']['tempo_art'] == 'woche' and k['ziel']['tempo']['von']
    u = j(pg, "select api.schule_uebersicht('leiter', '{}');")
    z2 = next(x for x in u['lernende'] if x['id'] == 2)['ziel']
    assert set(z2['prognosen']) == {'lerntag', 'woche'}
    assert next(x for x in u['lernende'] if x['id'] == 7 - 1)['ziel'] is not None
    # Vorschau: gleiche Eingabe -> gleiches Ergebnis wie Speichern, schreibt nichts
    vor = text(pg, "select count(*), coalesce(max(xmin::text), '') from schule.ziel; ") + text(pg, "select md5(string_agg(c::text, ';' order by c.lernender_id)) from schule.ziel_cache c;")
    neu = {'lernender_id': 3, 'titel': 'Vorschau', 'zieldatum': (h + dt.timedelta(70)).isoformat(), 'lerntage_woche': 4, 'tempo_art': 'woche',
           'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}, {'schulart': 'rs_by', 'klasse': 7, 'prozent': 40}]}
    pg.sql("select api.schule_ziel_vorschau('kind:3', " + E.sq(json.dumps(neu)) + "::jsonb);", 'Nur Eltern oder Lehrer')
    v = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps(neu)) + "::jsonb);")['ziel']
    assert text(pg, "select count(*), coalesce(max(xmin::text), '') from schule.ziel; ") + text(pg, "select md5(string_agg(c::text, ';' order by c.lernender_id)) from schule.ziel_cache c;") == vor
    gespeichert = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps(neu)) + "::jsonb);")['ziel']
    ohne = lambda x: {k: w for k, w in x.items() if k not in ('gerechnet_am', 'ziel_id', 'erreicht_gesichert')}  # noqa: E731
    assert ohne(v) == ohne(gespeichert), [k for k in v if v.get(k) != gespeichert.get(k)]
    assert v['noetig_je_lerntag'] is None or float(v['noetig_je_lerntag']) > 0
    aend = {'lernender_id': 3, 'ziel_id': gespeichert['ziel_id'], 'zieldatum': (h + dt.timedelta(20)).isoformat()}
    v2 = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps(aend)) + "::jsonb);")['ziel']
    g2 = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps(aend)) + "::jsonb);")['ziel']
    assert ohne(v2) == ohne(g2) and v2['ziel_id'] == g2['ziel_id']
    pruefen_gegen(pg, 3)
    # Vorschau mit eigener Pausenliste: lange Pause bis zum Zieldatum -> weniger verbleibende Lerntage
    v3 = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({**aend, 'pausen': [{'von': h.isoformat(), 'bis': (h + dt.timedelta(10)).isoformat()}]})) + "::jsonb);")['ziel']
    assert float(v3['verbleibende_lerntage']) < float(g2['verbleibende_lerntage']) or float(g2['verbleibende_lerntage']) == 0
    pg.sql("select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({**aend, 'pausen': [{'von': 'x'}]})) + "::jsonb);", 'pausen')
    # nur Pausentage bis zum Ziel: hinterher, keine_lerntage_mehr, kein Datum (beide Tempo-Arten)
    v4 = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({**aend, 'pausen': [{'von': h.isoformat(), 'bis': aend['zieldatum']}]})) + "::jsonb);")['ziel']
    assert v4['lage'] == 'hinterher' and v4['grund'] == 'keine_lerntage_mehr' and v4['noetig_je_lerntag'] is None and float(v4['verbleibende_lerntage']) == 0
    assert all(v4['prognosen'][a]['prognose_datum'] is None and v4['prognosen'][a]['grund'] == 'keine_lerntage_mehr' for a in ('lerntag', 'woche'))
    # neues, schon erfülltes Ziel: Vorschau und Speichern melden beide erreicht
    leicht = {'lernender_id': 1, 'zieldatum': (h + dt.timedelta(9)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 1}]}
    vl = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps(leicht)) + "::jsonb);")['ziel']
    assert vl['status'] == 'erreicht' and vl['lage'] == 'geschafft' and not vl['erreicht_gesichert']
    # Kind-Sicht der Übersicht: nur eigenes Kind, ohne Lehrer-Felder
    uk = j(pg, "select api.schule_uebersicht('kind:2', '{}');")
    assert [x['id'] for x in uk['lernende']] == [2] and uk['lernende'][0]['ziel'] and 'prognosen' not in uk['lernende'][0]['ziel'] and 'wieder_offen' not in uk['lernende'][0]['ziel']
    # Pflegen: Kind für sich ja, für ein anderes Kind nein
    assert 'prognosen' not in j(pg, "select api.schule_ziel_pflegen('kind:2', '{\"lernender_id\": 2}');")['ziel']
    pg.sql("select api.schule_ziel_pflegen('kind:2', '{\"lernender_id\": 3}');", 'Kein Zugriff')
    # Ablösen ohne neues Ziel: Feld null, Datensatz bleibt im Verlauf
    pg.sql("select api.schule_ziel_abloesen('kind:6', '{\"lernender_id\": 6}');", 'Nur Eltern oder Lehrer')
    pg.sql("select api.schule_ziel_abloesen('leiter', '{\"lernender_id\": 6}');")
    assert text(pg, "select schule.ziel_abruf(6) is null, (select string_agg(status, ',') from schule.ziel where lernender_id = 6);") == 't|abgeloest'
    k = j(pg, "select api.schule_konto('kind:6', '{\"lernender_id\": 6}');")
    assert k['ziel'] is None
    print('Rechte und Eingaben bestanden: Vorschau = Speichern (neu, Änderung, schon erfüllt), erreichtes Ziel auch in der Vorschau nicht änderbar, nur Pausen -> keine_lerntage_mehr, Übersicht Kind-Sicht, Pflegen nur für sich; Kind kann nicht schreiben/lesen/ablösen/Vorschau, 17 fehlerhafte Eingaben abgewiesen, ein aktuelles Ziel je Kind (Index), Verlauf, Konto nur eingestellte Prognose, Übersicht beide, Ablösen')


def zeitpunkt(pg):
    """Gegenprüfung 1324 (1): Rechenzeitpunkt nach der Sperre (clock_timestamp), Ortsdatum daraus, stand_heute abgeleitet."""
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(3);'))
    setzen(pg, 'leiter', {'lernender_id': 3, 'zieldatum': (h + dt.timedelta(50)).isoformat(), 'bedingungen': [{'schulart': 'rs_by', 'klasse': 7, 'prozent': 100}]})
    # umgekehrte Reihenfolge: T1 beginnt zuerst, pflegt aber nach T2 -> T1 legt mit späterem Zeitpunkt ab
    f = Path(pg.dir) / 't1.sql'
    f.write_text("begin;\nselect now();\nselect pg_sleep(2);\nselect schule.ziel_pflegen(3)->>'gerechnet_am';\nselect now()::text;\ncommit;\n", encoding='utf-8'); os.chmod(f, 0o644)
    t1 = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-t', '-A', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    time.sleep(0.7)
    g2 = j(pg, 'select schule.ziel_pflegen(3);')['gerechnet_am']
    out, err = t1.communicate(timeout=30)
    assert t1.returncode == 0, err
    zeilen = [z for z in out.split('\n') if z.strip()]
    t1_start, g1 = zeilen[0], zeilen[1]
    ts = lambda x: dt.datetime.fromisoformat(x.replace(' ', 'T').replace('+00', '+00:00') if x.endswith('+00') else x)  # noqa: E731
    assert ts(g1) > ts(g2) > ts(t1_start), (t1_start, g2, g1)
    assert ts(j(pg, 'select schule.ziel_abruf(3);')['gerechnet_am']) == ts(g1), 'zuletzt gepflegt = spätester Zeitpunkt'
    # zwei Pflegen in einer Transaktion: verschiedene Zeitpunkte
    zz = [z for z in text(pg, "select schule.ziel_pflegen(3)->>'gerechnet_am';\nselect schule.ziel_pflegen(3)->>'gerechnet_am';").split('\n') if z.strip()]
    assert len(zz) == 2 and ts(zz[1]) > ts(zz[0]), zz
    # Ortsdatum aus dem Rechenzeitpunkt (Zeitzone des Kindes): 23:30 UTC ist in UTC+14 schon der nächste Tag
    pg.sql("update schule.lernender set zeitzone = 'Pacific/Kiritimati' where id = 3;")
    z = text(pg, "select schule.ziel_rechnen_aus(3, z, null, '2026-12-01 23:30+00', l.zeitzone)->>'stand_tag' from schule.ziel z join schule.lernender l on l.id = z.lernender_id where lernender_id = 3 and status <> 'abgeloest';")
    pg.sql("update schule.lernender set zeitzone = 'Etc/GMT+12' where id = 3;")
    z2 = text(pg, "select schule.ziel_rechnen_aus(3, z, null, '2026-12-01 23:30+00', l.zeitzone)->>'stand_tag' from schule.ziel z join schule.lernender l on l.id = z.lernender_id where lernender_id = 3 and status <> 'abgeloest';")
    pg.sql("update schule.lernender set zeitzone = 'Europe/Berlin' where id = 3;")
    assert z == '2026-12-02' and z2 == '2026-12-01', (z, z2)
    r = j(pg, "select schule.ziel_rechnen_aus(3, z, null, now() + interval '1 day', 'Europe/Berlin') from schule.ziel z where lernender_id = 3 and status <> 'abgeloest';")
    assert r['heute'] == r['stand_tag'] == (h + dt.timedelta(1)).isoformat()
    # Stand von gestern: stand_heute false (nur Kalendertag)
    pg.sql("update schule.ziel_cache set stand_tag = stand_tag - 1 where lernender_id = 3;")
    a = j(pg, 'select schule.ziel_abruf(3);')
    assert a['stand_heute'] is False and j(pg, 'select schule.ziel_pflegen(3);')['stand_heute'] is True
    # Datumsgrenzen für die Maske
    rl = j(pg, "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 3}');")
    rv = j(pg, "select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps({'lernender_id': 3, 'zieldatum': (h + dt.timedelta(9)).isoformat(),
            'bedingungen': [{'schulart': 'rs_by', 'klasse': 7, 'prozent': 50}]})) + "::jsonb);")
    for x in (rl, rv):
        assert x['heute'] == h.isoformat() and x['spaetestes_zieldatum'] == text(pg, f"select ('{h}'::date + interval '5 years')::date;")
    setzen(pg, 'leiter', {'lernender_id': 3, 'ziel_id': a['ziel_id'], 'zieldatum': rl['spaetestes_zieldatum']})        # Grenze selbst ist erlaubt
    print('Zeitpunkt bestanden: umgekehrte Start-/Pflegereihenfolge (späterer Zeitpunkt gewinnt), zwei Pflegen in einer Transaktion verschieden, '
          'Ortsdatum aus Rechenzeitpunkt und Zeitzone (UTC+14 / UTC−12), stand_heute abgeleitet, heute/spaetestes_zieldatum in Lesen und Vorschau')


def mitternacht(pg):
    """Gegenprüfung 1326: Transaktionsbeginn vor, wirksamer Zeitpunkt nach der lokalen Mitternacht des Kindes (Zeitzone mit Sekunden-Versatz so
    gewählt, dass now() = 23:59:57 Ortszeit). Setzen und Vorschau nehmen EINEN Zeitpunkt: Vorabend abgewiesen, neue obere Grenze angenommen,
    Vorschau.heute = ziel.heute = ziel.stand_tag."""
    out = pg.sql("""do $mn$
declare off int; tz text; d0 date; d1 date; r jsonb; v jsonb; b jsonb := '[{"schulart": "rs_by", "klasse": 7, "prozent": 100}]';
begin
  off := 86397 - floor(extract(epoch from (now() at time zone 'UTC')::time))::int;
  off := ((off % 86400) + 86400) % 86400;
  if off > 43200 then off := off - 86400; end if;
  tz := 'ZZZ' || case when off >= 0 then '-' else '+' end || to_char(make_interval(secs => abs(off)), 'HH24:MI:SS');
  update schule.lernender set zeitzone = tz where id = 3;
  d0 := (now() at time zone tz)::date;
  perform pg_sleep(4);
  d1 := (clock_timestamp() at time zone tz)::date;
  if d1 <> d0 + 1 then raise exception 'Testaufbau: kein Mitternachtswechsel (% / %)', d0, d1; end if;
  begin   -- Vorabend als neues Zieldatum: abgewiesen
    perform api.schule_ziel_setzen('leiter', jsonb_build_object('lernender_id', 3, 'zieldatum', d0, 'bedingungen', b));
    raise exception 'Vorabend nicht abgewiesen';
  exception when others then
    if sqlerrm not like '%zwischen heute und 5 Jahren%' then raise; end if;
  end;
  r := api.schule_ziel_setzen('leiter', jsonb_build_object('lernender_id', 3, 'zieldatum', (d1 + interval '5 years')::date, 'bedingungen', b));
  if (r->>'heute')::date <> d1 or (r->'ziel'->>'heute')::date <> d1 or (r->'ziel'->>'stand_tag')::date <> d1
     or (r->>'spaetestes_zieldatum')::date <> (d1 + interval '5 years')::date or (r->'ziel'->>'zieldatum')::date <> (d1 + interval '5 years')::date then
    raise exception 'Setzen: Zeitpunkte uneinheitlich: %', r; end if;
  v := api.schule_ziel_vorschau('leiter', jsonb_build_object('lernender_id', 3, 'zieldatum', d1, 'bedingungen', b));
  if (v->>'heute')::date <> d1 or (v->'ziel'->>'heute')::date <> d1 or (v->'ziel'->>'stand_tag')::date <> d1
     or (v->>'spaetestes_zieldatum')::date <> (d1 + interval '5 years')::date or not (v->'ziel'->>'stand_heute')::boolean then
    raise exception 'Vorschau: Zeitpunkte uneinheitlich: %', v; end if;
  begin
    perform api.schule_ziel_vorschau('leiter', jsonb_build_object('lernender_id', 3, 'zieldatum', d0, 'bedingungen', b));
    raise exception 'Vorschau: Vorabend nicht abgewiesen';
  exception when others then
    if sqlerrm not like '%zwischen heute und 5 Jahren%' then raise; end if;
  end;
  r := api.schule_ziel_lesen('leiter', '{"lernender_id": 3}');
  if (r->>'heute')::date <> d1 or not (r->'ziel'->>'stand_heute')::boolean then raise exception 'Lesen: %', r->>'heute'; end if;
  update schule.lernender set zeitzone = 'Europe/Berlin' where id = 3;
  raise notice 'MITTERNACHT ok: Transaktionsbeginn % (Ortsdatum), wirksam %', d0, d1;
end $mn$;""")
    assert 'MITTERNACHT ok' in out, out
    print('Mitternacht bestanden: Beginn vor, Zeitpunkt nach lokaler Mitternacht – Vorabend abgewiesen (Setzen und Vorschau), neue obere Grenze angenommen,'
          ' Vorschau.heute = ziel.heute = ziel.stand_tag, Lesen-Grenzen vom selben Zeitpunkt')


def zeitzone(pg):
    """Gegenprüfung 1328: Zeitzone je Vorgang EINMAL festgehalten und durchgereicht (Eingabe, Grenzen, Kalender, Landungsdaten, Tagesvergleich)."""
    # (1) Rechnung nimmt die übergebene Zone, nicht die Tabelle: 15:30 UTC = 16:30 Berlin (1.12.) / 02:00 Adelaide (2.12.)
    pg.sql("update schule.lernender set zeitzone = 'Europe/Berlin' where id = 3;")
    q = ("select schule.ziel_rechnen_aus(3, z, null, '2026-12-01 15:30+00', '{zone}')->>'stand_tag' from schule.ziel z "
         "where lernender_id = 3 and status <> 'abgeloest';")
    assert text(pg, q.format(zone='Australia/Adelaide')) == '2026-12-02' and text(pg, q.format(zone='Europe/Berlin')) == '2026-12-01'
    a = j(pg, "select schule.ziel_abruf(3, '2026-12-01 15:30+00', 'Australia/Adelaide');")
    b = j(pg, "select schule.ziel_abruf(3, '2026-12-01 15:30+00', 'Europe/Berlin');")
    assert a['stand_tag'] == b['stand_tag'] and (a['stand_heute'], b['stand_heute']) == (a['stand_tag'] == '2026-12-02', b['stand_tag'] == '2026-12-01')
    # (2) Gegenprobe parallel: eine zweite Sitzung wechselt die Zone des Kindes laufend zwischen UTC−12 und UTC+14 (Ortsdatum immer verschieden);
    #     jede Vorschau- und Lese-Antwort muss in sich EINEN Ortstag haben
    f = Path(pg.dir) / 'zonen.sql'
    f.write_text("do $w$ begin for i in 1 .. 2000 loop update schule.lernender set zeitzone = case when i % 2 = 0 then 'ZZZ+12' else 'ZZZ-14' end where id = 3; "
                 "commit; perform pg_sleep(0.005); end loop; end $w$;\n", encoding='utf-8'); os.chmod(f, 0o644)
    w = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(3);'))
    daten = {'lernender_id': 3, 'zieldatum': (h + dt.timedelta(20)).isoformat(), 'bedingungen': [{'schulart': 'rs_by', 'klasse': 7, 'prozent': 100}]}
    sql = ("select api.schule_ziel_vorschau('leiter', " + E.sq(json.dumps(daten)) + "::jsonb)::text;\n"
           "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 3}')::text;\n") * 15
    tage = set(); n = 0
    while w.poll() is None and n < 5:
        for z in text(pg, sql).split('\n'):
            if not z.startswith('{'): continue
            x = json.loads(z)
            if x.get('vorschau'):
                assert x['heute'] == x['ziel']['heute'] == x['ziel']['stand_tag'], (x['heute'], x['ziel']['heute'], x['ziel']['stand_tag'])
                assert x['ziel']['stand_heute'] is True
            else:
                assert x['ziel']['stand_heute'] == (x['ziel']['stand_tag'] == x['heute']), (x['heute'], x['ziel']['stand_tag'], x['ziel']['stand_heute'])
            tage.add(x['heute'])
        n += 1
    w.terminate() if w.poll() is None else None
    w.wait(60)
    assert len(tage) == 2, f'Gegenprobe hat beide Zonen getroffen: {tage}'
    pg.sql("update schule.lernender set zeitzone = 'Europe/Berlin' where id = 3;")
    print(f'Zeitzone bestanden: Rechnung/Abruf nehmen die übergebene Zone (Berlin/Adelaide 15:30 UTC), {n * 30} Vorschau-/Lese-Antworten bei '
          f'laufendem Zonenwechsel je in sich EIN Ortstag (beide Ortstage getroffen: {sorted(tage)})')


def fall_a(pg):
    """Gegenprüfung 1322 (A): eine Berichtigung der Aufgabenzuordnung (aufgabe.variante_gruppe) ändert karte_sicher -> thema_stufe komplett ->
    Prozent und Erreichen. Ohne Fingerabdruck: der Abruf zeigt den gepflegten Stand (mit gerechnet_am), die nächste Pflege das neue Ergebnis."""
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(1);'))
    t, e = 12, 12                                                    # Thema 12: Gym Kl. 5, 8 Etappen, Pflichtliste = erste 7 (Nachbau)
    lz = json.loads(text(pg, f"select jsonb_agg(x->>'lernziel') from schule.einheit, jsonb_array_elements(inhalt->'etappen') x where id = {e};"))
    pfl = lz[:-1]
    assert text(pg, f"select (schule.thema_jahrgang({t})->>'gym_by')::int;") == '5' and len(lz) == 8
    pg.sql("insert into schule.lernender (id, schulart, klasse) values (9, 'gym_by', 5);")
    pg.sql("".join(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am, wdh_stufe, misch_ok_am) values (9, {e}, '{x}', true, now() - interval '10 days', 4, now());\n" for x in pfl))
    pg.sql("insert into schule.testsitzung (id, lernender_id, einheit_id, status, art, ergebnis, abgeschlossen_am) values (900, 9, 12, 'abgeschlossen', 'nachtest', 'bestanden', now() - interval '1 day');")
    pg.sql("".join(f"insert into schule.aufgabe (id, einheit_id, variante_gruppe) values ({900 + i}, {e}, '{x if i else 'falsch_zugeordnet'}');\n"
                   f"insert into schule.versuch (lernender_id, aufgabe_id, testsitzung_id, richtig, am) values (9, {900 + i}, 900, true, now() - interval '1 day');\n" for i, x in enumerate(pfl)))
    ges = j(pg, "select schule.schuljahr_stand(9);")['schularten']['gym_by']['klassen']
    E_ = next(k for k in ges if k['klasse'] == 5)['etappen']['gesamt']
    soll = 800 // E_
    assert soll * E_ > 700 and soll >= 1, (E_, soll)                 # genau 8 gelandete Etappen erfüllen die Bedingung
    setzen(pg, 'leiter', {'lernender_id': 9, 'zieldatum': (h + dt.timedelta(30)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': soll}]})
    z0 = j(pg, 'select schule.ziel_abruf(9);')
    assert z0['status'] == 'aktiv' and z0['bedingungen'][0]['etappen_gelandet'] == 7 and z0['offene_etappen'] == 1, z0['bedingungen']
    pg.sql(f"update schule.aufgabe set variante_gruppe = '{pfl[0]}' where id = 900;")      # Berichtigung der Aufgabenzuordnung
    z1 = j(pg, 'select schule.ziel_abruf(9);')
    assert z1 == z0 and z1['gerechnet_am'] == z0['gerechnet_am'], 'Abruf zeigt den gepflegten Stand, ausgewiesen mit gerechnet_am'
    z2 = j(pg, "select api.schule_ziel_pflegen('kind:9', '{\"lernender_id\": 9}');")['ziel']
    assert z2['status'] == 'erreicht' and z2['lage'] == 'geschafft' and z2['erreicht_gesichert'] and z2['bedingungen'][0]['etappen_gelandet'] == 8
    assert j(pg, 'select schule.ziel_abruf(9);')['status'] == 'erreicht' and j(pg, 'select schule.ziel_abruf(9);')['gerechnet_am'] > z0['gerechnet_am']
    print(f'Fall A bestanden: Berichtigung aufgabe.variante_gruppe -> karte_sicher -> komplett -> 8/8 Etappen -> Ziel erreicht (beim nächsten Pflegen; Abruf bis dahin „Stand von gerechnet_am“)')


def nur_lesen(pg):
    """Konto/Übersicht in einer schreibgeschützten Transaktion – kein Schreibversuch, kein Rechnen, Ergebnis in sich stimmig."""
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(1);'))
    setzen(pg, 'leiter', {'lernender_id': 1, 'zieldatum': (h + dt.timedelta(30)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 9, 'prozent': 100}]})
    pg.sql("update schule.ziel set bedingungen = '[{\"schulart\": \"gym_by\", \"klasse\": 5, \"prozent\": 1}]', geaendert_am = now() where lernender_id = 1 and status = 'aktiv';")
    out = text(pg, "set transaction read only;\nselect api.schule_konto('kind:1', '{\"lernender_id\": 1}')->'ziel';")   # psql -1: eine Transaktion
    k = json.loads([z for z in out.split('\n') if z.startswith('{')][-1])
    assert k['status'] == 'aktiv' and k['bedingungen'][0]['klasse'] == 9 and k['gerechnet_am'] and k['stand_heute'] is True   # gepflegter Stand, ausgewiesen
    pg.sql("set transaction read only;\nselect schule.ziel_pflegen(1);", 'read-only transaction')   # Pflege nur schreibfähig
    k2 = j(pg, "select api.schule_ziel_pflegen('kind:1', '{\"lernender_id\": 1}');")['ziel']
    assert k2['status'] == 'erreicht' and k2['erreicht_gesichert'] is True
    assert text(pg, "select status from schule.ziel where lernender_id = 1 and status <> 'abgeloest';") == 'erreicht'
    # ohne gepflegtes Ergebnis (Ziel direkt angelegt): Grunddaten mit lage wird_berechnet
    pg.sql("update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = 7 and status <> 'abgeloest';")
    pg.sql(f"insert into schule.ziel (lernender_id, zieldatum, bedingungen, wer) values (7, '{h + dt.timedelta(20)}', '[{{\"schulart\": \"rs_by\", \"klasse\": 6, \"prozent\": 100}}]', 'test');")
    out = text(pg, "set transaction read only;\nselect api.schule_konto('kind:7', '{\"lernender_id\": 7}')->'ziel';")
    k7 = json.loads([z for z in out.split('\n') if z.startswith('{')][-1])
    assert k7['lage'] == 'wird_berechnet' and k7['gerechnet_am'] is None and k7['stand_heute'] is False and 'prognosen' not in k7
    print('Nur-Lese-Abruf bestanden: Konto in schreibgeschützter Transaktion liefert den gepflegten Stand (gerechnet_am), rechnet und schreibt nicht;'
          ' ohne Ergebnis lage wird_berechnet; Pflege hält erreicht fest')


def parallel(pg):
    """Punkt 3: parallele Pflege, Änderung und Ablösung – Zielstand, Rechnung, Erreicht-Übergang und Cache passen zusammen."""
    h = dt.date.fromisoformat(text(pg, 'select schule.kind_heute(2);'))
    def hintergrund(sql):
        f = Path(pg.dir) / f'bg{time.time_ns()}.sql'
        f.write_text(sql, encoding='utf-8'); os.chmod(f, 0o644)
        return subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-f', str(f)],
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    leicht = "'[{\"schulart\": \"gym_by\", \"klasse\": 5, \"prozent\": 1}]'"
    schwer = {'schulart': 'gym_by', 'klasse': 9, 'prozent': 100}
    # (a) erfüllbares, noch nicht festgehaltenes Ziel; Lehrer verschärft es (Sperre, 2 s) – parallele Pflege darf es NICHT als erreicht markieren
    setzen(pg, 'leiter', {'lernender_id': 2, 'zieldatum': (h + dt.timedelta(30)).isoformat(), 'bedingungen': [schwer]})
    zid = text(pg, "select id from schule.ziel where lernender_id = 2 and status = 'aktiv';")
    pg.sql(f"update schule.ziel set bedingungen = {leicht}, geaendert_am = now() where id = {zid};")
    a = hintergrund("begin;\nselect api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 2, 'ziel_id': int(zid), 'bedingungen': [schwer]})) + "::jsonb);\nselect pg_sleep(2);\ncommit;")
    time.sleep(0.7)
    r = j(pg, 'select schule.ziel_pflegen(2);')                     # wartet auf die Sperre, rechnet dann mit dem verschärften Ziel
    assert a.wait(30) == 0, a.stderr
    assert r['status'] == 'aktiv' and r['bedingungen'][0]['klasse'] == 9, r['status']
    assert text(pg, f"select status from schule.ziel where id = {zid};") == 'aktiv'
    assert j(pg, 'select schule.ziel_abruf(2);') == r, 'Cache = Rechnung zum gültigen Ziel'
    # (b) Ablösen parallel zur Pflege: kein Reaktivieren, kein Indexfehler
    pg.sql(f"update schule.ziel set bedingungen = {leicht}, geaendert_am = now() where id = {zid};")
    a = hintergrund("begin;\nselect api.schule_ziel_abloesen('leiter', '{\"lernender_id\": 2}');\nselect pg_sleep(2);\ncommit;")
    time.sleep(0.7)
    assert text(pg, 'select schule.ziel_pflegen(2) is null;') == 't'
    assert a.wait(30) == 0, a.stderr
    assert text(pg, f"select status from schule.ziel where id = {zid};") == 'abgeloest' and text(pg, 'select schule.ziel_abruf(2) is null;') == 't'
    # (c) zwei Pflegen gleichzeitig: beide gleich, erreicht genau einmal festgehalten
    setzen(pg, 'leiter', {'lernender_id': 2, 'zieldatum': (h + dt.timedelta(30)).isoformat(), 'bedingungen': [schwer]})
    pg.sql(f"update schule.ziel set bedingungen = {leicht}, geaendert_am = now() where lernender_id = 2 and status = 'aktiv';")
    bs = [hintergrund("select schule.ziel_pflegen(2)->>'status', schule.ziel_pflegen(2)->>'erreicht_gesichert';") for _ in range(3)]
    for b in bs:
        assert b.wait(60) == 0, b.stderr
    assert text(pg, "select status || '|' || erreicht_am from schule.ziel where lernender_id = 2 and status <> 'abgeloest';") == f'erreicht|{h}'
    # (B) Rechnung in einem Snapshot: eine parallele, noch nicht festgeschriebene Änderung (Landungen) fließt weder halb noch unter
    #     falscher Kennzeichnung ein – die Pflege rechnet den alten Stand, der Abruf zeigt ihn mit gerechnet_am, die nächste Pflege den neuen
    setzen(pg, 'leiter', {'lernender_id': 1, 'zieldatum': (h + dt.timedelta(60)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 7, 'prozent': 100}]})
    o0 = j(pg, 'select schule.ziel_rechnen(1);')['offene_etappen']
    a = hintergrund("begin;\nupdate schule.karte_stand set sitzt = true, sitzt_am = now(), landung_art = 'direkt', landung = jsonb_build_object('am', now()) "
                    "where lernender_id = 1 and not sitzt;\nselect pg_sleep(2);\ncommit;")
    time.sleep(0.7)
    r1 = j(pg, 'select schule.ziel_pflegen(1);')
    assert a.wait(30) == 0, a.stderr
    assert r1['offene_etappen'] == o0, (r1['offene_etappen'], o0)
    assert j(pg, 'select schule.ziel_abruf(1);')['gerechnet_am'] == r1['gerechnet_am']
    r2 = j(pg, 'select schule.ziel_pflegen(1);')
    assert r2['offene_etappen'] == j(pg, 'select schule.ziel_rechnen(1);')['offene_etappen'] < o0 and r2['gerechnet_am'] > r1['gerechnet_am']
    # (d) Ändern des aktiven Ziels wirkt beim nächsten Abruf
    setzen(pg, 'leiter', {'lernender_id': 3, 'zieldatum': (h + dt.timedelta(40)).isoformat(), 'bedingungen': [schwer]})
    zid3 = text(pg, "select id from schule.ziel where lernender_id = 3 and status = 'aktiv';")
    setzen(pg, 'leiter', {'lernender_id': 3, 'ziel_id': int(zid3), 'zieldatum': (h + dt.timedelta(41)).isoformat(), 'lerntage_woche': 3,
                          'bedingungen': [{'schulart': 'rs_by', 'klasse': 8, 'prozent': 80}]})
    z3 = j(pg, "select api.schule_konto('kind:3', '{\"lernender_id\": 3}')->'ziel';")
    assert z3['zieldatum'] == (h + dt.timedelta(41)).isoformat() and z3['kalender']['lerntage_woche'] == 3 and z3['bedingungen'][0]['schulart'] == 'rs_by'
    # (e) Ablösen eines AKTIVEN Ziels: Konto und Übersicht sofort null, Verlauf behält es
    pg.sql("select api.schule_ziel_abloesen('leiter', '{\"lernender_id\": 3}');")
    assert j(pg, "select api.schule_konto('kind:3', '{\"lernender_id\": 3}');")['ziel'] is None
    assert next(x for x in j(pg, "select api.schule_uebersicht('leiter', '{}');")['lernende'] if x['id'] == 3)['ziel'] is None
    assert j(pg, "select api.schule_ziel_lesen('leiter', '{\"lernender_id\": 3}');")['verlauf'][0]['status'] == 'abgeloest'
    print('Parallel bestanden: Verschärfen während Pflege (kein falsches erreicht), Ablösen während Pflege (kein Reaktivieren), 3 Pflegen gleichzeitig;'
          ' Fall B (paralleler Commit: alter Stand mit gerechnet_am, nächste Pflege neu); Ändern wirkt beim nächsten Abruf; Ablösen aktiv -> Anzeige sofort null')


TRIGGER_LISTE = """select coalesce(string_agg(cl.relname || ':' || g.tgname, ',' order by cl.relname collate "C", g.tgname collate "C"), '')
  from pg_trigger g join pg_class cl on cl.oid = g.tgrelid where cl.relnamespace = 'schule'::regnamespace and not g.tgisinternal;"""


def berichtigung(pg):
    """Ein Inhalts-/Berichtigungspaket nach ZD-S1 (Muster tools/erklaerung_sql.py, bestand_berichtigung*_sql.py, vtest_sql.py): Einheit kurz auf
    geprueft und zurück, dann Schreibprüfung per xmin über ALLE Tabellen des Schemas schule – nur einheit darf geschrieben sein."""
    zid = text(pg, 'select min(id) from schule.einheit;')
    pg.sql(f"""do $bb$
declare tab text; cnt bigint; audit jsonb := '{{}}'::jsonb; xid_ xid := pg_current_xact_id()::xid;
begin
  update schule.einheit set status = 'geprueft' where id = {zid};
  update schule.einheit set status = 'freigegeben' where id = {zid};
  perform api.schule_konto('kind:1', '{{"lernender_id": 1}}');          -- Lese-Abruf in derselben Transaktion schreibt nichts
  perform api.schule_uebersicht('leiter', '{{}}');
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 then audit := audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if audit is distinct from jsonb_build_object('einheit', 1) then raise exception 'Schreibprüfung: % (erwartet nur einheit)', audit; end if;
end $bb$;""")
    print('Berichtigungspaket nach ZD-S1 bestanden: Schreibprüfung über alle schule-Tabellen sieht nur einheit (kein Trigger, Lese-Abrufe schreiben nicht)')


def messen(pg, sql, n=5):
    werte = []
    for _ in range(n):
        out = text(pg, f"""create temp table if not exists mz (ms float8);
truncate mz;
do $m$ declare t timestamptz; v jsonb; begin t := clock_timestamp(); v := {sql}; insert into mz values (extract(epoch from clock_timestamp() - t) * 1000); end $m$;
select round(ms::numeric, 1) from mz;""")
        werte.append(float(out.split('\n')[-1]))
    return round(sum(werte) / len(werte), 1)


def laufzeit(pg):
    res = {}
    for l in (1, 2, 5):
        res[l] = {
            'konto_ohne_ziel_teil': messen(pg, f"api.schule_konto('leiter', '{{\"lernender_id\": {l}}}') - 'ziel'"),
            'konto_cache': messen(pg, f"api.schule_konto('leiter', '{{\"lernender_id\": {l}}}')"),
            'rechnen': messen(pg, f"schule.ziel_rechnen({l})"),
            'abruf': messen(pg, f"schule.ziel_abruf({l})"),
            'pflegen': messen(pg, f"schule.ziel_pflegen({l})"),
        }
    print('Laufzeit Nachbau (ms, Mittel aus 5):', res)
    return res


def teil2(probe, einsp):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    # ohne SJ-S3: Abbruch
    pg = T.PG(bindir)
    try:
        nachbau(pg, mit_sj=False)
        k0 = katalog(pg)
        pg.sql(einsp, 'SJ-S3 (Fassung 2) ist nicht eingespielt')
        pg.sql(probe, 'ZD-S1 ABBRUCH – nichts geändert')
        assert katalog(pg) == k0
    finally:
        pg.ende()
    print('Abbruch ohne SJ-S3 bestanden')
    pg = T.PG(bindir)
    try:
        nachbau(pg)
        k0 = katalog(pg)
        trig0 = text(pg, TRIGGER_LISTE)
        out = pg.paket(probe, 'ZD-S1 PROBELAUF bestanden – Änderung angewandt')
        out = pg.sql(probe, 'ZD-S1 PROBELAUF bestanden')
        assert 'Konto für alle Lernenden verglichen; Übersicht verglichen' in out, out[-800:]
        assert katalog(pg) == k0 and text(pg, "select to_regclass('schule.ziel') is null;") == 't'
        print('Probelauf bestanden (execute und direkt), alles zurückgerollt:', re.search(r'Konto je Abruf[^–]*', out).group(0).strip())
        out = pg.paket(einsp)
        assert 'ZD-S1 eingespielt' in out, out
        assert text(pg, TRIGGER_LISTE) == trig0, 'ZD-S1 legt keinen Trigger an'
        k1 = katalog(pg).split('\n')
        st = E.stand()
        assert [z.split('|')[0] for z in k1[:len(E.KOERPER)]] == [st[f] for f in E.KOERPER], k1
        assert all(z.split('|')[1] == '{postgres=X/postgres}' for z in k1[:len(E.KOERPER)]), k1
        out = pg.sql(einsp)
        assert 'ZD-S1 schon eingespielt, nichts geändert' in out
        assert katalog(pg).split('\n') == k1
        pg.paket(probe, 'ZD-S1 PROBELAUF bestanden – Änderung war schon eingespielt')
        assert katalog(pg).split('\n') == k1
        print('Einspielen bestanden; zweiter Lauf ändert nichts; Probelauf danach bestanden')
        regeln(pg)
        rechte(pg)
        nur_lesen(pg)
        parallel(pg)
        zeitpunkt(pg)
        mitternacht(pg)
        zeitzone(pg)
        fall_a(pg)
        berichtigung(pg)
        laufzeit(pg)
        # Cache: eine neue Landung macht den Cache ungültig, offene Etappen sinken oder bleiben
        vor = j(pg, 'select schule.ziel_pflegen(1)')
        pg.sql("""update schule.karte_stand k set sitzt = true, sitzt_am = now(), landung_art = 'direkt', landung = jsonb_build_object('am', now())
                  where (k.lernender_id, k.einheit_id, k.lernziel) in (select lernender_id, einheit_id, lernziel from schule.karte_stand where lernender_id = 1 and not sitzt limit 1);""")
        nach = j(pg, 'select schule.ziel_pflegen(1)')
        assert nach['gerechnet_am'] != vor['gerechnet_am'] and nach['offene_etappen'] <= vor['offene_etappen']
        assert j(pg, 'select schule.ziel_abruf(1)') == nach
        pruefen_gegen(pg, 1)
        print('Pflege bestanden: neue Landung -> beim nächsten Pflegen neu gerechnet, Abruf liefert das Gepflegte')
    finally:
        pg.ende()
    for name, vorb, meldung in [
        ('fremde Funktion', "create function schule.ziel_rechnen(p_l bigint) returns jsonb language sql as $f$ select null::jsonb $f$;", 'ist vorhanden, aber nicht im neuen Stand'),
        ('Tabelle allein', "create table schule.ziel (lernender_id bigint);", 'nur eine der Tabellen'),
        ('Konto ohne Anker', "do $x$ declare d text := pg_get_functiondef('api.schule_konto(text, jsonb)'::regprocedure); begin execute replace(d, '/* SJ-S */', '/* SJ */'); end $x$;",
         'schule_konto: Anker')]:
        pg = T.PG(bindir)
        try:
            nachbau(pg)
            pg.sql(vorb)
            k0 = katalog(pg)
            pg.sql(einsp, meldung)
            pg.sql(probe, meldung)
            assert katalog(pg) == k0, name
        finally:
            pg.ende()
    print('Abbruchfälle bestanden (3): fremde Funktion, halbe Tabellen, Konto ohne Anker – jeweils nichts geändert')


def main():
    t0 = time.time()
    probe, einsp = teil1()
    teil2(probe, einsp)
    print(f'OK ({round(time.time() - t0)} s)')


if __name__ == '__main__':
    main()
