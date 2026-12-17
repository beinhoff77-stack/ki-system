#!/usr/bin/env python3
"""Lesewege-Test der Tranche 2 (Einheit 67 einheitsrate, Einheit 19 strecken) VOR und NACH dem ECHTEN ETAPPE-Paket, im Echt-Nachbau (h3_luecken_t2_echt_nachbau.py) plus den ECHTEN Funktionstexten der Lesewege
(h3_luecken_t2_lesewege_nachbau.py, Texte unter tools/tests/h3_t2_live2, md5 geprueft). KEINE echte Datenbank, keine Lerndaten.
Wege: (a) Cockpit "Was wackelt" und Besprechungsseite, (b) Fehlerkarten, (c) Expeditionen, (d) Ueberblick/Etappenlisten der Kinder, Reisekarte, Lehrplan.
Je Weg wird VOR dem Paket und NACH dem Paket aufgerufen: nichts bricht ab, die neue Etappe erscheint (Titel, Platz, Pflicht), bestehende Staende der Kinder (Karten, Zielstaende, Versuche, Sterne, Expeditionen) bleiben gleich.
Aufruf: python3 -I tools/tests/h3_luecken_t2_lesewege_test.py    (eigener temporaerer PostgreSQL, Port RB_PG_PORT, Standard 55472; Ausgabe endet mit "Ergebnis: N OK, M Fehler")"""
import json
import os
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
os.environ.setdefault('RB_PG_PORT', '55472')
import h3_luecken_t2_echt_test as T  # noqa: E402
import h3_luecken_t2_lesewege_nachbau as L  # noqa: E402

G, B, N1, N2, AUS = T.G, T.B, T.N1, T.N2, T.AUS
check, beob, kind, lesen, lande, start, abgeben = T.check, T.beob, T.kind, T.lesen, T.lande, T.start, T.abgeben
EXPLORE = os.environ.get('EXPLORE')


def aufruf(S, db, name, args=''):
    """Funktion der Datenbank aufrufen; Rueckgabe JSON oder {'FEHLER': ...}. Mengenfunktionen als Liste."""
    for sql in (f"select coalesce(to_jsonb(schule.{name}({args}))::text, 'null');", f"select coalesce(jsonb_agg(to_jsonb(x)), '[]')::text from schule.{name}({args}) x;"):
        rc, o, e = S.run(db, sql)
        if rc == 0:
            return json.loads(o.split('\n')[-1])
        if 'set-returning' not in e and 'cannot cast' not in e and 'to_jsonb' not in e and 'record' not in e:
            break
    return {'FEHLER': e.split('ERROR:')[-1].strip().split('\n')[0][:300]}


def ohne_neu(x, lz):
    """JSON ohne alles, was die neue Etappe betrifft (Schluessel = lz, Eintraege mit lernziel/lz/etappe = lz, Zeichenketten = lz)"""
    if isinstance(x, dict):
        if any(x.get(k) == lz for k in ('lernziel', 'lz', 'etappe', 'key', 'schluessel')): return None
        return {k: ohne_neu(v, lz) for k, v in x.items() if k != lz and ohne_neu(v, lz) is not None or (k != lz and v is None)}
    if isinstance(x, list):
        return [y2 for y in x for y2 in [ohne_neu(y, lz)] if y2 is not None and y != lz]
    return x


def diff(a, b, pfad='', o=None):
    o = [] if o is None else o
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            if k not in a: o.append((pfad + '/' + k, 'neu', None, b[k]))
            elif k not in b: o.append((pfad + '/' + k, 'weg', a[k], None))
            else: diff(a[k], b[k], pfad + '/' + k, o)
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)): diff(x, y, f'{pfad}[{i}]', o)
    elif a != b: o.append((pfad, 'anders', a, b))
    return o


def kurz(x, n=160):
    return json.dumps(x, ensure_ascii=False)[:n]


EXP_THEMEN = "insert into schule.thema (id, fach, schluessel, unterthema, kurz, klasse_fest, pruefstatus, reihenfolge) values (6, 'Mathematik', 'gleichungen.lgs2', 'x', null, '{}', 'ungeprueft', 90), (17, 'Mathematik', 'zahlen.teilbarkeit', 'x', null, '{}', 'ungeprueft', 91), (53, 'Mathematik', 'messen.koerper_berechnung', 'x', null, '{}', 'ungeprueft', 92), (1, 'Mathematik', 'gleichungen.einfach', 'x', null, '{}', 'ungeprueft', 93) on conflict do nothing;\n" \
             "insert into schule.einheit (id, thema_id, block_id, version, status, schema_version, inhalt, erstellt_von, geprueft_von, geprueft_am, freigegeben_von, freigegeben_am, angelegt_am) select 80 + t, t, 60, 1, 'freigegeben', 1, '{\"etappen\": []}', 'syn', 'syn', now(), 'syn', now(), now() from unnest(array[6, 17, 53, 1]) t on conflict do nothing;"
