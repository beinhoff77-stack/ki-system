"""Test für tools/expedition_paket.py (Einspiel-Pakete der drei Klasse-7-Expeditionen). Aufruf: python3 -I -B tools/tests/expedition_paket_test.py (endet mit OK, Rückgabewert 0)

Läuft auf einer lokalen, leeren PostgreSQL-Instanz (Nachbau, NICHT die echte Datenbank): echte Spalten/Typen und echte Zeilen der betroffenen Tabellen (expedition_k7_fixture.py),
die Funktionen aus den Migrationen im Repo (ihr md5 wird gegen die echte Datenbank verglichen). Der Test endet ROT, sobald psql einen Fehler meldet (Rückgabewert von psql, -v ON_ERROR_STOP=1);
Abschnitt 0 zeigt das mit einem absichtlich kaputten Aufruf.
"""
import glob
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import expedition_k7_fixture as F  # noqa: E402
import expedition_paket as P  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools' / 'tests' / 'aus'
DREI = P.DREI
ZAEHLER = {'faelle': 0}
PAK = {}   # die im Test verwendeten Pakete: wie ausgeliefert, nur die zwei Bindungswerte der übrigen Expeditionen stammen aus dem Nachbau (siehe main)


def ok(text):
    ZAEHLER['faelle'] += 1
    print('  ok  ' + text)


def extrahiere(name):
    """Letzte Fassung der Funktion aus den Migrationen (Kopf bis Ende des Dollar-Blocks)."""
    best = None
    for f in sorted(glob.glob(str(WURZEL / 'supabase/migrations/*.sql'))):
        s = open(f, encoding='utf-8').read()
        for m in re.finditer(r'create (?:or replace )?function schule\.' + name + r'\(', s):
            m2 = re.search(r'\bas\s+(\$[a-z_0-9]*\$)', s[m.end():])
            tag = m2.group(1); st = m.end() + m2.end()
            best = s[m.start():s.index(tag, st) + len(tag)] + ';'
    assert best, name
    return best


def nachbau(pg):
    teile = ["set check_function_bodies = off;", "create role anon nologin; create role authenticated nologin; create schema schule;"]
    for n in ['lernender', 'thema', 'einheit', 'expedition', 'aufgabe', 'versuch', 'karte_stand', 'sterne', 'expedition_angebot', 'regel', 'reise_station', 'reise_station_expedition', 'wiederholung',
              'misch_ausgabe', 'rueckmeldung', 'aufgabe_nicht_schwer', 'aufgabe_vtest', 'aufgabe_regel', 'aufgabe_fehlbild']:
        teile.append(f'create table schule.{n} ({F.SPALTEN[n]});')
    teile.append("create unique index aufgabe_expedition_teil on schule.aufgabe (expedition_id, teil) where expedition_id is not null;")
    # Trigger wie live: aufgabe_schutz lässt pool 'expedition' durch (Nachbau, vereinfacht), aufgabe_bedingung_schutz: nichts
    teile.append("""create function schule.aufgabe_schutz() returns trigger language plpgsql as $f$ begin
      if coalesce(new.pool, old.pool) = 'expedition' and coalesce(old.pool, new.pool) = 'expedition' then return coalesce(new, old); end if;
      if exists (select 1 from schule.einheit e where e.id = coalesce(old.einheit_id, new.einheit_id) and e.status = 'freigegeben') then raise exception 'Aufgaben einer freigegebenen Einheit sind unveränderlich'; end if;
      return coalesce(new, old); end $f$;
    create trigger aufgabe_schutz before update or delete on schule.aufgabe for each row execute function schule.aufgabe_schutz();
    create function schule.aufgabe_bedingung_schutz() returns trigger language plpgsql as $f$ begin return new; end $f$;
    create trigger aufgabe_bedingung_schutz before update on schule.aufgabe for each row execute function schule.aufgabe_bedingung_schutz();
    create function schule.karte_faellig(k schule.karte_stand) returns boolean language sql stable as $f$ select false $f$;""")   # karte_faellig: Nachbau-Stub
    for n in list(F.REAL_FUNKTION_MD5) + ['kind_heute', 'wd_regel', 'aufgabe_anzeige', 'karte_faellig_machen', 'aufgabe_zaehlt', 'loesung_sicht']:
        t = extrahiere(n)
        if n == 'expedition_buchen':   # FT-S (20261203_ft_s_form_takt.sql) ändert die Funktion per Textersatz: zählende Aufgaben
            a1 = "coalesce(p_anlauf, 1) = 1 then"; a2 = "a.variante_gruppe, p_zeit); -- H8"
            assert t.count(a1) == 1 and t.count(a2) == 1
            t = t.replace(a1, "coalesce(p_anlauf, 1) = 1 and schule.aufgabe_zaehlt(a) then").replace(a2, "a.variante_gruppe, p_zeit) where schule.aufgabe_zaehlt(a); -- H8")
        if n == 'expedition_importieren':   # I-2/H12 (20261120_i2_lernregeln.sql): Voraussetzung auch auf die Lernkarte prüfen, Textersatz
            a1 = "    if v_t is null then raise exception 'Voraussetzung: Thema % gibt es nicht', v->>'thema_schluessel'; end if;"
            assert t.count(a1) == 1
            t = t.replace(a1, a1 + chr(10) + "    if not exists (select 1 from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id" + chr(10)
                          + "                    where e.thema_id = v_t and a.variante_gruppe = v->>'lernziel' and a.pool = 'uebung' and e.status <> 'ersetzt') then" + chr(10)
                          + "      raise exception 'Voraussetzung: Lernkarte %/% gibt es nicht', v->>'thema_schluessel', v->>'lernziel'; end if; -- I-2/H12")
        if n in ('expeditionen_kind', 'expeditionen_alle'):   # BD-S2 (20261202_bd_s2_bedingung_ausgabe.sql): Lösung über loesung_sicht, Textersatz
            assert t.count("'loesung', a.loesung") == 1
            t = t.replace("'loesung', a.loesung", "'loesung', schule.loesung_sicht(a)")
        if n == 'aufgabe_anzeige':   # FT-S: form, zaehlt
            assert t.count("'typ', a.typ, 'bonus'") == 1
            t = t.replace("'typ', a.typ, 'bonus'", "'typ', a.typ, 'form', a.form, 'zaehlt', a.zaehlt, 'bonus'")
        teile.append(t)
    teile.append("create trigger karte_expedition_angebot after insert or update of sitzt on schule.karte_stand for each row execute function schule.expedition_angebot_ausloesen();")
    # echte Zeilen
    teile.append("insert into schule.regel values " + ', '.join(f"('{k}', '{v}'::jsonb)" for k, v in F.REGELN) + ';')
    for tid, sch, stamm, gym in F.THEMEN:
        teile.append(f"insert into schule.thema (id, fach, schluessel, block, teil_stamm, lehrplan_reihenfolge) values ({tid}, 'Mathematik', '{sch}', 'x', {stamm or 'null'}, '{{\"gym_by\": {gym}}}');")
    for eid, tid, st, ver in F.EINHEITEN:
        teile.append(f"insert into schule.einheit (id, thema_id, status, version) values ({eid}, {tid}, '{st}', {ver});")
    teile.append("alter table schule.expedition alter column id restart with 4;")
    for eid, sch, kl, ver, autor in F.EXPEDITIONEN:
        teile.append(f"insert into schule.expedition (id, schluessel, klasse, titel, einleitung, autor, status, version) overriding system value values ({eid}, '{sch}', '{{\"gym_by\": {kl}}}', 'Bestand', '', '{autor}', 'freigegeben', {ver});")
    for sid, name, bt, br, la in F.STATIONEN:   # echte Stationen 1..21, Zuordnung Expedition sid+3 -> Station sid
        teile.append(f"insert into schule.reise_station (id, name, betreiber, breite, laenge) overriding system value values ({sid}, '{name}', '{bt}', {br}, {la});"
                     f"insert into schule.reise_station_expedition (expedition_id, station_id) values ({sid + 3}, {sid});")
    teile.append(f"select setval(pg_get_serial_sequence('schule.reise_station', 'id'), {F.SEQ_STATION});")
    nr = F.AUFGABE_ERSTE_ID
    for eid, n in F.TEILE_JE.items():
        for i in range(n):
            teile.append(f"insert into schule.aufgabe (id, einheit_id, thema_id, art, antworttyp, frage, loesung, pool, expedition_id, teil, reihenfolge) overriding system value values "
                         f"({nr}, 3, 29, 'uebung', 'zahl', '{{\"text\": \"Bestand\"}}', '{{\"wert\": 1}}', 'expedition', {eid}, '{chr(97 + i)}', {i + 1});")
            nr += 1
    # Übungskarten (pool uebung) für die zehn Etappen, je 3 Aufgaben, damit die Importfunktion die Lernkarten findet
    karten = [('terme.umformen', 'ausmultiplizieren'), ('terme.umformen_teil2', 'summe_mal_summe'), ('terme.umformen_teil2', 'ausklammern'), ('messen.flaechen_vielecke', 'zusammengesetzt'),
              ('bruch.prozent_grundwert', 'zurueck'), ('bruch.prozent_grundwert', 'mehrfach'), ('bruch.prozent', 'rabatt_aufschlag'), ('finanzen.zinsen', 'zinssatz'),
              ('geometrie.winkelsaetze', 'innenwinkelsumme'), ('geometrie.winkelsaetze', 'vieleck')]
    for th, lz in karten:
        teile.append(f"insert into schule.aufgabe (einheit_id, thema_id, art, variante_gruppe, antworttyp, frage, loesung, pool) select e.id, t.id, 'uebung', '{lz}', 'zahl', '{{\"text\": \"k\"}}', '{{\"wert\": 1}}', 'uebung' "
                     f"from schule.thema t join schule.einheit e on e.thema_id = t.id where t.schluessel = '{th}' and e.status = 'freigegeben' limit 3;")
    teile.append(f"select setval(pg_get_serial_sequence('schule.expedition', 'id'), {F.SEQ['expedition']}); select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), greatest({F.SEQ['aufgabe']}, (select max(id) from schule.aufgabe)));")
    # Kinder (erfunden): 1 Kind ohne Etappen, 2 Kind mit den Etappen von 7-spielplatz und 7-preisentwicklung, 3 und 4 Testkinder mit allen Etappen; 5 fremdes Kind mit Etappen von 7-pflasterplatz
    teile.append("insert into schule.lernender (id, anzeigename, klasse, ist_test) values (1, 'Kind A', 5, false), (2, 'Kind B', 8, false), (3, 'Testkind', 7, true), (4, 'Testkind 2', 7, true), (5, 'Kind C', 8, false);")
    vor = {2: [('terme.umformen', 'ausmultiplizieren'), ('terme.umformen_teil2', 'summe_mal_summe'), ('terme.umformen_teil2', 'ausklammern'), ('messen.flaechen_vielecke', 'zusammengesetzt'),
               ('bruch.prozent_grundwert', 'zurueck'), ('bruch.prozent_grundwert', 'mehrfach'), ('bruch.prozent', 'rabatt_aufschlag'), ('finanzen.zinsen', 'zinssatz')],
           3: karten, 4: karten, 5: [('geometrie.winkelsaetze', 'innenwinkelsumme'), ('geometrie.winkelsaetze', 'vieleck'), ('messen.flaechen_vielecke', 'zusammengesetzt'), ('bruch.prozent', 'rabatt_aufschlag')]}
    for kid, lst in vor.items():
        for th, lz in lst:
            teile.append(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) select {kid}, e.id, '{lz}', true, now() from schule.thema t join schule.einheit e on e.thema_id = t.id "
                         f"where t.schluessel = '{th}' and e.status = 'freigegeben';")
    teile.append("delete from schule.expedition_angebot; insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) values (1, 8, '2026-12-02 10:00+00');")   # wie live: ein Angebot eines echten Kindes für eine Bestands-Expedition
    pg.sql('\n'.join(teile))


