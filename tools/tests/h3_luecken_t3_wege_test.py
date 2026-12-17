#!/usr/bin/env python3
"""Wege-Test der Tranche 3/4 (Einheiten 25, 60, 85, 307, 17, 33) im Wege-Nachbau (h3_luecken_t3_wege_nachbau.py) mit den ECHTEN Funktionstexten der Datenbank (Stand 17.12.2026 abends,
einschliesslich Wertungssperre in uebung_pruefen_intern md5 2ae0d814… und wdh_aufgabe_waehlen md5 2c3d5198…). KEINE echte Datenbank, keine Lerndaten; alle Kinder und die Aufgaben der alten Etappen sind erfunden.
Je Einheit drei Staende: V = vor den Paketen, U = nach Paket U (unsichtbar eingefuegt), S = nach Paket S (sichtbar). Die Pakete laufen als unveraenderte Dateien (tools/tests/aus/h3_luecken_t3_e<Einheit>_{u,s}_einspielen.sql).
 Teil A (Unsichtbar-Nachweis, Stand U gegen Stand V): jede Lesefunktion liefert fuer jedes Kind dieselbe Antwort wie vor dem Paket und keine Kennung einer neuen Aufgabe; Antworten auf neue Kennungen werden fuer
   echte Kinder abgewiesen und nicht gebucht (Wertungssperre); Wiederholung, Mischkarten, Nachpruefung, Flugtest, Korrektur, Nachtest liefern keine neue Aufgabe.
 Teil B (Wirkung von Paket S, Stand S gegen Stand U): Zahl der Flugtest-Fragen, Pflichtziele, Nachtragstest fuer Kinder mit bestandenem Flugtest, Flug-/Ort-Stand (Route), Wiederholung, Mischkarten, Nachpruefung, Expeditionen.
Aufruf: python3 -I tools/tests/h3_luecken_t3_wege_test.py [Einheit ...]   (eigener temporaerer PostgreSQL, Port RB_PG_PORT, Standard 55474; Ausgabe endet mit "ERGEBNIS Wege: N OK, M Fehler"; Zahlen stehen in den Zeilen ZAHLEN)"""
import json
import os
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
os.environ.setdefault('RB_PG_PORT', '55474')
import h3_luecken_t2_echt_test as E  # noqa: E402
import h3_luecken_t2_lesewege_test as LW  # noqa: E402
import h3_luecken_t3_wege_nachbau as WN  # noqa: E402
import h3_luecken_t3 as G  # noqa: E402

AUS = W / 'tools/tests/aus'
check, beob, kind, lesen, lande, start, abgeben, bereit, n_sitz, ids_in, ANTW = E.check, E.beob, E.kind, E.lesen, E.lande, E.start, E.abgeben, E.bereit, E.n_sitz, E.ids_in, E.ANTW
aufruf, diff = LW.aufruf, LW.diff
KEYS = [a for a in sys.argv[1:] if a in G.CFG] or list(G.FERTIG)
ZAHLEN = {}
ALT_NAMEN = set()
for _k in G.FERTIG:
    G.use(_k); ALT_NAMEN |= {x['lernziel'] for x in G.P['inhalt_alt']['etappen']}
# Regeln wie in der echten Datenbank (SELECT 17.12.2026; ohne die Advent-Schluessel): Einstellungen, keine Lerndaten
REGELN = {'anwenden_pflicht': 0, 'cockpit_fehler': 2, 'cockpit_lerntage': 20, 'cockpit_nachpruefung_anzahl': 3, 'cockpit_nachpruefung_je_lerntag': 3, 'cockpit_nachpruefung_lerntage': 7, 'cockpit_nachpruefung_richtig': 2,
          'cockpit_np_runde': 1, 'cockpit_np_runde_ab': '2026-12-11', 'cockpit_np_runde_max': 4, 'expedition_abstand_lerntage': 15, 'fehlerkarten_an': 1, 'fehlerkarten_max': 3, 'fehlerkarten_pause_lerntage': 2, 'form_jede': 3,
          'landung_sauber_fehler_max': 2, 'landung_sauber_lerntage_max': None, 'landung_sauber_mehr_max': 4, 'landung_sauber_stufe_gesenkt_max': 0, 'landung_wenig_fehler_max': 2, 'misch_ab_gelandet': 3, 'misch_ab_stau': 0,
          'misch_jede': 4, 'misch_jede_bis_kl6': 6, 'misch_jede_stau': 3, 'misch_stau_ab': 0, 'nachtest_abstaende_lerntage': [9999], 'nachtest_folgerunden': 'letzter_abstand', 'nachtest_min_aufgaben': 5,
          'nachtest_wiederholung_lerntage': 3, 'regel_version': 1, 'schwelle_gesichert': 0.8, 'schwelle_rueckreise': 0.6, 'sterne_bonus_richtig': 30, 'sterne_etappe_abgelegt': 30, 'sterne_expedition_fehlerfrei': 300,
          'sterne_expedition_geschafft': 200, 'sterne_flug_abgelegt': 100, 'sterne_landung_ohne_fehler': 80, 'sterne_landung_sonst': 10, 'sterne_landung_wenig_fehler': 40, 'sterne_ort_geschafft': 100, 'sterne_test_richtig': 20,
          'sterne_uebung_mit_hilfe': 5, 'sterne_uebung_richtig': 10, 'sterne_wdh_richtig': 10, 'stufe3_nicht_schwer_an': 1, 'verstehen_landung_an': 0, 'verstehen_test_an': 1, 'wdh_erlass_direkt': 1, 'wdh_erlass_sauber': 0,
          'wdh_erlass_sterne': 1, 'wdh_fehler_bis_offen': 2, 'wdh_fragen_zaehlen': 1, 'wdh_gesetzt_je_lerntag': 3, 'wdh_nur_selbst': True, 'wdh_rueckfall': 0, 'wdh_runde_max': 12, 'wdh_runde_max_bis_kl6': 10, 'wdh_runde_min': 6,
          'wdh_runde_teiler': 1, 'wdh_sperre_lerntage': 3, 'wdh_spruenge_max': 2, 'wdh_test_arten': ['blocktest']}
# Voraussetzungen der echten Expeditionen in den sechs Themen (SELECT 17.12.2026: Expedition, Lernziel, Thema; alle freigegeben). Keine nennt eine der neun neuen Etappen.
EXP_ECHT = [(122, 'verschiebung', 279), (19, 'zwei_punkte', 33), (15, 'aufstellen', 33), (15, 'graph_ablesen', 33), (16, 'schnittpunkte', 33), (17, 'aufstellen', 33), (20, 'schnittpunkte', 33), (22, 'schnittpunkte', 33)]


FNQ = r"""select coalesce(jsonb_object_agg(p.oid::regprocedure::text, md5(pg_get_functiondef(p.oid))), '{}'::jsonb)::text from pg_proc p join pg_namespace n on n.oid = p.pronamespace
   where n.nspname in ('schule', 'api') and p.prokind = 'f' and pg_get_functiondef(p.oid) ~ 'schule\.(aufgabe|aufgabe_regel|aufgabe_fehlbild)\M'"""
BINDUNG = {}


