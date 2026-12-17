"""Test fuer tools/wdh_lese.py (Paket WDH-LESE: gespeicherte Nachpruef-Aufgabe einer offenen Wiederholungs-Runde nur noch, solange sie regulaer zulaessig ist). Aufruf: python3 -I tools/tests/wdh_lese_test.py (endet mit OK)

Teil 1 (ohne Datenbank): Pakete aktuell, < 19000 Bytes, Probe/Einspielen und Ruecknahme-Probe/Ruecknahme nur in der Zeile v_probe verschieden, kein begin/commit/exception, Ersatzstelle genau einmal,
  md5 alt/neu, ALLE Fixture-Funktionstexte (wdh_lese_echt.sql) gegen ihren md5 aus der Datenbank, die vier freigegebenen Pakete luecke_wertung_* unveraendert (md5).
Teil 2 (lokaler Postgres): Schema und ECHTE Funktionen/Ausloeser der Wertungs-Kette (luecke_wertung_test) plus ECHTE Lese-Funktionen der Wiederholung und der Misch-Ausgabe (wdh_lese_echt.sql, md5-gleich zur Datenbank:
  wiederholung_intern, wdh_runde_holen, wdh_aufgabe_waehlen, mischkarten, mischkarten_waehlen, cockpit_np_karten, ...). Nachbau nur die Anzeige-/Zugriffs-Hilfen wie in luecke_wertung_test.
  Faelle laufen in je einer Transaktion mit ROLLBACK ueber die ECHTEN Einstiege (wiederholung_intern, mischkarten, api.schule_uebung_pruefen), in allen vier Zustaenden
  (Wertungssperre alt/neu x WDH-LESE alt/neu) und in beiden Einspiel-Reihenfolgen samt Ruecknahmen.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import wdh_lese as WL  # noqa: E402
import luecke_wertung_test as W  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
ECHT_WL = WURZEL / 'tools/tests/wdh_lese_echt.sql'
# md5 aus pg_get_functiondef der Datenbank (17.12.2026), je Signatur
MD5_WL = {
    'schule.aufgabe_anzeige(schule.aufgabe,boolean)': '5e7ebe56323406ffd847c391cae55edd', 'schule.cockpit_bearbeitungen(bigint,date)': '95ec3862ceb0a051fd1e0789ee3be872',
    'schule.cockpit_besprochen_stand(bigint)': '32f9e3f054407cc784df0662b7d730a0', 'schule.cockpit_nachpruefung(bigint,bigint,text,timestamp with time zone,smallint,bigint[])': 'e3e10c72b9a589e4f37a3433b1279b77',
    'schule.cockpit_np_aufgabe(schule.aufgabe,bigint[])': 'bbdd58d9a55c17b53869fc798b1c6592', 'schule.cockpit_np_karten(bigint,bigint)': '8712105d566d29c657a880fa42f97771',
    'schule.cockpit_np_karten_np0(bigint,bigint)': '3e1d097e57a651cf0004f4fbe8622c75', 'schule.cockpit_zahlendreher(jsonb,jsonb)': '08bd804ae747ceeeee8f5b4e09375b92',
    'schule.etappe_heute_beantwortet(bigint,bigint,text)': '2f7b6ede8b91c4f3dcd9ab75e7b268b7', 'schule.fehler_endgueltig_am(schule.versuch)': 'a69e35e38ac967a0b1afaa379efea00e',
    'schule.fehlerkarte_ab(bigint)': 'f6296bf58bdd7969dffb3c406af877bc', 'schule.fehlerkarte_an(bigint)': '8dbba9756b2419599ee4078130466ff1',
    'schule.fehlerkarte_faellig(bigint,bigint,timestamp with time zone)': 'f8a654451c4381265eac0de559d8dfab', 'schule.fehlerkarte_regel(text,integer)': '49f598492caa3657721d67b5148ffb55',
    'schule.fehlerkarte_serie(bigint,bigint)': 'eceaf01e378ecf4264dbabcafdc2d7ba', 'schule.misch_takt(bigint)': 'd2b4bb3bc3af55b1063e30408b1d0c77', 'schule.np_runde_ab()': '12f6c62b9e745dfe5f02a15418491a9c',
    'schule.mischkarten(bigint,bigint,integer)': '3611498d3abfbd51fdff56df37893aed', 'schule.mischkarten_waehlen(bigint,bigint,integer)': 'f27fa87da9965e026dea9086ff862ca8',
    'schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)': '6f05ce96588bc75d510da94275a4df8b', 'schule.wdh_aufgabe_waehlen_np0(bigint,bigint,text,boolean)': '153d9c67908371adb6dc545072023285',
    'schule.wdh_runde_groesse(bigint,integer)': '818f1d3cc21d45bb2ae96f2ac81a298b', 'schule.wdh_sperre_ab(bigint)': 'cf56ab0c22c1aeae2dfe4900ef3b86e9',
    'schule.np_runde_ergaenzen(bigint,date)': '96c3801be7faca44ea2ac15a03db8302', 'schule.wdh_aufgabe_da(bigint,text)': '7c9d9ddd38bbffbb9341f57e1bd31a23',
    'schule.wdh_aufgabe_da(bigint,bigint,text)': 'b4d043f1a10a4f668c9cb1e4cbbada71', 'schule.wdh_fehler(schule.karte_stand)': '35fcd4670be0c02414ac46a20e5b4ea4',
    'schule.wdh_runde_holen(bigint,date)': 'c95e14d2c5aa8b73c14cb50762bfd1d8', 'schule.wdh_runde_holen_np0(bigint,date)': '51ae7db22f27758bf798ca7932399391',
    'schule.wdh_runde_sperre(bigint)': 'fb05167acb951a0c2f4aec516fe8f93f', 'schule.wiederholung_intern(bigint,jsonb,boolean,date)': 'fc85894951a5ab5a2b0352f8793c56f1'}
# Pakete der Wertungssperre (Pruefer 1965/1969 freigegeben; 17.12.2026 nur der Rahmen geaendert: Parallellauf-Sperre pg_advisory_xact_lock statt Zeilensperre auf pg_proc, Funktionstexte unveraendert): duerfen sich nicht mehr aendern
FREIGEGEBEN = {'luecke_wertung_probe.sql': '34686bf658ccec3ed8ff667aeca1a314', 'luecke_wertung_einspielen.sql': '54039e3b10845dd6f1db78138d675d5b',
               'luecke_wertung_ruecknahme_probe.sql': '273bda5d493d61a682a72ad8dfa93c62', 'luecke_wertung_ruecknahme.sql': '6f45fc586e281a446ceb4affa99cb358'}
ALT_MD5 = '6f05ce96588bc75d510da94275a4df8b'
NEU_MD5 = WL.md5(WL.texte()[1])
SIG_WL = 'schule.wdh_aufgabe_waehlen(bigint,bigint,text,boolean)'
SIG_LW = 'schule.uebung_pruefen_intern(bigint,jsonb)'
md5 = WL.md5


def teil1():
    s = W.lesen(ECHT_WL)
    assert set(s) == set(MD5_WL), set(s) ^ set(MD5_WL)
    for k, v in s.items(): assert md5(v) == MD5_WL[k], k
    alt, neu, m_alt, m_neu = WL.texte()
    assert (m_alt, m_neu) == (ALT_MD5, NEU_MD5) and alt.count(WL.ALT) == 1 and neu.count(WL.NEU) == 1 and neu.replace(WL.NEU, WL.ALT) == alt
    ps = dict(WL.pakete())
    for n, t in ps.items():
        assert len(t.encode('utf-8')) < 19000, n
        assert (AUS / n).read_text(encoding='utf-8') == t, f'{n} veraltet (python3 -I tools/wdh_lese.py)'
        code = re.sub(r'--[^\n]*', '', t)
        assert not re.search(r'\b(begin\s*;|commit|rollback)\b', code, re.I) and not re.search(r'exception\s+when|\bwhen\s+others', code, re.I), n
        assert code.count('do $wl$') == 1 and code.count('begin') == 1 and 'pg_current_xact_id_if_assigned' in t, n
    a, b = ps['wdh_lese_probe.sql'], ps['wdh_lese_einspielen.sql']
    assert a.replace('v_probe boolean := true;', 'v_probe boolean := false;') == b and a != b
    a, b = ps['wdh_lese_ruecknahme_probe.sql'], ps['wdh_lese_ruecknahme.sql']
    assert a.replace('v_probe boolean := true;', 'v_probe boolean := false;') == b and a != b
    for n, m in FREIGEGEBEN.items(): assert md5((AUS / n).read_text(encoding='utf-8')) == m, f'{n} (freigegeben) hat sich geaendert'
    # nur diese eine Stelle: alle Zeilen des Funktionstexts ausser der Ersatzstelle gleich
    print(f'Teil 1: {len(s)} Fixture-Funktionstexte md5-gleich zur Datenbank, Ersatzstelle genau 1x, md5 alt {m_alt} -> neu {m_neu}, Pakete aktuell/<19000 Bytes/ein do-Block/ohne begin-commit-exception, '
          f'Probe=Einspielen und Ruecknahme-Probe=Ruecknahme bis auf v_probe, 4 freigegebene luecke_wertung-Pakete md5 unveraendert')


SCHEMA_ZUSATZ = """
create table schule.cockpit_besprechung_etappe (id bigint generated always as identity primary key, besprechung_id bigint not null, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null,
  hinzugefuegt_am timestamptz not null default now(), hinzugefuegt_von text not null, entfernt_am timestamptz, stufe smallint not null, neue_aufgabe_id bigint, neue_gesehen_am timestamptz,
  fehler_aufgaben bigint[] not null default '{}', besprochen_am timestamptz, besprochen_von text, zurueck_am timestamptz, np_anzahl smallint, np_richtig smallint, np_lerntage smallint);