# Nachbau-Expeditionen: Voraussetzungen WOERTLICH wie die echten (Lernziel, Thema) der Expeditionen, die Thema 26 betreffen (Abfrage 16.12.2026): 5-aquarium (Nr. 4), 8-saftbar (Nr. 21), 6-pizzaabend (Nr. 104, Status entwurf)
EXPEDITIONEN = [
    (4, '5-aquarium', 'freigegeben', [('quader', 53), ('sachaufgaben', 53), ('aufstellen', 1), ('einheit', 26)]),
    (21, '8-saftbar', 'freigegeben', [('verhaeltnis', 5), ('ein_bruch', 5), ('sachaufgabe', 6), ('sach', 26)]),
    (104, '6-pizzaabend', 'entwurf', [('bruchteil_von', 21), ('vergleichen', 21), ('dreisatz', 26), ('vielfache', 17)]),
]


def expeditionen_anlegen(S, db):
    S.ok(db, EXP_THEMEN)
    for i, (xid, schl, st, vor) in enumerate(EXPEDITIONEN):
        v = json.dumps([{'lernziel': a, 'thema_id': b, 'thema_schluessel': 'x'} for a, b in vor])
        S.ok(db, f"insert into schule.expedition (id, schluessel, klasse, titel, einleitung, grafik, voraussetzungen, status) values ({xid}, '{schl}', '{{\"gym_by\": 5}}', 'Titel {schl}', 'x', null, '{v}', '{st}');")
        for k in (1, 2):
            S.ok(db, f"insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool, typ, expedition_id, teil, freigegeben) "
                     f"values (null, 26, null, 'uebung', 2, null, 'zahl', '{{\"text\": \"x\"}}', '{{\"wert\": 1}}', 'x', {k}, 'expedition', 'direkt', {xid}, 'T{k}', true);")


def sitzt(S, db, kid, paare):
    """Karten 'sitzt' fuer (Einheit, Lernziel)-Paare (Vorrichtung fuer Expeditions-Voraussetzungen; echter Auslöser karte_expedition_angebot laeuft)"""
    for e, lz in paare:
        S.ok(db, f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, serie, richtig, falsch, sitzt) values ({kid}, {e}, '{lz}', 3, 3, 0, true) on conflict (lernender_id, einheit_id, lernziel) do update set sitzt = true;")


# Lehrplan-Zuordnung der Themen 26 und 35: (Thema, Schulart, Zweig der Quelle, Klasse, Etappen) WOERTLICH nach der echten Ansicht thema_lage_klasse (Abfrage 16.12.2026, vereinfacht auf eine Quelle je Zeile);
# kein Eintrag nennt einheitsrate oder strecken
LEHRPLAN = [(26, 'gym_by', 'allgemein', 5, ['dreisatz', 'einheit', 'sach']), (26, 'ib_myp', 'myp_beide', 2, ['aenderung', 'dreisatz', 'einheit', 'sach']), (26, 'rs_by', 'allgemein', 5, ['dreisatz', 'einheit']),
            (26, 'rs_by', 'allgemein', 6, ['dreisatz', 'einheit']), (35, 'gym_by', 'allgemein', 9, ['bestimmen', 'extremwert', 'nullstellen', 'parameter', 'punkte', 'scheitel', 'spiegeln', 'umformen']),
            (35, 'ib_myp', 'myp_beide', 4, ['nullstellen', 'scheitel', 'schnittpunkte']), (35, 'rs_by', 'allgemein', 9, ['bestimmen', 'extremwert', 'parameter', 'punkte', 'scheitel', 'schnittpunkte', 'umformen'])]


def lehrplan_anlegen(S, db):
    for i, (th, sa, zw, kl, et) in enumerate(LEHRPLAN):
        S.ok(db, f"insert into schule.quelle (schulart, zweig, jahr_von) values ('{sa}', '{zw}', {kl});"
                 f"insert into schule.eintrag (quelle_id, pfad, art, text, reihenfolge) select max(id), 'p{i}', 'lernbereich', 'Lernbereich {i}', 1 from schule.quelle;"
                 f"insert into schule.zuordnung (id, eintrag_id, thema_id, bezug, pruefstatus, rolle, etappen) select {i + 1}, max(id), {th}, 'haupt', 'ok', 'neu', array[{','.join(repr(x) for x in et)}]::text[] from schule.eintrag;")


def karte_vorbereiten(S, db, e, kids):
    """Reisekarte lesbar machen: Kontinente, Block-Thema-Zuordnung, Route-Zeile je Kind (Nachbau-Geruest, keine echten Daten)"""
    thema_e, block_e = int(S.ok(db, f'select thema_id from schule.einheit where id = {e}')), int(S.ok(db, f'select block_id from schule.einheit where id = {e}'))
    S.ok(db, "insert into schule.kontinent (id, schluessel, titel, reihenfolge) select distinct kontinent_id, 'k' || kontinent_id, 'Kontinent ' || kontinent_id, kontinent_id from schule.reise_land where kontinent_id is not null on conflict do nothing;"
             "insert into schule.reise_kontinent select distinct kontinent_id, 'reise' || kontinent_id, kontinent_id from schule.reise_land where kontinent_id is not null on conflict do nothing;")
    S.ok(db, f"insert into schule.block_thema (block_id, thema_id, reihenfolge) select {block_e}, {thema_e}, 1 where not exists (select 1 from schule.block_thema where block_id = {block_e} and thema_id = {thema_e});")
    for x in kids: S.ok(db, f"insert into schule.route (lernender_id, block_id, position, art, status) values ({x}, {block_e}, 3, 'normal', 'offen');")


