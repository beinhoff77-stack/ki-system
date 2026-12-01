"""Test für tools/erklaerung_sql.py (Erklärungs-Ergänzungen EE1). Aufruf: python3 -I tools/tests/erklaerung_sql_test.py (endet mit OK)

Teil 1: Vorschlag (tools/erklaerung_vorschlag.py --pruefen) und Pakete auf dem Stand; Themen-Dateien noch ohne Ergänzung; jede betroffene Themen-Datei ist
  im Format json.dumps(indent=1) gespeichert (--themen ändert dann nur die Ergänzungen); Paket nur in einer Transaktion, ohne BEGIN/COMMIT, ohne DROP/DELETE.
Teil 2 (lokaler Postgres, NACHBAU – nicht die echte Datenbank): Themen und Einheiten wie inhalte/plan/rollend-einheiten.json (geteilte Themen: Etappen je Teil),
  inhalt aus den Themen-Dateien. Probelauf bestanden und nichts geblieben; Negativfälle (Regel in der Datenbank weicht von der Datei ab; zwei Einheiten mit der
  Etappe; Wort schon im Wörterbuch mit anderer Erklärung) -> Abbruch; Einspielen: jedes Feld = Datei-Wert mit Ergänzung, übrige Einheiten und Aufgaben
  unverändert, Status wieder freigegeben; zweiter Lauf schreibt nichts.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import erklaerung_sql as E  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import bestand_berichtigung1_test as T1  # noqa: E402

AUSSEN = {'funktionen.trig': 9001, 'zahlen.schranken': 9002, 'funktionen.gebrochen': 9003}   # Themen außerhalb des Plans


def py(*a):
    p = subprocess.run([sys.executable, '-I', *a], capture_output=True, text=True, cwd=str(WURZEL))
    return p.returncode, p.stdout + p.stderr


def teil1(ae):
    for a in (['tools/erklaerung_vorschlag.py', '--pruefen'], ['tools/erklaerung_sql.py', '--pakete', '--pruefen']):
        rc, out = py(*a)
        assert rc == 0, (a, out[-800:])
    offen, _ = E.themen(ae, True)
    assert len(offen) == len(ae), 'Themen-Dateien sollen erst nach dem Einspielen geändert werden'
    for p in {E.datei(a['thema']) for a in ae}:
        t = p.read_text(encoding='utf-8')
        assert t in (json.dumps(json.loads(t), ensure_ascii=False, indent=1), json.dumps(json.loads(t), ensure_ascii=False, indent=1) + '\n'), p.name
    for n, t in E.pakete(ae):
        assert not re.search(r'^\s*(begin|commit|rollback)\s*;', t, re.M | re.I) and not re.search(r'\b(drop\s+(table|function|trigger|schema)|delete\s+from|truncate)\b', t, re.I), n
    print(f'Teil 1: {len(ae)} Ergänzungen; Vorschlag, Pakete und Lese-Abfrage auf dem Stand; Themen-Dateien unverändert und im Speicherformat')


def aufbauen(pg, ae):
    pg.sql(T.nachbau_sql())
    pg.sql("""create function schule.einheit_schutz() returns trigger language plpgsql as $$ begin return coalesce(new, old); end $$;
