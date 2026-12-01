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
        assert not re.search(r'(?i)\b(drop|delete|truncate)\b', code), 'kein DROP/DELETE'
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
        if offen > 0 and jemals and len(fenster) >= z['mindest_lerntage'] and n_land > 0:
            wo = Decimal(n_land) / len(fenster) * z['lerntage_woche'] if art == 'lerntag' else Decimal(n_land) / (Decimal(len(ohne)) / 7)
            n = math.ceil(Decimal(offen) / (wo / 7))
            d = heute; k = 0
            while d <= heute + dt.timedelta(1500):
                if frei(d):
                    k += 1
                    if k == n: prog = d; break
                d += dt.timedelta(1)
        if offen == 0 or z['status'] == 'erreicht': lage = 'geschafft'
        elif nfrei == 0: lage = 'hinterher'
        elif prog is None: lage = 'hinterher' if ohne_tempo else 'keine_prognose'
        else:
            a = (prog - zd).days
            lage = 'schneller' if a < -z['schwelle_tage'] else 'hinterher' if a > z['schwelle_tage'] else 'im_plan'
        erg[art] = {'prognose': prog.isoformat() if prog else None, 'lage': lage, 'landungen': n_land}
    return {'offen': offen, 'bed': bed, 'verbl': verbl, 'noetig': r1(offen / (nfrei * n7)) if offen and nfrei else None, 'prognosen': erg}