def zustand(pg, mit_seq=False):
    """md5 über ALLE Tabellen des Schemas (sortierte Zeilentexte) – für 'Probe ändert nichts' und 'Rücknahme stellt wieder her'."""
    ts = pg.q("select relname from pg_class where relnamespace = 'schule'::regnamespace and relkind = 'r' order by 1").split()
    teile = [f"select '{t}' || ':' || count(*) || ':' || coalesce(md5(string_agg(x::text, '|' order by x::text)), '-') from schule.{t} x" for t in ts]
    return pg.q(' union all '.join(teile) + ' order by 1')


class PGX(T.PG):
    def q(self, sql):
        return self.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()

    def datei(self, name, erwartet_fehler=None, ersetze=None):
        t = PAK[name]
        for a, b in (ersetze or []):
            assert a in t, a
            t = t.replace(a, b)
        return self.paket(t, erwartet_fehler)


def pruefe_formal(out):
    P.pruefe(out)
    for n, t in out.items():
        assert (AUS / n).read_text(encoding='utf-8') == t, n
    ok(f'{len(out)} Paketdateien: je EIN do-Block, unter 20 KB (größte {max(len(t.encode()) for t in out.values())} Byte), kein BEGIN/COMMIT, Probe und Einspielen byte-gleich bis auf v_probe, stimmen mit dem Erzeuger überein')


