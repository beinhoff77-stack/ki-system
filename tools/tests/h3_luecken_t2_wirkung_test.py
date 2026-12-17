#!/usr/bin/env python3
"""Wirkungs-Test der Tranche 2 (Etappen einheitsrate in Einheit 67 und strecken in Einheit 19) auf die Funktionen der App.
Aufruf: python3 -I tools/tests/h3_luecken_t2_wirkung_test.py     (endet mit OK; startet einen eigenen lokalen PostgreSQL-16, KEINE echte Datenbank, keine Lerndaten)

GERÜST (wie tools/tests/fta_test.py): Nachbau tools/tests/vtest_s_nachbau.py + VTEST-S-Paket; ECHTE Texte aus den Migrationen des Repos für lernziele_anlegen,
pflicht_lernziele, pflicht_schluessel, kind_gruppe, kind_zweig (TL-S), test_starten_intern und test_bereit (VTEST-S bzw. zusätzlich FT-A). Der Test läuft in zwei Ständen:
  "VTEST-S"   = test_starten_intern/test_bereit wie vor FT-A (Stand, den fta_test.py als live annimmt)
  "FT-A"      = nach dem Paket tools/tests/aus/fta_einspielen.sql (Flugtest/Nachtragstest erst, wenn alle Etappen geschafft sind; test_bereit)
Inhalt, Etappenliste, Pflicht-Listen je Gruppe: die ECHTEN Inhalte der Einheiten 67 und 19 (tools/h3_nachweis/t2_stand.json), Aufgaben der neuen Etappe: die 37 bzw. 30 Aufgaben des Erzeugers.
Die alten Etappen haben je eine Übung, einen Test und eine Korrektur (erfunden, nur Struktur).

WAS NICHT ECHT IST (offen ausgewiesen):
 - Die ETAPPE-Pakete laufen hier NICHT (anderes Schema, 34 Tabellen und Auslöser-md5 gebunden; die Pakete werden in h3_luecken_t2_test.py getestet). Ihre Wirkung auf die Eingaben
   dieser Funktionen wird nachgestellt: einheit.inhalt := berechneter Inhalt nach dem Paket (md5 gleich dem Paketwert) und freigegeben := true an den Aufgaben der Etappe.
 - einheit_lesen_intern läuft NICHT (der echte Text liegt unter tools/tests/stufe3_v2_live/, hängt aber an Funktionen und Tabellen, die das Gerüst nicht hat). Sein einziger
   Schreibaufruf auf den Lernstand ist der erste Aufruf lernziele_anlegen(kind, einheit); getestet wird dieser Aufruf (echter Text) und die Lesesicht auf lernziel_stand.
 - Das Abschließen einer Testsitzung (Bewertung, Status der Zielstände) läuft nicht: "Bestehen" wird nachgestellt (testsitzung abgeschlossen, lernziel_stand 'nachgewiesen').
 - Landung = Zeile in karte_stand (sitzt, sitzt_am), nicht die echte Landelogik (karte_buchen)."""
import json
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import fta_test as FT  # noqa: E402
import fta_einspielen as E  # noqa: E402
import vtest_s_nachbau as VN  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402
import h3_luecken_t2 as G  # noqa: E402

AUS = W / 'tools/tests/aus'
MIG = W / 'supabase/migrations'
N = {'ok': 0, 'bad': 0}
GRUPPEN = {'gym_by': ('gym_by', None), 'rs_I': ('rs_by', 'rs_I'), 'rs_II_III': ('rs_by', 'rs_II_III'), 'myp_standard': ('ib_myp', 'myp_standard'), 'myp_extended': ('ib_myp', 'myp_extended')}