create table schule.cockpit_np_ausgabe (id bigint generated always as identity primary key, lernender_id bigint not null, einheit_id bigint not null, lernziel text not null, aufgabe_id bigint not null,
  misch_ausgabe_id bigint, tag date not null, am timestamptz not null default now());
"""

HILFE_LESE = r"""
-- Fingerabdruck der fuer das Lesen relevanten Tabellen eines Kindes (Zeilen-Hashes; wdh_runde ohne fertig_am getrennt)
create function t.fp(p_l bigint) returns jsonb language sql as $$
  select jsonb_build_object(
    'karte_stand', (select coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) || '/' || count(*) from schule.karte_stand x where x.lernender_id = p_l),
    'versuch', (select coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) || '/' || count(*) from schule.versuch x where x.lernender_id = p_l),
    'sterne', (select coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) || '/' || count(*) from schule.sterne x where x.lernender_id = p_l),
    'misch_ausgabe', (select coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) || '/' || count(*) from schule.misch_ausgabe x where x.lernender_id = p_l),
    'wdh_runde_etappe', (select coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) || '/' || count(*) from schule.wdh_runde_etappe x where x.lernender_id = p_l),
    'wdh_runde_ohne_fertig', (select coalesce(sum(hashtextextended(row(x.lernender_id, x.tag, x.ziel, x.faellig, x.angelegt_am)::text, 0)::numeric), 0) || '/' || count(*) from schule.wdh_runde x where x.lernender_id = p_l),
    'wdh_runde_fertig', (select coalesce(string_agg((x.fertig_am is not null)::text, ',' order by x.tag), '') from schule.wdh_runde x where x.lernender_id = p_l)) $$;