def basis_bauen(S):
    """Basis-Datenbank wie im Echt-Test plus Lesewege-Aufsatz; je Teil eine Vorlage tpl_<key>_<fta> mit AUF_A/B/C und RF (bei fta zusaetzlich FT-A). Rueckgabe dict key -> {fta: name}"""
    S.ok('postgres', 'create database basis')
    S.ok('basis', N1.DDL + N1.AW + N1.FB_FUNKTIONEN + N2.daten_sql())
    S.ok('basis', B.COLS); S.ok('basis', B.ROLLEN); S.ok('basis', B.sql_funktionen()); S.ok('basis', B.sql_trigger())
    L.aufsatz(S, 'basis')
    tpls = {}
    for key in ('er', 'st'):
        G.use(key); pre = G.P['pre']
        for fta in (False, True):
            t = f'tpl_{key}_{int(fta)}'
            S.ok('postgres', f'create database {t} template basis')
            for p in ('auf_a', 'auf_b', 'auf_c', 'rf'):
                rc, o = S.datei(t, AUS / f'{pre}_{p}_einspielen.sql'); assert rc == 0 and 'eingespielt' in o, (p, o[-300:])
            if fta:
                rc, o = S.datei(t, AUS / 'fta_einspielen.sql'); assert rc == 0 and 'FT-A eingespielt' in o, o[-400:]
            tpls[(key, fta)] = t
    return tpls