def lit(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


def check(name, cond, info=''):
    N['ok' if cond else 'bad'] += 1
    print(('  OK    ' if cond else '  FEHLER ') + name + (('  [' + str(info).replace('\n', ' ')[-300:] + ']') if info and not cond else ''))
    return cond


def fehler(pg, sql, erwartet):
    """True, wenn der Aufruf mit der erwarteten Meldung scheitert"""
    try:
        pg.sql(sql, erwartet)
        return True
    except AssertionError:
        return False


def auszug(datei, name):
    t = (MIG / datei).read_text(encoding='utf-8')
    i = t.index(f'create or replace function schule.{name}(')
    return t[i:t.index('$function$;', t.index('as $function$', i)) + len('$function$;')]


def bauen(fta):
    pg = T.PG(T.pg_bin())
    pg.sql(VN.sql())
    pg.paket((AUS / 'vtest_s_einspielen.sql').read_text(encoding='utf-8'))
    pg.sql(FT.DATEN)
    # echte Gruppen-Zuordnung statt des Stummels (kind_gruppe = 'gym_by' für alle): TL-S-Texte
    pg.sql("alter table schule.lernender add column if not exists zweig text;\n" + auszug('20261123_tl_s_teilung.sql', 'kind_zweig') + '\n' + auszug('20261123_tl_s_teilung.sql', 'kind_gruppe'))
    pg.sql("alter table schule.lernziel_stand add column if not exists fehler_anzahl smallint default 0, add column if not exists sicherungen smallint default 0, add column if not exists letzte_sitzung_id bigint;")
    if fta:
        out = pg.paket((AUS / 'fta_einspielen.sql').read_text(encoding='utf-8'))
        assert 'FT-A eingespielt' in out, out[-500:]
    return pg


def einheit_anlegen(pg, key):
    """Einheit (vor der Etappe) mit den echten Etappen/Listen, je alter Etappe Übung/Test/Korrektur; die Aufgaben der neuen Etappe UNSICHTBAR"""
    G.use(key); P = G.P
    alt = G.inhalt_alt(); neu = G.inhalt_neu(alt, P['et'])
    e, th, lz = P['eid'], P['th'], P['lz']
    pg.sql(f"insert into schule.thema (id, teil_nr, teil_von, teil_stamm) values ({th}, null, null, null); "
           f"insert into schule.einheit (id, thema_id, block_id, status, inhalt) values ({e}, {th}, {900 + e}, 'freigegeben', {lit(json.dumps(alt, ensure_ascii=False))}::jsonb);")
    alt_lz = [x['lernziel'] for x in alt['etappen']]
    zeilen = []
    for i, l in enumerate(alt_lz):
        for k, pool in enumerate(('uebung', 'test', 'korrektur')):
            zeilen.append(f"({e * 1000 + i * 10 + k}, {e}, '{pool}', '{l}', true, 2, {k + 1})")
    for n, r in enumerate(P['rows']):
        zeilen.append(f"({e * 1000 + 500 + n}, {e}, {lit(r['p'])}, '{lz}', false, {r['s']}, {r['r']})")
    pg.sql("insert into schule.aufgabe (id, einheit_id, pool, variante_gruppe, freigegeben, stufe, reihenfolge) values " + ',\n'.join(zeilen) + ';')
    return alt, neu, alt_lz


def etappe_nachstellen(pg, key, neu):
    G.use(key); P = G.P
    pg.sql(f"update schule.einheit set inhalt = {lit(json.dumps(neu, ensure_ascii=False))}::jsonb where id = {P['eid']}; "
           f"update schule.aufgabe set freigegeben = true where einheit_id = {P['eid']} and variante_gruppe = '{P['lz']}';")
    soll = G.md5(G.jb(neu))
    return FT.text(pg, f"select md5(inhalt::text) from schule.einheit where id = {P['eid']};") == soll


def kind(pg, kid, gruppe):
    sa, zw = GRUPPEN[gruppe]
    pg.sql(f"insert into schule.lernender (id, ist_test, zeitzone, schulart, zweig) values ({kid}, false, 'Europe/Berlin', {lit(sa)}, {lit(zw)});")


def lesen(pg, kid, e):
    """erster Schreibaufruf von einheit_lesen_intern: lernziele_anlegen (echter Text)"""
    pg.sql(f"select schule.lernziele_anlegen({kid}, {e});")


def stand(pg, kid, e, ohne=None):
    """alles, was zum Kind und zur Einheit gespeichert ist (ohne die Zeilen des Lernziels `ohne`)"""
    w = f" and lernziel <> '{ohne}'" if ohne else ''
    return FT.text(pg, f"select md5(coalesce((select string_agg(k::text, '|' order by k::text) from schule.karte_stand k where lernender_id = {kid} and einheit_id = {e}{w.replace('lernziel', 'k.lernziel')}), '') "
                       f"|| coalesce((select string_agg(s::text, '|' order by s::text) from schule.lernziel_stand s where lernender_id = {kid} and einheit_id = {e}{w.replace('lernziel', 's.lernziel')}), '') "
                       f"|| coalesce((select string_agg(t::text, '|' order by t.id) from schule.testsitzung t where lernender_id = {kid} and einheit_id = {e}), ''));")


def bestanden(pg, sid, kid, e, ohne=None):
    """Nachstellung des Abschlusses: Sitzung abgeschlossen, Zielstände 'nachgewiesen' (außer `ohne`)"""
    w = f" and lernziel <> '{ohne}'" if ohne else ''
    pg.sql(f"update schule.testsitzung set status = 'abgeschlossen', abgeschlossen_am = now() where id = {sid}; "
           f"update schule.lernziel_stand set status = 'nachgewiesen' where lernender_id = {kid} and einheit_id = {e}{w};")


def pflicht_soll(neu, gruppe):
    b = neu['bewertung']; sa = GRUPPEN[gruppe][0]
    for k in (gruppe, sa):
        if isinstance(b.get('pflicht_je_schulart', {}).get(k), list): return b['pflicht_je_schulart'][k]
    return b['lernziele_pflicht']


def lauf(key, fta):
    G.use(key); P = G.P; e, lz = P['eid'], P['lz']
    tag = f"{'FT-A' if fta else 'VTEST-S'} / Einheit {e} ({lz})"
    print(f"\n######## Stand {tag} ########")
    pg = bauen(fta)
    try:
        alt, neu, alt_lz = einheit_anlegen(pg, key)
        gruppen = list(GRUPPEN) if key == 'er' else ['gym_by', 'rs_I']
        n_alt = len(alt_lz)
        test_neu = int(FT.text(pg, f"select id from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and pool = 'test';"))
        test_alle_alt = [int(x) for x in FT.text(pg, f"select string_agg(id::text, ',' order by reihenfolge, id) from schule.aufgabe where einheit_id = {e} and pool = 'test' and variante_gruppe <> '{lz}';").split(',')]
        kids = {}
        # ---- vorher: Kinder anlegen und in ihren Ausgangszustand bringen
        for gi, g in enumerate(gruppen):
            fertig, laufend, erst = 1000 + gi * 10, 1001 + gi * 10, 1002 + gi * 10
            for kid in (fertig, laufend, erst): kind(pg, kid, g)
            kids[g] = (fertig, laufend, erst)
            # (a)(b)(c): Kind hat alle Etappen gelandet und den Flugtest abgeschlossen
            lesen(pg, fertig, e)
            for l in alt_lz: FT.lande(pg, fertig, e, l)
            r = FT.start(pg, fertig, e); assert r['ok'], r
            bestanden(pg, r['sitzung_id'], fertig, e)
            # (e): Kind hat alle Etappen gelandet, der Flugtest läuft
            lesen(pg, laufend, e)
            for l in alt_lz: FT.lande(pg, laufend, e, l)
        lauf_sitz = {}
        for g in gruppen:
            r = FT.start(pg, kids[g][1], e); assert r['ok'] and len(r['aufgaben']) == n_alt, r
            lauf_sitz[g] = (r['sitzung_id'], [a['id'] for a in r['aufgaben']])
        vor_stand = {g: stand(pg, kids[g][0], e) for g in gruppen}
        vor_lauf = {g: FT.text(pg, f"select t::text from schule.testsitzung t where id = {lauf_sitz[g][0]};") for g in gruppen}
        # ---- die Etappe geht live (Nachstellung der Wirkung des ETAPPE-Pakets)
        check(f'{tag}: Nachstellung des Pakets: Inhalt-md5 = Paketwert, {len(P["rows"])} Aufgaben sichtbar', etappe_nachstellen(pg, key, neu)
              and FT.text(pg, f"select count(*) from schule.aufgabe where einheit_id = {e} and variante_gruppe = '{lz}' and freigegeben;") == str(len(P['rows'])))
        for g in gruppen:
            fertig, laufend, erst = kids[g]
            pf = pflicht_soll(neu, g)
            check(f'{tag} [{g}]: Pflicht-Liste der Gruppe enthält {lz} (Annahme der Entscheidung "Pflicht")', lz in pf, pf)
            # (a) Blocktest war abgeschlossen: Lesen legt nur die neue Zeile an, alles Alte bleibt
            n_sitz0 = FT.sitzungen(pg)
            lesen(pg, fertig, e)
            nach_alt = stand(pg, fertig, e, lz)
            check(f'{tag} [{g}] (a): kein Eintrag der alten Ziele, keine Sitzung geändert (Flugtest bleibt abgeschlossen)',
                  nach_alt == vor_stand[g] and FT.sitzungen(pg) == n_sitz0, (nach_alt, vor_stand[g]))
            zeile = FT.text(pg, f"select pflicht::text || ':' || status from schule.lernziel_stand where lernender_id = {fertig} and einheit_id = {e} and lernziel = '{lz}';")
            check(f'{tag} [{g}] (a): neue Etappe steht offen da (pflicht {str(lz in pf).lower()}, status offen)', zeile == f'{str(lz in pf).lower()}:offen', zeile)
            check(f'{tag} [{g}] (a): Blocktest weiter abgeschlossen, Karten der alten Etappen weiter gelandet',
                  FT.text(pg, f"select count(*) from schule.testsitzung where lernender_id = {fertig} and einheit_id = {e} and art = 'blocktest' and status = 'abgeschlossen';") == '1'
                  and FT.text(pg, f"select count(*) from schule.karte_stand where lernender_id = {fertig} and einheit_id = {e} and sitzt;") == str(n_alt))
            # (b) Nachtrag: genau EINER, erst mit der Landung (FT-A) bzw. sofort (VTEST-S)
            n0 = FT.sitzungen(pg)
            if fta:
                b = FT.start(pg, fertig, e, 'bereit')
                check(f'{tag} [{g}] (b): vor der Landung: test_bereit false, Art nachtrag, offen genau [{lz}]', not b['test_bereit'] and b['test_art'] == 'nachtrag' and [x['lernziel'] for x in b['offene_etappen']] == [lz], b)
                r = FT.start(pg, fertig, e)
                check(f'{tag} [{g}] (b): vor der Landung: Start verweigert (etappen_offen), keine Sitzung', r.get('ok') is False and r.get('grund') == 'etappen_offen' and FT.sitzungen(pg) == n0, r)
                FT.lande(pg, fertig, e, lz)
                b = FT.start(pg, fertig, e, 'bereit')
                check(f'{tag} [{g}] (b): nach der Landung: test_bereit true, Art nachtrag, nichts offen, keine Sitzung durch die Auskunft', b['test_bereit'] and b['test_art'] == 'nachtrag' and b['offene_etappen'] == [] and FT.sitzungen(pg) == n0, b)
            r = FT.start(pg, fertig, e)
            check(f'{tag} [{g}] (b): genau EIN neuer Nachtrag mit genau der Test-Aufgabe der neuen Etappe',
                  r.get('ok') is True and [a['id'] for a in r['aufgaben']] == [test_neu] and FT.sitzungen(pg) == n0 + 1
                  and FT.text(pg, f"select count(*) from schule.testsitzung where lernender_id = {fertig} and einheit_id = {e} and status = 'laeuft';") == '1', r)
            r2 = FT.start(pg, fertig, e)
            check(f'{tag} [{g}] (b): erneutes Starten liefert dieselbe Sitzung, keinen zweiten Nachtrag', r2.get('sitzung_id') == r['sitzung_id'] and FT.sitzungen(pg) == n0 + 1, r2)
            # (c) bestanden: kein zweiter Nachtrag
            FT.lande(pg, fertig, e, lz)
            bestanden(pg, r['sitzung_id'], fertig, e)
            n1 = FT.sitzungen(pg)
            check(f'{tag} [{g}] (c): nach Bestehen kein zweiter Nachtrag (Meldung "Blocktest ist schon abgeschlossen", keine neue Sitzung)',
                  fehler(pg, f"select schule.test_starten_intern({fertig}, '{{\"einheit_id\": {e}, \"art\": \"blocktest\"}}');", 'Der Blocktest ist schon abgeschlossen') and FT.sitzungen(pg) == n1)
            if fta:
                b = FT.start(pg, fertig, e, 'bereit')
                check(f'{tag} [{g}] (c): test_bereit false, keine Testart mehr', not b['test_bereit'] and b['test_art'] is None, b)
            # (e) laufender Test wird nicht gestört
            lesen(pg, laufend, e)
            r = FT.start(pg, laufend, e)
            sid, ids = lauf_sitz[g]
            check(f'{tag} [{g}] (e): laufender Test: dieselbe Sitzung, dieselben {n_alt} Aufgaben (ohne die neue), Zeile der Sitzung unverändert, keine zweite Sitzung',
                  r.get('ok') is True and r['sitzung_id'] == sid and [a['id'] for a in r['aufgaben']] == ids and test_neu not in ids
                  and FT.text(pg, f"select t::text from schule.testsitzung t where id = {sid};") == vor_lauf[g]
                  and FT.text(pg, f"select count(*) from schule.testsitzung where lernender_id = {laufend} and einheit_id = {e};") == '1', r)
            if fta:
                b = FT.start(pg, laufend, e, 'bereit')
                check(f'{tag} [{g}] (e): Auskunft meldet den laufenden Test (laeuft true, test_bereit false)', b['laeuft'] and not b['test_bereit'], b)
            # nach dem Abschluss des laufenden Tests: die neue Etappe bleibt offen, danach genau EIN Nachtrag
            bestanden(pg, sid, laufend, e, ohne=lz)
            check(f'{tag} [{g}] (e): nach dem Abschluss steht die neue Etappe weiter offen (Zielstand offen)', FT.text(pg, f"select status from schule.lernziel_stand where lernender_id = {laufend} and einheit_id = {e} and lernziel = '{lz}';") == 'offen')
            n2 = FT.sitzungen(pg)
            if fta:
                r = FT.start(pg, laufend, e)
                check(f'{tag} [{g}] (e): danach vor der Landung kein Nachtrag (etappen_offen)', r.get('grund') == 'etappen_offen' and FT.sitzungen(pg) == n2, r)
                FT.lande(pg, laufend, e, lz)
            r = FT.start(pg, laufend, e)
            check(f'{tag} [{g}] (e): danach genau EIN Nachtrag mit der Test-Aufgabe der neuen Etappe', r.get('ok') is True and [a['id'] for a in r['aufgaben']] == [test_neu] and FT.sitzungen(pg) == n2 + 1, r)
            # (d) Erstflug: Kind hat die Einheit noch nie gesehen
            n3 = FT.sitzungen(pg)
            check(f'{tag} [{g}] (d): Erstflug: vorher keine Zeilen zum Kind', FT.text(pg, f"select (select count(*) from schule.lernziel_stand where lernender_id = {erst}) + (select count(*) from schule.karte_stand where lernender_id = {erst});") == '0')
            if fta:
                r = FT.start(pg, erst, e)
                offen = [x['lernziel'] for x in r.get('offene_etappen', [])]
                check(f'{tag} [{g}] (d): Erstflug ohne Landung: etappen_offen mit allen {n_alt + 1} Etappen einschließlich {lz}, keine Sitzung', r.get('grund') == 'etappen_offen' and sorted(offen) == sorted(alt_lz + [lz]) and FT.sitzungen(pg) == n3, r)
            if not fta: lesen(pg, erst, e)
            for l in alt_lz + [lz]: FT.lande(pg, erst, e, l)
            r = FT.start(pg, erst, e)
            erwartet_ids = test_alle_alt + [test_neu]
            check(f'{tag} [{g}] (d): Erstflug nach den Landungen: ein Flugtest mit den {n_alt + 1} Test-Aufgaben, darunter die der neuen Etappe',
                  r.get('ok') is True and sorted(a['id'] for a in r['aufgaben']) == sorted(erwartet_ids) and FT.sitzungen(pg) == n3 + 1, r)
            check(f'{tag} [{g}] (d): Erstflug: Zielstände für alle Listen-Etappen angelegt, neue Etappe offen, Pflicht wie die Liste der Gruppe',
                  FT.text(pg, f"select count(*) || ':' || count(*) filter (where lernziel = '{lz}' and status = 'offen' and pflicht = {str(lz in pf).lower()}) from schule.lernziel_stand where lernender_id = {erst} and einheit_id = {e};")
                  == f"{len(set(neu['bewertung']['lernziele_pflicht'] + neu['bewertung']['lernziele_vertiefung'] + sum(neu['bewertung'].get('pflicht_je_schulart', {}).values(), [])))}:1")
    finally:
        pg.ende()


def main():
    for key in ('er', 'st'):
        for fta in (False, True):
            lauf(key, fta)
    print(f"\nErgebnis: {N['ok']} OK, {N['bad']} Fehler")
    return 1 if N['bad'] else 0


if __name__ == '__main__':
    sys.exit(main())