-- ECHTES Lesen der Wiederholung (wiederholung_intern) in Kurzform
create function t.lesen(p_l bigint) returns jsonb language plpgsql as $$ declare r jsonb; begin
  r := schule.wiederholung_intern(p_l, '{}'::jsonb, false);
  return jsonb_build_object('ids', (select coalesce(jsonb_agg((e.x->>'id')::bigint order by e.o), '[]'::jsonb) from jsonb_array_elements(r->'aufgaben') with ordinality e(x, o)),
    'runde', r->'runde', 'offen', r->'runde_offen', 'gemacht', r->'runde_gemacht'); end $$;
-- ECHTES Lesen der Misch-Ausgabe (mischkarten)
create function t.misch(p_l bigint, p_e bigint) returns jsonb language plpgsql as $$ declare r jsonb; begin
  r := schule.mischkarten(p_l, p_e, 8);
  return jsonb_build_object('ids', (select coalesce(jsonb_agg((e.x->>'id')::bigint order by e.o), '[]'::jsonb) from jsonb_array_elements(r) with ordinality e(x, o)),
    'np', (select coalesce(jsonb_agg((e.x->>'id')::bigint order by e.o) filter (where (e.x->>'nachpruefung')::boolean is true), '[]'::jsonb) from jsonb_array_elements(r) with ordinality e(x, o))); end $$;