def pruefen_gegen(pg, l):
    z = j(pg, f"select schule.ziel_abruf({l});")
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
    setzen(pg, 'leiter', {'lernender_id': 4, 'zieldatum': (h - dt.timedelta(1)).isoformat(), 'bedingungen': [{'schulart': 'ib_myp', 'klasse': 9, 'prozent': 100}]})
    # Kind 6: zu wenige Lerntage -> keine Prognose
    setzen(pg, 'leiter', {'lernender_id': 6, 'zieldatum': (h + dt.timedelta(90)).isoformat(), 'bedingungen': [{'schulart': 'rs_by', 'klasse': 9, 'prozent': 100}]})
    lagen = {}
    for l in (1, 2, 3, 4, 6):
        z = pruefen_gegen(pg, l)
        lagen[l] = (z['lage'], z['offene_etappen'], z['prognose_datum'], z['noetig_je_lerntag'], z['tempo'])
    assert lagen[4][0] == 'hinterher' and j(pg, 'select schule.ziel_abruf(4)')['grund'] in ('keine_lerntage_mehr', 'zu_wenig_lerntage', 'keine_landung', None)
    assert j(pg, 'select schule.ziel_abruf(4)')['noetig_je_lerntag'] is None
    # Kind 6: schon gelernt, aber zu wenige Lerntage -> hinterher ohne Prognose-Datum (Entscheidung 4)
    assert lagen[6][0] == 'hinterher' and j(pg, 'select schule.ziel_abruf(6)')['grund'] == 'zu_wenig_lerntage' and lagen[6][2] is None
    # ganz neues Kind ohne Lerntag: keine Prognose
    pg.sql("insert into schule.lernender (id, schulart, klasse) values (7, 'rs_by', 6);")
    setzen(pg, 'leiter', {'lernender_id': 7, 'zieldatum': (h + dt.timedelta(90)).isoformat(), 'bedingungen': [{'schulart': 'rs_by', 'klasse': 6, 'prozent': 100}]})
    z7 = pruefen_gegen(pg, 7)
    assert z7['lage'] == 'keine_prognose' and z7['grund'] == 'noch_kein_lerntag' and z7['tempo_art'] == 'woche' and z7['wieder_offen'] == 0
    z1 = j(pg, 'select schule.ziel_abruf(1)')
    assert z1['status'] == 'aktiv' and z1['offene_etappen_teile']['voll'] + z1['offene_etappen_teile']['teilweise'] == z1['offene_etappen']
    # Bedingung erfüllt -> geschafft; Ziel ohne Pflicht-Etappen (Klasse ohne Flüge) gilt als erfüllt
    setzen(pg, 'leiter', {'lernender_id': 5, 'titel': 'Klasse 5 anfangen', 'zieldatum': (h + dt.timedelta(10)).isoformat(), 'bedingungen': [{'schulart': 'gym_by', 'klasse': 5, 'prozent': 1}]})
    z5 = pruefen_gegen(pg, 5)
    assert z5['bedingungen'][0]['etappen_gelandet'] > 0, 'Nachbau: Kind 5 soll Klasse 5 begonnen haben'
    if True:
        assert z5['lage'] == 'geschafft' and z5['geschafft_am'] == h.isoformat() and z5['alle_erfuellt'] and z5['status'] == 'erreicht'
        assert text(pg, "select status, erreicht_am from schule.ziel where lernender_id = 5 and status <> 'abgeloest';") == f'erreicht|{h}'
        # erreicht bleibt „geschafft“, auch wenn danach Etappen wieder offen sind; Ändern geht nicht mehr, nur ein neues Ziel
        pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 5;")
        z5b = j(pg, 'select schule.ziel_abruf(5)')
        assert z5b['lage'] == 'geschafft' and z5b['geschafft_am'] == h.isoformat() and z5b['offene_etappen'] > 0
        assert z5b['wieder_offen'] == z5b['offene_etappen'] > 0                                       # Lehrer-Feld: wieder offen
        k5 = j(pg, "select api.schule_konto('kind:5', '{\"lernender_id\": 5}');")['ziel']
        assert k5['lage'] == 'geschafft' and 'wieder_offen' not in k5 and 'prognosen' not in k5     # Kind-Feld: bleibt geschafft
        setzen(pg, 'leiter', {'lernender_id': 5, 'ziel_id': z5['ziel_id'], 'zieldatum': h.isoformat()}, 'schon erreicht')
        r = j(pg, "select api.schule_ziel_setzen('leiter', " + E.sq(json.dumps({'lernender_id': 5, 'titel': 'Nächstes Ziel', 'zieldatum': (h + dt.timedelta(50)).isoformat(),
                  'bedingungen': [{'schulart': 'gym_by', 'klasse': 6, 'prozent': 100}]})) + "::jsonb);")
        assert r['abgeloest'] == z5['ziel_id'] and r['ziel']['status'] == 'aktiv' and r['ziel']['titel'] == 'Nächstes Ziel'
        assert text(pg, f"select status, erreicht_am from schule.ziel where id = {z5['ziel_id']};") == f'abgeloest|{h}'
    # Lage-Schwelle: Zieldatum = Prognose ± 5 -> im_plan; ± 6 -> schneller/hinterher (Standard 5)
    p = j(pg, 'select schule.ziel_abruf(1)')['prognosen']['lerntag']['prognose_datum']
    if p:
        pd = dt.date.fromisoformat(p)
        for verschub, erwartet in ((0, 'im_plan'), (5, 'im_plan'), (-5, 'im_plan'), (6, 'schneller'), (-6, 'hinterher')):
            setzen(pg, 'leiter', {'lernender_id': 1, 'ziel_id': z1['ziel_id'], 'zieldatum': (pd + dt.timedelta(verschub)).isoformat()})
            z = j(pg, 'select schule.ziel_abruf(1)')
            if float(z['verbleibende_lerntage']) > 0:
                assert z['lage'] == erwartet, (verschub, z['lage'], z['tage_abstand'])
    # Pause wirkt: neue Pause in der Prognose-Zeit verschiebt die Prognose (lerntag) nach hinten
    vor = j(pg, 'select schule.ziel_abruf(2)')['prognosen']['lerntag']['prognose_datum']
    if vor:
        pg.sql(f"insert into schule.pause (lernender_id, von, bis) values (2, '{h}', '{dt.date.fromisoformat(vor)}');")
        nach = j(pg, 'select schule.ziel_abruf(2)')['prognosen']['lerntag']['prognose_datum']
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
                            ({'lernender_id': 999}, 'Kind nicht gefunden'), ({'ziel_id': 99999}, 'nicht das aktuelle Ziel'), ({'titel': 'x' * 81}, 'titel')):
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
    ohne = lambda x: {k: w for k, w in x.items() if k not in ('berechnet_am', 'ziel_id')}  # noqa: E731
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
    # Ablösen ohne neues Ziel: Feld null, Datensatz bleibt im Verlauf
    pg.sql("select api.schule_ziel_abloesen('kind:6', '{\"lernender_id\": 6}');", 'Nur Eltern oder Lehrer')
    pg.sql("select api.schule_ziel_abloesen('leiter', '{\"lernender_id\": 6}');")
    assert text(pg, "select schule.ziel_abruf(6) is null, (select string_agg(status, ',') from schule.ziel where lernender_id = 6);") == 't|abgeloest'
    k = j(pg, "select api.schule_konto('kind:6', '{\"lernender_id\": 6}');")
    assert k['ziel'] is None
    print('Rechte und Eingaben bestanden: Vorschau = Speichern (neu und Änderung), schreibt nichts, eigene Pausen; Kind kann nicht schreiben/lesen/ablösen/Vorschau, 13 fehlerhafte Eingaben abgewiesen, ein aktuelles Ziel je Kind (Index), Verlauf, Konto nur eingestellte Prognose, Übersicht beide, Ablösen')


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
            'fingerabdruck': messen(pg, f"to_jsonb(schule.ziel_fingerabdruck({l}))"),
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
        out = pg.paket(probe, 'ZD-S1 PROBELAUF bestanden – Änderung angewandt')
        out = pg.sql(probe, 'ZD-S1 PROBELAUF bestanden')
        assert 'Konto für alle Lernenden verglichen; Übersicht verglichen' in out, out[-800:]
        assert katalog(pg) == k0 and text(pg, "select to_regclass('schule.ziel') is null;") == 't'
        print('Probelauf bestanden (execute und direkt), alles zurückgerollt:', re.search(r'Konto je Abruf[^–]*', out).group(0).strip())
        out = pg.paket(einsp)
        assert 'ZD-S1 eingespielt' in out, out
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
        laufzeit(pg)
        # Cache: eine neue Landung macht den Cache ungültig, offene Etappen sinken oder bleiben
        vor = j(pg, 'select schule.ziel_abruf(1)')
        pg.sql("""update schule.karte_stand k set sitzt = true, sitzt_am = now(), landung_art = 'direkt', landung = jsonb_build_object('am', now())
                  where (k.lernender_id, k.einheit_id, k.lernziel) in (select lernender_id, einheit_id, lernziel from schule.karte_stand where lernender_id = 1 and not sitzt limit 1);""")
        nach = j(pg, 'select schule.ziel_abruf(1)')
        assert nach['berechnet_am'] != vor['berechnet_am'] and nach['offene_etappen'] <= vor['offene_etappen']
        pruefen_gegen(pg, 1)
        print('Cache bestanden: neue Landung -> neu gerechnet')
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
