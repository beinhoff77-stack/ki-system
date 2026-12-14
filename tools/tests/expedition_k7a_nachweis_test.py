"""Nachweise vor den Stationen und vor der Freigabe der Klasse-7-Expeditionen (K7a). Aufruf: RB_PG_PORT=55477 python3 -I -B tools/tests/expedition_k7a_nachweis_test.py  (Ende: OK, Rückgabewert 0)

Lokale, leere PostgreSQL-Instanz (NICHT die echte Datenbank). Aufbau wie expedition_k7a_gemeinsam_test.py (Zustand C = Staffelung + Bestand), dazu:
  ECHT (Text aus der echten Datenbank vom 14.12.2026, nur SELECT; md5(pg_get_functiondef) wird gegen die echten Werte unten geprüft):
    schule.reise_karte (tools/tests/expedition_staffel/nachbau_reise_karte_echt.sql)
    versuch_karte, offene_entscheiden, versuch_wertung, versuch_buchen, versuch_buchen_np0, karte_np_takt, karte_wdh_ereignis, karte_wdh_zaehler, heute_tag, zusatz_eingeplant,
    zusatz_geschafft_buchen, zusatz_landung_ausloesen (tools/tests/expedition_staffel/nachbau_kette_echt.sql) sowie misch_buchen, karte_buchen, expedition_angebot_ausloesen,
    expedition_lerntag_ausloesen, lerntag_aus_versuch (schon vorhanden); Trigger wie live (versuch_karte, karte_np_takt, karte_wdh_ereignis, karte_wdh_zaehler, karte_zusatz_abschluss,
    karte_expedition_angebot, expedition_lerntag_angebot, versuch_lerntag).
  STAND-IN (nicht echt): leere Hilfstabellen (wdh_runde_etappe, wdh_runde, abgelegt, route, block_thema, kontinent, reise_kontinent, reise_quelle), kind_gruppe, thema_einheit, zusatz_gelandet,
    ort_stand, sterne_regel, wdh_ablegen, wdh_aufgabe_da, ist_plan, rk_d_basis, nachbessern(_start): die Zweige "Zusatz-Landung bucht" und "Wiederholung abgelegt" und der Kontinente-Teil der Karte
    laufen deshalb nicht; karte_landet (nur eigene_loesungen >= Ziel), landung_speichern (leer).
  NICHT nachgebaut: Trigger sterne_aus_versuch, versuch_misch_verfall, cockpit_versuch_erstwert, versuch_dauer, versuch_fehlbild, versuch_hilfe_merken, versuch_test_wdh, sterne_aufruf_zaehlen,
    die API-Hüllen (api.schule_reise_karte), ueb_s1/s2_karte (für Konten ohne Leitung nur Durchreichung), die Anmeldung."""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import expedition_k7a_gemeinsam_test as G  # noqa: E402
import expedition_paket as P  # noqa: E402
import expedition_paket_test as K  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

NB = G.NB
DREI = P.DREI
ES, ST, FG = G.ES if hasattr(G, 'ES') else ['expedition_k7_' + k.split('-', 1)[1] for k in DREI], 'expedition_k7_stationen', 'expedition_k7_freigabe'
ok, merke = G.ok, G.merke

# md5(pg_get_functiondef) der echten Datenbank, gelesen am 14.12.2026 (nur SELECT)
LIVE_MD5 = {
    'schule.reise_karte(bigint)': 'eb7a1063a13a9eece37d67e16bedaa70',
    'schule.versuch_karte()': 'eb86506061295e76aeb1d9641d65a96d',
    'schule.offene_entscheiden(bigint,bigint)': 'ef70bfe9aed19ae6437f63911702d58c',
    'schule.versuch_wertung(schule.versuch)': 'c2f4a635b0885b114333d3a4cd6b35e5',
    'schule.versuch_buchen(schule.versuch)': '5ad77df9d76c2662de6465c0860ed565',
    'schule.versuch_buchen_np0(schule.versuch)': '260513b3571419864c178c8090f0411a',
    'schule.karte_np_takt()': 'b165b9651d20a03a44beae8a3bc877d3',
    'schule.karte_wdh_ereignis()': 'fe23b069aa7ae233f21d2db7e59a12b6',
    'schule.karte_wdh_zaehler()': 'fd1a063e889eabacf054951607470f93',
    'schule.heute_tag(bigint)': '142bee4f9f5dd1c758a183e0c1e66ef4',
    'schule.zusatz_eingeplant(bigint,bigint)': '68e00b5e0aa157113e937a0f35d199d3',
    'schule.zusatz_geschafft_buchen(bigint,bigint)': 'a1cf632e750e9695884594df8991b57d',
    'schule.zusatz_landung_ausloesen()': '7dc3c9d3276bd9867bcd38044ad0dd66',
    'schule.misch_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)': '38d25e63ce6a2b89b9d727dbdaa7bb7e',
    'schule.karte_buchen(bigint,bigint,boolean,smallint,timestamp with time zone)': '15e43cda7934d1616e9f74f3744e37a5',
    'schule.expedition_angebot_ausloesen()': 'ef175bcba2cd2386b8c822cdc0357b8a',
    'schule.expedition_lerntag_ausloesen()': '20a1d973281af05e0fd023b21d33e537',
    'schule.lerntag_aus_versuch()': 'cb9c23ae8732caa8d5ec943c25e425be',
}
# Trigger der echten Datenbank auf karte_stand und versuch (pg_trigger, 14.12.2026), soweit nachgebaut
TRIGGER_ECHT = {'karte_stand': ['karte_expedition_angebot', 'karte_np_takt', 'karte_wdh_ereignis', 'karte_wdh_zaehler', 'karte_zusatz_abschluss'],
                'versuch': ['versuch_karte', 'versuch_lerntag'], 'lerntag': ['expedition_lerntag_angebot']}