create trigger einheit_schutz before update or delete on schule.einheit for each row execute function schule.einheit_schutz();
create table if not exists schule.aufgabe_fehlbild (aufgabe_id bigint, nr int); create table if not exists schule.aufgabe_regel (aufgabe_id bigint); create table if not exists schule.aufgabe_vtest (aufgabe_id bigint, ersetzt_test bigint);""")
    plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))['einheiten']
    for th, e in AUSSEN.items():
        plan[th] = {'id': e}
        pg.sql(f"insert into schule.thema values ({e}, '{th}') on conflict do nothing; insert into schule.einheit values ({e}, {e}, 'freigegeben');")
    themen = {E.basis(a['thema']) for a in ae}
    for key, e in plan.items():
        b = E.basis(key)
        if b not in themen: continue
        inh = json.loads(E.datei(b).read_text(encoding='utf-8'))['inhalt']
        geteilt = any(E.basis(k) == b and k != b for k in plan)
        if geteilt and e.get('lz'):
            inh = dict(inh, etappen=[x for x in inh['etappen'] if x['lernziel'] in e['lz']])
        pg.sql(f"update schule.einheit set inhalt = $j${json.dumps(inh, ensure_ascii=False)}$j$::jsonb where id = {e['id']};")


def inhalt_md5(pg):
    return pg.sql("\\pset tuples_only on\nselect md5(string_agg(x::text, '|' order by id)) from schule.einheit x;").strip()


def teil2(ae):
    b = T.pg_bin()
    if not b:
        print('Teil 2 übersprungen (kein Postgres)'); return
    probe, einsp = [t for _, t in E.pakete(ae)]
    pg = T.PG(b)
    try:
        aufbauen(pg, ae)
        vor = inhalt_md5(pg)
        auf_vor = T1.sig(pg, 'aufgabe')
        out = pg.paket(probe, erwartet_fehler='PROBELAUF bestanden')
        assert f'"neu": {len(ae)}' in out and '"schon_ergaenzt": 0' in out and '"fehler": 0' in out, out[:1500]
        assert inhalt_md5(pg) == vor
        print(f'Probelauf bestanden: {len(ae)} Ergänzungen, nichts geblieben')
        for satz, erw in (
            ("update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen,1,regel}', '\"anders\"') where id = (select e.id from schule.einheit e join schule.thema t "
             "on t.id = e.thema_id where t.schluessel = 'funktionen.gebrochen');\n", 'weicht von der Themen-Datei ab'),
            ("insert into schule.thema values (9100, 'gleichungen.formeln_teil2'); insert into schule.einheit select 9100, 9100, 'freigegeben', inhalt from schule.einheit "
             "where thema_id = (select id from schule.thema where schluessel = 'gleichungen.formeln');\n", 'Einheiten mit der Etappe'),
        ):
            out = pg.sql(satz + f"do $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;", erwartet_fehler=erw)
            assert 'EE1 ABBRUCH' in out
        assert inhalt_md5(pg) == vor
        print('Negativfälle: Regel weicht von der Datei ab; zwei Einheiten mit der Etappe -> Abbruch, nichts geblieben')
        out = pg.paket(einsp)
        assert 'EE1 eingespielt' in out and f'"neu": {len(ae)}' in out, out[-1500:]
        for a in ae:
            ist = pg.sql("\\pset tuples_only on\n\\pset format unaligned\nselect x->'" + a['feld'] + "' from schule.einheit e join schule.thema t on t.id = e.thema_id, "
                         f"jsonb_array_elements(e.inhalt->'etappen') x where t.schluessel = any(array[{', '.join(E.q(t) for t in a['themen'])}]) and x->>'lernziel' = {E.q(a['lernziel'])};").strip()
            assert json.loads(ist) == a['neu'], (a['k'], ist[:200])
        assert T1.sig(pg, 'aufgabe') == auf_vor
        assert T1.zahl(pg, "select count(*) from schule.einheit where status <> 'freigegeben'") == 0
        nach = inhalt_md5(pg)
        out = pg.paket(einsp)
        assert '"neu": 0' in out and f'"schon_ergaenzt": {len(ae)}' in out and '"schreibzeilen_je_tabelle": {}' in out, out[-1500:]
        assert inhalt_md5(pg) == nach
        print(f'Einspielen: {len(ae)} Felder wie Datei + Ergänzung, Aufgaben unverändert, Status freigegeben; zweiter Lauf: schon ergänzt, nichts geschrieben')
        out = pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + (E.ORDNER / 'wuerfelnetze_lesen.sql').read_text(encoding='utf-8'))
        assert len(out.strip().splitlines()) == len(E.WUERFEL), out[:500]
        print(f'Lese-Abfrage Würfelnetze läuft (nur SELECT): {len(E.WUERFEL)} Zeilen')
        print('Teil 2 (lokaler Nachbau) bestanden')
    finally:
        pg.ende()


def main():
    ae = E.aenderungen()
    teil1(ae)
    teil2(ae)
    print('OK')


if __name__ == '__main__':
    main()
