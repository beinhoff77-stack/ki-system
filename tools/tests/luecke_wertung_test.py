"""Test fuer tools/luecke_wertung.py (Paket: Wertung nur noch fuer regulaer erreichbare Aufgaben). Aufruf: python3 -I tools/tests/luecke_wertung_test.py (endet mit OK)

Teil 1 (ohne Datenbank): Pakete aktuell, < 19000 Bytes, Probe/Einspielen und Ruecknahme-Probe/Ruecknahme nur in der Zeile v_probe verschieden, kein begin/commit/exception im Paket,
  Ersatzstelle genau einmal, md5 der Funktionstexte (alt/neu), ALLE Fixture-Funktionstexte (luecke_wertung_echt.sql und luecke_wertung_echt2.sql) gegen ihren md5 aus der Datenbank, Abfragedatei nur lesend.
Teil 2 (lokaler Postgres): Schema = Tabellen der Datenbank (luecke_wertung_schema.sql, per SELECT auf pg_catalog gelesen); ECHT sind alle Funktionen/Ausloeser der Kette
  (Fixture 1 + 2, md5-gleich zur Datenbank) und die Ausloeser-Definitionen (Namen, Zeitpunkt, Ereignis wie pg_get_triggerdef); NACHBAU nur die in NACHBAU_FUNKTIONEN genannten reinen Anzeige-/Zugriffs-Hilfen.
  Die Faelle laufen ueber den ECHTEN Einstieg api.schule_uebung_pruefen, vorher (alter Funktionstext) und nachher (Paket eingespielt); Ablehnungen: kein Schreibversuch (Sequenzen, Tabellenhash, pg_stat_xact).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import luecke_wertung as L  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

MD5 = {'schule.uebung_pruefen_intern(bigint,jsonb)': '50cd286313bee9902a2a8437bee97dce', 'schule.uebung_pruefen_wd(bigint,jsonb)': '33a4d4c59a3ba72ab77c3df4d18f67f5',
       'schule.expedition_sichtbar(bigint,schule.expedition)': '0b18870ac9f50d3fe2e512c5c2ed02db', 'schule.expedition_voraussetzungen_ok(bigint,schule.expedition)': 'fa925b82cd798e1121d98bde982a39a4',
       'schule.expedition_zustand(bigint,schule.expedition)': '896b52f1480397fb59a60eded66f6b43', 'schule.expedition_teil_erledigt(bigint,bigint)': '9d57f698a749c3e0a76ee83ffd408cdb',
       'schule.thema_familie(bigint)': '36c9b01d8df72761a8b5f422ed11b409', 'schule.einheit_von_aufgabe(bigint)': '04144ee8e07e58dd63d1b1f58846e440',
       'schule.einheit_pruefen_sichtbar(text,bigint,bigint)': '9a2ebd61a2be300630eb785fa51ea0e4', 'api.schule_uebung_pruefen(text,jsonb)': '02677f1b655182069a03821282024017',
       'schule.lerntag_aus_versuch()': 'cb9c23ae8732caa8d5ec943c25e425be', 'schule.sterne_aus_versuch()': 'd27cff0a448bbb37acfcc204e84b06dc',
       'schule.misch_gueltig(bigint,schule.aufgabe,jsonb)': 'fafe601dbd5308b447dd740aaa5fab1e'}
# Fixture 2: md5 je Funktionsname aus pg_get_functiondef der Datenbank (17.12.2026)
MD5_2 = {
    'schule.cockpit_versuch_erstwert': 'd002c51fe24ecac35e29101f7a456d4c', 'schule.expedition_angebot_ausloesen': 'ef175bcba2cd2386b8c822cdc0357b8a',
    'schule.expedition_angebot_pruefen': '0b91b004fe60804aa7b1b275945bd305', 'schule.expedition_lerntag_ausloesen': '20a1d973281af05e0fd023b21d33e537',
    'schule.sterne_aufruf_zaehlen': '53255598f996435ab6932463685f5346', 'schule.versuch_buchen': '5ad77df9d76c2662de6465c0860ed565',
    'schule.versuch_buchen_np0': '260513b3571419864c178c8090f0411a', 'schule.versuch_dauer_merken': '9df829cc44e33a6cae9473f017d0a7dd',
    'schule.versuch_fehlbild': '92ac8937a16da50581bedf2639fefab2', 'schule.versuch_hilfe_merken': '1b105ea06ba78164d07cf50d20346b29',
    'schule.versuch_karte': 'eb86506061295e76aeb1d9641d65a96d', 'schule.versuch_misch_verfall': '13f4a5a0e3d18285c3ad2dee832b5eca',
    'schule.versuch_wertung': 'c2f4a635b0885b114333d3a4cd6b35e5', 'schule.aufgabe_anwenden': '6fb82e2ea6ddba1b6b8c9725c1106342',
    'schule.aufgabe_schwer_zaehlt': 'a04495623c25a2a33be7fc83ab39b450', 'schule.aufgabe_zaehlt': 'fbd4cf0ee2ffd7eb93ab0102d6d11eb6',
    'schule.expedition_buchen': '6390cfdf02ae4c9b5dd2af7840c00733', 'schule.expedition_etappe': 'deb5a146911d7f5ada4ca04b45b0da82',
    'schule.expedition_fehlerfrei': '8adc4b2e710131abee1881a947c29ad3', 'schule.expedition_staffel_nachziehen': 'ad6d3a8bc21ae346ef6b5cd13ad02032',
    'schule.expedition_wartend': '99fba2b9273df9264f917ccf75621392', 'schule.karte_buchen': '15e43cda7934d1616e9f74f3744e37a5',
    'schule.karte_faellig': '47b61dd27b7311b5f50eb1fcf4d6436b', 'schule.karte_faellig_machen': 'e9e2157f7cd922d49c1f00fb716ece36',
    'schule.karte_landet': '012846b2110d7bae103742b7db73cb4e', 'schule.karte_np_takt': 'b165b9651d20a03a44beae8a3bc877d3',
    'schule.misch_buchen': '38d25e63ce6a2b89b9d727dbdaa7bb7e', 'schule.offene_entscheiden': 'ef70bfe9aed19ae6437f63911702d58c',
    'schule.karte_anwenden_ok': '04dd1319bd64178b4124e3b7f1d9c269', 'schule.karte_anwenden_pflicht': '2a17166f24d894721b5339dc0118ccd5',
    'schule.karte_schwer_noetig': '2e05ce6ff17661097959fd9bfd279232', 'schule.karte_typen_noetig': '45f0ae3d399c9b177be3ca6c2f67908b',
    'schule.karte_verstehen_noetig': 'af219d0e66f8ec6da5710b5078a33d0f', 'schule.karte_verstehen_ok': 'bad361dd1c09c78da92f28c3fbb6a6dd',
    'schule.karte_verstehen_pflicht': 'c370908c9818fb0578cc0ce23e16410f', 'schule.karte_wdh_ereignis': 'fe23b069aa7ae233f21d2db7e59a12b6',
    'schule.karte_wdh_zaehler': 'fd1a063e889eabacf054951607470f93', 'schule.karte_ziel': '6edf5a241bdc67496f3e6336ba1e28ce',
    'schule.landung_bonus': 'e0303795965ef906b77443c7a3e4cf87', 'schule.landung_speichern': 'bc237648cbb6041df8ed01219aa5935c',
    'schule.landung_zaehlen': 'ebd396ed3131e83e2aca0ddbfa11f115', 'schule.lern_datum': '7e9f72e5a7936c64f087957654affb5a',
    'schule.lerntage_seit': 'e1a43fd30e6ebc58a8fa0f4d7878f7e1', 'schule.lernziel_rueckfall': '4d6868407dd3dfc586b638d65d213593',
    'schule.nachbessern_folge_noetig': '332f57a1f0945b178dfe5690728a4161', 'schule.verstehen_an': '37dc4d99df3503a614db4f9a939631bf',
    'schule.verstehen_regel': '9ebdef63a3b8bc0aa9bc5e63310b5313', 'schule.versuch_test_wdh': '45aa8d1f41a4991a7f935593be3c264b',
    'schule.wd_regel': '71627b1e5eacd0e94d27a1f5b91046df', 'schule.karte_anwenden_noetig': 'a0b387b54d28329456dcecccfc4069eb',
    'schule.wdh_runde_pruefen': 'fa61bc0b41f19bf8a16a5c257af10a3d', 'schule.sterne_regel': 'b557bc980f872e4b8438ef90b35d7f1e', 'schule.karte_bearbeitungen': 'f1662f323e4ca7ce33da8c87bd05cf55'}
ALT_MD5 = '50cd286313bee9902a2a8437bee97dce'
NEU_MD5 = L.md5(L.texte()[1])
AUS = WURZEL / 'tools/tests/aus'
ABFRAGEN = AUS / 'luecke_wertung_abfragen.sql'
SCHEMA = WURZEL / 'tools/tests/luecke_wertung_schema.sql'
ECHT2 = WURZEL / 'tools/tests/luecke_wertung_echt2.sql'
NACHBAU_FUNKTIONEN = ['antwort_bewerten', 'regelbezug_antwort', 'loesung_sicht', 'karte_sicher', 'etappe_fertig', 'flug_nachtest', 'heute_selbst', 'heute_tag', 'heute_bis', 'zugriff',
                      'ist_leiter', 'wdh_aufgabe_da', 'wdh_ablegen', 'zusatz_landung_ausloesen', 'fehlbild_finden']


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def lesen(pfad):
    teile = re.split(r'^-- @@ (.*)$\n', pfad.read_text(encoding='utf-8'), flags=re.M)
    return {teile[i]: teile[i + 1][:teile[i + 1].rindex('$function$') + len('$function$')] + '\n' for i in range(1, len(teile), 2)}


def teil1():
    sig = lesen(L.ECHT)
    assert set(sig) == set(MD5), set(sig) ^ set(MD5)
    for k, v in sig.items(): assert md5(v) == MD5[k], k
    s2 = lesen(ECHT2)
    assert {k.split('(')[0] for k in s2} == set(MD5_2) and len(s2) == len(MD5_2), set(k.split('(')[0] for k in s2) ^ set(MD5_2)
    for k, v in s2.items(): assert md5(v) == MD5_2[k.split('(')[0]], k
    alt, neu, m_alt, m_neu = L.texte()
    assert (m_alt, m_neu) == (ALT_MD5, NEU_MD5)
    assert alt.count(L.ALT) == 1 and neu.count(L.NEU) == 1 and neu.replace(L.NEU, L.ALT) == alt
    ps = dict(L.pakete())
    for n, t in ps.items():
        assert len(t.encode('utf-8')) < 19000, n
        assert (AUS / n).read_text(encoding='utf-8') == t, f'{n} veraltet (python3 -I tools/luecke_wertung.py)'
        code = re.sub(r'--[^\n]*', '', t)
        assert not re.search(r'\b(begin\s*;|commit|rollback)\b', code, re.I) and not re.search(r'exception\s+when|\bwhen\s+others', code, re.I), n
        assert code.count('do $lw$') == 1 and code.count('begin') == 1, n
        assert 'pg_current_xact_id_if_assigned' in t
    a, b = ps['luecke_wertung_probe.sql'], ps['luecke_wertung_einspielen.sql']
    assert a.replace('v_probe boolean := true;', 'v_probe boolean := false;') == b
    a, b = ps['luecke_wertung_ruecknahme_probe.sql'], ps['luecke_wertung_ruecknahme.sql']
    assert a.replace('v_probe boolean := true;', 'v_probe boolean := false;') == b
    sql = re.sub(r"'[^']*'", "''", re.sub(r'--[^\n]*', '', ABFRAGEN.read_text(encoding='utf-8')))
    assert not re.search(r'\b(insert|update|delete|drop|alter|create|truncate|grant|do|call|perform)\b', sql, re.I), 'Abfragedatei nicht rein lesend'
    print(f'Teil 1: {len(sig)} + {len(s2)} Fixture-Funktionstexte md5-gleich zur Datenbank, Ersatzstelle genau 1x, Pakete aktuell/<19000 Bytes/ein do-Block/ohne begin-commit-exception, Probe=Einspielen bis auf v_probe, Abfragen nur lesend')


NACHBAU = r"""
-- NACHBAU (reine Anzeige-/Zugriffs-Hilfen; keine Schreibwirkung ausser den ausdruecklich genannten Stubs)
create function schule.antwort_bewerten(a schule.aufgabe, p_antwort jsonb) returns jsonb language sql as $$ select jsonb_build_object('format_ok', p_antwort is not null, 'richtig', p_antwort->>'wert' = a.loesung->>'wert') $$;
create function schule.regelbezug_antwort(a schule.aufgabe, p_antwort jsonb, p_richtig boolean, p_endg boolean) returns jsonb language sql as $$ select null::jsonb $$;
create function schule.loesung_sicht(a schule.aufgabe) returns jsonb language sql as $$ select a.loesung $$;
create function schule.karte_sicher(k schule.karte_stand) returns boolean language sql as $$ select false $$;
create function schule.etappe_fertig(k schule.karte_stand, p_status text) returns boolean language sql as $$ select false $$;
create function schule.flug_nachtest(p_l bigint, p_e bigint) returns jsonb language sql as $$ select null::jsonb $$;
create function schule.heute_selbst(p_l bigint) returns int language sql as $$ select 0 $$;
create function schule.heute_tag(p_l bigint) returns date language sql as $$ select schule.lern_datum(p_l, now()) $$;
create function schule.heute_bis(p_l bigint) returns date language sql as $$ select schule.lern_datum(p_l, now()) $$;
create function schule.zugriff(p_schluessel text, p_l bigint) returns void language sql as $$ select 1 $$;
create function schule.ist_leiter(p_schluessel text) returns boolean language sql as $$ select p_schluessel = 'leiter' $$;
create function schule.wdh_aufgabe_da(p_l bigint, p_e bigint, p_lz text) returns boolean language sql as $$ select true $$;
create function schule.wdh_ablegen(p_l bigint, p_e bigint, p_lz text) returns jsonb language sql as $$ select null::jsonb $$;
create function schule.zusatz_landung_ausloesen() returns trigger language plpgsql as $$ begin return null; end $$;
create function schule.fehlbild_finden(a schule.aufgabe, p_antwort jsonb) returns smallint language sql as $$ select null::smallint $$;
"""

TRIGGER = """
create trigger cockpit_versuch_erstwert AFTER INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.cockpit_versuch_erstwert();
create trigger versuch_dauer BEFORE INSERT OR UPDATE OF antwort ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_dauer_merken();
create trigger versuch_fehlbild BEFORE INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_fehlbild();
create trigger versuch_hilfe_merken BEFORE INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_hilfe_merken();
create trigger versuch_karte AFTER INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_karte();
create trigger versuch_lerntag AFTER INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.lerntag_aus_versuch();
create trigger versuch_misch_verfall AFTER INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.versuch_misch_verfall();
create trigger versuch_sterne AFTER INSERT ON schule.versuch FOR EACH ROW EXECUTE FUNCTION schule.sterne_aus_versuch();
create trigger versuch_test_wdh AFTER INSERT ON schule.versuch FOR EACH ROW WHEN ((new.testsitzung_id IS NOT NULL)) EXECUTE FUNCTION schule.versuch_test_wdh();
create trigger karte_expedition_angebot AFTER INSERT OR UPDATE OF sitzt ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.expedition_angebot_ausloesen();
create trigger karte_np_takt BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_np_takt();
create trigger karte_wdh_ereignis BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_wdh_ereignis();
create trigger karte_wdh_zaehler BEFORE UPDATE ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.karte_wdh_zaehler();
create trigger karte_zusatz_abschluss AFTER INSERT OR UPDATE OF sitzt, gesetzt_am ON schule.karte_stand FOR EACH ROW EXECUTE FUNCTION schule.zusatz_landung_ausloesen();
create trigger expedition_lerntag_angebot AFTER INSERT ON schule.lerntag FOR EACH ROW EXECUTE FUNCTION schule.expedition_lerntag_ausloesen();
create trigger lernziel_rueckfall AFTER UPDATE OF status ON schule.lernziel_stand FOR EACH ROW EXECUTE FUNCTION schule.lernziel_rueckfall();
create trigger sterne_aufruf_zaehlen AFTER INSERT ON schule.sterne FOR EACH ROW EXECUTE FUNCTION schule.sterne_aufruf_zaehlen();
"""

# Ids: Kind 1 = Klasse 5, Kind 2 = Klasse 8, Kind 3 = Testkonto
ET = [('lz1', 'E1'), ('lzM', 'EM'), ('lzW', 'EW'), ('lzN', 'EN'), ('lzV', 'EV')]
ENTWURFS_EXPEDITIONEN = list(range(104, 129, 2))   # 13 Stueck wie in der Datenbank


def fixture_sql():
    z = []
    a = z.append
    a("set session_replication_role = replica;")
    a("insert into schule.lernender(id, anzeigename, klasse, ist_test) values (1, 'K5', 5, false), (2, 'K8', 8, false), (3, 'Test', 7, true);")
    a("insert into schule.thema(id, fach, schluessel, block) values (1, 'Mathematik', 'zahlen', 'b'), (3, 'Mathematik', 'e19', 'b'), (4, 'Mathematik', 'e67', 'b');")
    a("insert into schule.block(id, schluessel, titel, reihenfolge, stadt) values (1, 'b1', 'Block', 1, 'Stadt');")
    etappen = json.dumps({'etappen': [{'lernziel': k, 'titel': t} for k, t in ET]})
    ea = json.dumps({'etappen': [{'lernziel': 'lzA', 'titel': 'A'}]})
    a(f"insert into schule.einheit(id, thema_id, block_id, version, status, inhalt) values (10, 1, 1, 1, 'freigegeben', $j${etappen}$j$), (11, 1, 1, 2, 'entwurf', $j${etappen}$j$), "
      f"(19, 3, 1, 1, 'freigegeben', $j${ea}$j$), (67, 4, 1, 1, 'freigegeben', $j${ea}$j$);")
    rows = []

    def auf(id_, e, lz, pool, frei, stufe=1, x=None, teil=None):
        rows.append(f"({id_}, {e}, 1, 'z', '{lz}', 'zahl', '{{}}'::jsonb, '{{\"wert\": 5}}'::jsonb, '{pool}', {str(frei).lower()}, {stufe}, {x if x else 'null'}, {repr(teil) if teil else 'null'})")
    for i in (101, 102, 103): auf(i, 10, 'lz1', 'uebung', True)
    for i in range(104, 113): auf(i, 10, 'lz1', 'uebung', False)          # 104-112 versteckt
    auf(113, 10, 'lz_neu', 'uebung', False)                                # versteckt, Lernziel nicht in der Etappenliste
    auf(114, 10, 'lz1', 'bonus', False); auf(115, 10, 'lz1', 'bonus', True)
    auf(116, 10, 'lz_frei_ohne_etappe', 'uebung', True); auf(117, 10, 'lz_neu', 'uebung', False)
    for i in (121, 122, 123): auf(i, 10, 'lzM', 'uebung', True, 2)
    for i in (131, 132, 133): auf(i, 10, 'lzW', 'uebung', True)
    for i in (141, 142, 143): auf(i, 10, 'lzN', 'uebung', True)
    auf(151, 11, 'lz1', 'uebung', True); auf(152, 11, 'lz1', 'uebung', False)
    # Expeditionen: (id, status, voraussetzung, Teile)
    vor_ok = [{'thema_id': 1, 'lernziel': 'lzV'}]
    vor_fehlt = [{'thema_id': 1, 'lernziel': 'lzZ'}]
    ex = [(1, 'freigegeben', vor_ok, 'ab', 'c'), (2, 'freigegeben', vor_ok, 'ab', ''), (3, 'entwurf', vor_ok, 'ab', ''), (4, 'freigegeben', vor_fehlt, 'a', ''),
          (5, 'freigegeben', vor_ok, 'ab', ''), (6, 'freigegeben', vor_ok, 'ab', ''), (7, 'freigegeben', vor_ok, 'a', ''), (8, 'freigegeben', vor_ok, 'ab', 'c'), (9, 'freigegeben', vor_ok, 'a', '')]
    ex += [(x, 'entwurf', vor_ok, 'abcde', '') for x in ENTWURFS_EXPEDITIONEN]
    a("insert into schule.expedition(id, schluessel, titel, voraussetzungen, status) values " + ', '.join(f"({x}, 'x{x}', 'X{x}', $j${json.dumps(v)}$j$, '{s}')" for x, s, v, _, _ in ex) + ';')
    for x, s, v, teile, versteckt in ex:
        for j, t in enumerate(teile): auf(10000 + x * 10 + j + 1, 10, 'lzV', 'expedition', True, 1, x, t)
        for t in versteckt: auf(10000 + x * 10 + 9, 10, 'lzV', 'expedition', False, 1, x, t)
    # Einheiten 19 und 67 wie in der Datenbank: 68 bzw. 39 versteckte Uebungs-/Bonusaufgaben, davon 20 bzw. 27 im Lernziel ohne Etappe (strecken / einheitsrate), je 6 sichtbare
    global H19, H67
    H19, H67 = [], []
    for e, base, ohne, gesamt, lz_ohne, liste in ((19, 19000, 20, 68, 'strecken', H19), (67, 67000, 27, 39, 'einheitsrate', H67)):
        for i in range(6): auf(base + i, e, 'lzA', 'uebung', True)
        for i in range(gesamt):
            lz = lz_ohne if i < ohne else 'lzA'
            auf(base + 100 + i, e, lz, 'bonus' if i % 9 == 8 else 'uebung', False); liste.append(base + 100 + i)
    a("insert into schule.aufgabe(id, einheit_id, thema_id, art, variante_gruppe, antworttyp, frage, loesung, pool, freigegeben, stufe, expedition_id, teil) overriding system value values\n  " + ',\n  '.join(rows) + ';')
    # Karten (Voraussetzung lzV fuer alle drei; K5: Wiederholung lzW faellig, Mischkarte lzM sitzt, Nachbessern lzN wieder offen)
    kt = "insert into schule.karte_stand(lernender_id, einheit_id, lernziel, sitzt, sitzt_am, faellig_am, wdh_stufe, geoeffnet_am, richtig) values "
    a(kt + "(1, 10, 'lzV', true, now() - interval '30 days', now() + interval '30 days', 0, null, 3), (2, 10, 'lzV', true, now() - interval '30 days', now() + interval '30 days', 0, null, 3), (3, 10, 'lzV', true, now() - interval '30 days', now() + interval '30 days', 0, null, 3),"
        "(1, 10, 'lzM', true, now() - interval '10 days', now() + interval '5 days', 0, null, 3), (1, 10, 'lzW', true, now() - interval '5 days', now() - interval '1 day', 0, null, 3),"
        "(1, 10, 'lzN', false, now() - interval '20 days', null, 0, now() - interval '5 days', 3);")
    a("insert into schule.expedition_angebot(lernender_id, expedition_id, angeboten_am) values (1, 1, now() - interval '2 days'), (1, 8, now() - interval '3 days'), (2, 7, now() - interval '3 days'), (3, 1, now() - interval '3 days');")
    a("insert into schule.testsitzung(lernender_id, art, einheit_id, aufgaben, status) values (1, 'test', 10, array[108, 10061]::bigint[], 'abgeschlossen');")
    a("insert into schule.wdh_runde(lernender_id, tag) values (1, schule.lern_datum(1, now()));")
    a("insert into schule.wdh_runde_etappe(lernender_id, tag, nr, einheit_id, lernziel, np_aufgabe_id) values (1, schule.lern_datum(1, now()), 1, 10, 'lzW', null), (1, schule.lern_datum(1, now()), 2, 10, 'lz1', 111);")
    # Vorgeschichte (ohne Ausloeser): K5 + K8 + Test
    v = "insert into schule.versuch(lernender_id, aufgabe_id, testsitzung_id, client_id, antwort, richtig, hilfe, versuch_nr, anlauf, am, wertung_offen, wertung_fest) values "
    a(v + ", ".join([
        "(1, 105, null, 'c105', '{\"wert\": 5}', true, 0, 1, 1, now() - interval '1 day', null, 'eigen')",           # versteckt, frueher richtig
        "(1, 106, null, 'c106', '{\"wert\": 1}', false, 0, 1, 1, now() - interval '5 minutes', true, null)",         # versteckt, erster Fehlversuch noch offen (Anlauf 1, 5 Min alt)
        "(1, 107, null, 'c107', '{\"wert\": 1}', false, 0, 1, 1, now() - interval '2 hours', null, 'falsch')",       # versteckt, erster Fehlversuch endgueltig
        "(1, 108, 1, 'c108', '{\"wert\": 5}', true, 0, 1, null, now() - interval '1 day', null, null)",              # versteckt, nur in einer Testsitzung
        "(1, 113, null, 'c113', '{\"wert\": 5}', true, 0, 1, 1, now() - interval '1 day', null, 'eigen')",          # versteckt, Lernziel ohne Etappe, frueher richtig
        "(1, 101, null, 'c101', '{\"wert\": 5}', true, 0, 1, 1, now() - interval '3 days', null, 'eigen')",          # sichtbar, frueher richtig (Dedupe-Fall)
        "(2, 10051, null, 'c241', '{\"wert\": 5}', true, 0, 1, 1, now() - interval '9 days', null, 'eigen')",        # K8: Expedition 5 echt begonnen, ohne Angebot (Bestandsschutz)
        "(1, 10061, 1, 'c251', '{\"wert\": 5}', true, 0, 1, null, now() - interval '1 day', null, null)",            # K5: Expedition 6 NUR in einer Testsitzung begonnen
        "(2, 10071, null, 'c261', '{\"wert\": 5}', true, 0, 1, 1, now() - interval '9 days', null, 'eigen')",        # K8: Expedition 7 geschafft (mit Angebot)
        "(2, 10091, null, 'c281', '{\"wert\": 5}', true, 0, 1, 1, now() - interval '9 days', null, 'eigen')"]) + ';')  # K8: Expedition 9 geschafft, OHNE Angebot
    # Ausgaben: 109 offen (K5), 110 verfallen + alt, 121 gueltige Mischkarte (K5), 112 offene Ausgabe von K8, 111 offene WDH-Runde (oben)
    m = "insert into schule.misch_ausgabe(lernender_id, aufgabe_id, ausgegeben_am, einheit_id, lernziel, verfallen_am) values "
    a(m + "(1, 109, now() - interval '1 hour', 10, 'lz_x', null), (1, 110, now() - interval '30 hours', 10, 'lz_x', now() - interval '6 hours'), (1, 121, now() - interval '1 hour', 10, 'lz1', null), (2, 112, now() - interval '1 hour', 10, 'lz_x', null);")
    a("insert into schule.regel(schluessel, wert) values ('sterne_uebung_richtig', '10'), ('sterne_bonus_richtig', '20');")
    a("insert into schule.lerntag(lernender_id, fach, datum, zeitzone) values (1, 'Mathematik', current_date - 1, 'Europe/Berlin'), (2, 'Mathematik', current_date - 1, 'Europe/Berlin'), (3, 'Mathematik', current_date - 1, 'Europe/Berlin');")
    a("set session_replication_role = origin;")
    return '\n'.join(z)


HILFE = r"""
create function t.zaehl() returns jsonb language plpgsql as $$ declare r record; j jsonb := '{}'; x text; begin
  for r in select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', r.relname) into x; j := j || jsonb_build_object(r.relname, x); end loop; return j; end $$;