def aufbau(pg):
    """Zustand C im Nachbau (wie expedition_k7a_gemeinsam_test.main bis vor dem Einspielen der Entwürfe)."""
    G._kopf_der_meldung()
    out = P.pakete()
    K.pruefe_formal(out)
    K.PAK.clear()
    K.nachbau(pg)
    G.staffel_schicht(pg)
    fx = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) from schule.expedition x where x.schluessel <> all(" + G.ALLE_K7 + ")")
    fa = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) from schule.aufgabe a where a.pool = 'expedition'")
    fs = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(t::text), ',' order by t.id), '')) from schule.reise_station t where t.name <> all(array['Concordia-Station','Kunlun-Station','Dome-Fuji-Station'])")
    fse = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), '')) from schule.reise_station_expedition t")
    K.PAK.update(P.pakete(fremd_x=fx, fremd_a=fa, fremd_station=fs, fremd_se=fse))
    ok('Zustand C im Nachbau; Pakete = ausgelieferte Pakete bis auf die vier Bindungswerte der übrigen Bestandszeilen')


def echte_kette(pg):
    # Stand-in-Trigger aus staffel_schicht ersetzen durch die echten Texte
    pg.sql("drop trigger versuch_karte on schule.versuch; drop function schule.versuch_karte();")
    pg.sql((NB / 'nachbau_kette_echt.sql').read_text(encoding='utf-8'))
    pg.sql((NB / 'nachbau_reise_karte_echt.sql').read_text(encoding='utf-8'))
    pg.sql("alter database postgres set track_functions = 'all';")
    for sig, soll in LIVE_MD5.items():
        ist = pg.q(f"select md5(pg_get_functiondef('{sig}'::regprocedure))")
        assert ist == soll, (sig, ist, soll)
    ok(f'{len(LIVE_MD5)} Funktionen im Nachbau haben md5(pg_get_functiondef) = Wert der echten Datenbank vom 14.12.2026 (reise_karte, versuch_karte-Kette, BEFORE-Trigger-Funktionen, zusatz_*, misch_buchen, karte_buchen, Staffel-Trigger)')
    for rel, namen in TRIGGER_ECHT.items():
        ist = sorted(pg.q(f"select tgname from pg_trigger t join pg_class c on c.oid = t.tgrelid join pg_namespace n on n.oid = c.relnamespace where n.nspname = 'schule' and c.relname = '{rel}' and not tgisinternal").split())
        assert ist == sorted(namen), (rel, ist, namen)
    ok('Trigger auf karte_stand (5), versuch (versuch_karte, versuch_lerntag) und lerntag (1) im Nachbau = die nachgebauten Trigger der echten Datenbank (Namen); die nicht nachgebauten stehen im Kopf')


def lies_stationen_app():
    """LERN_EX_STATIONEN aus lernen.js (eine JSON-Zeile je Station)."""
    s = (WURZEL / 'lernen.js').read_text(encoding='utf-8')
    a = s.index('const LERN_EX_STATIONEN = ['); b = s.index('// </EX-STATIONEN>')
    return [json.loads(l.strip().rstrip(',')) for l in s[a:b].splitlines() if l.strip().startswith('{')]


def stand_ist_test(pg, l):
    return pg.q(f"select ist_test from schule.lernender where id = {l}") == 't'


def karte(pg, l):
    return json.loads(pg.q(f"select schule.reise_karte({l})::text"))


def stationen_der_karte(pg, l):
    return karte(pg, l)['antarktis']['stationen']


def versuch_am(pg, l, aufgabe, tage_zurueck, richtig=True, misch=False, tag=''):
    pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, anlauf, am, misch) values ({l}, {aufgabe}, 'n-{l}-{aufgabe}-{tage_zurueck}-{tag}-{'m' if misch else 'r'}-' || clock_timestamp()::text, "
           f"{str(richtig).lower()}, 1, now() - interval '{tage_zurueck} days', {str(misch).lower()});")


KARTEN_B = [('terme.umformen', 'ausmultiplizieren'), ('terme.umformen_teil2', 'summe_mal_summe'), ('terme.umformen_teil2', 'ausklammern'), ('messen.flaechen_vielecke', 'zusammengesetzt'),
            ('bruch.prozent_grundwert', 'zurueck'), ('bruch.prozent_grundwert', 'mehrfach'), ('bruch.prozent', 'rabatt_aufschlag'), ('finanzen.zinsen', 'zinssatz')]
KARTEN_ALLE = KARTEN_B + [('geometrie.winkelsaetze', 'innenwinkelsumme'), ('geometrie.winkelsaetze', 'vieleck')]