def paket(S, db, key, p, m='einspielen', echt=False):
    """Paketdatei ausfuehren. Am Nachbau wird GENAU die Zeile der Funktionsbindung (v_fn) durch die Werte des Nachbaus ersetzt: der Nachbau hat 79 der 103 gebundenen Funktionen
    (alle md5-gleich zur Bindung, im Test geprueft), die uebrigen 24 fehlen. Alles andere ist der unveraenderte Dateitext."""
    f = AUS / f'h3_luecken_t3_e{key}_{p}_{m}.sql'
    if echt: return S.datei(db, f)
    t = f.read_text(encoding='utf-8'); a = t.split('\n'); z = [i for i, x in enumerate(a) if x.startswith(G.FUNK_ZEILE)]
    if z:
        nb = json.loads(S.ok(db, FNQ)); fn = json.loads(a[z[0]][len(G.FUNK_ZEILE) + 1:-len("'::jsonb;")])
        BINDUNG['nachbau_gleich'] = sorted(k for k in nb if fn.get(k) == nb[k]); BINDUNG['nachbau_anders'] = sorted(k for k in nb if fn.get(k) != nb[k]); BINDUNG['fehlt_im_nachbau'] = sorted(k for k in fn if k not in nb)
        a[z[0]] = G.FUNK_ZEILE + "'" + json.dumps(nb, separators=(',', ':')) + "'::jsonb;"
    q = AUS.parent / f'.wege_{os.getpid()}.sql'; q.write_text('\n'.join(a), encoding='utf-8')
    try: return S.datei(db, q)
    finally: q.unlink()


def neu_ids(S, db, e, lzs):
    w = ' or '.join(f"variante_gruppe = '{l}'" for l in lzs)
    return {int(x.split('|')[0]): x.split('|')[1] for x in S.ok(db, f"select id || '|' || pool from schule.aufgabe where einheit_id = {e} and ({w}) and reihenfolge < 800 and frage->>'text' not like 'synthetisch%';").split('\n') if x}


def jtext(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True)


def antworten(S, db, kid, a, richtig=True, extra=''):
    ant = f"(select {ANTW} from schule.aufgabe a where a.id = {a})" if richtig else f"'{E.falsch_antwort(S, db, a)}'::jsonb"
    rc, o, err = S.run(db, f"select schule.uebung_pruefen_wd({kid}, jsonb_build_object('aufgabe_id', {a}, 'antwort', {ant}, 'anlauf', 1{extra}))::text;")
    return json.loads(o.split('\n')[-1]) if rc == 0 and o else {'FEHLER': err.split('ERROR:')[-1].strip().split('\n')[0][:200]}


def lesewege(S, db, kids, e, thema, block, alle_lz):
    """alle Lese-Auskuenfte je Kind (nur lesende Funktionen; schreibende Wege werden getrennt in Klonen geprueft)"""
    o = {}
    for nm, kid in kids.items():
        p = nm + '/'
        o[p + 'einheit_lesen_intern'] = lesen(S, db, kid, e)
        for f, a in (('etappen_stand', f'{kid}, {e}'), ('etappe_jetzt', f'{kid}, {e}'), ('stufe_etappen', f'{kid}, {e}'), ('pflicht_lernziele', f'{kid}, {e}'), ('test_bereit', f'{kid}, {e}'), ('nachtest_stand', f'{kid}, {e}'),
                     ('thema_stand', f'{kid}, {thema}'), ('thema_stufe', f'{kid}, {thema}'), ('ort_stand', f'{kid}, {block}'), ('flug_karte', f'{kid}, {block}, {thema}'), ('flug_nachtest', f'{kid}, {e}'), ('flug_ohne_test', f'{kid}, {e}'),
                     ('cockpit_lesen', kid), ('cockpit_besprochen_stand', kid), ('cockpit_bearbeitungen', f'{kid}, current_date - 30'), ('cockpit_np_karten', f'{kid}, {e}'), ('cockpit_besprechung_lesen', f'{kid}, null'),
                     ('cockpit_s3_flug', f'{kid}, {e}, {thema}'), ('ueb_s1_etappen', kid), ('ueb_s2_etappen', kid), ('ueb_s2_karte', f'false, {kid}'), ('ueb_s3_pruefung', kid), ('reise_karte', kid), ('reiseoptionen', kid),
                     ('expeditionen_kind', kid), ('expedition_stand', kid), ('expedition_wartend', kid), ('expedition_staffel', kid), ('nachbessern', kid), ('mischkarten_waehlen', f'{kid}, {e}, 50'), ('misch_takt', kid)):
            o[p + f] = aufruf(S, db, f, a)
            if f == 'cockpit_bearbeitungen' and isinstance(o[p + f], list): o[p + f] = sorted(o[p + f], key=jtext)      # Mengenfunktion ohne feste Reihenfolge
        for lz in alle_lz:
            o[p + f'wdh_aufgabe_da/{lz}'] = aufruf(S, db, 'wdh_aufgabe_da', f"{kid}, {e}, '{lz}'")
            o[p + f'wdh_aufgabe_waehlen/{lz}'] = aufruf(S, db, 'wdh_aufgabe_waehlen', f"{kid}, {e}, '{lz}', false")
            o[p + f'wdh_aufgabe_waehlen_misch/{lz}'] = aufruf(S, db, 'wdh_aufgabe_waehlen', f"{kid}, {e}, '{lz}', true")
            o[p + f'nachtest_auswahl/{lz}'] = aufruf(S, db, 'nachtest_auswahl', f"{kid}, {e}, '{lz}', 20")
            o[p + f'cockpit_neue_aufgabe/{lz}'] = aufruf(S, db, 'cockpit_neue_aufgabe', f"{kid}, {e}, '{lz}', 1::smallint, null")
            o[p + f'cockpit_nachpruefung/{lz}'] = aufruf(S, db, 'cockpit_nachpruefung', f"{kid}, {e}, '{lz}', now() - interval '30 days', 1::smallint, null")
            o[p + f'cockpit_s3_etappe/{lz}'] = aufruf(S, db, 'cockpit_s3_etappe', f"{kid}, {e}, '{lz}'")
            o[p + f'karte_ziel/{lz}'] = aufruf(S, db, 'karte_ziel', f"{e}, '{lz}'")
    o['etappen_alle'] = aufruf(S, db, 'etappen_alle', e)
    o['etappen_wenig_frisch'] = aufruf(S, db, 'etappen_wenig_frisch', '3')
    o['expeditionen_alle'] = aufruf(S, db, 'expeditionen_alle')
    o['lehrplan_thema'] = aufruf(S, db, 'lehrplan_thema', f'{thema}, false')
    o['lehrplan_matrix'] = aufruf(S, db, 'lehrplan_matrix', f"array[{','.join(str(x) for x in kids.values())}]::bigint[], false")
    for lz in alle_lz: o[f'wdh_aufgabe_da2/{lz}'] = aufruf(S, db, 'wdh_aufgabe_da', f"{e}, '{lz}'")
    return o


def alle_zahlen(x, out=None):
    """alle ganzen Zahlen irgendwo in einer JSON-Antwort (fuer die Suche nach Kennungen neuer Aufgaben, unabhaengig vom Schluesselnamen)"""
    out = set() if out is None else out
    if isinstance(x, bool): return out
    if isinstance(x, int): out.add(x)
    elif isinstance(x, dict):
        for v in x.values(): alle_zahlen(v, out)
    elif isinstance(x, list):
        for v in x: alle_zahlen(v, out)
    return out


FPK = """select md5(coalesce(string_agg(t || '=' || h, ',' order by t), '')) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), ''|'' order by md5(x::text)), '''')) c from schule.%I x where lernender_id in ({ids})', c.relname), false, true, '')))[1]::text h
      from pg_class c join pg_attribute at on at.attrelid = c.oid and at.attname = 'lernender_id' and not at.attisdropped where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r' and c.relname <> 'misch_ausgabe') q;"""
ZUFALL = ('mischkarten_waehlen', 'wdh_aufgabe_waehlen')      # waehlen unter mehreren zulaessigen Aufgaben zufaellig: kein Wortvergleich, dafuer Suche nach neuen Kennungen


