"""Test des Sachpflicht-Entwurfs im lokalen Nachbau (Postgres 16, Nachbau der Stufe-3-Tests + echte Live-Texte der Regel-Funktionen). Aufruf: python3 -I test/sachpflicht_test.py"""
import json, sys
from pathlib import Path
REPO = Path('/home/claude/repo/luecken-t2')
sys.path.insert(0, str(REPO / 'tools/tests')); sys.path.insert(0, '/home/claude/sachpflicht')
import stufe3_einschalten_v2_test as T
import erzeugen as G
ok, S = T.ok, T.S
L2 = REPO / 'tools/tests/h3_t2_live2'
ECHT = ['aufgabe_anwenden', 'aufgabe_verstehen', 'karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig', 'karte_anwenden_ok', 'karte_anwenden_pflicht',
        'verstehen_regel', 'verstehen_an', 'karte_verstehen_noetig', 'karte_verstehen_ok', 'karte_verstehen_pflicht']
INFO = {'titel': 'Sachaufgabe zum Landen verlangen', 'einheit': '', 'erklaerung': 'An: Eine Lernkarte gilt erst als gelandet, wenn das Kind mindestens eine Sachaufgabe gelöst hat (nur dort, wo es solche Übungen gibt). Aus: wie bisher.',
        'risiko_grund': 'Kinder können Karten ohne passende Sachaufgabe nicht mehr landen; Vorrat an Sachaufgaben muss reichen', 'heutiger_wert': 0,
        'wirkung_hinweis': 'Gilt auch für begonnene, nie gelandete Etappen; Geschafftes wird nicht zurückgenommen.', 'bereich_geschaetzt': False}
STUB = """
create table if not exists schule.aufgabe_vtest (aufgabe_id bigint primary key, schema boolean);
drop function if exists schule.etappen_stand(bigint, bigint);
create function schule.etappen_stand(p_lernender bigint, p_einheit bigint) returns jsonb language sql stable as $$
  select coalesce(jsonb_object_agg(k.lernziel, jsonb_build_object('anwenden_noetig', schule.karte_anwenden_pflicht(k, p_einheit, k.lernziel), 'anwenden_ok', coalesce(schule.karte_anwenden_ok(k), false))), '{}'::jsonb)
    from schule.karte_stand k where k.lernender_id = p_lernender and k.einheit_id = p_einheit $$;
create function schule.uebung_pruefen_intern(p_lernender bigint, p_daten jsonb) returns jsonb language sql stable as $$
  select (select jsonb_build_object('anwenden_noetig', schule.karte_anwenden_pflicht(k, k.einheit_id, k.lernziel), 'anwenden_ok', schule.karte_anwenden_ok(k)) from schule.karte_stand k limit 1) $$;
"""
DATEN = """
insert into schule.aufgabe (id, einheit_id, variante_gruppe, pool, freigegeben, stufe, zaehlt, typ, antworttyp, frage) values
  (9101, 901, 'S', 'uebung', true, 1, 'ja', 'direkt', 'zahl', '{"text": "s1"}'), (9102, 901, 'S', 'uebung', true, 2, 'ja', 'umkehr', 'zahl', '{"text": "s2"}'),
  (9103, 901, 'S', 'uebung', true, 3, 'ja', 'transfer', 'zahl', '{"text": "s3"}'), (9104, 901, 'S', 'uebung', true, 2, 'nein', 'einkleidung', 'zahl', '{"text": "s4 zählt nicht"}');
insert into schule.karte_stand (lernender_id, einheit_id, lernziel, eigene_loesungen, sitzt, gezaehlt) values (1, 901, 'S', 1, false, '{"9101": "2026-12-01"}');
"""
SNAP = T.SNAP