def szenario(S, tpl, key):
    """Klon der Vorlage (Einheit im Zustand VOR ETAPPE) mit vier Kindern je Einheit + Expeditionen. Rueckgabe: db, kids"""
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    alt = G.inhalt_alt(); alt_lz = [x['lernziel'] for x in alt['etappen']]
    db = S.klon(tpl)
    expeditionen_anlegen(S, db); lehrplan_anlegen(S, db)
    S.ok(db, "insert into schule.regel (schluessel, wert) values ('fehlerkarten_an', '1'), ('fehlerkarten_pause_lerntage', '0') on conflict (schluessel) do update set wert = excluded.wert;")
    k = {'fertig': 5001, 'fehler': 5002, 'neu': 5003, 'test': 5004}
    kind(S, db, k['fertig'], 'gym_by'); kind(S, db, k['fehler'], 'gym_by'); kind(S, db, k['neu'], 'gym_by'); kind(S, db, k['test'], 'gym_by')
    S.ok(db, f"update schule.lernender set ist_test = true where id = {k['test']};")
    for x in k.values(): S.ok(db, f"insert into schule.lerntag (lernender_id, fach, datum, zeitzone) select {x}, 'Mathematik', current_date - n, 'Europe/Berlin' from generate_series(0, 6) n on conflict do nothing;")
    karte_vorbereiten(S, db, e, list(k.values()))
    # fertig: alle alten Etappen gelandet + Blocktest echt bestanden
    lesen(S, db, k['fertig'], e)
    assert all(lande(S, db, k['fertig'], e, l) for l in alt_lz)
    r = start(S, db, k['fertig'], e); ab = abgeben(S, db, r['sitzung_id'], k['fertig']); assert ab.get('einheit_abgeschlossen') is True, ab
    # fehler: erste zwei alte Etappen gelandet, danach falsche Antworten auf Uebungen der dritten und vierten Etappe, Versuche auf 3 Tage zurueck
    lesen(S, db, k['fehler'], e)
    for l in alt_lz[:2]: assert lande(S, db, k['fehler'], e, l)
    for l in alt_lz[2:4]:
        for a in S.ok(db, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{l}' and pool = 'uebung' and freigegeben and reihenfolge < 800 order by stufe, reihenfolge limit 3;").split('\n'):
            if not a: continue
            f = T.falsch_antwort(S, db, a)
            if f: S.ok(db, f"select schule.uebung_pruefen_wd({k['fehler']}, jsonb_build_object('aufgabe_id', {a}, 'antwort', '{f}'::jsonb, 'anlauf', 1));")
    S.ok(db, f"update schule.versuch set am = now() - interval '3 days' where lernender_id = {k['fehler']};")
    # neu: nur gelesen
    lesen(S, db, k['neu'], e)
    # test (Testkonto): zwei Etappen gelandet
    lesen(S, db, k['test'], e)
    for l in alt_lz[:2]: lande(S, db, k['test'], e, l)
    # Expedition-Voraussetzungen: fertig erfuellt alle drei (ausser den Etappen der Einheit 67 hat es sie ja gelandet), fehler nur teilweise
    if e == 67:
        sitzt(S, db, k['fertig'], [(80 + 53, 'quader'), (80 + 53, 'sachaufgaben'), (81, 'aufstellen'), (20, 'verhaeltnis'), (20, 'ein_bruch'), (86, 'sachaufgabe')])
        sitzt(S, db, k['fertig'], [(9, 'bruchteil_von'), (9, 'vergleichen'), (97, 'vielfache')])
        sitzt(S, db, k['test'], [(133, 'quader'), (133, 'sachaufgaben'), (81, 'aufstellen')])
    return db, k, alt_lz


def schnappschuss(S, db, k, e, lz, thema, block):
    """Alle Lesewege, je Kind; Rueckgabe dict name -> json"""
    o = {}
    for nm, kid in k.items():
        p = f'{nm}/'
        o[p + 'cockpit_lesen'] = aufruf(S, db, 'cockpit_lesen', kid)
        o[p + 'cockpit_besprochen_stand'] = aufruf(S, db, 'cockpit_besprochen_stand', kid)
        o[p + 'cockpit_bearbeitungen'] = aufruf(S, db, 'cockpit_bearbeitungen', f'{kid}, current_date - 30')
        o[p + 'cockpit_np_karten'] = aufruf(S, db, 'cockpit_np_karten', f'{kid}, {e}')
        o[p + 'cockpit_besprechung_lesen'] = aufruf(S, db, 'cockpit_besprechung_lesen', f'{kid}, null')
        o[p + 'cockpit_s3_flug'] = aufruf(S, db, 'cockpit_s3_flug', f'{kid}, {e}, {thema}')
        o[p + 'etappen_stand'] = aufruf(S, db, 'etappen_stand', f'{kid}, {e}')
        o[p + 'etappe_jetzt'] = aufruf(S, db, 'etappe_jetzt', f'{kid}, {e}')
        o[p + 'stufe_etappen'] = aufruf(S, db, 'stufe_etappen', f'{kid}, {e}')
        o[p + 'ueb_s1_etappen'] = aufruf(S, db, 'ueb_s1_etappen', kid)
        o[p + 'ueb_s2_etappen'] = aufruf(S, db, 'ueb_s2_etappen', kid)
        o[p + 'ueb_s2_karte'] = aufruf(S, db, 'ueb_s2_karte', f'false, {kid}')
        o[p + 'reise_karte'] = aufruf(S, db, 'reise_karte', kid)
        o[p + 'flug_karte'] = aufruf(S, db, 'flug_karte', f'{kid}, {block}, {thema}')
        o[p + 'expeditionen_kind'] = aufruf(S, db, 'expeditionen_kind', kid)
        o[p + 'expedition_stand'] = aufruf(S, db, 'expedition_stand', kid)
        o[p + 'expedition_wartend'] = aufruf(S, db, 'expedition_wartend', kid)
        o[p + 'expedition_staffel'] = aufruf(S, db, 'expedition_staffel', kid)
    o['etappen_alle'] = aufruf(S, db, 'etappen_alle', e)
    o['etappen_wenig_frisch'] = aufruf(S, db, 'etappen_wenig_frisch', '3')
    o['expeditionen_alle'] = aufruf(S, db, 'expeditionen_alle')
    o['thema_lage_26_35'] = aufruf(S, db, 'thema_lage_json_dummy') if False else json.loads(S.ok(db, "select coalesce(jsonb_agg(to_jsonb(x) order by x.schulart, x.zweig, x.thema_id, x.lernziel nulls first), '[]') from schule.thema_lage x where x.thema_id in (26, 35)"))
    o['lehrplan_thema'] = aufruf(S, db, 'lehrplan_thema', f'{thema}, false')
    o['lehrplan_matrix'] = aufruf(S, db, 'lehrplan_matrix', f"array[{','.join(str(x) for x in k.values())}]::bigint[], false")
    return o


def suche(x, lz, pfad=''):
    """alle Fundstellen der Etappe lz in einem JSON (Pfade); dient dem Nachweis, dass sie erscheint"""
    o = []
    if isinstance(x, dict):
        for k, v in x.items():
            if k == lz or v == lz: o.append(f'{pfad}/{k}')
            o += suche(v, lz, f'{pfad}/{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            if v == lz: o.append(f'{pfad}[{i}]')
            o += suche(v, lz, f'{pfad}[{i}]')
    return o


FPK = """select md5(coalesce(string_agg(t || '=' || h, ',' order by t), '')) from (select c.relname t, (xpath('/row/c/text()', query_to_xml(format('select md5(coalesce(string_agg(md5(x::text), ''|'' order by md5(x::text)), '''')) c from schule.%I x where lernender_id in ({ids})', c.relname), false, true, '')))[1]::text h
      from pg_class c join pg_attribute at on at.attrelid = c.oid and at.attname = 'lernender_id' and not at.attisdropped where c.relnamespace = 'schule'::regnamespace and c.relkind = 'r') q;"""


def etappen_eintraege(x, o=None):
    """alle Objekte mit Schluessel lernziel (Etappen-Eintraege) in einem JSON"""
    o = [] if o is None else o
    if isinstance(x, dict):
        if 'lernziel' in x: o.append(x)
        for v in x.values(): etappen_eintraege(v, o)
    elif isinstance(x, list):
        for v in x: etappen_eintraege(v, o)
    return o


def kind_fp(S, db, kids):
    """Fingerabdruck ALLER Zeilen der Kinder in allen Tabellen mit lernender_id (nur ein md5, keine Inhalte)"""
    return S.ok(db, FPK.replace('{ids}', ','.join(str(x) for x in kids)))


def lesewege(S, tpl, key, fta):
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    tag = f"{'FT-A' if fta else 'VTEST-S'} / Einheit {e} ({lz}) [Lesewege]"
    print(f"\n######## {tag} ########")
    db, k, alt_lz = szenario(S, tpl, key)
    thema, block = int(S.ok(db, f'select thema_id from schule.einheit where id = {e}')), int(S.ok(db, f'select block_id from schule.einheit where id = {e}'))
    titel = P['et']['titel']; pos = P['pos']; n_ueb = sum(1 for x in P['rows'] if x['p'] == 'uebung')
    kids = list(k.values())
    # ---- vorher
    fp0 = kind_fp(S, db, kids)
    vor = schnappschuss(S, db, k, e, lz, thema, block)
    check(f'{tag}: Lesen VOR dem Paket aendert nichts (Fingerabdruck aller Zeilen der {len(kids)} Kinder in allen Tabellen gleich)', kind_fp(S, db, kids) == fp0)
    fehler_vor = {n: v['FEHLER'] for n, v in vor.items() if isinstance(v, dict) and 'FEHLER' in v}
    check(f'{tag}: VOR dem Paket laufen alle {len(vor)} Aufrufe der Lesewege ohne Fehler', not fehler_vor, fehler_vor)
    rc, o, err = S.run(db, f"select schule.cockpit_besprechung_etappe_setzen({k['fehler']}, {e}, '{lz}', false, 'T');")
    check(f'{tag}: VOR dem Paket: Besprechung kennt die neue Etappe nicht (Meldung "Etappe nicht gefunden"), nichts angelegt', rc != 0 and 'Etappe nicht gefunden' in err and S.ok(db, 'select count(*) from schule.cockpit_besprechung;') == '0', err[-160:])
    nsitz0 = T.n_sitz(S, db)
    fe = k['fehler']
    aid_alt = [a for a in S.ok(db, f"select distinct v.aufgabe_id from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = {fe} and a.einheit_id = {e};").split('\n') if a]
    fk = lambda kid, aid: aufruf(S, db, 'fehlerkarte_faellig', f"{kid}, {aid}, (select max(am) from schule.versuch where lernender_id = {kid} and aufgabe_id = {aid})")
    fs = lambda kid, aid: aufruf(S, db, 'fehlerkarte_serie', f'{kid}, {aid}')
    zu_alt_vor = {a: (fk(fe, a), fs(fe, a)) for a in aid_alt}
    # ---- das echte ETAPPE-Paket
    rc, out = S.datei(db, AUS / f"{P['pre']}_etappe_einspielen.sql")
    check(f'{tag}: ECHTES ETAPPE-Paket eingespielt', rc == 0 and 'eingespielt' in out and 'ABBRUCH' not in out, out[-300:])
    check(f'{tag}: ETAPPE aendert keine Zeile der Kinder (Fingerabdruck aller Kinderzeilen in allen Tabellen gleich)', kind_fp(S, db, kids) == fp0)
    nach = schnappschuss(S, db, k, e, lz, thema, block)
    check(f'{tag}: Lesen NACH dem Paket aendert nichts', kind_fp(S, db, kids) == fp0)
    fehler_nach = {n: v['FEHLER'] for n, v in nach.items() if isinstance(v, dict) and 'FEHLER' in v}
    check(f'{tag}: NACH dem Paket laufen alle {len(nach)} Aufrufe der Lesewege ohne Fehler', not fehler_nach, fehler_nach)
    # (a) Cockpit und Besprechung: ohne Antwort des Kindes auf die neue Etappe unveraendert
    gleich = ['cockpit_lesen', 'cockpit_besprochen_stand', 'cockpit_bearbeitungen', 'cockpit_np_karten', 'cockpit_besprechung_lesen']
    check(f'{tag} (a) Cockpit "Was wackelt", Besprochen-Stand, Bearbeitungen, Nachpruefungs-Karten, Besprechungsseite: fuer alle 4 Kinder VOR und NACH dem Paket identisch (kein Kind hat die neue Etappe bearbeitet)',
          all(vor[f'{n}/{f}'] == nach[f'{n}/{f}'] for n in k for f in gleich), [f'{n}/{f}' for n in k for f in gleich if vor[f'{n}/{f}'] != nach[f'{n}/{f}']])
    check(f'{tag} (a) Gegenprobe: das Cockpit des Kindes mit Fehlern ist nicht leer (alte Etappen mit Versuchen vorhanden: {len(vor["fehler/cockpit_bearbeitungen"])} Bearbeitungen)', len(vor['fehler/cockpit_bearbeitungen']) > 0)
    # Kind beantwortet die neue Etappe falsch -> Cockpit zeigt sie mit Titel; Besprechung kennt sie jetzt, mit Kann-Satz
    lesen(S, db, fe, e)
    cock_vor = aufruf(S, db, 'cockpit_lesen', fe)
    neue = [a for a in S.ok(db, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'uebung' and freigegeben order by stufe, reihenfolge limit 4;").split('\n') if a]
    for a in neue:
        f = T.falsch_antwort(S, db, a)
        if f: S.ok(db, f"select schule.uebung_pruefen_wd({fe}, jsonb_build_object('aufgabe_id', {a}, 'antwort', '{f}'::jsonb, 'anlauf', 1));")
    S.ok(db, f"update schule.versuch set am = now() - interval '3 days' where lernender_id = {fe} and aufgabe_id = any(array[{','.join(neue)}]::bigint[]);")
    cock_nach = aufruf(S, db, 'cockpit_lesen', fe)
    check(f'{tag} (a) NACH dem Paket und {len(neue)} falschen Antworten auf die neue Etappe: Cockpit laeuft ohne Fehler und nennt die neue Etappe ({len(suche(cock_nach, lz))} Fundstellen, vorher {len(suche(cock_vor, lz))})',
          'FEHLER' not in cock_nach and len(suche(cock_nach, lz)) > 0 and len(suche(cock_vor, lz)) == 0, kurz(cock_nach, 300))
    ee = lambda x: [d for d in etappen_eintraege(x) if d['lernziel'] != lz]
    check(f'{tag} (a) Cockpit: die {len(ee(cock_vor))} Eintraege der ALTEN Etappen (Fundstellen mit lernziel) sind nach den neuen Fehlern unveraendert; nur die Summen ("gesamt", Zaehler) wachsen um die neuen Versuche', ee(cock_vor) == ee(cock_nach), [diff(ee(cock_vor), ee(cock_nach))[:2]])
    b = aufruf(S, db, 'cockpit_besprechung_etappe_setzen', f"{fe}, {e}, '{lz}', false, 'T'")
    check(f'{tag} (a) NACH dem Paket: Etappe laesst sich in die Besprechung aufnehmen', isinstance(b, dict) and b.get('ok') is True and b.get('geaendert') is True, b)
    bl = aufruf(S, db, 'cockpit_besprechung_lesen', f'{fe}, null')
    et = [x for x in (bl.get('besprechung') or {}).get('etappen', []) if x.get('lernziel') == lz] if isinstance(bl, dict) else []
    check(f'{tag} (a) Besprechungsseite zeigt die neue Etappe mit Titel "{titel}", Kann-Satz (etappe_text) und ihren Fehler-Aufgaben ({len(et[0].get("fehler_aufgaben", [])) if et else 0})',
          len(et) == 1 and et[0].get('titel') == titel and et[0].get('kann') == P['kann'] and len(et[0].get('fehler_aufgaben', [])) > 0, kurz(et, 300))
    # (b) Fehlerkarten
    zu_alt = {a: (fk(fe, a), fs(fe, a)) for a in aid_alt if a not in neue}
    check(f'{tag} (b) Fehlerkarten (Schalter an = {aufruf(S, db, "fehlerkarte_an", fe)}): fuer die {len(zu_alt_vor)} alten Aufgaben mit Versuchen des Kindes sind fehlerkarte_faellig und fehlerkarte_serie NACH dem Paket dieselben wie VOR dem Paket ({sum(1 for v in zu_alt_vor.values() if v[0] is True)} faellig, Serien {sorted(set(v[1] for v in zu_alt_vor.values()))})',
          len(zu_alt_vor) > 0 and zu_alt == zu_alt_vor and not any(isinstance(x, dict) for v in zu_alt.values() for x in v), (zu_alt_vor, zu_alt))
    zu_neu = {a: (fk(fe, a), fs(fe, a)) for a in neue}
    check(f'{tag} (b) Fehlerkarten: die neuen Aufgaben mit falschen Antworten bekommen eine Fehlerkarte wie alte (faellig true, Serie >= 1): {sum(1 for v in zu_neu.values() if v[0] is True)} von {len(neue)}',
          all(v[0] is True and isinstance(v[1], int) and v[1] >= 1 for v in zu_neu.values()), zu_neu)
    check(f'{tag} (b) Fehlerkarten: fuer unberuehrte neue Aufgaben (Kind "neu", keine Versuche) faellig false, Serie 0',
          all(aufruf(S, db, 'fehlerkarte_faellig', f"{k['neu']}, {a}, now() - interval '5 days'") is False and aufruf(S, db, 'fehlerkarte_serie', f"{k['neu']}, {a}") == 0 for a in neue))
    # (c) Expeditionen: Voraussetzungen und Angebote bestehender Expeditionen
    voraus_lz = {a for (_, _, _, vs) in EXPEDITIONEN for a, _ in vs}
    check(f'{tag} (c) Keine der drei Nachbau-Expeditionen (Voraussetzungen woertlich wie echt 5-aquarium, 8-saftbar, 6-pizzaabend) nennt "{lz}"; in der echten Datenbank nennt keine der 38 Expeditionen "einheitsrate" oder "strecken" und keine Thema 35 (Abfrage 16.12.2026)', lz not in voraus_lz)
    for n in k:
        check(f'{tag} (c) Expeditionen Kind "{n}": expeditionen_kind, expedition_stand, expedition_wartend, expedition_staffel VOR und NACH dem Paket identisch (Voraussetzungen und Angebote unveraendert)',
              all(vor[f'{n}/{f}'] == nach[f'{n}/{f}'] for f in ('expeditionen_kind', 'expedition_stand', 'expedition_wartend', 'expedition_staffel')))
    check(f'{tag} (c) expeditionen_alle (Katalog) VOR und NACH dem Paket identisch', vor['expeditionen_alle'] == nach['expeditionen_alle'])
    if e == 67:
        zust = [(x['schluessel'], x['zustand']) for x in nach['fertig/expeditionen_kind']]
        check(f'{tag} (c) Beispiel Kind "fertig": 5-aquarium angeboten, 8-saftbar wartet (Staffel: immer nur ein Angebot), 6-pizzaabend (Entwurf) fuer ein echtes Kind unsichtbar', zust == [('5-aquarium', 'angeboten')] and nach['fertig/expedition_stand']['wartend'] == ['8-saftbar'], (zust, nach['fertig/expedition_stand']['wartend']))
        zt = [(x['schluessel'], x['zustand']) for x in nach['test/expeditionen_kind']]
        beob(f'{tag} (c) Testkonto sieht (Entwurf sichtbar)', zt)
        x0 = aufruf(S, db, 'expeditionen_kind', k['fertig'])
        ang = lambda: S.ok(db, f"select md5(coalesce(string_agg(x::text, '|' order by x.expedition_id), '')) from schule.expedition_angebot x where lernender_id = {k['fertig']};")
        ex_ang0 = ang()
        lesen(S, db, k['fertig'], e)
        check(f'{tag} (c) Kind "fertig" landet die neue Etappe ueber die echte Antwort-Funktion (Karte sitzt; der Trigger karte_expedition_angebot laeuft)', lande(S, db, k['fertig'], e, lz))
        x1 = aufruf(S, db, 'expeditionen_kind', k['fertig'])
        check(f'{tag} (c) Nach der Landung der neuen Etappe: Expeditionen des Kindes (Zustaende, Teile, Sterne) und expedition_angebot-Zeilen unveraendert', x0 == x1 and ex_ang0 == ang(), diff(x0, x1)[:2])
    # (d) Ueberblick / Etappenlisten
    for n in k:
        a, b2 = vor[f'{n}/etappen_stand'], nach[f'{n}/etappen_stand']
        check(f'{tag} (d) etappen_stand Kind "{n}": neue Etappe da (geloest 0, gesamt {n_ueb}, sitzt false, fertig false), alte Etappen unveraendert', lz not in a and lz in b2 and b2[lz]['geloest'] == 0 and b2[lz]['gesamt'] == n_ueb
              and b2[lz]['sitzt'] is False and b2[lz]['fertig'] is False and {x: y for x, y in b2.items() if x != lz} == a, kurz(b2.get(lz), 200))
        sa, sb = vor[f'{n}/stufe_etappen'], nach[f'{n}/stufe_etappen']
        check(f'{tag} (d) stufe_etappen Kind "{n}": Pflicht-Liste vorher {len(sa)} Etappen, nachher {len(sb)}; die neue Etappe steht in der Reihenfolge der Etappen der Einheit (Platz {pos} von {len(nach["etappen_alle"])}, in der Pflicht-Liste an Stelle {sb.index(lz) + 1 if lz in sb else 0}); Reihenfolge der alten gleich', sb == [x for x in nach['etappen_alle'] if x == lz or x in sa] and [x for x in sb if x != lz] == sa, sb)
    aa, ab = vor['etappen_alle'], nach['etappen_alle']
    check(f'{tag} (d) etappen_alle: neue Etappe an Platz {pos}, alte in unveraenderter Reihenfolge', ab[pos - 1] == lz and [x for x in ab if x != lz] == aa and len(ab) == len(aa) + 1, ab)
    for n in k:
        a, b2 = vor[f'{n}/reise_karte'], nach[f'{n}/reise_karte']
        fl = lambda r: [f for kt in r['kontinente'] for f in kt['fluege'] if f['thema_id'] == thema]
        sv, sn = fl(a), fl(b2)
        if sv and sn:
            stv, stn = sv[0]['staedte'], sn[0]['staedte']
            neu_st = [s for s in stn if s['lernziel'] == lz]
            check(f'{tag} (d) Reisekarte Kind "{n}": neue Stadt {P["stadt"]["name"]} an Platz {pos} (nr {pos}, Titel "{titel}", Stand offen, Pflicht {neu_st[0]["pflicht"] if neu_st else "?"}); alte Staedte in gleicher Reihenfolge mit gleichem Stand, Etappenzahl {sv[0]["etappen"]} -> {sn[0]["etappen"]}',
                  len(neu_st) == 1 and neu_st[0]['nr'] == pos and neu_st[0]['name'] == P['stadt']['name'] and neu_st[0]['titel'] == titel and neu_st[0]['stand'] == 'offen'
                  and [(s['name'], s['lernziel'], s['stand']) for s in stn if s['lernziel'] != lz] == [(s['name'], s['lernziel'], s['stand']) for s in stv] and sn[0]['etappen'] == sv[0]['etappen'] + 1
                  and [s['nr'] for s in stn] == list(range(1, len(stn) + 1)), kurz(stn, 400))
        else:
            check(f'{tag} (d) Reisekarte Kind "{n}": Flug des Themas {thema} gefunden', False, 'Flug nicht in der Karte')
    for n in ('fertig', 'neu'):
        fa, fb = vor[f'{n}/cockpit_s3_flug'], nach[f'{n}/cockpit_s3_flug']
        beob(f'{tag} (d) Kind "{n}" Flug-Stand (cockpit_s3_flug) vorher -> nachher', {'vorher': {x: fa.get(x) for x in ('art', 'stufe', 'gelandet', 'etappen_gesamt')}, 'nachher': {x: fb.get(x) for x in ('art', 'stufe', 'gelandet', 'etappen_gesamt')}})
    ff, fn = vor['fertig/cockpit_s3_flug'], nach['fertig/cockpit_s3_flug']
    check(f'{tag} (d) Kind "fertig" (alle alten Etappen gelandet, Blocktest bestanden): VOR dem Paket Flug "fertig", NACH dem Paket nicht mehr fertig (neue Pflicht-Etappe offen)', ff.get('art') == 'fertig' and fn.get('art') != 'fertig', {'vor': ff, 'nach': fn})
    lp, lpv = nach['lehrplan_thema'], vor['lehrplan_thema']
    et_l = [x for x in (lp.get('etappen') or []) if x.get('lernziel') == lz] if isinstance(lp, dict) else []
    check(f'{tag} (d) Lehrplan-Seite (lehrplan_thema, Eltern-Sicht): neue Etappe an Platz {pos} mit Titel und Pflicht, alte unveraendert', len(et_l) == 1 and et_l[0].get('titel') == titel and lp['etappen'][pos - 1].get('lernziel') == lz and et_l[0].get('pflicht') is True
          and [x for x in lp['etappen'] if x['lernziel'] != lz] == lpv['etappen'], kurz(et_l, 300))
    d_lm = diff(vor['lehrplan_matrix'], nach['lehrplan_matrix'])
    erw = {f'/lernstand/{k["fertig"]}/{thema}/etappe_jetzt', f'/lernstand/{k["fertig"]}/{thema}/stufe', f'/lernstand/{k["fertig"]}/{thema}/zeichen'}
    check(f'{tag} (d) Lehrplan-Matrix: Unterschiede nur (1) Etappenzahl des Themas +1, (2) beim Kind "fertig" (Flug vorher komplett): Stufe wiederholung -> dran, Zeichen, naechste Etappe = Platz {pos}; bei den anderen Kindern keine',
          {p for p, _, _, _ in d_lm if 'etappen_anzahl' not in p} == erw and [x for x in d_lm if x[0].endswith('etappen_anzahl')][0][3] == [x for x in d_lm if x[0].endswith('etappen_anzahl')][0][2] + 1
          and [x[3] for x in d_lm if x[0].endswith('etappe_jetzt')] == [pos] and [(x[2], x[3]) for x in d_lm if x[0].endswith('/stufe')] == [('wiederholung', 'dran')], [(p, a_, b_) for p, _, a_, b_ in d_lm])
    tl_n = [x for x in nach['thema_lage_26_35'] if x['thema_id'] == thema and x.get('lernziel') == lz]
    beob(f'{tag} (d) Ansicht thema_lage: neue Zeilen fuer die Etappe: {len(tl_n)}, klasse_ab {sorted(set(str(x["klasse_ab"]) for x in tl_n))} (kein Lehrplan-Eintrag nennt die Etappe; nur die Ansicht, keine Funktion liest Zeilen mit Etappe)', '')
    check(f'{tag} (d) thema_lage: Zeilen ohne Etappe (thema-weit; nur diese lesen die Lehrplan-Funktionen) VOR und NACH dem Paket identisch', [x for x in vor['thema_lage_26_35'] if x.get('lernziel') is None] == [x for x in nach['thema_lage_26_35'] if x.get('lernziel') is None])
    check(f'{tag}: die Lesewege haben keine Testsitzung angelegt', T.n_sitz(S, db) == nsitz0)
    return db


def main():
    S = T.Srv()
    try:
        tpls = basis_bauen(S)
        for key in ('er', 'st'):
            lesewege(S, tpls[(key, False)], key, False)
        for key in ('er', 'st'):
            lesewege(S, tpls[(key, True)], key, True)
    finally:
        S.ende()
    print(f"\nErgebnis: {T.N['ok']} OK, {T.N['bad']} Fehler")
    return 1 if T.N['bad'] else 0


if __name__ == '__main__':
    sys.exit(main())