def kind_fp(S, db, ids):
    """Fingerabdruck aller Zeilen der Kinder in allen Tabellen mit lernender_id, OHNE misch_ausgabe (das echte Lesen der Einheit gibt Mischkarten aus und schreibt dort; diese Tabelle wird gesondert auf neue Kennungen geprueft)"""
    return S.ok(db, FPK.replace('{ids}', ','.join(str(x) for x in ids)))


def etappe_genannt(x, lz):
    """nennt die Antwort die Etappe lz? (Schluessel = lz, Wert unter lernziel/lz/etappe, Eintrag einer Liste unter etappen/offene_etappen/pflicht). Der Aufgabentyp (typ: erkennen) zaehlt nicht."""
    if isinstance(x, dict):
        return any(k == lz or (k in ('lernziel', 'lz', 'etappe') and v == lz) or (isinstance(v, list) and lz in v) or etappe_genannt(v, lz) for k, v in x.items())
    if isinstance(x, list):
        return any(etappe_genannt(v, lz) for v in x)
    return False


def basis(S):
    S.ok('postgres', 'create database basis')
    for s in WN.basis_sql(): S.ok('basis', s)
    S.ok('basis', '\n'.join(f"insert into schule.regel (schluessel, wert) values ('{k}', '{json.dumps(v)}'::jsonb) on conflict (schluessel) do update set wert = excluded.wert;" for k, v in REGELN.items()))
    # Vergleich des Nachbaus mit dem am 17.12.2026 gegen die Datenbank geprueften Stand (Name, Argumente, md5, Laenge von pg_get_functiondef)
    soll = json.loads((WN.LIVE3 / 'NACHBAU_STAND.json').read_text(encoding='utf-8'))['funktionen']
    ist = json.loads(S.ok('basis', "select coalesce(json_agg(json_build_object('name', p.proname, 'args', pg_get_function_identity_arguments(p.oid), 'md5', md5(pg_get_functiondef(p.oid)), 'zeichen', length(pg_get_functiondef(p.oid))) order by p.proname, p.oid), '[]') "
                                   "from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.prokind = 'f'"))
    echt = [x for x in soll if x['echt']]
    check(f'Nachbau: alle {len(soll)} Funktionen wie im geprueften Stand NACHBAU_STAND.json ({len(echt)} davon md5-gleich zur echten Datenbank, SELECT 17.12.2026)', [{k: x[k] for k in ('name', 'args', 'md5', 'zeichen')} for x in soll] == ist,
          [x['name'] for x in ist if x not in [{k: y[k] for k in ('name', 'args', 'md5', 'zeichen')} for y in soll]][:8])
    print('  NICHT ECHT im Nachbau (Ersatztexte): ' + ', '.join(x['name'] for x in soll if not x['echt']) + '; Tabellen sind Gerueste; nicht nachgebaute Ausloeser der Datenbank: lernender_* (ausser lernender_zusatz_abgleich), route_* (ausser route_zusatz_abschluss), testsitzung_sterne')
    ist_md5 = {x['name']: x['md5'] for x in ist}
    check('Nachbau: uebung_pruefen_intern md5 2ae0d814a2afc3cb700610bc55b11745 und wdh_aufgabe_waehlen md5 2c3d5198dfbd724c06d0349a22a01689 (Wertungssperre und WDH-LESE vom 17.12.)',
          ist_md5['uebung_pruefen_intern'] == '2ae0d814a2afc3cb700610bc55b11745' and ist_md5['wdh_aufgabe_waehlen'] == '2c3d5198dfbd724c06d0349a22a01689')
    # Expeditionen mit den echten Voraussetzungen in den sechs Themen
    for xid in sorted({x for x, _, _ in EXP_ECHT}):
        v = json.dumps([{'lernziel': a, 'thema_id': b, 'thema_schluessel': 'x'} for x, a, b in EXP_ECHT if x == xid])
        S.ok('basis', f"insert into schule.expedition (id, schluessel, klasse, titel, einleitung, grafik, voraussetzungen, status) values ({xid}, 'x{xid}', '{{\"gym_by\": 5}}', 'Expedition {xid}', 'x', null, '{v}', 'freigegeben');"
                      f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool, typ, expedition_id, teil, freigegeben) "
                      f"values (null, {[b for x, a, b in EXP_ECHT if x == xid][0]}, null, 'uebung', 2, null, 'zahl', '{{\"text\": \"x\"}}', '{{\"wert\": 1}}', 'x', 1, 'expedition', 'direkt', {xid}, 'T1', true);")
    S.ok('basis', "insert into schule.kontinent (id, schluessel, titel, reihenfolge) select distinct kontinent_id, 'k' || kontinent_id, 'Kontinent ' || kontinent_id, kontinent_id from schule.reise_land where kontinent_id is not null on conflict do nothing;"
                  "insert into schule.reise_kontinent select distinct kontinent_id, 'reise' || kontinent_id, kontinent_id from schule.reise_land where kontinent_id is not null on conflict do nothing;"
                  "insert into schule.block_thema (block_id, thema_id, reihenfolge) select e.block_id, e.thema_id, 1 from schule.einheit e where e.id in (25, 60, 85, 307, 17, 33) and not exists (select 1 from schule.block_thema b where b.block_id = e.block_id and b.thema_id = e.thema_id);"
                  "select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), 5000000);")      # neue Aufgaben der Pakete bekommen Kennungen ab 5 000 001: in keiner Antwort mit anderen Zahlen zu verwechseln