def main():
    b = T.pg_bin()
    if not b:
        print('FEHLER: kein Postgres gefunden'); return 1
    out = P.pakete()
    pruefe_formal(out)
    pg = PGX(b)
    PAK.clear()
    try:
        # 0. Fehler im Testwerkzeug werden rot
        try:
            pg.sql('select 1;'); pg.sql('select * from schule.gibt_es_nicht;')
            raise SystemExit('FEHLER: kaputter psql-Aufruf wurde nicht erkannt')
        except AssertionError:
            ok('Testwerkzeug: ein absichtlich kaputter Aufruf (Tabelle gibt es nicht) lässt psql mit Fehlercode enden und den Test rot werden (AssertionError)')
        try:
            pg.sql('select 1;', erwartet_fehler='gibt es nicht')
            raise SystemExit('FEHLER: erwarteter Fehler blieb aus')
        except AssertionError:
            ok('Testwerkzeug: ein erwarteter Fehler, der ausbleibt, macht den Test ebenfalls rot')

        # 0b. Eingabedatei der echten Werte: ein Aufruf des Erzeugers mit anderer Datei ergibt andere Bindungen; fehlende/falsche Werte sind ein harter Fehler (kein Rückfall)
        import os, tempfile
        real = json.loads((WURZEL / 'tools' / 'expedition_real.json').read_text(encoding='utf-8'))
        def erzeuger(*args):
            return subprocess.run([sys.executable, '-I', '-B', str(WURZEL / 'tools' / 'expedition_paket.py'), *args], capture_output=True, text=True)
        with tempfile.TemporaryDirectory() as d:
            neu = json.loads(json.dumps(real)); neu['funktion']['schule.expedition_sichtbar(bigint, schule.expedition)'] = '0' * 32
            (Path(d) / 'neu.json').write_text(json.dumps(neu)); r = erzeuger('--pakete', '--real', str(Path(d) / 'neu.json'), '--pruefen')
            assert r.returncode != 0 and 'weicht vom Erzeuger ab' in (r.stderr + r.stdout), (r.stdout[-300:], r.stderr[-300:])
            for beschr, aender in (('Schlüssel fehlt', lambda x: x.pop('funktion')), ('md5 zu kurz', lambda x: x['fremd_station'].__setitem__(1, 'abc')), ('Bezug fehlt', lambda x: x['bezug'].pop('bruch.prozent')),
                                   ('Funktion fehlt', lambda x: x['funktion'].pop('schule.expedition_zustand(bigint, schule.expedition)')), ('Anzahl kein int', lambda x: x['fremd_aufgabe'].__setitem__(0, '90'))):
                x = json.loads(json.dumps(real)); aender(x); (Path(d) / 'x.json').write_text(json.dumps(x))
                r = erzeuger('--pakete', '--real', str(Path(d) / 'x.json'), '--pruefen')
                assert r.returncode != 0 and 'FEHLER' in (r.stderr + r.stdout), (beschr, r.stdout[-200:], r.stderr[-200:])
            r = erzeuger('--pakete', '--real', str(Path(d) / 'gibt_es_nicht.json'), '--pruefen')
            assert r.returncode != 0 and 'FEHLER' in (r.stderr + r.stdout)
        r = erzeuger('--pakete', '--pruefen'); assert r.returncode == 0 and '16 Pakete' not in r.stdout and 'Pakete auf dem Stand' in r.stdout, r.stdout + r.stderr
        r = erzeuger('--real-sql', '--pruefen'); assert r.returncode == 0, r.stdout + r.stderr
        ok('Eingabedatei der echten Werte: andere Funktions-md5 -> andere Pakete; fehlender Schlüssel, falsche md5, fehlender Bezug, fehlende Funktion, falscher Typ, fehlende Datei -> FEHLER (Rückgabewert ungleich 0); ausgelieferte Pakete und Lese-SELECT sind auf dem Stand des Erzeugers')
        nachbau(pg)
        # 1. Funktionen gegen die echte Datenbank
        ist = dict(l.split('|') for l in pg.q("select p.proname || '|' || md5(pg_get_functiondef(p.oid)) from pg_proc p where p.pronamespace = 'schule'::regnamespace and p.proname like any(array['expedition%', 'thema_familie'])").splitlines())
        falsch = [f'{n}: echte Datenbank {m}, Nachbau {ist.get(n)}' for n, m in F.REAL_FUNKTION_MD5.items() if ist.get(n) != m]
        assert not falsch, falsch
        ok(f'{len(F.REAL_FUNKTION_MD5)} Funktionen im Nachbau (aus den Migrationen) haben denselben md5(pg_get_functiondef) wie die echte Datenbank')
        # 2. Zahl der Bestandszeilen wie live
        assert pg.q("select count(*) from schule.expedition") == '21' and pg.q("select count(*) from schule.aufgabe where pool = 'expedition'") == '90'
        ok('Nachbau-Bestand: 21 Expeditionen, 90 Expedition-Teile, 1 Angebot eines echten Kindes (wie live)')

        # Die Bindungswerte (vollständige Zeilen) der übrigen Expeditionen kennt der Nachbau nicht aus der echten Datenbank (Zeitstempel, Titel, Texte):
        # der Test baut die Pakete mit den Nachbau-Werten, sonst gleich; die echten Werte stehen in den ausgelieferten Dateien (Abgleich gegen die echte Datenbank im Bericht).
        fx = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) from schule.expedition x where x.schluessel <> all(array['7-spielplatz','7-preisentwicklung','7-pflasterplatz'])")
        fa = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) from schule.aufgabe a where a.pool = 'expedition'")
        fs = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(t::text), ',' order by t.id), '')) from schule.reise_station t where t.name <> all(array['Concordia-Station','Kunlun-Station','Dome-Fuji-Station'])")
        fse = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), '')) from schule.reise_station_expedition t")
        PAK.update(P.pakete(fremd_x=fx, fremd_a=fa, fremd_station=fs, fremd_se=fse))
        # Dieser Test läuft im Zustand A (nur K7a, Funktionen der Migrationen). Die echte Datenbank hat seit der Staffelung (Zustand C) eine andere expedition_zustand;
        # die ausgelieferten Freigabe-Pakete binden deren md5. Hier wird sie für den Zustand A durch den md5 des Nachbaus ersetzt; der gemeinsame Zustand C steht in expedition_k7a_gemeinsam_test.py.
        zn = real['funktion']['schule.expedition_zustand(bigint, schule.expedition)']
        za = pg.q("select md5(pg_get_functiondef('schule.expedition_zustand(bigint, schule.expedition)'::regprocedure))")
        assert za == F.REAL_FUNKTION_MD5['expedition_zustand'] and za != zn
        for n in PAK: PAK[n] = PAK[n].replace(zn, za)
        assert fx.split('|')[0] == '21' and fa.split('|')[0] == '90' and fs.split('|')[0] == '21' and fse.split('|')[0] == '21'
        # Zeilenzahlen des Nachbaus = echte Zeilenzahlen aus der Eingabedatei (die Hashes selbst kann der Nachbau nicht gleich haben: andere Zeitstempel/Texte der Bestandszeilen)
        assert [int(x.split('|')[0]) for x in (fx, fa, fs, fse)] == [P.REAL_FREMD_EXPEDITION[0], P.REAL_FREMD_AUFGABE[0], P.REAL_FREMD_STATION[0], P.REAL_FREMD_SE[0]]
        for n, t in PAK.items():
            real = out[n]
            assert t != real or n.startswith('expedition_k7_x') or n.startswith('expedition_k7_stationen')
            assert t.replace(za, zn).replace(fx, '%d|%s' % P.REAL_FREMD_EXPEDITION, 1).replace(fa, '%d|%s' % P.REAL_FREMD_AUFGABE, 1).replace(fs, '%d|%s' % P.REAL_FREMD_STATION, 1).replace(fse, '%d|%s' % P.REAL_FREMD_SE, 1) == real, n
        ok('Test-Pakete = ausgelieferte Pakete bis auf die vier Bindungswerte der übrigen Bestands-Zeilen (Expeditionen, Teile, Stationen, Zuordnungen; Nachbau hat andere Zeitstempel/Texte als die echten Zeilen); Zeilenzahlen gleich der Eingabedatei')
        s0 = zustand(pg)
        # 3. Probe ändert nichts, Einspielen = Soll, zweiter Lauf
        for k in DREI:
            nm = 'expedition_k7_' + k.split('-', 1)[1]
            o = pg.datei(nm + '_probe.sql', erwartet_fehler='PROBELAUF bestanden')
            assert '"zustand_vorher": "neu"' in o and '"fehler": 0' in o and '"sichtbar_fuer_kinder_ohne_test": 0' in o, o[:1500]
        assert zustand(pg) == s0
        ok('Probelauf aller drei: Meldung "PROBELAUF bestanden … zurückgerollt", Zustand aller Tabellen unverändert (md5 je Tabelle)')
        vorher = {}
        for i, k in enumerate(DREI):
            nm = 'expedition_k7_' + k.split('-', 1)[1]
            vorher[k] = zustand(pg)
            o = pg.datei(nm + '_einspielen.sql')
            assert 'K7 eingespielt' in o and '"zustand_vorher": "neu"' in o and f'"status": "entwurf"' in o and '"schreibzeilen_je_tabelle": {"aufgabe": 5, "expedition": 1}' in o, o[-1200:]
            ok(f'{k} eingespielt: Status entwurf, geschrieben genau expedition 1 + aufgabe 5')
        n = pg.q("select count(*) from schule.expedition") + '/' + pg.q("select count(*) from schule.aufgabe where pool = 'expedition'")
        assert n == '24/105', n
        ids = pg.q("select string_agg(id::text, ',' order by id) from schule.expedition where schluessel = any(array['7-spielplatz','7-preisentwicklung','7-pflasterplatz'])")
        assert ids == '98,99,100', ids   # die 3 Probeläufe haben 95-97 verbraucht (Sequenzen werden nicht zurückgerollt)
        mn = pg.q("select min(id) || '-' || max(id) from schule.aufgabe where expedition_id >= 95")
        assert mn == '56290-56304', mn   # Probeläufe haben 56275-56289 verbraucht
        ok('Bestand danach 24 Expeditionen und 105 Expedition-Teile; neue Ids 98-100 und 56290-56304 (die drei Probeläufe haben davor 95-97 und 56275-56289 verbraucht: Sequenzen laufen weiter, das ist normal)')
        # Soll-Zustand gegen die JSON-Dateien: Feldvergleich
        for k in DREI:
            d = P.lade(k)
            for t in d['teile']:
                zeile = json.loads(pg.q(f"select jsonb_build_object('y', antworttyp, 'f', frage, 'a', antworten, 'o', loesung, 'h', tipp, 'w', loesungsweg, 'lz', variante_gruppe, 'pool', pool, 'frei', freigegeben) "
                                        f"from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '{k}' and a.teil = '{t['k']}'"))
                assert zeile['y'] == t['y'] and zeile['f'] == t['f'] and zeile['o'] == t['o'] and zeile['lz'] == t['bezug']['lernziel'] and zeile['pool'] == 'expedition' and zeile['frei'] is True, (k, t['k'])
                assert zeile['w'] == t['w'] and zeile['h'] == t.get('h') and zeile['a'] == t.get('a'), (k, t['k'])
            kopf = json.loads(pg.q(f"select to_jsonb(x) - 'id' - 'angelegt_am' - 'geaendert_am' from schule.expedition x where schluessel = '{k}'"))
            assert kopf['klasse'] == {'gym_by': 7} and kopf['titel'] == d['titel'] and kopf['einleitung'] == d['einleitung'] and kopf['status'] == 'entwurf' and kopf['version'] == 1 and kopf['autor'] == d['autor']
            assert [(v['thema_schluessel'], v['lernziel']) for v in kopf['voraussetzungen']] == [(v['thema_schluessel'], v['lernziel']) for v in d['voraussetzungen']]
        ok('Einspielen = Soll: jedes Feld jedes Teils (Antworttyp, Frage, Antworten, Lösung, Tipp, Lösungsweg, Lernziel, Pool) und der Kopf (Klasse, Titel, Einleitung, Autor, Voraussetzungen) wie die JSON-Datei (15 Teile, 3 Köpfe)')
        s1 = zustand(pg)
        for k in DREI:
            nm = 'expedition_k7_' + k.split('-', 1)[1]
            o = pg.datei(nm + '_einspielen.sql')
            assert '"zustand_vorher": "fertig"' in o and '"schreibzeilen_je_tabelle": {}' in o, o[-800:]
            o = pg.datei(nm + '_probe.sql', erwartet_fehler='PROBELAUF bestanden')
            assert '"zustand_vorher": "fertig"' in o
        assert zustand(pg) == s1
        ok('Zweiter Lauf (Einspielen und Probe): "fertig", nichts geschrieben, Zustand aller Tabellen unverändert')

        # 4. Rücknahme der Einspielung: md5-gleich zum Zustand vor dem ersten Einspielen
        for k in reversed(DREI):
            nm = 'expedition_k7_' + k.split('-', 1)[1]
            pg.datei(nm + '_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert zustand(pg) == s1
        for k in reversed(DREI):
            nm = 'expedition_k7_' + k.split('-', 1)[1]
            o = pg.datei(nm + '_ruecknahme.sql')
            assert 'K7 zurückgenommen' in o and '"teile_geloescht": 5' in o, o[-600:]
            assert zustand(pg) == vorher[k], k   # jeweils wie vor dem Einspielen dieser Expedition
        assert zustand(pg) == s0
        ok('Rücknahme: Probe ändert nichts; nach der Rücknahme jeder Expedition ist der Zustand aller Tabellen md5-gleich zu dem vor ihrem Einspielen, am Ende gleich dem Ausgangszustand (Sequenzen bleiben weitergezählt: dokumentiert)')
        o = pg.datei('expedition_k7_spielplatz_ruecknahme.sql')
        assert '"zustand_vorher": "schon_zurueck"' in o and zustand(pg) == s0
        ok('Rücknahme zweimal: zweiter Lauf "schon_zurueck", nichts geschrieben')
        for k in DREI:
            pg.datei('expedition_k7_' + k.split('-', 1)[1] + '_einspielen.sql')
        s1 = zustand(pg)

        # 5. Abbruchfälle (jeweils: Fehlermeldung, Zustand danach unverändert)
        def abbruch(name, datei, erw, vorsatz, nachsatz, ersetze=None, probe=False):
            pg.sql(vorsatz)
            z = zustand(pg)
            pg.datei(datei, erwartet_fehler=erw, ersetze=ersetze)
            assert zustand(pg) == z, name
            pg.sql(nachsatz)
            ok(f'Abbruch: {name} -> "{erw}", nichts geschrieben')
        # frischer Pflasterplatz-Fall: erst zurücknehmen, dann Abbruchfälle am Einspiel-Paket
        pg.datei('expedition_k7_pflasterplatz_ruecknahme.sql')
        s_pf = zustand(pg)
        E = 'expedition_k7_pflasterplatz_einspielen.sql'
        abbruch('Bezug-Einheit nur geprüft statt freigegeben', E, 'Bezug', "update schule.einheit set status = 'geprueft' where id = 92;", "update schule.einheit set status = 'freigegeben' where id = 92;")
        abbruch('Bezug-Thema fehlt (NULL-sicher)', E, 'Bezug', "update schule.thema set schluessel = 'weg' where id = 99; update schule.einheit set status = 'freigegeben' where id = 93;", "update schule.thema set schluessel = 'messen.flaechen_vielecke' where id = 99;")
        abbruch('Bezug-Einheit: andere Einheit ist jetzt die beste', E, 'Bezug', "insert into schule.einheit (id, thema_id, status, version) values (999, 98, 'freigegeben', 2);", "delete from schule.einheit where id = 999;")
        abbruch('Bestand der übrigen Expeditionen verändert (22. Expedition)', E, 'übrige Expeditionen',
                "insert into schule.expedition (schluessel, titel, status) values ('9-fremd', 'x', 'freigegeben');", "delete from schule.expedition where schluessel = '9-fremd';")
        abbruch('Bestand der übrigen Teile verändert (Teil freigegeben=false)', E, 'übrige Expedition-Teile',
                "update schule.aufgabe set freigegeben = false where id = 37254;", "update schule.aufgabe set freigegeben = true where id = 37254;")
        pg.sql("insert into schule.expedition (schluessel, klasse, titel, einleitung, autor, status) values ('7-pflasterplatz', '{}', 'Anderer Titel', '', 'x', 'entwurf');")
        pg.datei(E, erwartet_fehler='Ausgangszustand')
        pg.sql("delete from schule.expedition where schluessel = '7-pflasterplatz'")
        ok('Abbruch: gleichnamige, aber andere Expedition schon da (md5-Bindung) -> "Ausgangszustand", nichts geschrieben')
        assert zustand(pg) == s_pf
        # Löschungs-/Änderungs-/Einfüge-Negativtest: eingeschleuste Schreibzugriffe in unberührte Tabellen müssen die Fingerabdrücke und die Schreibprüfung treffen
        marke = '  execute v_sql_fp into v_fp_nach;'
        for beschr, sql, erw in (('Löschung in thema', "delete from schule.einheit where id = 2; delete from schule.thema where id = 71;", 'Fingerabdruck verändert'),
                                 ('Änderung in regel', "update schule.regel set wert = '1' where schluessel = 'sterne_expedition_geschafft';", 'Fingerabdruck verändert: regel'),
                                 ('Einfügen in sterne', "insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y');", 'Fingerabdruck verändert: sterne'),
                                 ('Löschung eines fremden Expedition-Teils', "delete from schule.aufgabe where id = 37254;", 'Fingerabdruck verändert: aufgabe')):
            pg.datei(E, erwartet_fehler=erw, ersetze=[(marke, '  ' + sql + '\n' + marke)])
            assert zustand(pg) == s_pf, beschr
            ok(f'Negativtest eingeschleust "{beschr}": Fingerabdruck schlägt an, alles zurückgerollt, Zustand unverändert')
        pg.datei(E, erwartet_fehler='Schreibprüfung', ersetze=[(marke, "  update schule.lernender set zeitzone = zeitzone where id = 1;\n" + marke)])
        ok('Negativtest: Schreibzugriff ohne sichtbare Änderung (update auf sich selbst) wird von der xmin-Schreibprüfung gemeldet')
        pg.datei(E)
        # 5b Geschwister und Angebote: nur die Änderung der eigenen Operation ist vom Fingerabdruck ausgenommen
        z_alle = zustand(pg)
        sib = "(select id from schule.expedition where schluessel = '7-spielplatz')"
        marke = '  execute v_sql_fp into v_fp_nach;'
        R = 'expedition_k7_pflasterplatz_ruecknahme.sql'
        for datei, beschr, sql, erw in (
                (E, 'Einspielen (fertig): Teil der Geschwister-Expedition gelöscht', f"delete from schule.aufgabe where expedition_id = {sib} and teil = 'e';", 'Fingerabdruck verändert: aufgabe'),
                (E, 'Einspielen (fertig): Kopf der Geschwister-Expedition geändert', "update schule.expedition set titel = 'x' where schluessel = '7-preisentwicklung';", 'Fingerabdruck verändert: expedition'),
                (E, 'Einspielen (fertig): Angebotszeile gelöscht', "delete from schule.expedition_angebot;", 'Fingerabdruck verändert: expedition_angebot'),
                (R, 'Rücknahme: Teil der Geschwister-Expedition gelöscht', f"delete from schule.aufgabe where expedition_id = {sib} and teil = 'e';", 'Fingerabdruck verändert: aufgabe'),
                (R, 'Rücknahme: Angebotszeile (anderes Kind) gelöscht', "delete from schule.expedition_angebot;", 'Fingerabdruck verändert: expedition_angebot')):
            pg.datei(datei, erwartet_fehler=erw, ersetze=[(marke, '  ' + sql + '\n' + marke)])
            assert zustand(pg) == z_alle, beschr
            ok(f'Negativtest "{beschr}": Fingerabdruck/Prüfung schlägt an ({erw}), alles zurückgerollt, Zustand unverändert')
        # 5c IS DISTINCT FROM: ein fehlendes Feld im Funktionsergebnis (NULL) darf nicht still durchgehen
        pg.datei(R)
        z_pf = zustand(pg)
        pg.datei(E, erwartet_fehler='Funktionsergebnis unerwartet', ersetze=[("v_res := schule.expedition_importieren(v_json, 'entwurf');", "v_res := schule.expedition_importieren(v_json, 'entwurf') - 'teile_gesperrt';")])
        pg.datei(E, erwartet_fehler='Funktionsergebnis unerwartet', ersetze=[("v_res := schule.expedition_importieren(v_json, 'entwurf');", "v_res := schule.expedition_importieren(v_json, 'entwurf') - 'status';")])
        assert zustand(pg) == z_pf
        ok('Negativtest: fehlt "teile_gesperrt" oder "status" im Ergebnis der Importfunktion (NULL), bricht das Paket ab (IS DISTINCT FROM statt <>), zurückgerollt')
        # 5d Funktionsstand zur Laufzeit gebunden
        for sig, aend, teil in (('schule.expedition_importieren(jsonb, text)', "set statement_timeout = '5s'", 'expedition_importieren'),
                                ('schule.expedition_sichtbar(bigint, schule.expedition)', "set work_mem = '5MB'", 'expedition_sichtbar'),
                                ('schule.expedition_voraussetzungen_ok(bigint, schule.expedition)', "set work_mem = '5MB'", 'expedition_voraussetzungen_ok')):
            t = PAK[E.replace('_einspielen', '_einspielen')]
            pg.sql(f"alter function {sig} {aend};\ndo $rbpaket$ begin execute $rbpaketinhalt${t}$rbpaketinhalt$; end $rbpaket$;", erwartet_fehler=f'Funktion schule.{teil}')
            assert zustand(pg) == z_pf
        t = PAK['expedition_k7_freigabe_einspielen.sql']
        pg.sql(f"alter function schule.expedition_zustand(bigint, schule.expedition) set work_mem = '5MB';\ndo $rbpaket$ begin execute $rbpaketinhalt${t}$rbpaketinhalt$; end $rbpaket$;", erwartet_fehler='Funktion schule.expedition_zustand')
        ok('Negativtest: Importfunktion, Sichtbarkeits-, Voraussetzungs- und Zustandsfunktion im Nachbau verändert -> das Paket bricht VOR dem Schreiben mit "Paket erwartet md5 …, Datenbank liefert …" ab')
        pg.datei(E)

        # 6. Lese-Funktionen
        def kind(l):
            return json.loads(pg.q(f"select schule.expeditionen_kind({l})::text"))
        def liste(l):
            return sorted((x['schluessel'], x['zustand']) for x in kind(l) if x['schluessel'].startswith('7-'))
        assert liste(1) == [] and liste(2) == [] and liste(5) == []
        assert liste(3) == [('7-pflasterplatz', 'angeboten'), ('7-preisentwicklung', 'angeboten'), ('7-spielplatz', 'angeboten')], liste(3)
        ok('Als Entwurf: nur Testkinder sehen die drei (zustand "angeboten"); Kind A (ohne Etappen), Kind B (4 von 4 für zwei Expeditionen) und Kind C sehen keine')
        # 6b. Stationen (Antarktis-Karte): Reihenfolge im Code erzwungen, Einspielen, Zweitlauf, Abbruchfälle, Rücknahme md5-gleich
        SE = 'expedition_k7_stationen_einspielen.sql'; SP = 'expedition_k7_stationen_probe.sql'; SR = 'expedition_k7_stationen_ruecknahme.sql'; SRP = 'expedition_k7_stationen_ruecknahme_probe.sql'
        marke = '  execute v_sql_fp into v_fp_nach;'
        zs0 = zustand(pg)
        pg.datei('expedition_k7_freigabe_einspielen.sql', erwartet_fehler='zuerst das Stationen-Paket')
        pg.datei('expedition_k7_freigabe_probe.sql', erwartet_fehler='zuerst das Stationen-Paket')
        assert zustand(pg) == zs0
        ok('Reihenfolge erzwungen: Freigabe (und ihre Probe) bricht ab, solange die Stationen fehlen ("zuerst das Stationen-Paket"), nichts geschrieben')
        o = pg.datei(SP, erwartet_fehler='PROBELAUF bestanden')
        assert '"zustand_vorher": "leer"' in o and '"reise_station": 3' in o and '"reise_station_expedition": 3' in o and '"fehler": 0' in o, o[:900]
        assert zustand(pg) == zs0
        ok('Stationen-Probe: "PROBELAUF bestanden … zurückgerollt", geschrieben würden genau reise_station 3 und reise_station_expedition 3, Zustand aller Tabellen unverändert')
        # Abbruchfälle vor dem Einspielen
        def sabbruch(name, datei, erw, vor, nach, ersetze=None):
            pg.sql(vor); z = zustand(pg)
            pg.datei(datei, erwartet_fehler=erw, ersetze=ersetze)
            assert zustand(pg) == z, name
            pg.sql(nach); ok(f'Abbruch Stationen: {name} -> "{erw}", nichts geschrieben')
        sabbruch('eine der drei Expeditionen fehlt (Einspielen vergessen)', SE, 'von 3 vorhanden', "update schule.expedition set schluessel = 'zz' where schluessel = '7-pflasterplatz';", "update schule.expedition set schluessel = '7-pflasterplatz' where schluessel = 'zz';")
        sabbruch('Kopf einer Expedition verändert (Titel)', SE, 'weichen vom eingespielten Stand ab', "update schule.expedition set titel = 'x' where schluessel = '7-spielplatz';", "update schule.expedition set titel = 'Spielplatz-Umbau' where schluessel = '7-spielplatz';")
        tipp_a = "'Zerlege die L-Form in zwei Rechtecke und rechne beide Flächen aus.'"
        teil_a = "expedition_id = (select id from schule.expedition where schluessel = '7-spielplatz') and teil = 'a'"
        sabbruch('Teil einer Expedition verändert (Tipp)', SE, 'weichen vom eingespielten Stand ab', f"update schule.aufgabe set tipp = 'x' where {teil_a};", f"update schule.aufgabe set tipp = {tipp_a} where {teil_a};")
        sabbruch('Name einer Station schon mit anderen Werten belegt', SE, 'Ausgangszustand der Stationen', "insert into schule.reise_station (name, betreiber, breite, laenge) values ('Kunlun-Station', 'China', -80, 77);", "delete from schule.reise_station where name = 'Kunlun-Station';")
        sabbruch('halber Zustand (eine Station schon da, ohne Zuordnung)', SE, 'Ausgangszustand der Stationen', "insert into schule.reise_station (name, betreiber, breite, laenge) values ('Concordia-Station', 'Frankreich und Italien', -75.09978, 123.33220);", "delete from schule.reise_station where name = 'Concordia-Station';")
        sabbruch('Zuordnung einer der drei Expeditionen zeigt auf eine fremde Station', SE, 'Ausgangszustand der Stationen', "insert into schule.reise_station_expedition (expedition_id, station_id) select id, 1 from schule.expedition where schluessel = '7-pflasterplatz';",
                 "delete from schule.reise_station_expedition where expedition_id = (select id from schule.expedition where schluessel = '7-pflasterplatz');")
        sabbruch('übrige Stationszeile verändert (Betreiber)', SE, 'übrige Stationen', "update schule.reise_station set betreiber = 'X' where id = 1;", "update schule.reise_station set betreiber = 'USA' where id = 1;")
        sabbruch('übrige Station gelöscht (samt Zuordnung)', SE, 'übrige Stationen', "delete from schule.reise_station_expedition where station_id = 21; delete from schule.reise_station where id = 21;",
                 "insert into schule.reise_station (id, name, betreiber, breite, laenge) overriding system value values (21, 'Scott Base', 'Neuseeland', -77.84944, 166.76728); insert into schule.reise_station_expedition values (24, 21);")
        sabbruch('übrige Zuordnung verändert (andere Station)', SE, 'übrige Zuordnungen', "update schule.reise_station_expedition set station_id = 2 where expedition_id = 4;", "update schule.reise_station_expedition set station_id = 1 where expedition_id = 4;")
        sabbruch('Trigger auf einer Stationstabelle', SE, 'Trigger auf den Stationstabellen',
                 "create function schule.k7_tr() returns trigger language plpgsql as $f$ begin return new; end $f$; create trigger k7_tr before insert on schule.reise_station for each row execute function schule.k7_tr();",
                 "drop trigger k7_tr on schule.reise_station; drop function schule.k7_tr();")
        sabbruch('weiterer Fremdschlüssel auf reise_station', SE, 'weitere Fremdschlüssel', "create table schule.k7_x (s int8 references schule.reise_station(id));", "drop table schule.k7_x;")
        assert zustand(pg) == zs0
        # eingeschleuste Schreibzugriffe: Fingerabdruck beider Stationstabellen und Löschungen
        for beschr, sql, erw in (('Löschung einer fremden Station samt Zuordnung', "delete from schule.reise_station_expedition where expedition_id = 5; delete from schule.reise_station where id = 2;", 'Fingerabdruck verändert: reise_station'),
                                 ('Änderung einer fremden Zuordnung', "update schule.reise_station_expedition set station_id = 3 where expedition_id = 5;", 'Fingerabdruck verändert: reise_station_expedition'),
                                 ('Änderung einer fremden Station (Koordinate)', "update schule.reise_station set breite = -70 where id = 3;", 'Fingerabdruck verändert: reise_station'),
                                 ('Einfügen einer vierten Station', "insert into schule.reise_station (name, betreiber, breite, laenge) values ('Vierte-Station', 'X', -70, 10);", 'Fingerabdruck verändert: reise_station')):
            pg.datei(SE, erwartet_fehler=erw, ersetze=[(marke, '  ' + sql + '\n' + marke)])
            assert zustand(pg) == zs0, beschr
            ok(f'Negativtest eingeschleust "{beschr}": Fingerabdruck schlägt an, alles zurückgerollt, Zustand unverändert')
        pg.datei(SE, erwartet_fehler='Fingerabdruck verändert: aufgabe, expedition', ersetze=[(marke, "  delete from schule.aufgabe where expedition_id = (select id from schule.expedition where schluessel = '7-spielplatz') and teil = 'e';\n  update schule.expedition set titel = 'x' where schluessel = '7-spielplatz';\n" + marke)])
        assert zustand(pg) == zs0
        ok('Negativtest eingeschleust: Teil und Kopf einer der drei Expeditionen verändert -> Fingerabdruck schlägt an (diese Tabellen sind beim Stationen-Paket nicht ausgenommen)')
        # Einspielen
        o = pg.datei(SE)
        assert 'K7 Stationen eingespielt' in o and '"zustand_vorher": "leer"' in o and '"reise_station": 3' in o, o[-900:]
        assert pg.q("select count(*) from schule.reise_station") == '24' and pg.q("select count(*) from schule.reise_station_expedition") == '24'
        z = pg.q("select string_agg(x.schluessel || '=' || st.name || '|' || st.betreiber || '|' || st.breite || '|' || st.laenge, ';' order by x.schluessel) from schule.reise_station_expedition se "
                 "join schule.reise_station st on st.id = se.station_id join schule.expedition x on x.id = se.expedition_id where x.schluessel like '7-%'")
        soll = ';'.join(f"{x['key']}={x['name']}|{x['betreiber']}|{x['b']}|{x['l']}" for x in sorted(P.stationen(), key=lambda x: x['key']))
        assert z == soll, (z, soll)
        ok('Stationen eingespielt: 24 Stationszeilen und 24 Zuordnungen; Namen, Betreiber, Breite und Länge (auf 5 Stellen wie numeric(9,5)) genau wie in aufbau-vorschlag.json')
        zs1 = zustand(pg)
        o = pg.datei(SE); assert '"zustand_vorher": "fertig"' in o and '"schreibzeilen_je_tabelle": {}' in o, o[-500:]
        pg.datei(SP, erwartet_fehler='PROBELAUF bestanden')
        assert zustand(pg) == zs1
        ok('Stationen zweiter Lauf (Einspielen und Probe): "fertig", nichts geschrieben, Zustand unverändert')
        sabbruch('Station nachträglich verändert (Koordinate) -> weder leer noch fertig', SE, 'Ausgangszustand der Stationen', "update schule.reise_station set breite = -75 where name = 'Concordia-Station';", "update schule.reise_station set breite = -75.09978 where name = 'Concordia-Station';")
        # Reihenfolge Rücknahme: Expeditions-Rücknahme bricht ab, solange die Zuordnung hängt
        pg.datei('expedition_k7_spielplatz_ruecknahme.sql', erwartet_fehler='reise_station_expedition.expedition_id')
        assert zustand(pg) == zs1
        ok('Reihenfolge erzwungen: Rücknahme einer Expedition bricht ab, solange ihre Stationszuordnung da ist (reise_station_expedition.expedition_id), nichts geschrieben')
        for beschr, sql, erw in (('Löschung einer fremden Station', "delete from schule.reise_station_expedition where expedition_id = 6; delete from schule.reise_station where id = 3;", 'Fingerabdruck verändert: reise_station'),
                                 ('Änderung einer fremden Zuordnung', "update schule.reise_station_expedition set station_id = 2 where expedition_id = 6;", 'Fingerabdruck verändert: reise_station_expedition')):
            pg.datei(SR, erwartet_fehler=erw, ersetze=[(marke, '  ' + sql + '\n' + marke)])
            assert zustand(pg) == zs1, beschr
        ok('Negativtest Stationen-Rücknahme: eine fremde Station oder Zuordnung zusätzlich gelöscht/geändert -> Fingerabdruck schlägt an, zurückgerollt')
        pg.datei(SRP, erwartet_fehler='PROBELAUF bestanden')
        assert zustand(pg) == zs1
        o = pg.datei(SR)
        assert 'K7 Stationen zurückgenommen' in o and '"stationszeilen_geloescht": 3' in o and '"zuordnungen_geloescht": 3' in o, o[-500:]
        assert zustand(pg) == zs0
        ok('Stationen-Rücknahme: Probe ändert nichts; danach Zustand aller Tabellen md5-gleich zu vor dem Einspielen der Stationen (24 -> 21 Zeilen), genau 3 + 3 gelöscht')
        o = pg.datei(SR); assert '"zustand_vorher": "schon_zurueck"' in o and zustand(pg) == zs0
        ok('Stationen-Rücknahme zweimal: zweiter Lauf "schon_zurueck", nichts geschrieben')
        pg.datei(SE)   # wieder da (die Stations-Ids sind neu: Sequenzen laufen weiter)
        assert pg.q("select count(*) from schule.reise_station") == '24'
        # Freigabe: nur der Kopf-Status der betroffenen Expeditionen ist ausgenommen (Teile, Angebote, andere Spalten, Stationen werden vollständig verglichen)
        FG = 'expedition_k7_freigabe_einspielen.sql'; zg = zustand(pg)
        k1 = "  select md5(coalesce(string_agg(md5((to_jsonb(x) - 'status')::text), ',' order by x.id), '')) into v_k1"
        for beschr, sql, erw, vorher in (('Teil gelöscht', "delete from schule.aufgabe where teil = 'e' and expedition_id in (select id from schule.expedition where schluessel like '7-%');", 'Fingerabdruck verändert: aufgabe', False),
                                         ('Angebotszeile gelöscht', "delete from schule.expedition_angebot;", 'Fingerabdruck verändert: expedition_angebot', False),
                                         ('Station gelöscht (Zuordnung und Zeile)', "delete from schule.reise_station_expedition where expedition_id = 5; delete from schule.reise_station where id = 2;", 'Fingerabdruck verändert: reise_station', False),
                                         ('neben status noch der Titel geändert', "update schule.expedition set titel = 'x' where schluessel = '7-spielplatz';", 'außer status', True)):
            anker = k1 if vorher else marke
            pg.datei(FG, erwartet_fehler=erw, ersetze=[(anker, '  ' + sql + '\n' + anker)])
            assert zustand(pg) == zg, beschr
            ok(f'Negativtest Freigabe "{beschr}": Fingerabdruck/Prüfung schlägt an ({erw}), alles zurückgerollt, Zustand unverändert')
        # Freigabe
        o = pg.datei('expedition_k7_freigabe_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert o.count('"kinder_ohne_test_sofort_angeboten"') == 3, o[:900]
        z_vor = zustand(pg)
        pg.datei('expedition_k7_freigabe_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert zustand(pg) == z_vor
        ok('Freigabe-Probe: Bericht je Expedition (Kinder ohne Test, denen sie sofort angeboten würde), Zustand unverändert')
        o = pg.datei('expedition_k7_freigabe_einspielen.sql')
        assert 'K7 freigegeben (3)' in o and '"schreibzeilen' not in o
        st = pg.q("select string_agg(schluessel || ':' || status || ':' || version, ',' order by schluessel) from schule.expedition where schluessel like '7-%'")
        assert st == '7-pflasterplatz:freigegeben:1,7-preisentwicklung:freigegeben:1,7-spielplatz:freigegeben:1', st
        assert liste(2) == [('7-preisentwicklung', 'angeboten'), ('7-spielplatz', 'angeboten')], liste(2)
        assert liste(5) == [('7-pflasterplatz', 'angeboten')], liste(5)
        assert liste(1) == []
        ok('Nach der Freigabe: Kind B sieht 7-spielplatz und 7-preisentwicklung (angeboten), nicht 7-pflasterplatz; Kind C nur 7-pflasterplatz; Kind A nichts; Version bleibt 1')
        st1 = zustand(pg)
        o = pg.datei('expedition_k7_freigabe_einspielen.sql')
        assert 'K7 freigegeben (0)' in o and zustand(pg) == st1
        ok('Freigabe zweimal: zweiter Lauf "0" neu freigegeben, nichts geschrieben')
        zf = zustand(pg)
        pg.datei(SR, erwartet_fehler='zuerst die Freigabe zurücknehmen'); pg.datei(SRP, erwartet_fehler='zuerst die Freigabe zurücknehmen')
        assert zustand(pg) == zf
        ok('Reihenfolge erzwungen: Stationen-Rücknahme (und Probe) bricht ab, solange die Expeditionen freigegeben sind ("zuerst die Freigabe zurücknehmen"), nichts geschrieben')
        # expedition_stand
        sd = json.loads(pg.q("select schule.expedition_stand(2)::text"))
        assert sd['stationen_gesamt'] == 24, sd
        ok(f'expedition_stand: stationen_gesamt = {sd["stationen_gesamt"]} (21 + 3; die App kennt die Stufen 24 und 37 (LERN_EX_STUFEN) und zeigt bei gemeldeten 24 genau 24 Plätze, ältere App-Stände nur 21), geschafft {sd["stationen_geschafft"]}')
        # Rücknahme der Freigabe
        pg.datei('expedition_k7_freigabe_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert zustand(pg) == st1
        # Zeitanker: Angebot eines ECHTEN Kindes -> Rücknahme bricht ab und löscht nichts; Angebot eines Testkindes -> mitgelöscht und im Bericht gezählt
        pg.sql("insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 2, id, now() from schule.expedition where schluessel = '7-spielplatz';")
        zz = zustand(pg)
        pg.datei('expedition_k7_freigabe_ruecknahme.sql', erwartet_fehler='Zeitanker')
        pg.datei('expedition_k7_spielplatz_ruecknahme.sql', erwartet_fehler='Zeitanker')
        assert zustand(pg) == zz
        ok('Zeitanker: Angebotszeile eines echten Kindes -> Freigabe-Rücknahme und Entwurfs-Rücknahme brechen ab ("Zeitanker einer Staffelung"), nichts gelöscht')
        pg.sql("delete from schule.expedition_angebot where lernender_id = 2;")
        pg.sql("insert into schule.expedition_angebot (lernender_id, expedition_id, angeboten_am) select 3, id, now() from schule.expedition where schluessel = '7-spielplatz';")
        o = pg.datei('expedition_k7_freigabe_ruecknahme.sql')
        assert '"zurueckgesetzt": 3' in o and '"angebote_testkinder_geloescht": 1' in o, o[-500:]
        assert zustand(pg) == z_vor
        ok('Rücknahme der Freigabe: Angebot eines Testkindes mitgelöscht und gemeldet (1); danach Zustand aller Tabellen md5-gleich zu vor der Freigabe; Kind B sieht wieder keine: ' + str(liste(2)))
        assert liste(2) == []
        # Rücknahme der Freigabe bricht ab, wenn ein Kind begonnen hat
        pg.datei('expedition_k7_freigabe_einspielen.sql')
        aid = pg.q("select a.id from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '7-spielplatz' and a.teil = 'a'")
        pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, anlauf) values (2, {aid}, 'c-k7-test', true, 1);")
        zz = zustand(pg)
        pg.datei('expedition_k7_freigabe_ruecknahme.sql', erwartet_fehler='versuch.aufgabe_id')
        assert zustand(pg) == zz
        pg.datei('expedition_k7_spielplatz_ruecknahme.sql', erwartet_fehler='versuch.aufgabe_id')
        assert zustand(pg) == zz
        ok('Rücknahme bricht ab, sobald ein Kind einen Teil beantwortet hat (versuch.aufgabe_id, 1 Verweis): Freigabe-Rücknahme und Entwurfs-Rücknahme, nichts geschrieben')
        pg.sql("delete from schule.versuch where client_id = 'c-k7-test';")
        # Freigabe-Abbrüche
        pg.datei('expedition_k7_freigabe_ruecknahme.sql')
        pg.sql("update schule.einheit set status = 'geprueft' where id = 305;")
        pg.datei('expedition_k7_freigabe_einspielen.sql', erwartet_fehler='keine freigegebene Einheit')
        pg.sql("update schule.einheit set status = 'freigegeben' where id = 305;")
        pg.datei(SRP, erwartet_fehler='PROBELAUF bestanden')   # Entwurf: Stationen lassen sich zurücknehmen
        pg.datei(SR)
        pg.datei('expedition_k7_pflasterplatz_ruecknahme.sql')
        pg.datei('expedition_k7_freigabe_einspielen.sql', erwartet_fehler='Expedition fehlt')
        pg.datei('expedition_k7_pflasterplatz_einspielen.sql')
        pg.datei(SE)
        ok('Freigabe bricht ab: Bezugs-Einheit nicht mehr freigegeben; Expedition fehlt (Einspielen vergessen)')

        # 7. Durchspielen: Testkind löst alle Teile richtig / mit Fehler
        pg.datei('expedition_k7_freigabe_einspielen.sql')
        def loese(l, key, plan):
            """plan: Liste (teil, [(richtig, anlauf), ...]); ruft je Versuch expedition_buchen wie die App-Funktion nach dem Speichern."""
            for teil, versuche in plan:
                a = pg.q(f"select a.id from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '{key}' and a.teil = '{teil}'")
                for i, (ri, an) in enumerate(versuche):
                    pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, anlauf) values ({l}, {a}, 'k7-{l}-{key}-{teil}-{i}', {str(ri).lower()}, {an});"
                           f"select schule.expedition_buchen({l}, {a}, {str(ri).lower()}, 0::int2, {an}::int2, now());")
        def sterne(l, key):
            return pg.q(f"select coalesce(string_agg(menge::text, ','), '') from schule.sterne s join schule.expedition x on s.bezug = 'expedition:' || x.id where s.lernender_id = {l} and s.grund = 'expedition' and x.schluessel = '{key}'")
        for k in DREI:
            teile = [t['k'] for t in P.lade(k)['teile']]
            loese(3, k, [(t, [(True, 1)]) for t in teile[:-1]])
            assert sterne(3, k) == '', 'Sterne vor dem letzten Teil'
            assert pg.q(f"select schule.expedition_zustand(3, x) from schule.expedition x where schluessel = '{k}'") == 'begonnen'
            loese(3, k, [(teile[-1], [(True, 1)])])
            assert sterne(3, k) == '300', (k, sterne(3, k))
            assert pg.q(f"select schule.expedition_zustand(3, x) from schule.expedition x where schluessel = '{k}'") == 'geschafft'
            # Fehler: zweites Testkind, Teil b erst falsch (1. Anlauf), dann richtig (2. Anlauf)
            plan = [(t, [(True, 1)]) for t in teile]
            plan[1] = (teile[1], [(False, 1), (True, 2)])
            loese(4, k, plan)
            assert sterne(4, k) == '200', (k, sterne(4, k))
            # nochmal buchen: genau einmal
            a = pg.q(f"select a.id from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '{k}' and a.teil = '{teile[-1]}'")
            pg.sql(f"select schule.expedition_buchen(4, {a}, true, 0::int2, 1::int2, now());")
            assert sterne(4, k) == '200'
        ok('Durchspielen je Expedition: Testkind löst alle Teile richtig im 1. Anlauf -> genau 1 Sternbuchung zu 300 (fehlerfrei), erst nach dem letzten Teil, Zustand begonnen -> geschafft; '
           'zweites Testkind mit einem Fehler im 1. Anlauf von Teil b -> 200; erneutes Buchen schreibt keine zweite Zeile (je 3 Expeditionen, 6 Läufe)')
        n = pg.q("select count(*) from schule.sterne where grund = 'expedition'")
        assert n == '6', n
        # Rücknahme bricht bei Sternen ab
        o = pg.datei('expedition_k7_freigabe_ruecknahme.sql', erwartet_fehler='versuch.aufgabe_id')
        ok('Nach dem Durchspielen bricht jede Rücknahme ab (Versuche und Sterne hängen dran)')
        print(f'\nOK ({ZAEHLER["faelle"]} Prüfpunkte, lokaler Nachbau PostgreSQL {pg.q("show server_version")})')
        return 0
    finally:
        pg.ende()


if __name__ == '__main__':
    sys.exit(main())