create function t.zeilen() returns jsonb language plpgsql as $$ declare r record; j jsonb := '{}'; x bigint; begin
  for r in select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I', r.relname) into x; j := j || jsonb_build_object(r.relname, x); end loop; return j; end $$;
create function t.seq() returns text language sql as $$ select coalesce(string_agg(sequencename || '=' || coalesce(last_value, 0), ',' order by sequencename), '') from pg_sequences where schemaname = 'schule' $$;
create function t.xact() returns bigint language sql as $$ select coalesce(sum(n_tup_ins + n_tup_upd + n_tup_del), 0)::bigint from pg_stat_xact_all_tables where schemaname = 'schule' $$;
-- Ein Aufruf ueber den echten Einstieg api.schule_uebung_pruefen (mit optionaler Vorbereitung), danach ALLES zurueck.
-- schreibt = Tabellen mit anderem Inhalt nach dem Aufruf; versuch_gebucht = Zeilenzuwachs je Tabelle; seq = Sequenz-Verbrauch (auch bei Abbruch); xact = Schreibzugriffe laut pg_stat_xact (auch bei Abbruch)
create function t.lauf2(p_setup text, p_schluessel text, p_l bigint, p_daten jsonb) returns jsonb language plpgsql as $$
declare v_vor jsonb; v_nach jsonb; v_z0 jsonb; v_z1 jsonb; v_r jsonb; v_err text; v_s0 text; v_s1 text; v_x0 bigint; v_x1 bigint; v_ende boolean := false; begin
  begin
    if p_setup is not null then execute p_setup; end if;
    v_vor := t.zaehl(); v_z0 := t.zeilen(); v_s0 := t.seq(); v_x0 := t.xact();
    begin
      v_r := api.schule_uebung_pruefen(p_schluessel, p_daten || jsonb_build_object('lernender_id', p_l));
    exception when others then v_err := sqlerrm; end;
    v_nach := t.zaehl(); v_z1 := t.zeilen(); v_s1 := t.seq(); v_x1 := t.xact();
    raise exception 'ZURUECK' using errcode = 'P0099';
  exception when sqlstate 'P0099' then null; end;
  return jsonb_build_object('ok', v_err is null, 'fehler', v_err, 'loesung', coalesce(v_r ? 'loesung', false), 'wiederholt', coalesce((v_r->>'wiederholt')::boolean, false),
    'nochmal', coalesce((v_r->>'nochmal')::boolean, false), 'richtig', v_r->'richtig', 'misch_gueltig', v_r#>'{misch,gueltig}', 'wdh_bestanden', v_r#>'{wiederholung,bestanden}',
    'geschafft', v_r#>'{expedition,geschafft}', 'schreibt', coalesce((select jsonb_agg(k order by k) from jsonb_object_keys(v_vor) k where v_vor->k is distinct from v_nach->k), '[]'::jsonb),
    'zuwachs', coalesce((select jsonb_object_agg(k, (v_z1->>k)::bigint - (v_z0->>k)::bigint) from jsonb_object_keys(v_z0) k where (v_z1->>k)::bigint <> (v_z0->>k)::bigint), '{}'::jsonb),
    'seq_gleich', v_s0 = v_s1, 'xact_delta', v_x1 - v_x0, 'nach_rollback_gleich', t.zaehl() = v_vor);