def neues_kind(pg, l, karten, test=False):
    pg.sql(f"insert into schule.lernender (id, anzeigename, klasse, ist_test) values ({l}, 'Kind {l}', 8, {str(test).lower()});")
    for th, lz in karten:
        pg.sql(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) select {l}, e.id, '{lz}', true, now() from schule.thema t join schule.einheit e on e.thema_id = t.id "
               f"where t.schluessel = '{th}' and e.status = 'freigegeben';")


def aufrufe(pg, namen):
    return {n: int(pg.q(f"select coalesce(sum(calls), 0) from pg_stat_user_functions where funcname = '{n}'")) for n in namen}


def zusatz_block(pg):
    """Auflage 1: Ein Kind hat einen Zusatz TATSÄCHLICH eingeplant; die Landung löst über den echten Trigger zusatz_landung_ausloesen wirklich zusatz_geschafft_buchen aus (Buchung nachgewiesen)."""
    pg.sql((NB / 'nachbau_zusatz_echt.sql').read_text(encoding='utf-8'))
    # Einheit des Zusatzthemas (geometrie.winkelsaetze) bekommt ihre beiden Etappen als inhalt (der Nachbau hatte keinen inhalt; echte Einheiten haben ihn)
    pg.sql("update schule.einheit e set inhalt = jsonb_build_object('etappen', jsonb_build_array(jsonb_build_object('lernziel', 'innenwinkelsumme', 'titel', 'x'), jsonb_build_object('lernziel', 'vieleck', 'titel', 'y'))) "
           "from schule.thema t where t.id = e.thema_id and t.schluessel = 'geometrie.winkelsaetze' and e.status = 'freigegeben';")
    th = pg.q("select t.id from schule.thema t where t.schluessel = 'geometrie.winkelsaetze'")
    ee = pg.q(f"select schule.thema_einheit({th})")
    assert ee != '' and pg.q(f"select schule.etappen_alle({ee})::text") == '{innenwinkelsumme,vieleck}'
    zfn = ['zusatz_landung_ausloesen', 'zusatz_eingeplant', 'zusatz_geschafft_buchen', 'zusatz_gelandet']
    # Kontrollkind 11: gleiche Landung, aber der Zusatz ist NICHT eingeplant (leere Route) -> Trigger läuft, bucht nichts
    # Zusatzkind 12: Zusatz eingeplant (Route-Eintrag art normal, Status aktiv, im Plan) -> Trigger bucht
    for l in (11, 12):
        neues_kind(pg, l, [('geometrie.winkelsaetze', 'vieleck'), ('messen.flaechen_vielecke', 'zusammengesetzt'), ('bruch.prozent', 'rabatt_aufschlag')])
    pg.sql(f"update schule.thema set zusatz = array[schule.kind_gruppe(12)] where id = {th};")   # Gruppe des Kindes (Stand-in kind_gruppe), das Thema ist für diese Gruppe Zusatz
    pg.sql("insert into schule.block_thema (block_id, thema_id, reihenfolge) values (900, " + th + ", 1);")
    pg.sql("insert into schule.route (lernender_id, block_id, art, status, ausgelassen, position) values (12, 900, 'normal', 'aktiv', '{}', 1);")
    assert pg.q(f"select schule.zusatz_eingeplant(12, {th})") == 't', 'Zusatz muss für Kind 12 eingeplant sein'
    assert pg.q(f"select schule.zusatz_eingeplant(11, {th})") == 'f', 'Kontrollkind hat nichts eingeplant'
    for l in (11, 12):   # Ausgangslage: noch kein Angebot, Zusatz noch nicht gebucht
        s = G.kind_stand(pg, l); assert s['angeboten'] == 0 and s['wartend'] == [], (l, s)
        assert pg.q(f"select count(*) from schule.expedition_angebot where lernender_id = {l}") == '0'
    def zeilen(l):
        return {t: pg.q(f"select count(*) from schule.{t} where lernender_id = {l}") for t in ('zusatz_geschafft', 'flug_erstabschluss', 'expedition_angebot')} | {'sterne_ort': pg.q(f"select count(*) from schule.sterne where lernender_id = {l} and grund = 'ort'")}
    # --- Kontrollkind: Landung ohne eingeplanten Zusatz
    v0 = aufrufe(pg, zfn)
    G.lande_echt(pg, 11, 'geometrie.winkelsaetze', 'innenwinkelsumme')
    v1 = aufrufe(pg, zfn)
    assert v1['zusatz_landung_ausloesen'] > v0['zusatz_landung_ausloesen'] and v1['zusatz_geschafft_buchen'] == v0['zusatz_geschafft_buchen'], (v0, v1)
    assert zeilen(11) == {'zusatz_geschafft': '0', 'flug_erstabschluss': '0', 'expedition_angebot': '1', 'sterne_ort': '0'}, zeilen(11)
    merke('Kontrollkind (Zusatz nicht eingeplant): Landung löst zusatz_landung_ausloesen aus (+%d Aufrufe), zusatz_geschafft_buchen wird NICHT ausgeführt (+0), keine Zusatz-Buchung, 1 Angebot' % (v1['zusatz_landung_ausloesen'] - v0['zusatz_landung_ausloesen']))
    # --- Zusatzkind: Landung bucht wirklich
    vor_stand = G.zeile(pg, 12, 'Zusatzkind vor der Landung')
    v0 = aufrufe(pg, zfn)
    G.lande_echt(pg, 12, 'geometrie.winkelsaetze', 'innenwinkelsumme')
    v1 = aufrufe(pg, zfn)
    assert v1['zusatz_geschafft_buchen'] > v0['zusatz_geschafft_buchen'], 'zusatz_geschafft_buchen wurde nicht ausgeführt'
    assert v1['zusatz_gelandet'] > v0['zusatz_gelandet'], 'der Zweig "Landung prüfen" wurde nicht erreicht (Frühausstieg)'
    z = zeilen(12)
    assert z == {'zusatz_geschafft': '1', 'flug_erstabschluss': '1', 'expedition_angebot': '1', 'sterne_ort': '1'}, z
    assert pg.q("select sterne from schule.zusatz_geschafft where lernender_id = 12") == '100' and pg.q("select block_id from schule.zusatz_geschafft where lernender_id = 12") == '900'
    assert pg.q(f"select einheit_id from schule.zusatz_geschafft where lernender_id = 12") == ee and pg.q(f"select einheit_id from schule.flug_erstabschluss where lernender_id = 12") == ee
    merke('Zusatzkind: zusatz_geschafft_buchen +%d Aufrufe, zusatz_gelandet +%d (Buchungszweig erreicht); gebucht: 1 Zeile zusatz_geschafft (100 Sterne, Block 900), 1 Stempel flug_erstabschluss, 1 Sternbuchung "ort"' % (v1['zusatz_geschafft_buchen'] - v0['zusatz_geschafft_buchen'], v1['zusatz_gelandet'] - v0['zusatz_gelandet']))
    # Zustandswechsel der Expedition/Staffel
    nach = G.zeile(pg, 12, 'Zusatzkind nach der Landung')
    assert nach['angeboten'] == 1 and nach['vorn'] == 1 and nach['wartend'] == [] and nach['bald_lerntage'] is None, nach
    assert G.kind_liste(pg, 12) == [('7-pflasterplatz', 'angeboten')], G.kind_liste(pg, 12)
    assert G.kind_stand(pg, 11)['angeboten'] == 1 and G.kind_liste(pg, 11) == [('7-pflasterplatz', 'angeboten')]
    # genau EIN zulässiges Angebot
    ang = pg.q("select string_agg(x.schluessel || ':' || x.status || ':' || schule.expedition_sichtbar(12, x) || ':' || schule.expedition_voraussetzungen_ok(12, x) || ':' || coalesce(schule.expedition_zustand(12, x), '-'), ',') "
               "from schule.expedition_angebot a join schule.expedition x on x.id = a.expedition_id where a.lernender_id = 12")
    assert ang == '7-pflasterplatz:freigegeben:true:true:angeboten', ang
    ok('Zusatz tatsächlich eingeplant: die echte Kette (Versuch -> karte_stand.sitzt -> Trigger karte_zusatz_abschluss -> zusatz_landung_ausloesen -> zusatz_eingeplant -> zusatz_geschafft_buchen) bucht wirklich (Zusatz geschafft, Stempel, 100 Sterne je genau einmal); Kontrollkind ohne eingeplanten Zusatz: zusatz_geschafft_buchen nicht ausgeführt')
    ok('Staffel in dieser Landung: Zustand 7-pflasterplatz wechselt für das Zusatzkind von nicht angeboten (angeboten 0) auf angeboten (angeboten 1, vorn 1, nichts wartend); genau EINE Angebotszeile, Expedition freigegeben, sichtbar, Voraussetzungen erfüllt, Zustand "angeboten"; Kontrollkind identisch (1 Angebot)')
    # zweiter Aufruf: dieselbe Landung wird erneut ausgelöst (sitzt false -> true; Trigger feuert mit old.sitzt = false), dazu direkter Aufruf der Buchungsfunktion
    pg.sql(f"update schule.karte_stand k set sitzt = false from schule.einheit e where e.id = k.einheit_id and k.lernender_id = 12 and e.thema_id = {th} and k.lernziel = 'innenwinkelsumme';")
    w0 = aufrufe(pg, zfn)
    pg.sql(f"update schule.karte_stand k set sitzt = true from schule.einheit e where e.id = k.einheit_id and k.lernender_id = 12 and e.thema_id = {th} and k.lernziel = 'innenwinkelsumme';")
    w1 = aufrufe(pg, zfn)
    assert w1['zusatz_geschafft_buchen'] > w0['zusatz_geschafft_buchen'], 'zweiter Auslöser hat zusatz_geschafft_buchen nicht erreicht'
    assert pg.q(f"select schule.zusatz_geschafft_buchen(12, {th})") == 'f', 'direkter Zweitaufruf darf nichts Neues buchen (false)'
    assert zeilen(12) == z, (zeilen(12), z)
    nach2 = G.kind_stand(pg, 12); assert nach2['angeboten'] == 1 and nach2['wartend'] == [] and G.kind_liste(pg, 12) == [('7-pflasterplatz', 'angeboten')], nach2
    pg.sql("select schule.expedition_angebot_pruefen(12); select schule.expedition_angebot_pruefen(12);")
    assert zeilen(12) == z
    assert pg.q("select count(*) from (select lernender_id, expedition_id from schule.expedition_angebot group by 1, 2 having count(*) > 1) q") == '0'
    ok('Zweiter Aufruf (Landung erneut ausgelöst: sitzt false -> true; zusatz_geschafft_buchen +%d Aufrufe; dazu direkter Aufruf, Rückgabe false): kein zweites Angebot (weiter genau 1), keine zweite Zusatz-Buchung, kein zweiter Stempel, keine zweite Sternbuchung; Staffelstand unverändert' % (w1['zusatz_geschafft_buchen'] - w0['zusatz_geschafft_buchen']))