-- ECHTE Antwort ueber api.schule_uebung_pruefen; Ablehnung wird als Text zurueckgegeben (Teil-Transaktion)
create function t.antwort(p_l bigint, p_a bigint, p_cid text, p_misch boolean default false) returns jsonb language plpgsql as $$ declare r jsonb; begin
  begin
    r := api.schule_uebung_pruefen('kind', jsonb_build_object('lernender_id', p_l, 'aufgabe_id', p_a, 'antwort', jsonb_build_object('wert', 5), 'anlauf', 1, 'client_id', p_cid, 'misch', p_misch));
    return jsonb_build_object('ok', true, 'wdh', r#>'{wiederholung,bestanden}', 'misch_gueltig', r#>'{misch,gueltig}');
  exception when others then return jsonb_build_object('ok', false, 'fehler', sqlerrm); end; end $$;
create function t.aufg(p_id bigint, p_lz text, p_pool text default 'uebung', p_frei boolean default true, p_stufe int default 2, p_zaehlt text default null, p_e bigint default 10) returns void language sql as $$
  insert into schule.aufgabe(id, einheit_id, thema_id, art, variante_gruppe, antworttyp, frage, loesung, pool, freigegeben, stufe, zaehlt) overriding system value
  values (p_id, p_e, 1, 'z', p_lz, 'zahl', '{}'::jsonb, '{"wert": 5}'::jsonb, p_pool, p_frei, p_stufe, p_zaehlt) $$;
-- Kind 2 (Klasse 8): Etappe lzP faellig, Runde von heute mit gespeicherter Nachpruef-Aufgabe p_np (wie np_runde_ergaenzen sie ablegt)
create function t.basis(p_np bigint) returns void language plpgsql as $$ begin
  perform t.aufg(201, 'lzP'); perform t.aufg(202, 'lzP'); perform t.aufg(203, 'lzP', 'uebung', true, 3);
  insert into schule.karte_stand(lernender_id, einheit_id, lernziel, sitzt, sitzt_am, faellig_am, wdh_stufe, richtig) values (2, 10, 'lzP', true, now() - interval '20 days', now() - interval '1 day', 0, 3);
  insert into schule.wdh_runde(lernender_id, tag, ziel, faellig) values (2, schule.lern_datum(2, now()), 1, 1);
  insert into schule.wdh_runde_etappe(lernender_id, tag, nr, einheit_id, lernziel, np_aufgabe_id) values (2, schule.lern_datum(2, now()), 1, 10, 'lzP', p_np); end $$;
"""


def q(pg, sql):
    return W.q1(pg, sql)


def szenario(pg, sql):
    """Eine Transaktion, Schritte 'select ...' liefern je eine Zeile 'label<TAB>json'; danach ROLLBACK."""
    out = W.q1(pg, 'begin;\n' + sql + '\nrollback;')
    res = {}
    for z in out.splitlines():
        if '\t' in z:
            k, v = z.split('\t', 1); res[k] = json.loads(v)
    return res


def step(label, expr):
    return f"select '{label}' || E'\\t' || ({expr})::text;"


def state(pg):
    return (q(pg, f"select md5(pg_get_functiondef('{SIG_LW}'::regprocedure));"), q(pg, f"select md5(pg_get_functiondef('{SIG_WL}'::regprocedure));"))


def zustand_name(st):
    return ('LW neu' if st[0] == W.NEU_MD5 else 'LW alt') + ' / ' + ('WL neu' if st[1] == NEU_MD5 else 'WL alt')


def faelle(pg, lw_neu, wl_neu, bericht):
    """Alle Lese-Faelle im aktuellen Zustand; Erwartungen haengen nur von (lw_neu, wl_neu) ab."""
    name = f"LW {'neu' if lw_neu else 'alt'} / WL {'neu' if wl_neu else 'alt'}"
    # --- F1 Kernweg: LESEN -> Aufgabe verstecken -> Antwort -> erneutes LESEN -> (weitere) verstecken ---
    r = szenario(pg, 'select t.basis(201);\n'
                 + step('fp0', 't.fp(2)') + step('l1', 't.lesen(2)')
                 + step('fp1', 't.fp(2)')
                 + "update schule.aufgabe set freigegeben = false where id = 201;\n"
                 + (step('a1', "t.antwort(2, 201, 'f1a')") if lw_neu else step('a1', "'null'::jsonb")) + step('fp2', 't.fp(2)')
                 + step('l2', 't.lesen(2)') + step('fp3', 't.fp(2)')
                 + step('l2b', 't.lesen(2)')
                 + "update schule.aufgabe set freigegeben = false where id in (202, 203);\n"
                 + step('fp4', 't.fp(2)') + step('l3', 't.lesen(2)') + step('fp5', 't.fp(2)'))
    assert r['l1']['ids'] == [201] and r['fp0'] == r['fp1'], (name, r)              # gespeicherte, zulaessige Karte; LESEN schreibt nichts
    if lw_neu:
        assert r['a1']['ok'] is False and 'noch nicht freigegeben' in r['a1']['fehler'], (name, r['a1'])       # versteckte Antwort abgelehnt
        assert r['fp1'] == r['fp2'], (name, 'Ablehnung schreibt nichts')
    if wl_neu:
        assert len(r['l2']['ids']) == 1 and r['l2']['ids'][0] in (202, 203), (name, r['l2'])       # andere zulaessige Karte, nicht die gesperrte
        assert r['l2b']['ids'] == [r['l2']['ids'][0]] or r['l2b']['ids'][0] in (202, 203), (name, r['l2b'])
        assert r['fp2'] == r['fp3'], (name, 'erneutes LESEN schreibt nichts (Runde, Faelligkeit, Fortschritt gleich)')
        assert r['l3']['ids'] == [] and r['l3']['offen'] == 0 and r['l3']['gemacht'] is True, (name, 'kein Kandidat: sauber heute keine Aufgabe', r['l3'])
        a, b = r['fp4'], r['fp5']
        assert {k: v for k, v in a.items() if k != 'wdh_runde_fertig'} == {k: v for k, v in b.items() if k != 'wdh_runde_fertig'}, (name, a, b)   # nur fertig_am (regulaerer Abschluss) darf sich aendern
        schleife = False
    else:
        assert r['l2']['ids'] == [201] and r['l3']['ids'] == [201], (name, 'alter Lesepfad liefert dieselbe gesperrte Karte', r)
        schleife = lw_neu
    bericht.append(f"F1 Kernweg [{name}]: gespeichert 201 -> versteckt -> Antwort {'abgelehnt' if lw_neu else 'angenommen'} -> LESEN: {r['l2']['ids']}; alle versteckt: {r['l3']['ids']} (offen {r['l3']['offen']}, Runde gemacht {r['l3']['gemacht']})"
                   + ('  <- SCHLEIFE (bekannte Luecke)' if schleife else ''))
    # --- F1b Antwort auf die neu gewaehlte Karte laeuft normal (wl_neu) und bucht Fortschritt wie eine normale Wiederholung ---
    if wl_neu:
        r = szenario(pg, 'select t.basis(201);\nupdate schule.aufgabe set freigegeben = false where id = 201;\n' + step('l', 't.lesen(2)'))
        neu = r['l']['ids'][0]
        r = szenario(pg, f"select t.basis(201);\nupdate schule.aufgabe set freigegeben = false where id = 201;\n" + step('a', f"t.antwort(2, {neu}, 'f1b')")
                     + step('k', "(select to_jsonb(k) - 'sitzt_am' - 'faellig_am' - 'zuletzt' from schule.karte_stand k where lernender_id = 2 and lernziel = 'lzP')")
                     + step('v', f"(select count(*) from schule.versuch where lernender_id = 2 and aufgabe_id = {neu})")
                     + step('b', "(select bool_and(bearbeitet_am is not null) from schule.wdh_runde_etappe where lernender_id = 2)"))
        assert r['a']['ok'] is True and r['v'] == 1 and r['a']['wdh'] is True and r['b'] is True, (name, r)   # Antwort auf die neue Karte: Wiederholung bestanden, Runden-Etappe bearbeitet
    # --- F2 Nachpruef-Aufgabe gespeichert und zulaessig: bleibt (Regression, alt == neu) ---
    for nr_, lab in ((201, 'Stufe 2'), (203, 'Stufe 3')):
        r = szenario(pg, f'select t.basis({nr_});\n' + step('l', 't.lesen(2)'))
        assert r['l']['ids'] == [nr_], (name, lab, r)
    # --- F3 gespeicherte Karte nicht mehr regulaer zulaessig: neu Rueckfall, alt unveraendert ---
    for lab, upd, bleibt_alt in (('zaehlt = nein', "update schule.aufgabe set zaehlt = 'nein' where id = 201;", True),
                                 ('Pool bonus', "update schule.aufgabe set pool = 'bonus' where id = 201;", True),
                                 ('anderes Lernziel', "update schule.aufgabe set variante_gruppe = 'lzQ' where id = 201;", True),
                                 ('andere Einheit', "update schule.aufgabe set einheit_id = 11 where id = 201;", True),
                                 ('versteckt (Entwurf-Zustand der Aufgabe)', "update schule.aufgabe set freigegeben = false where id = 201;", True)):
        r = szenario(pg, 'select t.basis(201);\n' + upd + '\n' + step('l', 't.lesen(2)'))
        if wl_neu: assert r['l']['ids'] and r['l']['ids'][0] in (202, 203), (name, lab, r)
        else: assert r['l']['ids'] == [201], (name, lab, r)
    # --- F4 normale Wiederholung ohne gespeicherte Karte; bearbeitete Etappe (gespeicherte Karte zaehlt nicht, Etappe nicht offen) ---
    r = szenario(pg, 'select t.basis(null);\n' + step('l', 't.lesen(2)'))
    assert len(r['l']['ids']) == 1 and r['l']['ids'][0] in (201, 202, 203), (name, r)
    r = szenario(pg, "select t.basis(201);\nupdate schule.wdh_runde_etappe set bearbeitet_am = now() where lernender_id = 2;\n" + step('l', 't.lesen(2)'))
    assert r['l']['ids'] == [] and r['l']['offen'] == 0, (name, r)
    # --- F5 Misch-Ausgabe (echtes mischkarten): offene Ausgaben auf versteckten Aufgaben werden NICHT wieder ausgegeben, auch ohne WDH-LESE ---
    r = szenario(pg, step('m0', 't.misch(1, 10)') + step('v0', "(select coalesce(jsonb_agg(aufgabe_id order by aufgabe_id), '[]') from schule.misch_ausgabe where lernender_id = 1 and eingeloest_am is null and verfallen_am is null)")
                 + "update schule.aufgabe set freigegeben = false where id = 121;\n"
                 + step('a', "t.antwort(1, 121, 'f5a', true)") + step('m1', 't.misch(1, 10)')
                 + step('v1', "(select coalesce(jsonb_agg(aufgabe_id order by aufgabe_id), '[]') from schule.misch_ausgabe where lernender_id = 1 and eingeloest_am is null and verfallen_am is null)")
                 + step('verfallen121', "(select count(*) from schule.misch_ausgabe where lernender_id = 1 and aufgabe_id = 121 and verfallen_am is not null)")
                 + step('m2', 't.misch(1, 10)'))
    assert 121 in r['m0']['ids'] and 121 in r['v0'], (name, r)                                  # gueltige offene Ausgabe wird wieder ausgegeben
    assert 121 not in r['m1']['ids'] and 121 not in r['v1'] and r['verfallen121'] >= 1, (name, r)  # nach dem Sperren: nicht mehr geliefert, Ausgabe verfallen
    assert 121 not in r['m2']['ids'], (name, r)
    if lw_neu: assert r['a']['ok'] is False and 'noch nicht freigegeben' in r['a']['fehler'], (name, r['a'])
    # hidden Ausgaben aus dem Bestand (109, 112) nie geliefert
    assert not ({109, 110, 111, 112} & set(r['m0']['ids'] + r['m1']['ids'])), (name, r)
    bericht.append(f"F5 Misch [{name}]: Ausgabe 121 gueltig geliefert {121 in r['m0']['ids']} -> versteckt -> Antwort {'abgelehnt' if lw_neu else 'angenommen'} -> mischkarten: 121 nicht mehr in {r['m1']['ids']}; Ausgabe verfallen; weiteres Laden {r['m2']['ids']}")
    # --- F6 Nachpruef-Karte in der Misch-Ausgabe (echtes cockpit_np_karten): zulaessig geliefert, nach dem Sperren nicht mehr ---
    sql6 = ("select t.aufg(231, 'lzR'); select t.aufg(232, 'lzR'); select t.aufg(233, 'lzR');\n"
            "insert into schule.karte_stand(lernender_id, einheit_id, lernziel, sitzt, sitzt_am, faellig_am, wdh_stufe, richtig) values (2, 10, 'lzR', true, now() - interval '30 days', now() + interval '30 days', 0, 3);\n"
            "insert into schule.cockpit_besprechung_etappe(besprechung_id, lernender_id, einheit_id, lernziel, hinzugefuegt_von, stufe, besprochen_am, besprochen_von) values (1, 2, 10, 'lzR', 'x', 2, now() - interval '10 days', 'x');\n")
    r = szenario(pg, sql6 + step('m0', 't.misch(2, 10)') + "update schule.aufgabe set freigegeben = false where id in (231, 232, 233);\n" + step('m1', 't.misch(2, 10)'))
    if r['m0']['np']:
        assert set(r['m0']['np']) <= {231, 232, 233} and not ({231, 232, 233} & set(r['m1']['ids'])), (name, r)
        np_ok = True
    else: np_ok = False
    bericht.append(f"F6 Nachpruef-Karte in mischkarten [{name}]: zulaessig geliefert {r['m0']['np']} -> alle versteckt -> {r['m1']['ids']}" + ('' if np_ok else ' (Fixture lieferte keine Nachpruef-Karte)'))
    return np_ok


def regression(pg, name):
    """Echte Wiederholung/Mischkarte/Uebung ueber den Einstieg, mit Rollback."""
    f = lambda a, **k: json.loads(q(pg, "select t.lauf2(null, 'kind', 1, " + W.lit(json.dumps({'aufgabe_id': a, 'antwort': {'wert': 5}, 'anlauf': 1, 'client_id': 'rg' + str(a), **k})) + "::jsonb)::text;"))
    r = f(131); assert r['ok'] and r['wdh_bestanden'] is True and 'versuch' in r['schreibt'], (name, 'Wiederholung', r)
    r = f(121, misch=True); assert r['ok'] and r['misch_gueltig'] is True, (name, 'Mischkarte', r)
    r = f(101); assert r['ok'], (name, 'Uebung', r)
    r = f(141); assert r['ok'], (name, 'Nachbessern', r)


def teil2():
    b = T.pg_bin()
    if not b:
        print('Teil 2 uebersprungen: kein lokaler Postgres'); return
    pg = T.PG(b)
    bericht = []
    try:
        print('Postgres lokal:', q(pg, 'select version();'))
        sig = W.lesen(W.L.ECHT); sig2 = W.lesen(W.ECHT2); sig3 = W.lesen(ECHT_WL)
        pg.sql(W.SCHEMA.read_text(encoding='utf-8') + SCHEMA_ZUSATZ)
        alle = {**sig, **sig2, **sig3}
        pg.sql('set check_function_bodies = off;\n' + '\n'.join(t[:t.rindex('$function$') + 10] + ';' for t in alle.values()))
        # Nachbau wie in luecke_wertung_test, aber OHNE den wdh_aufgabe_da-Stub (die echte Funktion ist da)
        nach = W.NACHBAU.replace("create function schule.wdh_aufgabe_da(p_l bigint, p_e bigint, p_lz text) returns boolean language sql as $$ select true $$;\n", '')
        assert nach != W.NACHBAU
        pg.sql(nach + W.TRIGGER + W.HILFE + HILFE_LESE)
        pg.sql(W.fixture_sql())
        for k, v in alle.items():
            assert q(pg, f"select md5(pg_get_functiondef('{k}'::regprocedure)) = '{md5(v)}';") == 't', k
        assert q(pg, f"select md5(pg_get_functiondef('{SIG_WL}'::regprocedure));") == ALT_MD5
        ps = dict(WL.pakete()); lwp = {n: (AUS / n).read_text(encoding='utf-8') for n in FREIGEGEBEN}
        gesehen = []

        def lauf(erwartet):
            st = state(pg); lw_neu, wl_neu = st[0] == W.NEU_MD5, st[1] == NEU_MD5
            assert (lw_neu, wl_neu) == erwartet, (st, erwartet)
            gesehen.append(zustand_name(st))
            np_ok = faelle(pg, lw_neu, wl_neu, bericht)
            regression(pg, zustand_name(st))
            return np_ok

        eig = lambda sg: q(pg, f"select proowner::regrole::text || proconfig::text || coalesce(proacl::text, '-') || prosecdef from pg_proc where oid = '{sg}'::regprocedure;")
        eig0 = eig(SIG_WL)
        fremd0 = q(pg, f"select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.prokind = 'f' and p.oid <> '{SIG_WL}'::regprocedure and p.oid <> '{SIG_LW}'::regprocedure;")
        tab0 = q(pg, 'select t.zaehl()::text;')
        np_ok = lauf((False, False))
        print('Zustand 1 (beide alt): Faelle und Regression laufen; alter Lesepfad zeigt die bekannte Luecke')

        # ---- Reihenfolge A: WDH-LESE zuerst, dann Wertungssperre ----
        pg.paket(ps['wdh_lese_probe.sql'], 'PROBELAUF bestanden (WL Einspielen)'); assert state(pg)[1] == ALT_MD5
        pg.sql("select set_config('x.y', '1', false);insert into schule.lernender(id, anzeigename) values (99, 'x');"
               f"do $rbpaket$ begin execute $rbpaketinhalt${ps['wdh_lese_einspielen.sql']}$rbpaketinhalt$; end $rbpaket$;", 'schon eine Transaktions-ID')
        assert q(pg, 'select count(*) from schule.lernender where id = 99;') == '0' and state(pg)[1] == ALT_MD5
        d = q(pg, f"select pg_get_functiondef('{SIG_WL}'::regprocedure);")
        pg.sql(d.replace('return coalesce(v,', 'return coalesce(v ,'))
        pg.paket(ps['wdh_lese_einspielen.sql'], 'Funktionstext weicht ab')
        pg.sql(sig3[SIG_WL] + ';')   # alter Text wieder herstellen
        assert state(pg)[1] == ALT_MD5
        pg.paket(ps['wdh_lese_ruecknahme_probe.sql'], 'PROBELAUF bestanden (WL Ruecknahme)')
        pg.paket(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5), state(pg)
        pg.paket(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5)          # zweiter Lauf: nichts zu tun
        assert q(pg, 'select t.zaehl()::text;') == tab0, 'Paket hat Tabellen veraendert'
        lauf((False, True))
        pg.paket(lwp['luecke_wertung_probe.sql'], 'PROBELAUF bestanden (LW Einspielen)')
        pg.paket(lwp['luecke_wertung_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        lauf((True, True))
        pg.paket(lwp['luecke_wertung_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5)
        pg.paket(ps['wdh_lese_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, ALT_MD5)
        assert q(pg, f"select pg_get_functiondef('{SIG_WL}'::regprocedure) = $x${WL.echt()}$x$;") == 't'
        print('Reihenfolge A (WDH-LESE -> Wertungssperre -> Ruecknahme Wertungssperre -> Ruecknahme WDH-LESE): ok, Funktionstexte md5-gleich')

        # ---- Reihenfolge B: Wertungssperre zuerst, dann WDH-LESE ----
        pg.paket(lwp['luecke_wertung_einspielen.sql']); assert state(pg) == (W.NEU_MD5, ALT_MD5)
        lauf((True, False))
        pg.paket(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        lauf((True, True))
        pg.paket(ps['wdh_lese_ruecknahme.sql']); assert state(pg) == (W.NEU_MD5, ALT_MD5)
        pg.paket(ps['wdh_lese_ruecknahme.sql']); assert state(pg) == (W.NEU_MD5, ALT_MD5)           # zweiter Lauf: nichts zu tun
        pg.paket(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        pg.paket(lwp['luecke_wertung_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5)
        pg.paket(ps['wdh_lese_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, ALT_MD5)
        print('Reihenfolge B (Wertungssperre -> WDH-LESE -> Ruecknahme WDH-LESE -> WDH-LESE -> Ruecknahme Wertungssperre -> Ruecknahme WDH-LESE): ok')
        assert eig(SIG_WL) == eig0, 'Eigenschaften der Funktion veraendert'
        assert q(pg, 'select t.zaehl()::text;') == tab0, 'Tabellen nach allen Paketen veraendert'
        assert q(pg, f"select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.prokind = 'f' and p.oid <> '{SIG_WL}'::regprocedure and p.oid <> '{SIG_LW}'::regprocedure;") == fremd0
        assert set(gesehen) == {'LW alt / WL alt', 'LW alt / WL neu', 'LW neu / WL neu', 'LW neu / WL alt'}, gesehen
        # ---- Nicht-Superuser (wie postgres auf Supabase): Besitzer der Objekte, kein Superuser; beide Pakete, beide Reihenfolgen ----
        W.rolle_einrichten(pg)
        pr = lambda t, *a: W.paket_rolle(pg, t, *a)
        for n in ('wdh_lese_probe.sql', 'wdh_lese_einspielen.sql'):      # Reproduktion: das ALTE Paket scheitert mit genau dem Fehler der echten Datenbank
            e_ = pr(W.alt_paket(n, ps[n]), 'permission denied for table pg_proc', '42501'); assert state(pg) == (W.ALT_MD5, ALT_MD5)
            print('  altes Paket', n, 'als', W.ROLLE, '->', next(l for l in e_.splitlines() if 'ERROR' in l)[-120:])
        pr(ps['wdh_lese_probe.sql'], 'PROBELAUF bestanden (WL Einspielen)'); pr(lwp['luecke_wertung_probe.sql'], 'PROBELAUF bestanden (LW Einspielen)'); assert state(pg) == (W.ALT_MD5, ALT_MD5)
        W.sperre_pruefen(pg, 'wdh_lese_paket', ps['wdh_lese_einspielen.sql'], ALT_MD5, lambda: state(pg))
        # Reihenfolge A
        pr(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5)
        pr(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5)                  # zweiter Lauf
        pr(ps['wdh_lese_ruecknahme_probe.sql'], 'PROBELAUF bestanden (WL Ruecknahme)'); assert state(pg) == (W.ALT_MD5, NEU_MD5)
        pr(lwp['luecke_wertung_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        pr(lwp['luecke_wertung_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)           # zweiter Lauf
        pr(lwp['luecke_wertung_ruecknahme_probe.sql'], 'PROBELAUF bestanden (LW Ruecknahme)'); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        pr(lwp['luecke_wertung_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, NEU_MD5)
        pr(ps['wdh_lese_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, ALT_MD5)
        pr(ps['wdh_lese_ruecknahme.sql']); pr(lwp['luecke_wertung_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, ALT_MD5)   # zweiter Lauf der Ruecknahmen
        # Reihenfolge B
        pr(lwp['luecke_wertung_einspielen.sql']); assert state(pg) == (W.NEU_MD5, ALT_MD5)
        pr(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        pr(ps['wdh_lese_ruecknahme.sql']); assert state(pg) == (W.NEU_MD5, ALT_MD5)
        pr(lwp['luecke_wertung_ruecknahme.sql']); assert state(pg) == (W.ALT_MD5, ALT_MD5)
        assert q(pg, f"select pg_get_functiondef('{SIG_WL}'::regprocedure) = $x${WL.echt()}$x$;") == 't' and q(pg, f"select pg_get_functiondef('{SIG_LW}'::regprocedure) = $x${W.L.echt()}$x$;") == 't'
        assert q(pg, 'select t.zaehl()::text;') == tab0, 'Tabellen nach den Nicht-Superuser-Laeufen veraendert'
        print('Nicht-Superuser-Rolle (Besitzer der Objekte): ALTES Paket scheitert mit ERROR 42501 permission denied for table pg_proc; NEUE Pakete: Probe, Einspielen, zweiter Lauf, Ruecknahme-Probe, Ruecknahme in Reihenfolge A und B, Sperre gegen Parallellauf (lock timeout 55P03): ok')
        # ---- Abschluss-Lauf (committed) im Zielzustand beider Pakete: Schleife nicht moeglich ----
        pg.paket(lwp['luecke_wertung_einspielen.sql']); pg.paket(ps['wdh_lese_einspielen.sql']); assert state(pg) == (W.NEU_MD5, NEU_MD5)
        pg.sql("select t.basis(201);")
        for i in range(3):   # 3 Mal neu laden nach gesperrter Karte: nie die gesperrte Karte, nie ein Schreibvorgang
            pg.sql("update schule.aufgabe set freigegeben = false where id = 201;") if i == 0 else None
            fp = json.loads(q(pg, 'select t.fp(2)::text;')); r = json.loads(q(pg, 'select t.lesen(2)::text;'))
            assert 201 not in r['ids'] and r['ids'][0] in (202, 203) and json.loads(q(pg, 'select t.fp(2)::text;')) == fp, r
        rc, out, err = W.psql_roh(pg, "select t.antwort(2, 201, 'abschluss')::text;")
        assert 'noch nicht freigegeben' in out, out
        print('Abschluss-Lauf (committed, beide Pakete): gesperrte Karte 3x nicht mehr geliefert, Antwort abgelehnt, keine Schreibwirkung beim Lesen: ok')
        print('\n'.join(bericht))
        if not np_ok: print('HINWEIS: F6 (Nachpruef-Karte in mischkarten) lieferte im Nachbau keine Karte')
    finally:
        pg.ende()


def main():
    teil1()
    teil2()
    print('OK')


if __name__ == '__main__':
    main()