end $$;
"""

F = 'Diese Aufgabe ist noch nicht freigegeben'
E = 'Diese Expedition ist noch nicht freigegeben'
EF = 'Diese Expedition ist noch nicht freigegeben'
EO = 'Diese Expedition ist noch nicht offen'
EU = 'Diese Einheit ist noch nicht freigegeben'
FA = 'Diese Antwort gehört zu einer anderen Aufgabe'
OK = 'ok'


def fall(name, l, aufgabe, alt, neu, setup=None, schl='kind', **kw):
    d = {'aufgabe_id': aufgabe, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 'neu-' + re.sub(r'\W+', '', name)}
    d.update(kw)
    d = {k: v for k, v in d.items() if v is not None}
    return {'name': name, 'l': l, 'd': d, 'alt': alt, 'neu': neu, 'setup': setup, 'schl': schl}


def faelle():
    f = []
    # Regression: unveraendert angenommen
    f += [fall('R1 reguläre Übung (freigegeben, 1. Anlauf richtig)', 1, 101, OK, OK, client_id='r1'),
          fall('R2 reguläre Übung falsch (1. Anlauf, noch einmal)', 1, 102, OK, OK, antwort={'wert': 4}),
          fall('R3 Bonus freigegeben', 1, 115, OK, OK, anlauf=None),
          fall('R4 Mischkarte gültig (freigegebene Aufgabe, offene Ausgabe, misch=true)', 1, 121, OK, OK, misch=True),
          fall('R5 Wiederholung (fällige Etappe, richtig)', 1, 131, OK, OK),
          fall('R6 Nachbessern (wieder geöffnete Etappe)', 1, 141, OK, OK),
          fall('R7 Testkonto: normale Übung', 3, 101, OK, OK),
          fall('R8 Testkonto: versteckte Aufgabe', 3, 104, OK, OK),
          fall('R9 Testkonto (Rolle leiter): versteckte Aufgabe, Entwurf-Einheit', 3, 152, OK, OK, schl='leiter'),
          fall('R10 Testkonto: Expedition Entwurf', 3, 10031, OK, OK),
          fall('R11 Testkonto: Expedition freigegeben ohne Angebot', 3, 10021, OK, OK),
          fall('R12 Testkonto: Expedition Voraussetzung fehlt', 3, 10041, EO, EO),
          fall('R13 Kind: Expedition angeboten (Teil a)', 1, 10011, OK, OK),
          fall('R14 Kind K8: Expedition begonnen (echt, ohne Angebot) = Bestandsschutz', 2, 10052, OK, OK),
          fall('R15 Kind K8: Expedition geschafft ohne Angebot, erneuter Versuch', 2, 10091, OK, OK),
          fall('R16 Kind: Expedition Entwurf', 1, 10031, EF, EF),
          fall('R17 Kind: Expedition Voraussetzung fehlt', 1, 10041, EO, EO),
          fall('R18 Kind: Aufgabe in Entwurf-Einheit', 1, 151, EU, EU),
          fall('R19 falscher Kontext: misch=true ohne offene Ausgabe (normale Buchung, kein Mischkarten-Erfolg)', 1, 101, OK, OK, misch=True),
          fall('R20 sichtbare Aufgabe, Lernziel nicht in der Etappenliste (Daten: 0 solche Aufgaben)', 1, 116, OK, OK)]
    # Neu abgelehnt: Expeditionen
    f += [fall('X1 Kind: Expedition freigegeben, Voraussetzung ok, KEIN Angebot', 1, 10021, OK, E),
          fall('X2 Kind: Expedition nur in einer Testsitzung "begonnen", kein Angebot', 1, 10062, OK, E),
          fall('X3 Kind: versteckter Teil einer angebotenen Expedition', 1, 10019, OK, F)]
    # Neu abgelehnt: versteckte Aufgaben
    f += [fall('H1 versteckt, nie beantwortet', 1, 104, OK, F),
          fall('H2 versteckt, früher richtig, NEUE client_id', 1, 105, OK, F),
          fall('H3 versteckt, früher richtig, KEINE client_id', 1, 105, OK, F, client_id=None),
          fall('H4 versteckt, zweiter Anlauf bei noch offenem ersten Fehlversuch (5 Min alt)', 1, 106, OK, F, anlauf=2),
          fall('H5 versteckt, zweiter Anlauf, erster Fehlversuch schon endgültig', 1, 107, OK, F, anlauf=2),
          fall('H6 versteckt, nur in einer Testsitzung beantwortet', 1, 108, OK, F),
          fall('H7 versteckt, offene Mischkarten-Ausgabe, misch=true', 1, 109, OK, F, misch=True),
          fall('H8 versteckt, offene Mischkarten-Ausgabe, ohne misch', 1, 109, OK, F),
          fall('H9 versteckt, abgelaufene/verfallene Ausgabe, misch=true', 1, 110, OK, F, misch=True),
          fall('H10 versteckt, offene Wiederholungs-Runde', 1, 111, OK, F),
          fall('H11 versteckt, Ausgabe gehört dem anderen Kind, misch=true', 1, 112, OK, F, misch=True),
          fall('H12 versteckt, Lernziel ohne Etappe, früher richtig, neue client_id', 1, 113, OK, F),
          fall('H13 versteckt, Lernziel ohne Etappe, nie beantwortet', 1, 117, OK, F),
          fall('H14 versteckter Bonus', 1, 114, OK, F, anlauf=None),
          fall('H15 fremdes Kind (K8) nutzt die client_id von K5', 2, 105, OK, F, client_id='c105'),
          fall('H16 client_id gehört zu anderer Aufgabe', 1, 105, FA, F, client_id='c107'),
          fall('H17 exakt derselbe gespeicherte Versuch, aber aus einer Testsitzung (Wiedergabe nicht erlaubt)', 1, 108, OK, F, client_id='c108'),
          fall('H18 Rolle leiter, versteckt, neue client_id', 1, 104, OK, F, schl='leiter'),
          fall('H19 Rolle leiter, früher richtig, neue client_id', 1, 105, OK, F, schl='leiter')]
    # Dedupe: gleiche gespeicherte Antwort, KEINE Schreibwirkung
    f += [fall('P1 versteckt, exakt derselbe gespeicherte Versuch (richtig) – Wiedergabe', 1, 105, OK, OK, client_id='c105'),
          fall('P2 versteckt, exakt derselbe gespeicherte 1. Fehlversuch – Wiedergabe, noch einmal', 1, 106, OK, OK, client_id='c106'),
          fall('P3 versteckt, derselbe Versuch, Rolle leiter', 1, 105, OK, OK, client_id='c105', schl='leiter'),
          fall('P4 sichtbar, derselbe gespeicherte Versuch', 1, 101, OK, OK, client_id='c101'),
          fall('P5 versteckt, derselbe Versuch, misch=true', 1, 105, OK, OK, client_id='c105', misch=True)]
    return f


def ergebnis_text(r):
    if r['ok']: return 'angenommen' + (' (Wiedergabe)' if r['wiederholt'] else '') + (' +Lösung' if r['loesung'] else '')
    return 'abgelehnt'


def pruefen_fall(c, r, nachher):
    soll = c['neu'] if nachher else c['alt']
    titel = ('nachher ' if nachher else 'vorher ') + c['name']
    assert r['nach_rollback_gleich'], titel
    if soll == OK:
        assert r['ok'], (titel, r)
        if r['wiederholt']:
            assert r['schreibt'] == [] and r['seq_gleich'], (titel, 'Wiedergabe darf nichts schreiben', r)
        else:
            assert 'versuch' in r['schreibt'], (titel, r)
    else:
        assert not r['ok'] and r['fehler'].startswith(soll), (titel, r)
        assert r['schreibt'] == [] and not r['loesung'], (titel, 'Ablehnung: keine Schreibwirkung, keine Lösung', r)
        if nachher or True:
            assert r['seq_gleich'] and r['xact_delta'] == 0, (titel, 'Ablehnung darf nicht einmal einen Schreibversuch machen', r)
    if c['name'].startswith('R4 '): assert r['misch_gueltig'] is True, r
    if c['name'].startswith('R19 '): assert r['misch_gueltig'] in (False, None), r
    if c['name'].startswith('R5 '): assert r['wdh_bestanden'] is True, r
    if c['name'].startswith('R2 '): assert r['nochmal'] is True, r


def q1(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


def lit(s):
    return '$l$' + s + '$l$'


def lauf_aufrufe(liste):
    """liste: (setup, schl, l, daten) -> Ergebnisse (je Aufruf ein JSON)"""
    return '\n'.join(f"select t.lauf2({lit(s) if s else 'null'}, '{k}', {l}, {lit(json.dumps(d))}::jsonb)::text;" for s, k, l, d in liste)


def laufen(pg, liste):
    zeilen = [json.loads(z) for z in q1(pg, lauf_aufrufe(liste)).splitlines() if z.strip()]
    assert len(zeilen) == len(liste), (len(zeilen), len(liste))
    return zeilen


def matrix(pg, nachher):
    fs = faelle()
    res = laufen(pg, [(c['setup'], c['schl'], c['l'], c['d']) for c in fs])
    for c, r in zip(fs, res): pruefen_fall(c, r, nachher)
    # 13 Entwurfs-Expeditionen: Zustandsmatrix, je 5 Teile
    zs = {}
    def zust(name, setup, l, alt, neu):
        liste, teile = [], []
        for x in ENTWURFS_EXPEDITIONEN:
            for j in range(5):
                a = 10000 + x * 10 + j + 1
                liste.append((setup.replace('{X}', str(x)) if setup else None, 'kind', l, {'aufgabe_id': a, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': f'e{a}'})); teile.append(a)
        rs = laufen(pg, liste)
        soll = neu if nachher else alt
        for (s, k, ll, d), r in zip(liste, rs):
            if soll == OK: assert r['ok'] and 'versuch' in r['schreibt'], (name, d, r)
            else: assert not r['ok'] and r['fehler'].startswith(soll) and r['schreibt'] == [] and r['seq_gleich'] and r['xact_delta'] == 0 and not r['loesung'], (name, d, r)
        zs[name] = (len(rs), soll)
    frei = "update schule.expedition set status = 'freigegeben' where id = {X}"
    zust('Entwurf', None, 1, EF, EF)
    zust('freigegeben ohne Angebot', frei, 1, OK, E)
    zust('freigegeben, Voraussetzung fehlt', frei + "; delete from schule.karte_stand where lernender_id = 1 and lernziel = 'lzV'", 1, EO, EO)
    zust('angeboten', frei + "; insert into schule.expedition_angebot values (1, {X}, now())", 1, OK, OK)
    zust('Testkonto (Entwurf)', None, 3, OK, OK)
    zust('Testkonto (freigegeben ohne Angebot)', frei, 3, OK, OK)
    # Einheiten 19 und 67: alle versteckten Aufgaben, beide Kinder, beide Rollen; Testkonto wie bisher
    nr = 0
    for liste_h in (H19, H67):
        liste = [(None, s, k, {'aufgabe_id': a, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': f'u{a}-{k}-{s}'}) for a in liste_h for k in (1, 2) for s in ('kind', 'leiter')]
        rs = laufen(pg, liste)
        for (s0, s, k, d), r in zip(liste, rs):
            if nachher: assert not r['ok'] and r['fehler'].startswith(F) and r['schreibt'] == [] and r['seq_gleich'] and r['xact_delta'] == 0 and not r['loesung'], (d, r)
            else: assert r['ok'] and r['loesung'], (d, r)       # vorher: angenommen UND Lösung in der Antwort
        nr += len(rs)
        rt = laufen(pg, [(None, 'leiter', 3, {'aufgabe_id': a, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': f'ut{a}'}) for a in liste_h[:5]])
        assert all(r['ok'] for r in rt)
    return fs, res, zs, nr


def psql_roh(pg, sql):
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-c', sql], capture_output=True, text=True)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def api(pg, l, d, schl='kind'):
    return psql_roh(pg, f"select api.schule_uebung_pruefen('{schl}', {lit(json.dumps({**d, 'lernender_id': l}))}::jsonb)::text;")


def zahl(pg, sql):
    return int(q1(pg, sql))



# --- Nicht-Superuser-Lauf (Supabase: postgres ist KEIN Superuser, darf keine Zeilensperre auf Systemkataloge nehmen; Fund 17.12.2026: 42501 an pg_proc) ---
ALT_PAKET_MD5 = {'luecke_wertung_probe.sql': '86c8ed669d64f057db6785c70cee51ef', 'luecke_wertung_einspielen.sql': '4c8f6d5b221444549344b7ca3432c187',
                 'luecke_wertung_ruecknahme_probe.sql': '90bbd0caf30177dd69bb5cd899e5b5d0', 'luecke_wertung_ruecknahme.sql': 'e2875e7cbfa8ea9ef8ace4cdda7e3cab',
                 'wdh_lese_probe.sql': '16b23ca35256e6bebe82e8fa9d98fb11', 'wdh_lese_einspielen.sql': 'b3e7716395d74417a3e11acec16daee0',
                 'wdh_lese_ruecknahme_probe.sql': '5242aadfc8b98ff5ec222b702eb91042', 'wdh_lese_ruecknahme.sql': '61b583aa9a298d5c097f6ffb652c8c66'}   # md5 der Pakete vor der Aenderung (Commit 709982db)
ROLLE = 'paket_besitzer'


def alt_paket(name, text):
    """Rekonstruiert das ALTE Paket (Zeilensperre auf pg_proc) aus dem neuen; md5-gleich zum frueher ausgelieferten Paket."""
    t = re.sub(r'^-- Schutz gegen Parallellauf: .*\n', '', text, count=1, flags=re.M)
    t, n = re.subn(r'^  perform pg_advisory_xact_lock\(.*\n', '', t, count=1, flags=re.M); assert n == 1
    marker = "nichts geaendert: Funktion nicht gefunden'; end if;\n"
    assert t.count(marker) == 1
    t = t.replace(marker, marker + '  perform 1 from pg_proc where oid = v_oid for no key update;\n')
    assert md5(t) == ALT_PAKET_MD5[name], (name, md5(t))
    return t


def rolle_einrichten(pg):
    """Rolle ohne Superuser, Besitzer aller Objekte (wie postgres auf Supabase: Besitzer, aber kein Superuser)."""
    pg.sql(f"create role {ROLLE} nosuperuser nocreaterole nocreatedb nologin noinherit;\n" + """do $o$ declare r record; begin
  for r in select nspname from pg_namespace where nspname in ('schule', 'api', 'council') loop execute format('alter schema %I owner to paket_besitzer', r.nspname); end loop;
  for r in select c.oid::regclass::text n, c.relkind k from pg_class c where c.relnamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and c.relkind in ('r', 'p', 'v', 'm', 'S') and not exists (select 1 from pg_depend d where d.objid = c.oid and d.deptype in ('a', 'i') and d.classid = 'pg_class'::regclass and c.relkind = 'S') loop
    execute format('alter %s %s owner to paket_besitzer', case r.k when 'S' then 'sequence' when 'v' then 'view' when 'm' then 'materialized view' else 'table' end, r.n); end loop;
  for r in select p.oid::regprocedure::text n, p.prokind k from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) loop
    execute format('alter %s %s owner to paket_besitzer', case r.k when 'p' then 'procedure' else 'function' end, r.n); end loop;
  for r in select t.oid::regtype::text n from pg_type t where t.typnamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and t.typtype in ('e', 'd') loop
    execute format('alter type %s owner to paket_besitzer', r.n); end loop;