def kinder(S, db, e, block, alt_lz, gruppe, basis_id):
    """vier Kinder je Gruppe: fertig (alle alten Etappen gelandet, Flugtest echt bestanden), bereit (alle gelandet, kein Test), mitten (zwei gelandet, drei falsche Antworten), neu (nur gelesen)"""
    k = {'fertig': basis_id, 'bereit': basis_id + 1, 'mitten': basis_id + 2, 'neu': basis_id + 3}
    for x in k.values():
        kind(S, db, x, gruppe)
        S.ok(db, f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) select {x}, 'Mathematik', current_date - n, 'Europe/Berlin' from generate_series(1, 8) n on conflict do nothing;"
                 f"insert into schule.route (lernender_id, block_id, position, art, status) values ({x}, {block}, 3, 'normal', 'offen');")
        lesen(S, db, x, e)
    for x in (k['fertig'], k['bereit']):
        assert all(lande(S, db, x, e, l) for l in alt_lz), 'Landung alter Etappen'
    r = start(S, db, k['fertig'], e); assert r.get('ok'), r
    ab = abgeben(S, db, r['sitzung_id'], k['fertig']); assert ab.get('ok') and ab['richtig'] == ab['gesamt'], ab
    for l in alt_lz[:2]: assert lande(S, db, k['mitten'], e, l)
    for a in S.ok(db, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{alt_lz[2]}' and pool = 'uebung' and freigegeben order by stufe, reihenfolge limit 3;").split('\n'):
        antworten(S, db, k['mitten'], a, richtig=False)
    # Vorrichtung: Antworten neun Tage alt (ausserhalb der Wiederholungs-Sperre der letzten Lerntage), Karten faellig
    S.ok(db, "update schule.versuch set am = am - interval '9 days'; delete from schule.lerntag where datum >= current_date; update schule.cockpit_np_erstwert set am = am - interval '9 days', zeile_am = zeile_am - interval '9 days';"
             "update schule.karte_stand set faellig_am = now() - interval '2 days', wdh_ab = now() - interval '9 days', sitzt_am = now() - interval '9 days', zuletzt = now() - interval '9 days' where sitzt;")
    for x in k.values(): lesen(S, db, x, e)      # einmal lesen: das echte Lesen entscheidet offene erste Anlaeufe (aelter als 30 Minuten) und gibt Mischkarten aus; danach ist der Stand ruhig
    return k, ab


ZUS_KIND = 7200


def zusatz_lesen(S, db, kids, e, thema, block):
    """Zusatzflug-, Schuljahr-, Kind-S1- und Flug-Auskuenfte (echte Texte aus h3_t3_live3) je Kind"""
    o = {}
    for nm, kid in kids.items():
        p = nm + '/'
        for f, a in (('zusatz_eingeplant', f'{kid}, {thema}'), ('zusatz_ort', f'{kid}, {block}'), ('zusatz_plan_json', kid), ('zusatz_gelandet', f'{kid}, {e}'), ('schuljahr_stand', kid), ('schuljahr_fluege', kid),
                     ('schuljahr_fluege_alle', f'{kid}, true'), ('kind_s1_landungen', kid), ('kind_s1_tage', f'{kid}, current_date'), ('kind_s1_flug_gesetzt', f'{kid}, {e}'), ('naechster_flug', f'{kid}, null'),
                     ('thema_stufe', f'{kid}, {thema}'), ('ort_stand', f'{kid}, {block}')):
            o[p + f] = aufruf(S, db, f, a)
        sz = S.ok(db, f"select coalesce(max(testsitzung_id), 0) from schule.versuch where lernender_id = {kid} and testsitzung_id is not null")
        if sz != '0': o[p + 'flug_abschluss'] = aufruf(S, db, 'flug_abschluss', f'{kid}, {sz}')
    return o


ZUS_FP = """select md5(coalesce((select string_agg((to_jsonb(z) - 'am')::text, '|' order by z.lernender_id, z.thema_id) from schule.zusatz_geschafft z), '') || '#' ||
  coalesce((select string_agg((to_jsonb(s) - 'id' - 'am')::text, '|' order by s.lernender_id, s.grund, s.bezug, s.menge) from schule.sterne s), '') || '#' ||
  coalesce((select string_agg((to_jsonb(r) - 'id' - 'geaendert_am')::text, '|' order by r.lernender_id, r.block_id, r.art) from schule.route r), '') || '#' ||
  coalesce((select string_agg((to_jsonb(f) - 'am')::text, '|' order by f.lernender_id, f.einheit_id) from schule.flug_erstabschluss f), ''))"""


def zusatz(S, db, key, e, thema, block, alt_lz, lzs, kids):
    """Auflage 2243 D: Zusatzflug (Thema der Einheit als Zusatz eingeplant, wie Einheit 85 bei Kind 1 und Kind 2 und 307 bei Kind 2) im Nachbau mit den echten Funktionstexten:
    Stand V gegen Stand U wortgleich, Landung der letzten alten Etappe loest den Zusatz-Abschluss (Ausloeser karte_zusatz_abschluss) in V und U gleich aus."""
    tag = f'Einheit {e} Zusatzflug'
    dz = S.klon(db)
    S.ok(dz, f"update schule.thema set zusatz = array['gym_by'] where id = {thema};")
    kind(S, dz, ZUS_KIND, 'gym_by')
    S.ok(dz, f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) select {ZUS_KIND}, 'Mathematik', current_date - n, 'Europe/Berlin' from generate_series(1, 8) n on conflict do nothing;"
             f"insert into schule.route (lernender_id, block_id, position, art, status) values ({ZUS_KIND}, {block}, 3, 'normal', 'offen');")
    lesen(S, dz, ZUS_KIND, e)
    for l in alt_lz[:-1]: assert lande(S, dz, ZUS_KIND, e, l), ('Landung', l)
    alle = dict(kids, zusatz=ZUS_KIND)
    check(f'{tag}: Thema im Nachbau als Zusatz eingeplant (zusatz_eingeplant = true), Zusatz-Kind hat {len(alt_lz) - 1} von {len(alt_lz)} alten Etappen gelandet', aufruf(S, dz, 'zusatz_eingeplant', f'{ZUS_KIND}, {thema}') is True)
    dzv = S.klon(dz)
    V = zusatz_lesen(S, dz, alle, e, thema, block)
    fehl = {n: v['FEHLER'] for n, v in V.items() if isinstance(v, dict) and 'FEHLER' in v}
    check(f'{tag} V: alle {len(V)} Auskuenfte (zusatz_*, schuljahr_*, kind_s1_*, naechster_flug, flug_abschluss, thema_stufe, ort_stand) laufen ohne Fehler', not fehl, fehl)
    rc, out = paket(S, dz, key, 'u'); assert rc == 0 and 'ABBRUCH' not in out, out[-300:]
    nu = neu_ids(S, dz, e, lzs)
    U = zusatz_lesen(S, dz, alle, e, thema, block)
    ungleich = [n for n in V if jtext(V[n]) != jtext(U[n])]
    check(f'{tag} U (Unsichtbar): alle {len(V)} Auskuenfte fuer {len(alle)} Kinder (davon eines mit Zusatzflug) WORTGLEICH zum Stand vor Paket U; keine Kennung einer neuen Aufgabe',
          not ungleich and not any(alle_zahlen(v) & set(nu) for v in U.values()), [(n, diff(V[n], U[n])) for n in ungleich[:3]])
    for d in (dzv, dz): assert lande(S, d, ZUS_KIND, e, alt_lz[-1]), 'Landung letzte Etappe'
    gv, gu = S.ok(dzv, ZUS_FP), S.ok(dz, ZUS_FP)
    zg = S.ok(dz, f"select count(*) from schule.zusatz_geschafft where lernender_id = {ZUS_KIND} and thema_id = {thema}")
    check(f'{tag} U: Landung der letzten alten Etappe bucht den Zusatz-Abschluss (Ausloeser) ohne und mit Paket U GLEICH (zusatz_geschafft, Sterne, Route, Flug-Stempel md5-gleich); gebucht: {zg}', gv == gu and zg == '1', (gv, gu, zg))
    V2, U2 = zusatz_lesen(S, dzv, alle, e, thema, block), zusatz_lesen(S, dz, alle, e, thema, block)
    import re
    oz = lambda x: re.sub(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(\.\d+)?[+-]\d\d:\d\d', 'ZEIT', jtext(x))   # die Landung lief in zwei Klonen nacheinander: nur die Zeitstempel unterscheiden sich
    ungleich = [n for n in V2 if oz(V2[n]) != oz(U2[n])]
    check(f'{tag} U: nach dem Zusatz-Abschluss alle Auskuenfte ohne/mit Paket U wortgleich (bis auf die Zeitstempel der Landung)', not ungleich, [(n, diff(V2[n], U2[n])) for n in ungleich[:3]])
    rc, out = paket(S, dz, key, 's'); assert rc == 0 and 'ABBRUCH' not in out, out[-300:]
    S3 = zusatz_lesen(S, dz, alle, e, thema, block)
    zp = [x for x in S3['zusatz/zusatz_plan_json'] if x.get('thema_id') == thema]
    beob(f'{tag} S (Wirkung, nur beobachtet): Zusatz-Kind nach Paket S', {'zusatz_gelandet': S3['zusatz/zusatz_gelandet'], 'plan': [{k: x.get(k) for k in ('etappen', 'gelandet', 'geschafft')} for x in zp],
         'zusatz_geschafft_bleibt': S.ok(dz, f"select count(*) from schule.zusatz_geschafft where lernender_id = {ZUS_KIND} and thema_id = {thema}")})
    ZAHLEN.setdefault(key, {})['zusatzflug_nach_S'] = {'zusatz_gelandet': S3['zusatz/zusatz_gelandet'], 'plan': [{k: x.get(k) for k in ('etappen', 'gelandet', 'geschafft')} for x in zp]}


def einheit(S, key):
    G.use(key); P = G.P; e = P['eid']; lzs = list(P['lz'])
    alt_lz = [x['lernziel'] for x in P['inhalt_alt']['etappen']]; neu_lz_alle = [x['lernziel'] for x in P['inhalt_neu']['etappen']]
    b0, b1 = P['inhalt_alt']['bewertung'], P['inhalt_neu']['bewertung']
    tag = f'Einheit {e}'
    print(f"\n######## {tag}: neue Etappen {lzs} ########")
    db = S.klon('basis')
    thema, block = int(S.ok(db, f'select thema_id from schule.einheit where id = {e}')), int(S.ok(db, f'select block_id from schule.einheit where id = {e}'))
    gruppen = ['gym_by'] + (['rs_I'] if key == '307' else [])
    K = {}; AB = {}
    for gi, g in enumerate(gruppen): K[g], AB[g] = kinder(S, db, e, block, alt_lz, g, 7000 + 10 * gi)
    kids = {f'{g}:{n}': x for g in gruppen for n, x in K[g].items()}
    S.ok(db, "insert into schule.lernender (id, ist_test, zeitzone, schulart, zweig, klasse) values (7900, true, 'Europe/Berlin', 'gym_by', null, 7);")
    lesen(S, db, 7900, e)
    Z = ZAHLEN.setdefault(key, {})
    Z['flugtest_fragen_vorher'] = AB['gym_by']['gesamt']
    for g in gruppen: Z[f'flugtest_vorher_alles_richtig_einheit_abgeschlossen[{g}]'] = AB[g].get('einheit_abgeschlossen')
    # ============ Stand V
    fpk = lambda: kind_fp(S, db, list(kids.values()))
    f0 = fpk(); V = lesewege(S, db, kids, e, thema, block, alt_lz + lzs)
    fehl = {n: v['FEHLER'] for n, v in V.items() if isinstance(v, dict) and 'FEHLER' in v}
    check(f'{tag} V: alle {len(V)} Lese-Aufrufe laufen ohne Fehler und aendern keine Zeile der {len(kids)} Kinder', not fehl and fpk() == f0, fehl)
    zusatz(S, db, key, e, thema, block, alt_lz, lzs, kids)
    Vz = zusatz_lesen(S, db, kids, e, thema, block)
    # ============ Paket U
    rc, out = paket(S, db, key, 'u', echt=True)
    check(f'{tag}: Paket U UNVERAENDERT am Nachbau bricht an der Funktionsbindung ab (Nachbau hat nur einen Teil der gebundenen Funktionen)', rc != 0 and 'Funktionen, die Aufgaben lesen' in out, out[-300:])
    rc, out = paket(S, db, key, 'u')
    check(f'{tag}: Paket U eingespielt (Dateitext unveraendert bis auf die Zeile der Funktionsbindung = Werte des Nachbaus); alle {len(BINDUNG["nachbau_gleich"])} gebundenen Funktionen des Nachbaus md5-gleich zur Bindung', not BINDUNG['nachbau_anders'] and len(BINDUNG['nachbau_gleich']) > 70 and rc == 0 and 'ABBRUCH' not in out, out[-300:])
    nu = neu_ids(S, db, e, lzs); n_neu = len(P['rows'])
    check(f'{tag} U: {n_neu} neue Aufgaben in der Tabelle, alle freigegeben = false; Inhalt, Staedte und Kann-Saetze unveraendert; keine Zeile der Kinder geaendert',
          len(nu) == n_neu and S.ok(db, f"select count(*) filter (where freigegeben) from schule.aufgabe where id = any(array{sorted(nu)}::bigint[])") == '0'
          and S.ok(db, f'select md5(inhalt::text) from schule.einheit where id = {e}') == P['m_alt'] and fpk() == f0, len(nu))
    U = lesewege(S, db, kids, e, thema, block, alt_lz + lzs)
    Uz = zusatz_lesen(S, db, kids, e, thema, block)
    ungleich_z = [n for n in Vz if jtext(Vz[n]) != jtext(Uz[n])]
    check(f'{tag} U (Unsichtbar): Zusatzflug-, Schuljahr-, Kind-S1-, Flug-Auskuenfte ({len(Vz)}) wortgleich, keine neue Kennung', not ungleich_z and not any(alle_zahlen(v) & set(neu_ids(S, db, e, lzs)) for v in Uz.values()), ungleich_z[:4])
    ungleich = [n for n in V if jtext(V[n]) != jtext(U[n]) and not any(z in n for z in ZUFALL)]
    check(f'{tag} U (Unsichtbar): alle {len(V)} Lese-Auskuenfte (Etappenliste, Uebungsauswahl und Erklaerkarten in einheit_lesen_intern, Wiederholung, Mischkarten-Wahl, Nachpruefung, Nachtest-Auswahl, Flugtest-Auskunft, Cockpit, Eltern-Ueberblick, '
          f'Reisekarte, Lehrplan, Expeditionen) sind fuer alle {len(kids)} Kinder WORTGLEICH zum Stand vor dem Paket (ohne die {sum(1 for n in V if any(z in n for z in ZUFALL))} Auskuenfte mit Zufallswahl; fuer sie gilt die Suche nach Kennungen)', not ungleich and fpk() == f0, [(n, diff(V[n], U[n])[:2]) for n in ungleich[:3]])
    treffer = {n: sorted(alle_zahlen(v) & set(nu))[:3] for n, v in U.items() if alle_zahlen(v) & set(nu)}
    check(f'{tag} U (Unsichtbar): in keiner der {len(U)} Auskuenfte steht irgendwo die Kennung einer der {len(nu)} neuen Aufgaben (Suche ueber alle Zahlen der Antwort); keine nennt eine neue Etappe (als Schluessel oder unter lernziel/lz/etappe/etappen; Namen, die schon eine ALTE Etappe einer der sechs Einheiten traegt – sachaufgabe in Einheit 25 –, sind durch den Wortvergleich abgedeckt)',
          not treffer and not any(etappe_genannt(v, lz) for v in U.values() for lz in lzs if lz not in ALT_NAMEN), treffer or [(n, lz) for n, v in U.items() for lz in lzs if lz not in ALT_NAMEN and etappe_genannt(v, lz)][:4])
    check(f'{tag} U (Unsichtbar): keine ausgegebene Mischkarte (misch_ausgabe) zeigt auf eine neue Aufgabe', S.ok(db, f"select count(*) from schule.misch_ausgabe where aufgabe_id = any(array{sorted(nu)}::bigint[])") == '0')
    for lz in lzs:
        leer = {f: [U[f'{n}/{f}/{lz}'] for n in kids] for f in ('wdh_aufgabe_da', 'wdh_aufgabe_waehlen', 'wdh_aufgabe_waehlen_misch', 'nachtest_auswahl', 'cockpit_neue_aufgabe', 'cockpit_nachpruefung')}
        check(f'{tag} U (Unsichtbar) Etappe {lz}: gezielte Abfrage der NEUEN Etappe liefert nichts: Wiederholung (wdh_aufgabe_da false, wdh_aufgabe_waehlen null, auch als Mischkarte), Nachtest-Auswahl leer, '
              f'Nachpruefung/neue Aufgabe fuer die Besprechung leer; wdh_aufgabe_da(Einheit, Etappe) false',
              all(x is False for x in leer['wdh_aufgabe_da']) and all(x is None for x in leer['wdh_aufgabe_waehlen'] + leer['wdh_aufgabe_waehlen_misch']) and all(x in ([], None) for x in leer['nachtest_auswahl'])
              and all(x in ([], None) for x in leer['cockpit_neue_aufgabe']) and all(not (alle_zahlen(x) & set(nu)) for x in leer['cockpit_nachpruefung']) and U[f'wdh_aufgabe_da2/{lz}'] is False,
              {f: v[:2] for f, v in leer.items()})
    # schreibende Wege im Klon: Mischkarten, Wiederholung, Tests
    dbu = S.klon(db)
    g = 'gym_by'; kf, kb, km, kn = (K[g][x] for x in ('fertig', 'bereit', 'mitten', 'neu'))
    wege = {}
    for nm, kid in (('fertig', kf), ('bereit', kb), ('mitten', km)):
        wege[f'Mischkarten {nm}'] = alle_zahlen(S.j(dbu, f"select coalesce(schule.mischkarten({kid}, {e}, 50)::text, '[]');"))
        wege[f'Wiederholung {nm}'] = alle_zahlen(S.j(dbu, f"select schule.wiederholung_intern({kid}, '{{}}'::jsonb, false)::text;"))
    rb = start(S, dbu, kb, e); wege['Flugtest-Start (Kind bereit)'] = alle_zahlen(rb)
    check(f'{tag} U: Flugtest des Kindes "bereit" hat weiter {len(alt_lz)} Fragen (eine je alter Etappe), keine neue', rb.get('ok') is True and len(rb['aufgaben']) == len(alt_lz) and not ({a['id'] for a in rb['aufgaben']} & set(nu)), rb)
    abf = abgeben(S, dbu, rb['sitzung_id'], kb, richtig=False); wege['Flugtest-Ergebnis falsch (Kind bereit)'] = alle_zahlen(abf)
    rk = start(S, dbu, kb, e, 'korrektur'); wege['Korrektur-Start (Kind bereit)'] = alle_zahlen(rk)
    rn = start(S, dbu, kf, e, 'nachtest'); wege['Nachtest-Start (Kind fertig)'] = alle_zahlen(rn)
    rc, o, err = S.run(dbu, f"select schule.test_starten_intern({kf}, '{{\"einheit_id\": {e}, \"art\": \"blocktest\"}}');")
    check(f'{tag} U: Kind "fertig" (Flugtest bestanden) bekommt KEINEN Nachtragstest (Meldung "Der Blocktest ist schon abgeschlossen")', rc != 0 and 'Der Blocktest ist schon abgeschlossen' in err, err[-200:])
    for w, ids in wege.items():
        check(f'{tag} U (Unsichtbar) schreibender Weg "{w}": keine Kennung einer neuen Aufgabe ({len(ids)} Zahlen in der Antwort)', not (ids & set(nu)), sorted(ids & set(nu))[:3])
    check(f'{tag} U: Gegenprobe – Mischkarten und Wiederholung des Kindes "fertig" liefern ueberhaupt Aufgaben (alte)', len(wege['Mischkarten fertig']) > 2 and len(wege['Wiederholung fertig']) > 2, {w: len(v) for w, v in wege.items()})
    # Wertungssperre: Antwort auf die Kennung einer unsichtbaren Aufgabe
    vers = lambda d: int(S.ok(d, 'select count(*) from schule.versuch;'))
    fpu = S.ok(dbu, E.FPQ); res = {}
    for pl in ('uebung', 'bonus', 'test', 'korrektur', 'sicherung'):
        a = next(i for i in sorted(nu) if nu[i] == pl); res[pl] = antworten(S, dbu, km, a).get('FEHLER', 'GEWERTET')
    check(f'{tag} U (Wertungssperre): Antwort eines echten Kindes auf die Kennung einer unsichtbaren Aufgabe wird in allen fuenf Pools abgewiesen, nichts gebucht (alle Tabellen md5-gleich)',
          all(v != 'GEWERTET' for v in res.values()) and 'noch nicht freigegeben' in res['uebung'] and 'noch nicht freigegeben' in res['bonus'] and S.ok(dbu, E.FPQ) == fpu, res)
    beob(f'{tag} U Meldungen der Wertungssperre je Pool', res)
    a_u = next(i for i in sorted(nu) if nu[i] == 'uebung')
    rt = antworten(S, dbu, 7900, a_u)
    beob(f'{tag} U Testkonto antwortet auf eine unsichtbare Uebung', {x: rt.get(x) for x in ('ok', 'richtig', 'FEHLER') if x in rt})
    if 'FEHLER' not in rt:
        rc, out = paket(S, dbu, key, 's', 'probe')
        check(f'{tag} U: nach einer GEWERTETEN Antwort des Testkontos auf eine unsichtbare Aufgabe bricht Paket S ab (Waechter: Versuch auf neue Aufgabe)', rc != 0 and 'ABBRUCH' in out and 'PROBELAUF' not in out, out[-300:])
    Z['testkonto_antwort_unsichtbar'] = 'abgewiesen' if 'FEHLER' in rt else 'gewertet (Paket S bricht dann ab)'
    # ============ Paket S
    vorS = {n: S.ok(db, f"select coalesce(string_agg(lernziel || ':' || pflicht || ':' || status, ',' order by lernziel), '') from schule.lernziel_stand where lernender_id = {x} and einheit_id = {e}") for n, x in kids.items()}
    rc, out = paket(S, db, key, 's')
    check(f'{tag}: Paket S (Dateitext bis auf die Bindungszeile) eingespielt; Inhalt-md5 = Zielwert; keine Zeile der Kinder geaendert', rc == 0 and 'ABBRUCH' not in out and S.ok(db, f'select md5(inhalt::text) from schule.einheit where id = {e}') == P['m_neu'] and fpk() == f0, out[-300:])
    test_neu = {lz: [i for i in sorted(nu) if nu[i] == 'test' and S.ok(db, f'select variante_gruppe from schule.aufgabe where id = {i}') == lz] for lz in lzs}
    Sx = lesewege(S, db, kids, e, thema, block, alt_lz + lzs)
    fehl = {n: v['FEHLER'] for n, v in Sx.items() if isinstance(v, dict) and 'FEHLER' in v}
    check(f'{tag} S: alle {len(Sx)} Lese-Aufrufe laufen ohne Fehler', not fehl, fehl)
    Z['etappen'] = f"{len(alt_lz)} -> {len(Sx['etappen_alle'])}"
    check(f'{tag} S: etappen_alle = Reihenfolge des neuen Inhalts', Sx['etappen_alle'] == neu_lz_alle, Sx['etappen_alle'])
    Z['test_aufgaben_frei'] = S.ok(db, f"select count(*) from schule.aufgabe where einheit_id = {e} and pool = 'test' and freigegeben")
    for g in gruppen:
        kf, kb, km, kn = (K[g][x] for x in ('fertig', 'bereit', 'mitten', 'neu')); p = lambda n, f: (U[f'{g}:{n}/{f}'], Sx[f'{g}:{n}/{f}'])
        pf0, pf1 = p('neu', 'pflicht_lernziele'); pflicht_neu = [lz for lz in lzs if lz in (pf1 or [])]
        Z[f'pflichtziele[{g}]'] = f'{len(pf0 or [])} -> {len(pf1 or [])}'; Z[f'neue_pflicht[{g}]'] = pflicht_neu; Z[f'neue_kuer[{g}]'] = [lz for lz in lzs if lz not in pflicht_neu]
        soll_pf = E.pflicht_soll(P['inhalt_neu'], g)
        check(f'{tag} [{g}] S: Pflichtziele {len(pf0 or [])} -> {len(pf1 or [])}; neu in der Pflicht: {pflicht_neu}; Kuer: {[lz for lz in lzs if lz not in pflicht_neu]} (wie die Liste der Gruppe im neuen Inhalt)',
              sorted(pf1 or []) == sorted(soll_pf) and sorted(pf0 or []) == sorted(E.pflicht_soll(P['inhalt_alt'], g)), (pf0, pf1))
        # Zielstaende entstehen beim Lesen
        zs = {n: S.ok(db, f"select coalesce(string_agg(lernziel || ':' || pflicht || ':' || status, ',' order by lernziel), '') from schule.lernziel_stand where lernender_id = {x} and einheit_id = {e} and lernziel = any(array{lzs})") for n, x in K[g].items()}
        check(f'{tag} [{g}] S: das Lesen der Einheit legt fuer jedes Kind die Zielstaende der neuen Etappen an (offen; Pflicht wie die Liste), alte Zielstaende unveraendert',
              all(v == ','.join(f"{lz}:{'true' if lz in pflicht_neu else 'false'}:offen" for lz in sorted(lzs)) for v in zs.values())
              and all(S.ok(db, f"select coalesce(string_agg(lernziel || ':' || pflicht || ':' || status, ',' order by lernziel), '') from schule.lernziel_stand where lernender_id = {x} and einheit_id = {e} and not lernziel = any(array{lzs})") == vorS[f'{g}:{n}'] for n, x in K[g].items()), zs)
        # Flug-/Ort-Stand (Route)
        st = {f: p('fertig', f) for f in ('thema_stand', 'ort_stand', 'test_bereit', 'cockpit_s3_flug', 'thema_stufe')}
        Z[f'fertig_thema_stand[{g}]'] = f"{st['thema_stand'][0]} -> {st['thema_stand'][1]}"; Z[f'fertig_ort_abgeschlossen[{g}]'] = f"{st['ort_stand'][0].get('abgeschlossen')} -> {st['ort_stand'][1].get('abgeschlossen')}"
        Z[f'fertig_test_art[{g}]'] = f"{st['test_bereit'][0].get('test_art')} -> {st['test_bereit'][1].get('test_art')}"
        beob(f'{tag} [{g}] S Kind "fertig": thema_stand, ort_stand, test_bereit, cockpit_s3_flug vorher -> nachher',
             {'thema_stand': st['thema_stand'], 'ort_abgeschlossen': [x.get('abgeschlossen') for x in st['ort_stand']], 'test_bereit': [{k: x.get(k) for k in ('test_bereit', 'test_art', 'offene_etappen', 'laeuft')} for x in st['test_bereit']],
              'cockpit_s3_flug': [{k: x.get(k) for k in ('art', 'stufe', 'gelandet', 'etappen_gesamt')} for x in st['cockpit_s3_flug']]})
        if pflicht_neu:
            check(f'{tag} [{g}] S (Pflicht-Etappe neu): Kind mit bestandenem Flugtest: Flug "erledigt" -> wieder offen/laeuft, Ort nicht mehr abgeschlossen, Testart "nachtrag" mit den offenen Etappen {pflicht_neu}',
                  st['thema_stand'][0] == 'erledigt' and st['thema_stand'][1] != 'erledigt' and st['ort_stand'][0].get('abgeschlossen') is True and st['ort_stand'][1].get('abgeschlossen') is False
                  and st['test_bereit'][1].get('test_art') == 'nachtrag' and sorted(x['lernziel'] for x in st['test_bereit'][1].get('offene_etappen', [])) == sorted(pflicht_neu), st['test_bereit'][1])
        else:
            check(f'{tag} [{g}] S (nur Kuer-Etappen neu): Kind mit bestandenem Flugtest: Flug bleibt "erledigt", Ort-Stand unveraendert (abgeschlossen {st["ort_stand"][0].get("abgeschlossen")}), keine Testart (kein Nachtragstest)',
                  list(st['thema_stand']) == ['erledigt', 'erledigt'] and st['ort_stand'][1].get('abgeschlossen') == st['ort_stand'][0].get('abgeschlossen') and jtext(st['ort_stand'][0]) == jtext(st['ort_stand'][1])
                  and st['test_bereit'][1].get('test_art') is None and not st['test_bereit'][1].get('test_bereit'), st)
        # alte Etappen unveraendert in allen Auskuenften der Kinder: Karten, Wiederholung, Nachpruefung
        gleich_alt = [f'{g}:{n}/{f}/{lz}' for n in K[g] for lz in alt_lz for f in ('wdh_aufgabe_da', 'nachtest_auswahl', 'cockpit_neue_aufgabe', 'cockpit_nachpruefung', 'karte_ziel')]
        check(f'{tag} [{g}] S: fuer die {len(alt_lz)} ALTEN Etappen sind Wiederholungs-Vorrat, Nachtest-Auswahl, Nachpruefung und Karten-Ziel bei allen Kindern unveraendert ({len(gleich_alt)} Auskuenfte)',
              all(jtext(U[x]) == jtext(Sx[x]) for x in gleich_alt), [x for x in gleich_alt if jtext(U[x]) != jtext(Sx[x])][:4])
        ex_gleich = [f for f in ('expeditionen_kind', 'expedition_stand', 'expedition_wartend', 'expedition_staffel') for n in K[g] if jtext(U[f'{g}:{n}/{f}']) != jtext(Sx[f'{g}:{n}/{f}'])]
        check(f'{tag} [{g}] S: Expeditionen (Voraussetzungen, Angebote, Staffel) fuer alle Kinder unveraendert; Katalog unveraendert', not ex_gleich and jtext(U['expeditionen_alle']) == jtext(Sx['expeditionen_alle']), ex_gleich)
        ck = [f for f in ('cockpit_lesen', 'cockpit_bearbeitungen', 'cockpit_besprochen_stand', 'cockpit_np_karten', 'cockpit_besprechung_lesen', 'nachbessern', 'misch_takt') for n in K[g] if jtext(U[f'{g}:{n}/{f}']) != jtext(Sx[f'{g}:{n}/{f}'])]
        beob(f'{tag} [{g}] S: Auskuenfte, die sich durch Paket S aendern (ohne Antwort eines Kindes), unter Cockpit/Nachbessern/Misch-Takt', sorted(set(ck)) or 'keine')
        Z[f'geaendert_cockpit_misch[{g}]'] = sorted(set(ck))
        neu_in_misch = {n: sorted(alle_zahlen(Sx[f'{g}:{n}/mischkarten_waehlen']) & set(nu)) for n in K[g]}
        check(f'{tag} [{g}] S: Mischkarten-Wahl enthaelt fuer kein Kind eine neue Aufgabe, solange die neue Etappe nicht gelandet ist', not any(neu_in_misch.values()), neu_in_misch)
        for lz in lzs:
            w = {n: (Sx[f'{g}:{n}/wdh_aufgabe_da/{lz}'], Sx[f'{g}:{n}/wdh_aufgabe_waehlen/{lz}']) for n in K[g]}
            beob(f'{tag} [{g}] S Etappe {lz}: Wiederholungs-Vorrat (wdh_aufgabe_da, wdh_aufgabe_waehlen) je Kind – nur relevant, wenn die Karte der Etappe sitzt', w)
        # ---- schreibende Folgen im Klon
        d = S.klon(db)
        # Kind "bereit" (alle alten gelandet, kein Test): Flugtest
        rb = start(S, d, kb, e)
        offen_b = sorted(x['lernziel'] for x in rb.get('offene_etappen', []))
        Z[f'bereit_wartet_auf[{g}]'] = offen_b
        check(f'{tag} [{g}] S Kind "bereit" (alle alten Etappen gelandet, noch kein Flugtest): Start verweigert (etappen_offen) – der ERSTE Flugtest wartet auf ALLE neuen Etappen, Pflicht UND Kuer: {offen_b} '
              f'(Regel FT-A in test_bereit: Flugtest erst, wenn alle Etappen der Einheit geschafft sind)', rb.get('ok') is False and rb.get('grund') == 'etappen_offen' and offen_b == sorted(lzs), rb)
        for lz in lzs: assert lande(S, d, kb, e, lz), ('Landung neue Etappe', lz)
        rb = start(S, d, kb, e)
        ids_b = [a['id'] for a in rb.get('aufgaben', [])]
        Z[f'flugtest_fragen_nachher[{g}]'] = len(ids_b); Z[f'flugtest_neue_fragen[{g}]'] = len(set(ids_b) & set(nu))
        check(f'{tag} [{g}] S Flugtest (Erstflug) nachher: {len(ids_b)} Fragen statt {len(alt_lz)} = eine je Etappe, darunter die Test-Aufgaben ALLER {len(lzs)} neuen Etappen (auch der Kuer-Etappen {[lz for lz in lzs if lz not in pflicht_neu]})',
              rb.get('ok') is True and len(ids_b) == len(alt_lz) + len(lzs) and all(set(test_neu[lz]) <= set(ids_b) for lz in lzs), rb if not rb.get('ok') else ids_b)
        kuer_neu = [lz for lz in lzs if lz not in pflicht_neu]
        if kuer_neu and rb.get('ok'):
            # Kuer-Frage falsch, alles andere richtig: zaehlt die Kuer-Frage fuer das Bestehen?
            for a in ids_b:
                falsch = a in [t for lz in kuer_neu for t in test_neu[lz]]
                fa = E.falsch_antwort(S, d, a) if falsch else None
                if falsch and not fa: continue          # kein formal gueltiger falscher Wert (Lueckentext): Frage bleibt unbeantwortet = falsch
                ant = f"'{fa}'::jsonb" if falsch else f"(select {ANTW} from schule.aufgabe a where a.id = {a})"
                S.ok(d, f"select schule.test_antwort_intern({kb}, jsonb_build_object('sitzung_id', {rb['sitzung_id']}, 'aufgabe_id', {a}, 'antwort', {ant}));")
            ab = S.j(d, f"select schule.test_abschliessen_intern({kb}, jsonb_build_object('sitzung_id', {rb['sitzung_id']}))::text;")
            zk = S.ok(d, f"select coalesce(string_agg(lernziel || ':' || pflicht || ':' || status, ','), '') from schule.lernziel_stand where lernender_id = {kb} and einheit_id = {e} and lernziel = any(array{kuer_neu})")
            beob(f'{tag} [{g}] S Flugtest mit FALSCHER Antwort nur auf die Frage(n) der neuen Kuer-Etappe(n), sonst alles richtig',
                 {'richtig': ab.get('richtig'), 'gesamt': ab.get('gesamt'), 'einheit_abgeschlossen': ab.get('einheit_abgeschlossen'), 'flug_geschafft': ab.get('flug_geschafft'), 'ergebnis': ab.get('ergebnis'), 'quote': ab.get('quote'), 'zielstand_kuer': zk,
                  'thema_stand': aufruf(S, d, 'thema_stand', f'{kb}, {thema}')})
            Z[f'kuer_frage_falsch[{g}]'] = {'richtig': f"{ab.get('richtig')}/{ab.get('gesamt')}", 'einheit_abgeschlossen': ab.get('einheit_abgeschlossen'), 'zielstand_kuer': zk, 'thema_stand': aufruf(S, d, 'thema_stand', f'{kb}, {thema}')}
        # Kind "fertig": Nachtrag
        n0 = n_sitz(S, d)
        if pflicht_neu:
            r = start(S, d, kf, e)
            check(f'{tag} [{g}] S Kind "fertig": vor der Landung der neuen Pflicht-Etappen kein Nachtragstest (etappen_offen), keine Sitzung', r.get('ok') is False and r.get('grund') == 'etappen_offen' and n_sitz(S, d) == n0, r)
            for lz in pflicht_neu: assert lande(S, d, kf, e, lz), ('Landung neue Etappe', lz)
            r = start(S, d, kf, e); ids_n = [a['id'] for a in r.get('aufgaben', [])]
            Z[f'nachtrag_fragen[{g}]'] = len(ids_n)
            check(f'{tag} [{g}] S Kind "fertig": nach der Landung genau EIN Nachtragstest mit {len(pflicht_neu)} Frage(n) = Test-Aufgabe je neuer Pflicht-Etappe; keine Frage zu neuen Kuer-Etappen',
                  r.get('ok') is True and sorted(ids_n) == sorted(t for lz in pflicht_neu for t in test_neu[lz]) and n_sitz(S, d) == n0 + 1, r)
            ab = abgeben(S, d, r['sitzung_id'], kf)
            check(f'{tag} [{g}] S Kind "fertig": Nachtrag echt bestanden -> Einheit wieder abgeschlossen, Flug wieder "erledigt", Ort wieder abgeschlossen',
                  ab.get('ok') is True and ab.get('einheit_abgeschlossen') is True and aufruf(S, d, 'thema_stand', f'{kf}, {thema}') == 'erledigt' and aufruf(S, d, 'ort_stand', f'{kf}, {block}').get('abgeschlossen') is True, ab)
        else:
            rc, o, err = S.run(d, f"select schule.test_starten_intern({kf}, '{{\"einheit_id\": {e}, \"art\": \"blocktest\"}}');")
            Z[f'nachtrag_fragen[{g}]'] = 0
            check(f'{tag} [{g}] S Kind "fertig" (nur Kuer neu): KEIN Nachtragstest (Meldung "Der Blocktest ist schon abgeschlossen"), keine Sitzung', rc != 0 and 'Der Blocktest ist schon abgeschlossen' in err and n_sitz(S, d) == n0, err[-200:])
        # neue Etappe landen (Kind neu), dann Wiederholung/Mischkarten/Nachpruefung
        lz0 = lzs[0]; lesen(S, d, kn, e)
        ok_l = lande(S, d, kn, e, lz0)
        check(f'{tag} [{g}] S: die neue Etappe {lz0} laesst sich ueber die echte Antwort-Funktion landen (Karte sitzt)', ok_l)
        S.ok(d, f"update schule.versuch set am = am - interval '5 days' where lernender_id = {kn}; update schule.karte_stand set faellig_am = now() - interval '2 days', sitzt_am = now() - interval '5 days' where lernender_id = {kn} and sitzt;")
        wa = aufruf(S, d, 'wdh_aufgabe_waehlen', f"{kn}, {e}, '{lz0}', false"); wd = aufruf(S, d, 'wdh_aufgabe_da', f"{kn}, {e}, '{lz0}'")
        mk = alle_zahlen(S.j(d, f"select coalesce(schule.mischkarten_waehlen({kn}, {e}, 50)::text, '[]');")) & set(nu)
        na = aufruf(S, d, 'cockpit_neue_aufgabe', f"{kn}, {e}, '{lz0}', 1::smallint, null")
        beob(f'{tag} [{g}] S nach Landung der neuen Etappe {lz0}: Wiederholung waehlt', {'wdh_aufgabe_da': wd, 'wdh_aufgabe_waehlen': wa, 'ist_neue_aufgabe': wa in nu, 'mischkarten_neue': len(mk), 'cockpit_neue_aufgabe': na})
        Z[f'wdh_nach_landung[{g}]'] = {'vorrat': wd, 'aufgabe_ist_neu': wa in nu, 'mischkarten_mit_neuen': len(mk)}
    return db


def main():
    S = E.Srv()
    try:
        basis(S)
        for key in KEYS: einheit(S, key)
    finally:
        S.ende()
    print('\nZAHLEN ' + json.dumps(ZAHLEN, ensure_ascii=False))
    print("BINDUNG " + json.dumps({k: (len(v) if k != "fehlt_im_nachbau" else v) for k, v in BINDUNG.items()}, ensure_ascii=False))
    print(f"ERGEBNIS Wege: {E.N['ok']} OK, {E.N['bad']} Fehler (Einheiten {KEYS})")
    sys.exit(1 if E.N['bad'] else 0)


if __name__ == '__main__':
    main()
