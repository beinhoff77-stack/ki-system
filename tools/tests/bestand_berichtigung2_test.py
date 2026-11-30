"""Test für das Einspiel-Paket Bestands-Berichtigung 2 (tools/bestand_berichtigung2_sql.py, tools/tests/aus/bestand_berichtigung2_*.sql).

Teil 1 (immer): vorschlag.json auf dem Stand (bauen.py --pruefen: Nachrechnung, R1/R2, verbotene Wörter), 5 Pflichtpaare mit Kennnummer (Urteil 1250),
  Kennungen/Plätze eindeutig und frei (auch gegenüber BB1), Pakete auf dem Stand, BB1-Pakete unberührt.
Teil 2 (nur mit lokalem Postgres): NACHBAU wie bestand_berichtigung1_test.aufbauen (NICHT die echte Datenbank), dazu die Fehlbild-Nachträge
  rb_nachtrag_r11/r12 (alte Fehlbilder von S3-V013 und R5-V123 wie live); die fünf Vorgänger auf die live gelesenen Kennnummern umgestellt,
  Malgitter mit Teilfähigkeit 'verfahren'; Drucker und Malgitter je 1 Versuch eines Kindes. Dann: Probelauf rollt zurück; Negativfälle
  (Kennnummer fehlt wirklich, nur Fragetext / nur Tipp / nur Lösungsweg / nur altes Fehlbild / nur Platz geändert, alter Platz doppelt belegt,
  Gegenprobe Kennnummer/Teilfähigkeit/Stufe, Einheit nicht freigegeben, Zwischenstand, verfälschtes Paket, Trigger) -> Abbruch, nichts geblieben;
  offener Verweis -> zurückgestellt und nachgeholt; Einspielen (5 neu, 5 gesperrt, 0 Regeln, 13 Fehlbilder; Versuche/Karten/Sterne byteidentisch);
  zweiter Lauf = „schon berichtigt“.
Aufruf: python3 -I tools/tests/bestand_berichtigung2_test.py   (endet mit OK; Teil 2 wird übersprungen, wenn kein Postgres da ist)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import bestand_berichtigung2_sql as B  # noqa: E402
import bestand_berichtigung1_sql as B1  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import regelbezug_sql as R  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
N, N_FB = 5, 13
LIVE_IDS = {'BB2-1': 36862, 'BB2-2': 36867, 'BB2-3': 36851, 'BB2-4': 48605, 'BB2-5': 49509}


def py(*args):
    p = subprocess.run([sys.executable, '-I', *args], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout, p.stderr


def teil1():
    rc, out, err = py('inhalte/mathe-profi/bestand-berichtigung-2/bauen.py', '--pruefen')
    assert rc == 0 and 'OK' in out, out + err
    paare = B.daten()
    assert len(paare) == N and [p['bb'] for p in paare] == [f'BB2-{i}' for i in range(1, 6)]
    assert {p['bb']: p['live'].get('id') for p in paare} == LIVE_IDS
    assert [len(p['fb_alt']) for p in paare] == [0, 0, 0, 3, 3] and all(p['soll_alt']['tipp'] and p['soll_alt']['loesungsweg'] for p in paare)
    ks = [p['kennung'] for p in paare]
    bb1 = json.loads((B1.BB / 'abbildung.json').read_text(encoding='utf-8'))['aufgaben']
    assert len(set(ks)) == N and not set(ks) & set(R.repo_eintraege()) and not set(ks) & {a['kennung_neu'] for a in bb1}, 'Kennungen nicht eindeutig oder schon vergeben'
    plaetze = [(p['e'], p['nr']) for p in paare]
    aus, _ = R.eingespielt()
    assert len(set(plaetze)) == N and not set(plaetze) & set(aus) and not set(plaetze) & {(a['einheit_id'], a['platz_neu']) for a in bb1}, 'Platz schon belegt'
    assert sum(1 for p in paare if p['regel']) == 0 and sum(len(p['fb']) for p in paare) == N_FB
    soll = {'BB2-1': (34, 'multiplizieren', 2, 180), 'BB2-2': (34, 'multiplizieren', 3, 150), 'BB2-3': (34, 'multiplizieren', 3, 400),
            'BB2-4': (44, 'schriftlich', 3, 180), 'BB2-5': (49, 'um_punkt', 2, 105)}
    for p in paare:
        assert re.match(r'^[A-Z0-9]+-V\d{3}$', p['kennung'])
        assert (p['e'], p['l'], p['s'], p['row']['o']['wert']) == soll[p['bb']] and p['ao'] == p['row']['o'] and p['pool'] == 'uebung' and p['y'] == 'zahl', p['bb']
        assert p['row']['s'] == p['s'] and p['row']['l'] == p['l'] and p['row']['p'] == p['pool']
    p4 = paare[3]
    assert p4['row']['t'] == 'verfahren' and 'grafik' not in p4['nf'] and 'grafik' in p4['af'] and p4['alt_kennung'] == 'S3-V013'
    p5 = paare[4]
    assert p5['nf']['grafik']['kopf'] == ['Obst', 'Winkel in der Mitte'] and p5['nf']['grafik']['zeilen'] == p5['af']['grafik']['zeilen']
    rc, out, err = py('tools/bestand_berichtigung2_sql.py', '--pakete', '--pruefen')
    assert rc == 0, 'Pakete nicht auf dem Stand: python3 -I tools/bestand_berichtigung2_sql.py --pakete\n' + err
    rc, out, err = py('tools/bestand_berichtigung1_sql.py', '--pakete', '--pruefen')
    assert rc == 0, 'BB1-Pakete verändert?\n' + err
    einsp = (AUS / 'bestand_berichtigung2_einspielen.sql').read_text(encoding='utf-8')
    probe = (AUS / 'bestand_berichtigung2_probe.sql').read_text(encoding='utf-8')
    for t in (einsp, probe):
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I) and not re.search(r'^\s*\\', t, re.M)
        assert t.startswith('-- Bestands-Berichtigung 2') and "set_config('lock_timeout', '3s', true)" in t and t.index('set_config') < t.index('do $bb2$')
        assert 'bb1' not in t.lower() and not re.search(r'\b(delete\s+from|drop\s+(table|function|trigger))\b', t, re.I)
    assert "raise exception 'PROBELAUF bestanden, ALLES zurückgerollt" in probe and 'PROBELAUF' not in einsp.split('do $bb2$')[1]
    abb = json.loads((B.BB / 'abbildung.json').read_text(encoding='utf-8'))
    assert [a['kennung_neu'] for a in abb['aufgaben']] == ks
    print(f'Teil 1: {N} Pflichtpaare mit Kennnummer, Kennungen {", ".join(ks)}, Plätze frei, Pakete auf dem Stand, BB1 unberührt')
    return paare


sig, zahl, altid = T1.sig, T1.zahl, T1.altid


def ein(paket):
    return f"do $rbpaket$ begin execute $rbpaketinhalt${paket}$rbpaketinhalt$; end $rbpaket$;"


def aufbauen(pg, paare):
    T1.aufbauen(pg, paare)
    for n in ('rb_nachtrag_r11.sql', 'rb_nachtrag_r12.sql'):      # alte Fehlbilder der Runden-Vorgänger wie live (RB-S-Nachtrag)
        pg.paket((AUS / n).read_text(encoding='utf-8'))
    ids = ', '.join(str(i) for i in LIVE_IDS.values())
    assert zahl(pg, f'select count(*) from schule.aufgabe where id in ({ids})') == 0, 'Kennnummer im Nachbau schon belegt'
    satz = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\nalter table schule.aufgabe_fehlbild drop constraint if exists aufgabe_fehlbild_aufgabe_id_fkey;\n'
    for p in paare:
        assert zahl(pg, f'select count(*) from schule.aufgabe where id = {altid(p)}') == 1, p['bb']
        assert zahl(pg, f'select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {altid(p)}') == len(p['fb_alt']), p['bb']
        satz += (f"alter table schule.aufgabe_fehlbild disable trigger aufgabe_fehlbild_schutz;\n"
                 f"update schule.aufgabe_fehlbild set aufgabe_id = {p['live']['id']} where aufgabe_id = {altid(p)};\n"
                 f"alter table schule.aufgabe_fehlbild enable trigger aufgabe_fehlbild_schutz;\n"
                 f"update schule.aufgabe set id = {p['live']['id']} where id = {altid(p)};\n")
    satz += "update schule.aufgabe set teilfaehigkeit = 'verfahren' where id = 48605;\n"
    satz += ("alter table schule.aufgabe enable trigger aufgabe_schutz;\n"
             "alter table schule.aufgabe_fehlbild add constraint aufgabe_fehlbild_aufgabe_id_fkey foreign key (aufgabe_id) references schule.aufgabe(id);\n"
             "select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), (select max(id) from schule.aufgabe));\n")
    pg.sql(satz)
    for p in paare:
        assert zahl(pg, f"select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {p['live']['id']}") == len(p['fb_alt']), p['bb']
    # Drucker und Malgitter: je 1 Versuch eines Kindes (wie live)
    for p, cid in ((paare[1], 'bb2-drucker'), (paare[3], 'bb2-malgitter')):
        pg.sql(f"select schule.uebung_pruefen_wd(2, jsonb_build_object('aufgabe_id', {p['live']['id']}, 'client_id', '{cid}', 'antwort', jsonb_build_object('wert', '100'), 'anlauf', 2));")
    assert zahl(pg, 'select count(*) from schule.versuch') == 2


TABELLEN = ('versuch', 'karte_stand', 'sterne', 'lerntag', 'lernender', 'einheit', 'thema', 'regel')


def teil2(paare):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    probe = (AUS / 'bestand_berichtigung2_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'bestand_berichtigung2_einspielen.sql').read_text(encoding='utf-8')
    p_zug, p_dr, p_be, p_mg, p_r5 = paare
    pg = T.PG(b)
    try:
        aufbauen(pg, paare)
        vor = {t: sig(pg, t) for t in TABELLEN}
        auf_vor = pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip()
        n_auf, n_reg, n_fb = (zahl(pg, f'select count(*) from schule.{t}') for t in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild'))

        def nichts_geaendert(was):
            assert (zahl(pg, 'select count(*) from schule.aufgabe'), zahl(pg, 'select count(*) from schule.aufgabe_regel'),
                    zahl(pg, 'select count(*) from schule.aufgabe_fehlbild')) == (n_auf, n_reg, n_fb), was
            assert pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.aufgabe x;").strip() == auf_vor, f'{was}: Aufgaben verändert'
            assert {t: sig(pg, t) for t in TABELLEN} == vor, f'{was}: Tabellen verändert'

        # --- Probelauf
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        for s in ('"neu_eingefuegt": 5', '"alte_gesperrt": 5', '"regeln_neu": 0', '"fehlbilder_neu": 13', '"einheiten_geaendert": 3', '"zurueckgestellt": []', '"sollantworten_richtig": 5', '"fehlantworten_gueltig_und_falsch": 13', '"lernkarten_regeln_gleich": true',
                  '"fingerabdruck_unberuehrter_zeilen_gleich": true', '"fehler": 0'):
            assert s in out, (s, out[-2500:])
        nichts_geaendert('Probelauf')
        pg.sql(probe, erwartet_fehler='PROBELAUF bestanden')
        nichts_geaendert('Probelauf direkt')
        assert 'uebersprungen' not in out
        print('Probelauf: bestanden, zurückgerollt, Bericht 5 neu / 5 gesperrt / 0 Regeln / 13 Fehlbilder / 3 Einheiten, nichts zurückgestellt')

        # --- Negativfälle (jeweils EINE Transaktion mit der Änderung; Abbruch rollt sie mit zurück)
        aus = 'alter table schule.aufgabe disable trigger aufgabe_schutz;\n'
        out = pg.sql(aus + f"update schule.aufgabe set loesung = '{{\"wert\": 181, \"einheit\": \"km\"}}' where id = 36862;\n" + ein(einsp), erwartet_fehler='weder alte noch neue Aufgabe')
        assert 'BB2-1' in out
        nichts_geaendert('Pflichtaufgabe nicht erkannt')
        # Gegenprobe Kennnummer: gleiche Aufgabe, andere ID (z. B. falsche Aufgabe gleichen Inhalts) -> Abbruch
        out = pg.sql(aus + "update schule.aufgabe set id = 999001 where id = 36862;\n" + ein(einsp), erwartet_fehler='Kennnummer 36862 (Themen-Aufgabe) nicht vorhanden')
        assert 'BB2-1' in out
        out = pg.sql(aus + "update schule.aufgabe set teilfaehigkeit = 'schriftlich' where id = 48605;\n" + ein(probe), erwartet_fehler='weicht aber von der Gegenprobe ab')
        assert 'BB2-4' in out and 'verfahren' in out
        out = pg.sql(aus + "update schule.aufgabe set stufe = 2 where id = 36851;\n" + ein(einsp), erwartet_fehler='weicht aber von der Gegenprobe ab')
        assert 'BB2-3' in out
        nichts_geaendert('Gegenprobe')
        pg.sql("update schule.einheit set status = 'geprueft' where id = 44;\n" + ein(einsp), erwartet_fehler='Einheit 44 ist nicht freigegeben')
        pg.sql(f"select schule.aufgaben_einfuegen({p_mg['e']}, $j${json.dumps([p_mg['row']], ensure_ascii=False)}$j$::jsonb);\n" + ein(einsp), erwartet_fehler='beide gültig')
        # Kennnummer-Probe (Urteil 1250), je Fall EINE Transaktion; alle fünf Paare sind Pflicht
        fbs = 'alter table schule.aufgabe_fehlbild disable trigger aufgabe_fehlbild_schutz;\n'
        for was, satz, erwartet in (
                ('Torte fehlt wirklich (Kennnummer und Inhalt weg, ohne Löschen nachgestellt)', aus + fbs + "alter table schule.aufgabe_fehlbild drop constraint aufgabe_fehlbild_aufgabe_id_fkey;\n"
                 "update schule.aufgabe set id = 999002, frage = '{\"text\": \"andere Aufgabe\"}' where id = 49509;\n"
                 "update schule.aufgabe_fehlbild set aufgabe_id = 999002 where aufgabe_id = 49509;\n", 'Kennnummer 49509 (R5-V123) nicht vorhanden'),
                ('Torte: nur Fragetext geändert, Platz gleich', aus + "update schule.aufgabe set frage = jsonb_set(frage, '{text}', '\"Ein Kreisdiagramm zeigt etwas anderes.\"') where id = 49509;\n", 'abweichend: Frage'),
                ('Torte: nur Tipp', aus + "update schule.aufgabe set tipp = tipp || ' ' where id = 49509;\n", 'abweichend: Tipp'),
                ('Zug: nur Lösungsweg', aus + "update schule.aufgabe set loesungsweg = loesungsweg || ' ' where id = 36862;\n", 'abweichend: Lösungsweg'),
                ('Malgitter: nur ein altes Fehlbild', fbs + "update schule.aufgabe_fehlbild set beschreibung = beschreibung || ' ' where aufgabe_id = 48605 and nr = 1;\n", 'abweichend: alte Fehlbilder'),
                ('Drucker: ein altes Fehlbild zu viel', f"insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung) values (36867, 1, 'zahl', null, '99', 'x');\n", 'abweichend: alte Fehlbilder'),
                ('Torte: nur Platz', aus + "update schule.aufgabe set reihenfolge = reihenfolge + 1 where id = 49509;\n", 'abweichend: Platz'),
                ('Torte: alter Platz doppelt belegt', f"select schule.aufgaben_einfuegen(49, $j$[{{\"l\": \"um_punkt\", \"p\": \"uebung\", \"s\": 2, \"y\": \"zahl\", \"f\": {{\"text\": \"Fremd\"}}, \"o\": {{\"wert\": 1}}, \"r\": {p_r5['ar']}}}]$j$::jsonb);\n", 'noch von einer anderen Aufgabe belegt'),
                ('Becken (Themen-Aufgabe): alter Platz doppelt belegt', "select schule.aufgaben_einfuegen(34, $j$[{\"l\": \"kuerzen\", \"p\": \"uebung\", \"s\": 1, \"y\": \"zahl\", \"f\": {\"text\": \"Fremd\"}, \"o\": {\"wert\": 1}, \"r\": " + str(zahl(pg, 'select reihenfolge from schule.aufgabe where id = 36851')) + "}]$j$::jsonb);\n", 'noch von einer anderen Aufgabe belegt')):
            for paket in (einsp, probe):
                out = pg.sql(satz + ein(paket), erwartet_fehler=erwartet)
                assert 'BB2 ABBRUCH' in out, was
            nichts_geaendert(was)
        nichts_geaendert('Einheit/Zwischenstand')
        # verfälschtes Paket: Fehlbild gleich der Lösung
        schlecht = einsp.replace('"wert": "1380"', '"wert": "180"', 1)
        assert schlecht != einsp
        pg.paket(schlecht, erwartet_fehler='BB2 ABBRUCH')
        # verfälschtes Paket: Zusatzdaten eines Paars fehlen
        i = einsp.index("    ('BB2-5', $bbj$")
        schlecht = einsp[:i].rstrip(',\n') + '\n' + einsp[einsp.index('\n', i) + 1:]
        assert schlecht.count("('BB2-5', $bbj$") == 0
        pg.paket(schlecht, erwartet_fehler='Zusatzdaten (Kennnummer/erwarteter Stand) passen nicht')
        # Trigger mit Nebenwirkung (aus dem Muster BB1 geerbt)
        pg.sql("create function schule.t_a() returns trigger language plpgsql as $$ begin insert into schule.sterne (lernender_id, menge, grund, bezug) values (1, 1, 'x', 'y'); return new; end $$;\n"
               "create trigger t_a after update of status on schule.einheit for each row execute function schule.t_a();\n" + ein(einsp), erwartet_fehler='schreibt oder meldet')
        nichts_geaendert('verfälschtes Paket / Trigger')
        print('Negativfälle: Kennnummer fehlt wirklich, nur Fragetext / Tipp / Lösungsweg / altes Fehlbild (geändert, zusätzlich) / Platz geändert, '
              'alter Platz doppelt belegt (Runden- und Themen-Aufgabe), Gegenprobe (Kennnummer, Teilfähigkeit, Stufe), Einheit nicht freigegeben, '
              'Zwischenstand, verfälschtes Paket, Trigger -> Abbruch (Einspielen und Probe), nichts geblieben')

        # --- Offener Verweis auf den Zug (Mischkarte) -> zurückgestellt, die anderen vier berichtigt; später nachgeholt
        pg.sql("insert into schule.misch_ausgabe (lernender_id, aufgabe_id) values (2, 36862);")
        vor['misch_ausgabe'] = sig(pg, 'misch_ausgabe')
        out = pg.paket(einsp)
        assert 'BB2 eingespielt' in out and '"neu_eingefuegt": 4' in out and '"alte_gesperrt": 4' in out and 'BB2-1' in out and 'offene Mischkarte' in out, out[-1500:]
        assert zahl(pg, 'select count(*) from schule.aufgabe where id = 36862 and freigegeben') == 1
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and '"schon_berichtigt": 4' in out, out[-1500:]
        pg.sql("update schule.misch_ausgabe set eingeloest_am = now();")
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 1' in out and '"schon_berichtigt": 4' in out and '"zurueckgestellt": []' in out, out[-1500:]
        print('Offener Verweis: Zug zurückgestellt (unberührt), 4 berichtigt; zweiter Lauf ohne Änderung; nach Einlösen nachgeholt')

        # --- Frischer Nachbau: Einspielen in einem Zug, Versuche/Karten/Sterne byteidentisch, zweiter Lauf
        pg.ende()
        pg = T.PG(b)
        aufbauen(pg, paare)
        vor = {t: sig(pg, t) for t in TABELLEN}
        n_frei = zahl(pg, 'select count(*) from schule.aufgabe where freigegeben')
        n_reg, n_fb = zahl(pg, 'select count(*) from schule.aufgabe_regel'), zahl(pg, 'select count(*) from schule.aufgabe_fehlbild')
        out = pg.paket(einsp)
        assert 'BB2 eingespielt' in out and '"neu_eingefuegt": 5' in out and '"alte_gesperrt": 5' in out and '"schon_berichtigt": 0' in out and '"zurueckgestellt": []' in out, out[-1500:]
        assert zahl(pg, 'select count(*) from schule.aufgabe where freigegeben') == n_frei
        assert zahl(pg, 'select count(*) from schule.aufgabe where not freigegeben') == N
        assert zahl(pg, 'select count(*) from schule.aufgabe_regel') == n_reg and zahl(pg, 'select count(*) from schule.aufgabe_fehlbild') == n_fb + N_FB
        assert {t: sig(pg, t) for t in TABELLEN} == vor, 'Versuche/Karten/Sterne/Einheiten nach dem Einspielen verändert'
        assert zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0
        for p in paare:
            nid = f"(select id from schule.aufgabe where einheit_id = {p['e']} and reihenfolge = {p['nr']})"
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {nid} and freigegeben and stufe = {p['s']} and variante_gruppe = '{p['l']}' and pool = 'uebung'") == 1, p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe_fehlbild where aufgabe_id = {nid}") == len(p['fb']), p['bb']
            assert zahl(pg, f"select count(*) from schule.aufgabe where id = {altid(p)} and not freigegeben") == 1, p['bb']
        assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = 44 and reihenfolge = {p_mg['nr']} and teilfaehigkeit = 'verfahren' and frage ? 'grafik'") == 0
        assert zahl(pg, f"select count(*) from schule.aufgabe where einheit_id = 44 and reihenfolge = {p_mg['nr']} and teilfaehigkeit = 'verfahren' and form = 'bruecke'") == 1
        assert zahl(pg, 'select count(*) from schule.versuch where aufgabe_id in (36867, 48605)') == 2
        nach = {t: sig(pg, t) for t in ('aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild', 'einheit')}
        out = pg.paket(einsp)
        assert '"neu_eingefuegt": 0' in out and '"alte_gesperrt": 0' in out and '"schon_berichtigt": 5' in out, out[-1500:]
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        assert '"schon_berichtigt": 5' in out
        assert {t: sig(pg, t) for t in nach} == nach, 'zweiter Lauf hat etwas verändert'
        print('Einspielen: 5 neu, 5 gesperrt, 0 Regeln, 13 Fehlbilder; Versuche (Drucker, Malgitter)/Karten/Sterne byteidentisch; zweiter Lauf: 5 schon berichtigt')

        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    paare = teil1()
    teil2(paare)
    print('OK')


if __name__ == '__main__':
    main()