end $o$;""")
    assert q1(pg, f"select rolsuper::text || rolcreaterole::text from pg_roles where rolname = '{ROLLE}';") == 'falsefalse'
    assert q1(pg, f"select count(*) from pg_proc where pronamespace = 'schule'::regnamespace and proowner <> '{ROLLE}'::regrole;") == '0'


def paket_rolle(pg, text, fehler=None, sqlstate=None):
    """Paket wie psql_roh in EINEM execute innerhalb eines do-Blocks, aber als set role <nicht-Superuser>; mit \\set VERBOSITY verbose, damit der SQLSTATE sichtbar ist."""
    f = Path(pg.dir) / 'r.sql'
    f.write_text(f"\\set VERBOSITY verbose\nset role {ROLLE};\ndo $chk$ begin if current_user <> '{ROLLE}' or (select rolsuper from pg_roles where rolname = current_user) then raise exception 'Rolle nicht nicht-Superuser'; end if; end $chk$;\n"
                 f"do $rbpaket$ begin execute $rbpaketinhalt${text}$rbpaketinhalt$; end $rbpaket$;\n", encoding='utf-8')
    os.chmod(f, 0o644)
    p = subprocess.run([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-1', '-f', str(f)], capture_output=True, text=True)
    if fehler is None:
        assert p.returncode == 0, p.stderr[-2000:]
    else:
        assert p.returncode != 0 and fehler in p.stderr and (sqlstate is None or f'ERROR:  {sqlstate}:' in p.stderr), (fehler, sqlstate, p.stderr[:900])
    return p.stdout + p.stderr


def sperre_pruefen(pg, schluessel, text, erwartet_alt_md5, fun):
    """Zweiter Lauf desselben Pakets waehrend ein anderer die Paket-Sperre haelt: lock_timeout (55P03), nichts geaendert; danach laeuft das Paket."""
    h = subprocess.Popen([f'{pg.bin}/psql', '-h', pg.dir, '-p', pg.port, '-U', 'postgres', '-X', '-q', '-At', '-c', f"select pg_advisory_lock(hashtext('{schluessel}')); select pg_sleep(30);"],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        import time
        for _ in range(50):
            if q1(pg, "select count(*) from pg_locks where locktype = 'advisory' and granted;") != '0': break
            time.sleep(0.1)
        else: raise AssertionError('Sperre nicht gehalten')
        vor = fun()
        paket_rolle(pg, text, 'lock timeout', '55P03')
        assert fun() == vor
    finally:
        h.kill(); h.wait()
        q1(pg, "select pg_terminate_backend(pid) from pg_locks where locktype = 'advisory' and granted and pid <> pg_backend_pid();")
        for _ in range(50):
            if q1(pg, "select count(*) from pg_locks where locktype = 'advisory' and granted and pid <> pg_backend_pid();") == '0': break
            time.sleep(0.1)

def teil2():
    b = T.pg_bin()
    if not b:
        print('Teil 2 uebersprungen: kein lokaler Postgres'); return
    pg = T.PG(b)
    try:
        print('Postgres lokal:', q1(pg, 'select version();'))
        sig = lesen(L.ECHT); sig2 = lesen(ECHT2)
        pg.sql(SCHEMA.read_text(encoding='utf-8'))
        pg.sql('set check_function_bodies = off;\n' + '\n'.join(t[:t.rindex('$function$') + 10] + ';' for t in list(sig.values()) + list(sig2.values())))
        pg.sql(NACHBAU + TRIGGER + HILFE)
        pg.sql(fixture_sql())
        fun = lambda: q1(pg, "select md5(pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure));")
        assert fun() == ALT_MD5, 'Fixture in der lokalen Datenbank nicht md5-gleich zur echten Funktion'
        # jede Fixture-Funktion in der lokalen Datenbank md5-gleich zum Text (Gegenprobe, dass nichts ueberschrieben wurde)
        for k, v in {**sig, **sig2}.items():
            ident = k.split('(')[0] + '(' + k.split('(', 1)[1]
            assert q1(pg, f"select md5(pg_get_functiondef('{ident}'::regprocedure)) = '{md5(v)}';") == 't', k
        assert zahl(pg, "select count(*) from pg_trigger where not tgisinternal and tgrelid::regclass::text like 'schule.%'") == 17
        eig = lambda: q1(pg, "select proowner::regrole::text || proconfig::text || coalesce(proacl::text, '-') || prosecdef from pg_proc where oid = 'schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure;")
        eig0 = eig()
        ps = dict(L.pakete())
        # Ausgangslage: Zeilen auf Einheit 19/67 = 0
        assert zahl(pg, "select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where a.einheit_id in (19, 67)") == 0
        vor_f, vor_r, vor_z, vor_n = matrix(pg, False)
        print('vorher : alle Faelle laufen wie erwartet (Einstieg api.schule_uebung_pruefen, echte Ausloeser)')
        pg.paket(ps['luecke_wertung_probe.sql'], 'PROBELAUF bestanden (LW Einspielen)')
        assert fun() == ALT_MD5
        # Abbrueche
        pg.sql("select set_config('x.y', '1', false);"
               "insert into schule.lernender(id, anzeigename) values (99, 'x');"
               f"do $rbpaket$ begin execute $rbpaketinhalt${ps['luecke_wertung_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$;", 'schon eine Transaktions-ID')
        assert zahl(pg, 'select count(*) from schule.lernender where id = 99;') == 0 and fun() == ALT_MD5
        d = q1(pg, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure);")
        pg.sql(d.replace("raise exception 'Keine Übungsaufgabe'", "raise exception 'Keine Uebungsaufgabe'"))   # Funktionstext weicht ab
        pg.paket(ps['luecke_wertung_einspielen.sql'], 'Funktionstext weicht ab')
        pg.sql(L.echt())
        assert fun() == ALT_MD5
        pg.paket(ps['luecke_wertung_ruecknahme_probe.sql'], 'PROBELAUF bestanden (LW Ruecknahme)')
        pg.paket(ps['luecke_wertung_einspielen.sql'])
        assert fun() == NEU_MD5, fun()
        nach_f, nach_r, nach_z, nach_n = matrix(pg, True)
        print('nachher: alle Faelle laufen wie erwartet; Ablehnungen ohne Schreibversuch und ohne Loesung')
        # Regression: was angenommen wird, schreibt dieselben Tabellen/Zeilen wie vorher
        for c, rv, rn in zip(nach_f, vor_r, nach_r):
            if c['alt'] == OK and c['neu'] == OK:
                assert rv['schreibt'] == rn['schreibt'] and rv['zuwachs'] == rn['zuwachs'], (c['name'], rv, rn)
        pg.paket(ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5
        pg.paket(ps['luecke_wertung_ruecknahme_probe.sql'], 'PROBELAUF bestanden (LW Ruecknahme)'); assert fun() == NEU_MD5
        assert eig() == eig0, 'Eigenschaften der Funktion veraendert'
        # --- Abschluss-Laeufe (committed), Funktion NEU ---
        def ok_(l, d, schl='kind'):
            rc, out, err = api(pg, l, d, schl); assert rc == 0, (d, err); return json.loads(out)

        def abg(l, d, text, schl='kind'):
            rc, out, err = api(pg, l, d, schl); assert rc != 0 and text in err and 'loesung' not in err, (d, out, err)
        n_v0 = zahl(pg, 'select count(*) from schule.versuch')
        # S1 reguelaere Uebung bis zur Landung
        for i, a_ in enumerate((101, 102, 103)):
            r = ok_(1, {'aufgabe_id': a_, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': f's1-{i}'})
        _k = q1(pg, "select sitzt::text || coalesce(landung_art, '-') || ' ' || eigene_loesungen || ' ' || folge || ' ' || coalesce(landung::text,'') from schule.karte_stand where lernender_id = 1 and lernziel = 'lz1';"); assert _k.startswith('true'), _k
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 1 and grund = 'landung'") == 1
        # zweiter Anlauf regulaer (sichtbare Aufgabe): 1. falsch, 2. richtig
        r = ok_(2, {'aufgabe_id': 101, 'antwort': {'wert': 4}, 'anlauf': 1, 'client_id': 's1a'}); assert r['nochmal']
        r = ok_(2, {'aufgabe_id': 101, 'antwort': {'wert': 5}, 'anlauf': 2, 'client_id': 's1b'}); assert r['richtig'] is True
        # S2 Nachbessern bis wieder gelandet
        for i, a_ in enumerate((141, 142, 143)): ok_(1, {'aufgabe_id': a_, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': f's2-{i}'})
        assert q1(pg, "select sitzt::text from schule.karte_stand where lernender_id = 1 and lernziel = 'lzN';") == 'true'
        # S3 Wiederholung bestanden
        r = ok_(1, {'aufgabe_id': 131, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's3'}); assert r['wiederholung']['bestanden'] is True
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 1 and grund = 'wdh'") == 1
        # S4 Mischkarte gueltig
        r = ok_(1, {'aufgabe_id': 121, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's4', 'misch': True}); assert r['misch']['gueltig'] is True
        assert zahl(pg, "select count(*) from schule.misch_ausgabe where aufgabe_id = 121 and eingeloest_am is not null") == 1
        # S5 Expedition angeboten, versteckter Teil dazwischen abgelehnt, Abschlussbelohnung genau einmal
        r = ok_(1, {'aufgabe_id': 10081, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's5a'}); assert r['expedition']['geschafft'] is False
        abg(1, {'aufgabe_id': 10089, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's5x'}, F)
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 1 and grund = 'expedition'") == 0
        r = ok_(1, {'aufgabe_id': 10082, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's5b'}); assert r['expedition']['geschafft'] is True
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 1 and grund = 'expedition' and bezug = 'expedition:8'") == 1
        ok_(1, {'aufgabe_id': 10082, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's5c'})        # noch ein Versuch auf den erledigten Teil: Belohnung bleibt einmal
        ok_(1, {'aufgabe_id': 10082, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's5b'})        # Wiedergabe
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 1 and grund = 'expedition' and bezug = 'expedition:8'") == 1
        # S6 Bestandsschutz K8: Expedition 5 (echt begonnen, ohne Angebot) bis zum Abschluss
        assert zahl(pg, "select count(*) from schule.expedition_angebot where lernender_id = 2 and expedition_id = 5") == 0
        r = ok_(2, {'aufgabe_id': 10052, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's6'}); assert r['expedition']['geschafft'] is True
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 2 and bezug = 'expedition:5'") == 1
        # S7 Expedition NUR per Testsitzung begonnen: bleibt gesperrt, auch nach Abschluss anderer Laeufe
        abg(1, {'aufgabe_id': 10062, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's7'}, E)
        # S8 Testkonto: versteckte Aufgabe wie bisher
        ok_(3, {'aufgabe_id': 104, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 's8'}, 'leiter')
        # S9 Dedupe nach Abschluss: gespeicherte Antwort kommt zurueck, Zeilenzahlen unveraendert
        z0 = zahl(pg, 'select count(*) from schule.versuch') + zahl(pg, 'select count(*) from schule.sterne') + zahl(pg, 'select count(*) from schule.karte_stand')
        r = ok_(1, {'aufgabe_id': 105, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 'c105'}); assert r['wiederholt'] is True
        r = ok_(1, {'aufgabe_id': 106, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 'c106'}); assert r['wiederholt'] is True and 'loesung' not in r
        assert z0 == zahl(pg, 'select count(*) from schule.versuch') + zahl(pg, 'select count(*) from schule.sterne') + zahl(pg, 'select count(*) from schule.karte_stand')
        # S10 gleichzeitige Doppelaufrufe (8 echte Verbindungen)
        stand = q1(pg, "select (select count(*) from schule.versuch) || '/' || (select count(*) from schule.sterne) || '/' || (select count(*) from schule.misch_ausgabe) || '/' || (select count(*) from schule.karte_stand);")
        with ThreadPoolExecutor(8) as ex_:
            neu_ = list(ex_.map(lambda i: api(pg, 1, {'aufgabe_id': 104, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': f'par{i}'}), range(8)))
            zweit = list(ex_.map(lambda i: api(pg, 1, {'aufgabe_id': 106, 'antwort': {'wert': 5}, 'anlauf': 2, 'client_id': f'pa2{i}'}), range(8)))
            wieder = list(ex_.map(lambda i: api(pg, 1, {'aufgabe_id': 105, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 'c105'}), range(8)))
        assert all(rc != 0 and F in err for rc, out, err in neu_), neu_
        assert all(rc != 0 and F in err for rc, out, err in zweit), zweit
        assert all(rc == 0 and json.loads(out)['wiederholt'] for rc, out, err in wieder), wieder
        assert stand == q1(pg, "select (select count(*) from schule.versuch) || '/' || (select count(*) from schule.sterne) || '/' || (select count(*) from schule.misch_ausgabe) || '/' || (select count(*) from schule.karte_stand);")
        # gleichzeitig dieselbe NEUE Antwort auf eine sichtbare Aufgabe: genau ein Versuch, genau eine Buchung
        with ThreadPoolExecutor(6) as ex_:
            gl = list(ex_.map(lambda i: api(pg, 2, {'aufgabe_id': 102, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 'gleich'}), range(6)))
        assert sum(1 for rc, o, e in gl if rc == 0) >= 1 and zahl(pg, "select count(*) from schule.versuch where lernender_id = 2 and client_id = 'gleich'") == 1
        assert zahl(pg, "select count(*) from schule.sterne where lernender_id = 2 and bezug = 'aufgabe:102'") == 1
        # Ende: Einheiten 19/67 nach allem ohne Versuch
        assert zahl(pg, "select count(*) from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where a.einheit_id in (19, 67)") == 0
        # Ruecknahme
        pg.paket(ps['luecke_wertung_ruecknahme.sql'])
        assert fun() == ALT_MD5
        assert q1(pg, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure) = $x$" + L.echt() + "$x$;") == 't'
        assert eig() == eig0
        pg.paket(ps['luecke_wertung_ruecknahme.sql']); assert fun() == ALT_MD5     # zweiter Lauf: nichts zu tun
        pg.paket(ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5     # und wieder vor
        # --- Nicht-Superuser (wie postgres auf Supabase): Besitzer der Objekte, aber kein Superuser ---
        assert q1(pg, "select pg_advisory_xact_lock(hashtext('x')) is not null, pg_current_xact_id_if_assigned() is null;") == 't|t', 'advisory lock darf keine Transaktions-ID vergeben'
        pg.paket(ps['luecke_wertung_ruecknahme.sql']); assert fun() == ALT_MD5
        rolle_einrichten(pg)
        for n in ('luecke_wertung_probe.sql', 'luecke_wertung_einspielen.sql'):      # Reproduktion: das ALTE Paket scheitert mit genau dem Fehler der echten Datenbank
            _e = paket_rolle(pg, alt_paket(n, ps[n]), 'permission denied for table pg_proc', '42501'); assert fun() == ALT_MD5
            print('  altes Paket', n, 'als', ROLLE, '->', next(l for l in _e.splitlines() if 'ERROR' in l)[-120:])
        paket_rolle(pg, ps['luecke_wertung_probe.sql'], 'PROBELAUF bestanden (LW Einspielen)'); assert fun() == ALT_MD5
        sperre_pruefen(pg, 'luecke_wertung_paket', ps['luecke_wertung_einspielen.sql'], ALT_MD5, fun)
        paket_rolle(pg, ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5
        paket_rolle(pg, ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5          # zweiter Lauf: nichts zu tun
        paket_rolle(pg, ps['luecke_wertung_ruecknahme_probe.sql'], 'PROBELAUF bestanden (LW Ruecknahme)'); assert fun() == NEU_MD5
        paket_rolle(pg, ps['luecke_wertung_ruecknahme.sql']); assert fun() == ALT_MD5 and q1(pg, "select pg_get_functiondef('schule.uebung_pruefen_intern(bigint,jsonb)'::regprocedure) = $x$" + L.echt() + "$x$;") == 't'
        paket_rolle(pg, ps['luecke_wertung_ruecknahme.sql']); assert fun() == ALT_MD5
        paket_rolle(pg, ps['luecke_wertung_einspielen.sql']); assert fun() == NEU_MD5
        assert eig().replace(ROLLE, 'postgres') == eig0, 'Eigenschaften der Funktion (ausser Besitzer) veraendert'
        print('Nicht-Superuser-Rolle (Besitzer der Objekte): ALTES Paket scheitert mit ERROR 42501 permission denied for table pg_proc; NEUES: Probe, Einspielen, zweiter Lauf, Ruecknahme-Probe, Ruecknahme, Sperre gegen Parallellauf (lock timeout 55P03): ok')
        print('Pakete: Probe, Einspielen, zweiter Lauf, Ruecknahme-Probe, Ruecknahme (md5-gleich), Abbruch bei abweichendem Funktionstext und bei vergebener Transaktions-ID: ok')
        print('Abschluss-Laeufe S1-S10 (Landung, 2. Anlauf, Nachbessern, Wiederholung, Mischkarte, Expedition bis Abschluss mit einmaliger Belohnung, Bestandsschutz, Testsitzungs-Expedition gesperrt, Doppelaufrufe): ok')
        print(f'Zustandsmatrix 13 Entwurfs-Expeditionen x 5 Teile (nachher): { {k: v for k, v in nach_z.items()} }; Einheiten 19/67: {nach_n} Aufrufe (alle versteckten x K5/K8 x kind/leiter), nachher alle abgelehnt')
        print('| Fall | vorher | nachher | geschriebene Tabellen (nachher, falls angenommen) | Lösung in der Antwort nachher |')
        print('|---|---|---|---|---|')
        for c, rv, rn in zip(nach_f, vor_r, nach_r):
            print(f"| {c['name']} | {ergebnis_text(rv)} | {ergebnis_text(rn)} | {', '.join(rn['schreibt']) if rn['ok'] and not rn['wiederholt'] else '-'} | {'ja' if rn['loesung'] else 'nein'} |")
    finally:
        pg.ende()


def main():
    teil1()
    teil2()
    print('OK')


if __name__ == '__main__':
    main()