def main():
    pg = T.bauen()
    try:
        pg.sql('create table if not exists schule.aufgabe_vtest (aufgabe_id bigint primary key, schema boolean);')
        pg.sql('set check_function_bodies = off;\n' + ';\n'.join((L2 / f'{n}.sql').read_text(encoding='utf-8') for n in ECHT) + ';\n'
               + (REPO / 'tools/tests/np_runde_live/karte_landet.sql').read_text(encoding='utf-8') + ';\n' + STUB + DATEN)
        pg.sql("update schule.regel set hinweis = 'FT-S Regel 6: Sachaufgaben-Pflicht 1 = an, 0 = aus (an erst mit App ab 0.94.0)' where schluessel = 'anwenden_pflicht';")
        pg.sql("update schule.regel_katalog set info = %s::jsonb where schluessel = 'anwenden_pflicht';" % T.E.sq(json.dumps(INFO, ensure_ascii=False)))
        for f, m in G.MD5 + G.EINST:
            ok('bau', S(pg, f"select md5(prosrc) from pg_proc where oid = to_regprocedure('{f}')") == m, f'md5 {f}')
        ok('bau', S(pg, f"select {G.ROW}") == G.ZEILE_ALT, 'Katalogzeile wie live: ' + S(pg, f"select {G.ROW}"))
        ok('bau', S(pg, "select md5(hinweis) from schule.regel where schluessel = 'anwenden_pflicht'") == G.HINWEIS_MD5, 'Hinweis wie live')
        d = {p.name: t for p, t in G.dateien().items()}
        ein, einp, zur, zurp = d['sachpflicht_einschalten.sql'], d['sachpflicht_einschalten_probe.sql'], d['sachpflicht_ruecknahme.sql'], d['sachpflicht_ruecknahme_probe.sql']
        for a, b in ((ein, einp), (zur, zurp)):
            x = [(u, v) for u, v in zip(a.splitlines(), b.splitlines()) if u != v]
            ok('datei', len(a.splitlines()) == len(b.splitlines()) and len(x) == 2 and 'v_probe boolean := true' in x[1][1], f'Probe/Einspielen nur Kopfzeile und v_probe verschieden ({len(x)})')
            ok('datei', a.count('\ndo $sp$') == 1 and 'execute ' not in a.lower().replace('execute function', '') and 'exception when' not in a.lower() and 'delete from' not in a.lower() and 'drop ' not in a.lower(), 'eine do-Anweisung, kein EXECUTE, keine Untertransaktion, kein DELETE/DROP')
        # 1 Proben ändern nichts
        s0 = S(pg, SNAP)
        out = pg.sql(einp, erwartet_fehler='PROBELAUF bestanden – ')
        ok('probe', 'eingeschaltet; Schalter 1' in out and 'Buchungsprobe am Testkonto bestanden' in out and S(pg, SNAP) == s0, 'Einschalt-Probe: ' + out[-400:])
        print('PROBE:', out.strip()[-420:])
        out = pg.sql(zurp, erwartet_fehler='PROBELAUF bestanden – ')
        ok('probe', 'schon ausgeschaltet, nichts geändert' in out and S(pg, SNAP) == s0, 'Rücknahme-Probe im Aus-Zustand: ' + out[-300:])
        # 2 Abbrüche
        sz = lambda n, v, p, e: T.szenario(pg, n, v, p, e)
        sz('Regel fehlt', "delete from schule.regel where schluessel = 'anwenden_pflicht';", ein, 'fehlt oder unerwarteter Wert')
        sz('Wert 2', "update schule.regel set wert = '2' where schluessel = 'anwenden_pflicht';", ein, 'unerwarteter Wert')
        sz('Hinweis anders', "update schule.regel set hinweis = 'x' where schluessel = 'anwenden_pflicht';", ein, 'Hinweistext')
        sz('karte_landet anders', "create or replace function schule.karte_landet(k schule.karte_stand) returns boolean language sql stable as $$ select true $$;", ein, 'karte_landet nicht im geprüften Stand')
        sz('pflicht-Funktion fehlt', "drop function schule.uebung_pruefen_intern(bigint, jsonb);", ein, 'fehlt: uebung_pruefen_intern')
        sz('etappen_stand ohne Feld', "create or replace function schule.etappen_stand(p_lernender bigint, p_einheit bigint) returns jsonb language sql stable as $$ select '{}'::jsonb $$;", ein, 'etappen_stand liefert')
        sz('Katalogzeile anders', "update schule.regel_katalog set risiko = 'mittel' where schluessel = 'anwenden_pflicht';", ein, 'weder wie live')
        sz('Katalogzeile schreibbar', "update schule.regel_katalog set schreibbar = true where schluessel = 'anwenden_pflicht';", ein, 'schreibbar')
        sz('Schalter 1, Text alt', "update schule.regel set wert = '1' where schluessel = 'anwenden_pflicht';", ein, 'passen nicht zusammen')
        sz('Auslöser aus', "alter table schule.regel disable trigger regel_einst_revision;", ein, 'Auslöser regel_einst_revision')
        sz('Trigger auf Katalog', "create function public.zz_t() returns trigger language plpgsql as $$ begin return new; end $$; create trigger zz before update on schule.regel_katalog for each row execute function public.zz_t();", ein, 'Auslöser regel_einst_revision')
        sz('keine Etappe mit Sachaufgabe', "update schule.aufgabe set typ = 'direkt' where typ in ('einkleidung', 'transfer', 'pruefung');", ein, 'Wirkungsprüfung nicht möglich')
        sz('kein Testkonto (Probe)', "update schule.lernender set ist_test = false;", einp, 'kein aktives Testkonto')
        sz('Rücknahme: Wert 1, Text alt', "update schule.regel set wert = '1' where schluessel = 'anwenden_pflicht';", zur, 'passen nicht zusammen')
        ok('abbruch', S(pg, SNAP) == s0, 'nach allen Abbrüchen unverändert')
        # 3 Einschalten, Zweitlauf, Wirkung, Rücknahme
        rev0 = int(S(pg, "select revision from schule.regel_katalog where schluessel = 'anwenden_pflicht'")); p0 = int(S(pg, "select count(*) from schule.regel_protokoll where schluessel = 'anwenden_pflicht'"))
        k0 = S(pg, "select md5(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel)) from schule.karte_stand s")
        out = pg.sql(ein); print('EIN:', out.strip()[-330:])
        ok('ein', 'eingeschaltet; Schalter 1' in out and S(pg, "select wert::text from schule.regel where schluessel = 'anwenden_pflicht'") == '1', out[-300:])
        ok('ein', '1 begonnene, nie gelandete Karten echter Kinder' in out and '1 Etappen mit Pflicht (davon 1 mit nur einer Sachaufgabe, 1 mit Sachaufgaben nur auf Stufe 3)' in out, 'Zahlen in der Meldung: ' + out[-300:])
        ok('ein', int(S(pg, "select revision from schule.regel_katalog where schluessel = 'anwenden_pflicht'")) == rev0 + 1 and int(S(pg, "select count(*) from schule.regel_protokoll where schluessel = 'anwenden_pflicht'")) == p0 + 1, 'Revision/Protokoll +1')
        ok('ein', S(pg, f"select {G.ROW}") == G.ZEILE_NEU and S(pg, "select info->>'anmerkung' from schule.regel_katalog where schluessel = 'anwenden_pflicht'") == G.ANM, 'Katalogzeile neu (md5 wie auf live gerechnet)')
        ok('ein', S(pg, "select md5(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel)) from schule.karte_stand s") == k0, 'keine Karte geändert')
        ok('ein', S(pg, "select schule.etappen_stand(1, 901)->'S'->>'anwenden_noetig'") == 'true', 'Feld anwenden_noetig für begonnene Karte true')
        s1 = S(pg, SNAP)
        out = pg.sql(ein); ok('ein', 'schon eingeschaltet, nichts geändert' in out and S(pg, SNAP) == s1, 'Zweitlauf nichts')
        out = pg.sql(einp, erwartet_fehler='PROBELAUF bestanden – '); ok('ein', 'schon eingeschaltet' in out and 'Buchungsprobe am Testkonto bestanden' in out and S(pg, SNAP) == s1, 'Probe im An-Zustand')
        sz('Einschalten: Wert 0, Text neu', "update schule.regel set wert = '0' where schluessel = 'anwenden_pflicht';", ein, 'passen nicht zusammen')
        # Rücknahme
        out = pg.sql(zurp, erwartet_fehler='PROBELAUF bestanden – '); ok('zur', 'zurückgenommen' in out and S(pg, SNAP) == s1, 'Rücknahme-Probe ändert nichts')
        out = pg.sql(zur); print('ZUR:', out.strip()[-200:])
        ok('zur', 'zurückgenommen (Schalter 0, alter Text)' in out and S(pg, "select wert::text from schule.regel where schluessel = 'anwenden_pflicht'") == '0' and S(pg, f"select {G.ROW}") == G.ZEILE_ALT, 'Rücknahme: ' + out[-300:])
        ok('zur', int(S(pg, "select revision from schule.regel_katalog where schluessel = 'anwenden_pflicht'")) == rev0 + 2 and int(S(pg, "select count(*) from schule.regel_protokoll where schluessel = 'anwenden_pflicht'")) == p0 + 2, 'Revision/Protokoll +2')
        ok('zur', S(pg, "select md5(string_agg(to_jsonb(s)::text, '|' order by s.lernender_id, s.einheit_id, s.lernziel)) from schule.karte_stand s") == k0, 'keine Karte geändert')
        s2 = S(pg, SNAP); out = pg.sql(zur); ok('zur', 'schon ausgeschaltet' in out and S(pg, SNAP) == s2, 'Rücknahme-Zweitlauf nichts')
        out = pg.sql(ein); ok('zur', 'eingeschaltet; Schalter 1' in out, 'erneutes Einschalten nach Rücknahme')
        # als Rolle ohne Superuser-Rechte (Eigentümer der Objekte wie auf Supabase nicht nachgebaut: Rolle mit Rechten auf das Schema)
        pg.sql(zur)
        pg.sql("create role paket login nosuperuser bypassrls; grant usage on schema schule to paket; grant all on all tables in schema schule to paket; grant execute on all functions in schema schule to paket; grant all on all sequences in schema schule to paket;")
        out = pg.sql("set role paket;\n" + einp, erwartet_fehler='PROBELAUF bestanden – '); ok('rolle', 'PROBELAUF bestanden' in out, 'Probe als Rolle ohne Superuser: ' + out[-300:])
        out = pg.sql("set role paket;\n" + ein + "\nreset role;"); ok('rolle', 'eingeschaltet; Schalter 1' in out, 'Einschalten als Rolle ohne Superuser: ' + out[-300:])
        out = pg.sql("set role paket;\n" + zur + "\nreset role;"); ok('rolle', 'zurückgenommen' in out, 'Rücknahme als Rolle ohne Superuser: ' + out[-300:])
        pg.sql(ein)   # ab hier bleibt der Stand verändert (Buchungen am Nachbau-Kind 1)
        # Wirkung mit echter Buchung (echtes Kind 1, Etappe S: Ziel 3 zählende Aufgaben, Typen 2)
        B = lambda a, h=0, r='true': pg.sql(f"select schule.karte_buchen(1, {a}, {r}, {h}::smallint, clock_timestamp());")
        K = lambda: S(pg, "select sitzt::text || '/' || eigene_loesungen || '/' || folge from schule.karte_stand where lernender_id = 1 and einheit_id = 901 and lernziel = 'S'")
        pg.sql("update schule.karte_stand set gezaehlt = '{}', eigene_loesungen = 0, folge = 0, typen = '{}' where lernender_id = 1 and lernziel = 'S';")
        B(9101); B(9102); B(9101); ok('wirk', K().startswith('false/2/3'), 'ohne Sachaufgabe nicht gelandet: ' + K())
        B(9104); ok('wirk', K().startswith('false'), 'Sachaufgabe mit zaehlt = nein zählt nicht: ' + K())
        B(9103, 0, 'false'); ok('wirk', K() == 'false/2/0', 'Sachaufgabe falsch: Folge 0: ' + K())
        B(9103, 1); ok('wirk', K() == 'false/2/0', 'Sachaufgabe mit Tipp: zählt nicht: ' + K())
        B(9103); ok('wirk', K() == 'false/3/1', 'Sachaufgabe eigen: gezählt, Folge 1, noch nicht gelandet: ' + K())
        B(9101); B(9102); ok('wirk', K() == 'true/3/3', 'nach 3 in Folge gelandet (einzige Sachaufgabe nach Fehler und Tipp doch gezählt): ' + K())
        # wieder geöffnete Karte: Pflicht gilt nicht
        pg.sql("update schule.karte_stand set gezaehlt = '{}', eigene_loesungen = 3, folge = 0, typen = '{direkt,umkehr}', sitzt = false, sitzt_am = now() - interval '5 days' where lernender_id = 1 and lernziel = 'S';")
        ok('wirk', S(pg, "select schule.etappen_stand(1, 901)->'S'->>'anwenden_noetig'") == 'false', 'wieder offen: anwenden_noetig false')
        B(9101); B(9102); B(9101); ok('wirk', K().startswith('true'), 'wieder offene Karte landet ohne Sachaufgabe: ' + K())
        # Schalter 0: dieselbe Karte landet ohne Sachaufgabe
        pg.sql(zur)
        pg.sql("update schule.karte_stand set gezaehlt = '{}', eigene_loesungen = 0, folge = 0, typen = '{}', sitzt = false, sitzt_am = null where lernender_id = 1 and lernziel = 'S';")
        B(9101); B(9102); B(9101); ok('wirk', K().startswith('false/2/3'), 'Schalter 0, nur 2 von 3 eigenen: ' + K())
        pg.sql("update schule.karte_stand set eigene_loesungen = 3 where lernender_id = 1 and lernziel = 'S';"); B(9101); ok('wirk', K().startswith('true'), 'Schalter 0: landet ohne Sachaufgabe: ' + K())
    finally:
        pg.ende()
    print(json.dumps(T.ZAHL, ensure_ascii=False))

main()