def main():
    b = T.pg_bin()
    if not b:
        print('FEHLER: kein Postgres gefunden'); return 1
    pg = K.PGX(b)
    try:
        aufbau(pg)
        echte_kette(pg)
        app = lies_stationen_app()
        assert [s['nr'] for s in app[-3:]] == [22, 23, 24] and len(app) == 24
        ES_ = ['expedition_k7_' + k.split('-', 1)[1] for k in DREI]

        # ================= Punkt 1: Karte in den Zuständen =================
        z0 = pg.q("select count(*) from schule.reise_station")
        assert z0 == '21'
        k_c0 = {l: stationen_der_karte(pg, l) for l in (1, 3)}
        assert len(k_c0[1]) == 21 and k_c0[1] == k_c0[3]
        for n in ES_:
            pg.datei(n + '_probe.sql', erwartet_fehler='PROBELAUF bestanden'); pg.datei(n + '_einspielen.sql')
        k_c1 = {l: stationen_der_karte(pg, l) for l in (1, 3)}
        assert len(k_c1[1]) == 21 and k_c1[1] == k_c1[3] == k_c0[1], 'Entwürfe allein ändern die Karte nicht'
        ok('Karte (echter Text reise_karte), Zustand "nur Entwürfe" (C): normales Konto und Testkonto bekommen dieselben 21 Stationen, keine der drei neuen, byte-gleich zum Zustand davor')
        pg.datei(ST + '_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert pg.q("select count(*) from schule.reise_station") == '21'
        pg.datei(ST + '_einspielen.sql')
        k_c2 = {l: stationen_der_karte(pg, l) for l in (1, 3)}
        assert len(k_c2[1]) == 24 and k_c2[1] == k_c2[3]
        neu = [s for s in k_c2[1] if s['name'] in ('Concordia-Station', 'Kunlun-Station', 'Dome-Fuji-Station')]
        assert {s['name']: s['expeditionen'] for s in neu} == {'Concordia-Station': ['7-spielplatz'], 'Kunlun-Station': ['7-preisentwicklung'], 'Dome-Fuji-Station': ['7-pflasterplatz']}, neu
        assert all(not s['expeditionen'] or len(s['expeditionen']) == 1 for s in k_c2[1])
        merke('Karte, Stationen eingespielt (Entwürfe, nicht freigegeben): beide Kontotypen 24 Stationen; die Karte ist serverseitig KONTOUNABHÄNGIG (reise_karte filtert die Stationen weder nach Konto noch nach Expeditionsstatus; Name, Betreiber, Koordinaten und Schlüssel der drei neuen stehen auch für normale Konten in der Antwort, die App blendet sie aus)')
        ok('Karte, Zustand "Stationen eingespielt, nicht freigegeben": 24 Stationen für beide Kontotypen (identisch), Zuordnung 22 Concordia = 7-spielplatz, 23 Kunlun = 7-preisentwicklung, 24 Dome Fuji = 7-pflasterplatz')
        # Zweitlauf Stationen (schreibt nichts), Rücknahme, Zweitlauf Rücknahme, erneut
        z_st = K.zustand(pg)
        o = pg.datei(ST + '_einspielen.sql'); assert K.zustand(pg) == z_st
        merke('Stationen, Zweitlauf Einspielen: Meldung "%s"; Zustand unverändert' % re.sub(r'\s+', ' ', o.strip().splitlines()[-1] if o.strip() else '(keine Meldung)')[:110])
        pg.datei(ST + '_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden'); assert K.zustand(pg) == z_st
        pg.datei(ST + '_ruecknahme.sql')
        assert pg.q("select count(*) from schule.reise_station") == '21' and len(stationen_der_karte(pg, 3)) == 21
        z_zurueck = K.zustand(pg)
        pg.datei(ST + '_ruecknahme.sql'); assert K.zustand(pg) == z_zurueck
        pg.datei(ST + '_einspielen.sql'); assert len(stationen_der_karte(pg, 1)) == 24
        ok('Stationen-Paket (Punkt 4): Probe ändert nichts, Einspielen (3 Stationen + 3 Zuordnungen), Zweitlauf schreibt nichts, Rücknahme-Probe ändert nichts, Rücknahme stellt 21 Stationen her, Zweitlauf der Rücknahme schreibt nichts, erneutes Einspielen geht')
        # Namen/Zuordnung gegen die App (LERN_EX_STATIONEN)
        for s in app[-3:]:
            db = [x for x in k_c2[1] if x['name'] == s['station']]
            assert len(db) == 1 and db[0]['expeditionen'] == [s['schluessel']] and db[0]['betreiber'] == s['betreiber'], (s['station'], db)
            assert abs(float(db[0]['breite']) - s['breite']) < 5e-5 and abs(float(db[0]['laenge']) - s['laenge']) < 5e-5, (s['station'], db[0], s)
        assert [(s['nr'], s['station'], s['schluessel']) for s in app[-3:]] == [(22, 'Concordia-Station', '7-spielplatz'), (23, 'Kunlun-Station', '7-preisentwicklung'), (24, 'Dome-Fuji-Station', '7-pflasterplatz')]
        ok('Namen, Betreiber, Schlüssel und Nummern der Stationen 22 bis 24 in der Datenbankkarte = LERN_EX_STATIONEN in lernen.js; Koordinaten Datenbank (5 Stellen) zu App (4 Stellen) um höchstens 0,00005 Grad verschieden (Rundung)')
        koord = []
        for s in app[-3:]:
            db = [x for x in k_c2[1] if x['name'] == s['station']][0]
            koord.append((s['station'], float(db['breite']), float(db['laenge']), s['breite'], s['laenge']))
        for k in koord:
            merke('Koordinaten %s: Paket/Datenbank %.5f / %.5f, App %.4f / %.4f, Differenz %.5f / %.5f Grad' % (k[0], k[1], k[2], k[3], k[4], abs(k[1] - k[3]), abs(k[2] - k[4])))

        # ================= Freigabe: Probe, Einspielen, Rückweg vor dem ersten Angebot (Punkt 8) =================
        z_vor = K.zustand(pg)
        pg.datei(FG + '_probe.sql', erwartet_fehler='PROBELAUF bestanden'); assert K.zustand(pg) == z_vor
        ok('Freigabe-Probe mit den aktuellen Bindungswerten (tools/expedition_real.json = echte Datenbank 14.12.): "PROBELAUF bestanden", nichts geändert; das Bestandsangebot eines echten Kindes (Fixture) bleibt unverändert')
        ang0 = pg.q("select md5(string_agg(a::text, ',' order by lernender_id, expedition_id)) from schule.expedition_angebot a")
        pg.datei(FG + '_einspielen.sql')
        assert pg.q("select md5(string_agg(a::text, ',' order by lernender_id, expedition_id)) from schule.expedition_angebot a") == ang0
        assert pg.q("select string_agg(status, ',' order by schluessel) from schule.expedition where schluessel like '7-%'") == 'freigegeben,freigegeben,freigegeben'
        k_c3 = {l: stationen_der_karte(pg, l) for l in (1, 3)}
        # beide Konten einzeln (1 = normales Kind-Konto, 3 = Testkonto) gegen den Zustand davor UND gegeneinander; keine abgeschwächte Bedingung
        assert not stand_ist_test(pg, 1) and stand_ist_test(pg, 3), 'Konto 1 muss ein normales Kind-Konto, Konto 3 das Testkonto sein'
        assert len(k_c3[1]) == 24 and k_c3[1] == k_c2[1], 'normales Konto: Karte nach Freigabe nicht byte-gleich zum Zustand davor'
        assert len(k_c3[3]) == 24 and k_c3[3] == k_c2[3], 'Testkonto: Karte nach Freigabe nicht byte-gleich zum Zustand davor'
        assert k_c3[1] == k_c3[3], 'normales Konto und Testkonto bekommen nicht dieselbe Karte'
        merke('Karte nach Freigabe, Vergleich einzeln: normales Konto (id 1, ist_test = false) 24 Stationen, byte-gleich zu seinem Zustand "Stationen eingespielt"; Testkonto (id 3, ist_test = true) 24 Stationen, byte-gleich zu seinem Zustand davor; beide Konten untereinander byte-gleich')
        ok('Karte, Zustand "freigegeben": unverändert 24 Stationen für beide Kontotypen (die Freigabe ändert nur expedition.status, die Karte liest ihn nicht); Angebote vor/nach Freigabe byte-gleich (keine Angebote durch die Freigabe)')
        z_frei = K.zustand(pg)
        pg.datei(FG + '_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden'); assert K.zustand(pg) == z_frei
        pg.datei(FG + '_ruecknahme.sql')
        assert pg.q("select string_agg(status, ',' order by schluessel) from schule.expedition where schluessel like '7-%'") == 'entwurf,entwurf,entwurf'
        pg.datei(FG + '_ruecknahme.sql'); pg.datei(FG + '_einspielen.sql')
        assert pg.q("select count(*) from schule.expedition_angebot where expedition_id in (select id from schule.expedition where schluessel like '7-%')") == '0'
        ok('Rückweg VOR dem ersten Angebot: Rücknahme-Probe ändert nichts, Rücknahme setzt auf Entwurf, Zweitlauf der Rücknahme schreibt nichts, erneute Freigabe geht; kein K7-Angebot entstanden')

        # ================= Punkt 7: echte Kette =================
        # Kinder erst NACH der Freigabe anlegen: das Anlegen der Landungen (INSERT in karte_stand) löst über den echten Trigger karte_expedition_angebot die Staffel aus
        vor = aufrufe(pg, ['karte_np_takt', 'karte_wdh_ereignis', 'karte_wdh_zaehler', 'zusatz_landung_ausloesen', 'versuch_karte', 'offene_entscheiden', 'expedition_angebot_ausloesen'])
        # 7a regulärer Versuch + Landung: Kind 9 hat drei der vier Karten von 7-pflasterplatz
        neues_kind(pg, 9, [('geometrie.winkelsaetze', 'vieleck'), ('messen.flaechen_vielecke', 'zusammengesetzt'), ('bruch.prozent', 'rabatt_aufschlag')])
        s = G.kind_stand(pg, 9); assert s['angeboten'] == 0 and s['wartend'] == [] and s['stationen_gesamt'] == 24, s
        G.lande_echt(pg, 9, 'geometrie.winkelsaetze', 'innenwinkelsumme')
        s = G.zeile(pg, 9, 'Kind 9 nach regulärer Landung (3 Versuche, echte Kette)')
        assert s['angeboten'] == 1 and s['wartend'] == [] and G.kind_liste(pg, 9) == [('7-pflasterplatz', 'angeboten')], s
        assert pg.q("select count(*) from schule.expedition_angebot where lernender_id = 9") == '1'
        pg.sql("select schule.expedition_angebot_pruefen(9); select schule.expedition_angebot_pruefen(9);"); assert pg.q("select count(*) from schule.expedition_angebot where lernender_id = 9") == '1'
        G.versuch(pg, 9, G.uebung_ids(pg, 'geometrie.winkelsaetze', 'innenwinkelsumme')[0], True)   # erster Versuch des Lerntags nach der Landung: kein zweites Angebot
        assert pg.q("select count(*) from schule.expedition_angebot where lernender_id = 9") == '1'
        ok('Regulärer Versuch -> echte versuch_karte-Kette (offene_entscheiden, versuch_wertung, versuch_buchen, versuch_buchen_np0, karte_buchen, expedition_buchen) -> karte_stand mit allen echten Triggern: Landung gibt genau EIN Angebot (7-pflasterplatz); weitere Anstöße am selben Tag geben kein Doppelangebot')

        # 7b Mischbuchung (echte misch_buchen) auf gelandete Etappe: Kind 10 (zwei bereit: ein Angebot, eine wartend)
        neues_kind(pg, 10, KARTEN_B)
        s = G.kind_stand(pg, 10); assert s['angeboten'] == 1 and len(s['wartend']) == 1, s
        a1 = G.uebung_ids(pg, 'terme.umformen', 'ausmultiplizieren')[0]
        eid = pg.q("select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id where t.schluessel = 'terme.umformen' and e.status = 'freigegeben'")
        r0 = int(pg.q(f"select richtig from schule.karte_stand where lernender_id = 10 and einheit_id = {eid} and lernziel = 'ausmultiplizieren'"))
        pg.sql(f"insert into schule.misch_ausgabe (lernender_id, aufgabe_id, einheit_id, lernziel) values (10, {a1}, {eid}, 'ausmultiplizieren');")
        versuch_am(pg, 10, a1, 0, True, misch=True, tag='misch')
        m = pg.q(f"select (misch_ok_am is not null) || ':' || richtig from schule.karte_stand where lernender_id = 10 and einheit_id = {eid} and lernziel = 'ausmultiplizieren'")
        assert m == f'true:{r0 + 1}', m
        assert pg.q("select (eingeloest_am is not null) from schule.misch_ausgabe where lernender_id = 10") == 't'
        s = G.kind_stand(pg, 10); assert s['angeboten'] == 1 and len(s['wartend']) == 1, s
        ok('Mischbuchung (Versuch mit misch = true -> versuch_karte -> versuch_buchen_np0 -> ECHTE misch_buchen): Ausgabe eingelöst, misch_ok_am gesetzt, Antwort gezählt, die BEFORE-Trigger liefen ohne Fehler; kein Angebot dazu oder weg (Staffel: 1 angeboten, 1 wartend)')
        # 7c Nachholen
        pg.sql("select t.tage(20); alter table schule.lerntag disable trigger expedition_lerntag_angebot; insert into schule.lerntag select 10, 'Mathematik', current_date - g, 'Europe/Berlin' from generate_series(1, 16) g on conflict do nothing; alter table schule.lerntag enable trigger expedition_lerntag_angebot;")
        s = G.zeile(pg, 10, 'Kind 10 nach 16 Lerntagen ohne Anstoß')
        assert s['angeboten'] == 1 and len(s['wartend']) == 1 and s['bald_lerntage'] == 1, s
        versuch_am(pg, 10, a1, 0, True, tag='nachholen')
        s = G.zeile(pg, 10, 'Kind 10 nach dem nächsten Anstoß (echter Versuch)')
        assert s['angeboten'] == 2 and s['wartend'] == [] and s['bald_lerntage'] is None, s
        ok('Nachholen: der Anstoß (Trigger auf lerntag) fiel aus (Stand-in: Trigger für die 16 eingefügten Lerntage abgeschaltet), die Wartende blieb liegen ("beim nächsten Lerntag"); der nächste echte Versuch (Kette -> lerntag -> Staffel) holt sie nach, genau eine')
        # 7d Grenze 14 gegen 15 (Kind 7 mit allen drei Expeditionen: erstes Angebot beim Anlegen, zwei wartend)
        neues_kind(pg, 7, KARTEN_ALLE)
        s = G.kind_stand(pg, 7); assert s['angeboten'] == 1 and len(s['wartend']) == 2, s
        a7 = G.uebung_ids(pg, 'terme.umformen', 'ausmultiplizieren')[0]
        pg.sql("select t.tage(30);")   # Anker (Angebot) liegt 30 Tage zurück, vorhandene Lerntage mit
        for i in range(14, 0, -1):     # 14 Lerntage nach dem Anker (vor 14 bis vor 1 Tag), je ein echter Versuch an dem Tag, in zeitlicher Reihenfolge
            versuch_am(pg, 7, a7, i, True, tag='g')
        n_lt = int(pg.q("select schule.lerntage_seit(7, (select max(angeboten_am) from schule.expedition_angebot where lernender_id = 7))"))
        s = G.zeile(pg, 7, 'Kind 7 nach 14 Lerntagen')
        assert n_lt == 14 and s['angeboten'] == 1 and len(s['wartend']) == 2 and s['bald_lerntage'] == 1, (n_lt, s)
        versuch_am(pg, 7, a7, 0, True, tag='g15')   # der 15. Lerntag (heute): erster Versuch des Lerntags = Anstoß
        n_lt = 15   # vor dem Angebot gezählt: 14 + heute
        s = G.zeile(pg, 7, 'Kind 7 nach 15 Lerntagen')
        assert s['angeboten'] == 2 and len(s['wartend']) == 1 and s['bald_lerntage'] == 15, (n_lt, s)
        merke('Grenze: bei 14 Lerntagen seit dem letzten Angebot kein Angebot (bald_lerntage 1), beim 15. genau eines (angeboten 2, wartend 1, Anzeige 15 bis zum nächsten)')
        ok('Grenze 14 gegenüber 15 Lerntage (echte Kette, echte Trigger): bei 14 kein Angebot, bei 15 genau eines')
        # Aufrufbeweis: die echten Trigger haben gelaufen
        nach = aufrufe(pg, list(vor))
        for n in vor:
            assert nach[n] > vor[n], (n, vor[n], nach[n])
        merke('Aufrufzähler (pg_stat_user_functions, track_functions = all) in Punkt 7: ' + ', '.join(f'{n} {vor[n]}->{nach[n]}' for n in vor))
        merke('zusatz_landung_ausloesen wird in diesem Block nur ANGESTOSSEN (Kinder ohne Route: zusatz_eingeplant = false, es wird nichts gebucht); der echte Zusatz-Lauf steht im Block "Zusatz tatsächlich eingeplant"')
        ok('Beleg, dass die echten Funktionen der Kette wirklich liefen: Aufrufzähler von karte_np_takt, karte_wdh_ereignis, karte_wdh_zaehler, versuch_karte, offene_entscheiden, expedition_angebot_ausloesen stiegen (zusatz_landung_ausloesen zählt hier NICHT als Beleg, siehe Zusatz-Block)')
        # keine Doppelangebote im ganzen Bestand
        assert pg.q("select count(*) from (select lernender_id, expedition_id from schule.expedition_angebot group by 1, 2 having count(*) > 1) z") == '0'
        # Staffel-Abstand je Kind: zwischen zwei Angeboten der K7-Expeditionen derselben Kinder mindestens ein Anstoß; hier genügt: nie mehr Angebote als Landungen/Anstöße erlauben
        ok('Keine doppelte Angebotszeile (Schlüssel lernender_id + expedition_id) im gesamten Nachbau nach allen Läufen')

        zusatz_block(pg)

        # ================= Punkt 8: nach einem realen Angebot keine erzwungene Rücknahme =================
        zz = K.zustand(pg)
        n_ang = pg.q("select count(*) from schule.expedition_angebot")
        o = pg.datei(FG + '_ruecknahme.sql', erwartet_fehler='Zeitanker')
        assert K.zustand(pg) == zz and pg.q("select count(*) from schule.expedition_angebot") == n_ang
        assert pg.q("select string_agg(status, ',' order by schluessel) from schule.expedition where schluessel like '7-%'") == 'freigegeben,freigegeben,freigegeben'
        pg.datei(FG + '_ruecknahme_probe.sql', erwartet_fehler='Zeitanker'); assert K.zustand(pg) == zz
        ok('Nach realen Angeboten (Kinder 7, 9, 10, 11, 12): Freigabe-Rücknahme UND ihre Probe brechen mit "Zeitanker" ab; Zustand aller Tabellen und alle %s Angebotszeilen unverändert, Expeditionen bleiben freigegeben (kein erzwungenes Löschen)' % n_ang)
        # Rücknahme der Stationen: bricht ab, solange eine Expedition freigegeben ist
        pg.datei(ST + '_ruecknahme.sql', erwartet_fehler='ABBRUCH'); assert K.zustand(pg) == zz
        ok('Stationen-Rücknahme bricht ab, solange die Expeditionen freigegeben sind (Reihenfolge erzwungen), nichts geändert')

        print(f'\nOK ({K.ZAEHLER["faelle"]} Prüfpunkte, lokaler Nachbau PostgreSQL {pg.q("show server_version")})')
        for z in G.BERICHT:
            pass
        return 0
    finally:
        pg.ende()


if __name__ == '__main__':
    sys.exit(main())
