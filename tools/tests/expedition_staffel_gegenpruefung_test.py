"""Gegenprüfung der Expeditions-Staffelung: zusätzliche Nachbautests (nur lokales PostgreSQL 16, NICHTS auf der echten Datenbank).
Baut auf tools/tests/expedition_staffel_test.py auf (gleicher Nachbau, gleiche Hilfen) und ergänzt:
  Teil A  ECHTE schule.misch_buchen / schule.karte_buchen (tools/tests/expedition_staffel/nachbau_misch.sql, md5 wie live) parallel zu Landung und erstem Versuch eines Lerntags
  Teil B  Rücknahme und Zweitlauf: verdeckter Entwurf, Testkonto, sichtbare Wartende, je Regelwert 0, 15, 40; neu angelegte Angebotspaare gegen die erwartete Menge
  Teil C  defekte Regel: Verhalten von Einspielen/Rücknahme, Wiederherstellungsweg; Kosten einer Regelprüfung im Funktionen-Rückweg (Vorschlag, die Pakete bleiben unverändert)
  Teil D  Zeitgrenze: früher Nutzerabbruch, später Nutzerabbruch (> 90 Prozent), echte Zeitgrenze; Restverhalten
Aufruf: python3 -I tools/tests/expedition_staffel_gegenpruefung_test.py [A] [B] [C] [D]   (ohne Angabe: alles). Ende: OK <Zahl> Prüfungen.
Voraussetzung: PostgreSQL läuft (PGHOST/PGPORT, Standard Socket /tmp, Port 5499, Benutzer postgres)."""
import hashlib
import json
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import expedition_staffel_test as T  # noqa: E402
from expedition_staffel_test import psql, sc, ok, gleich, q, fp, paket, paket_datei, lies, meldung, szenario, setze_n, stand, sichtbar_ids, anzahl_angebote, bg, lauf, PsqlFehler  # noqa: E402

E = T.E
NB = T.NB
BERICHT = []   # Zeilen für den Bericht (Beobachtungen, keine Prüfungen)


def merke(zeile):
    BERICHT.append(zeile)
    print('  ·', zeile, flush=True)


def vorlage():
    T.vorlage_bauen()
    psql('ex_vorlage', NB / 'nachbau_misch.sql', datei=True)
    # Übungsaufgaben (je Lernziel zwei) für die echten Buchungsfunktionen
    s = ["set session_replication_role = replica;"]
    for i, lz in enumerate(('ls_a', 'ls_b', 'ls_c', 'ls_d')):
        for j in (1, 2):
            s.append("insert into schule.aufgabe (id, einheit_id, thema_id, variante_gruppe, pool, freigegeben) values (%d, 1, 15, '%s', 'uebung', true);" % (7001 + i * 10 + j - 1, lz))
    s.append("set session_replication_role = origin;")
    psql('ex_vorlage', '\n'.join(s))
    for n, soll in (('karte_buchen', '090da56fe3d62ca19dfee8716dd552ef'), ('misch_buchen', '33eb35bc85eb97cdc4615b0a4a7ce78e')):
        gleich(sc('ex_vorlage', "select md5(prosrc) from pg_proc where proname = '%s'" % n), soll, 'echter Text von %s (md5 wie live am 13.12.2026)' % n)


AUF = {'ls_a': (7001, 7002), 'ls_b': (7011, 7012), 'ls_c': (7021, 7022), 'ls_d': (7031, 7032)}


def buchen(k, lz, i, richtig='true'):
    return "select schule.karte_buchen(%d, %d, %s, 0::smallint, now())" % (k, AUF[lz][i], richtig)


def kind_vorbereiten(d, k, n=1):
    """Kind k: ls_a, ls_b gelandet (Expedition 101 sichtbar, 102/103 wartend), eine Antwort für ls_c schon gebucht (die zweite landet), n Lerntage Abstand, 2 Tage vergangen."""
    psql(d, "select t.lerne(%d); select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b'); %s" % (k, k, k, buchen(k, 'ls_c', 0)))
    setze_n(d, n)
    psql(d, "select t.tage(2); insert into schule.misch_ausgabe (lernender_id, aufgabe_id, einheit_id, lernziel) values (%d, %d, 1, 'ls_a')" % (k, AUF['ls_a'][0]))


def tor(d, sqls, halte=1.0):
    """Startschuss: alle Arbeiter warten an einer Sperre und laufen gemeinsam los. Rückgabe: Liste (Rückgabewert, stderr, Dauer in s)."""
    g = bg(d, "select pg_advisory_lock(777); select pg_sleep(%s)" % halte); time.sleep(0.35)
    erg = [None] * len(sqls)

    def arbeit(i, s):
        zeit = "select extract(epoch from clock_timestamp()); "
        p = subprocess.run(T.PSQL + ['-d', d, '-c', "select pg_advisory_lock_shared(777); select pg_advisory_unlock_shared(777); " + zeit + s.rstrip().rstrip(';') + "; " + zeit.rstrip('; ')], capture_output=True, text=True, env=T.ENV)
        zs = [float(x) for x in p.stdout.split() if re.fullmatch(r'\d{9,}\.\d+', x)]
        erg[i] = (p.returncode, p.stderr, (zs[-1] - zs[0]) if len(zs) >= 2 else 99.0)
    th = [threading.Thread(target=arbeit, args=(i, s)) for i, s in enumerate(sqls)]
    for t in th: t.start()
    for t in th: t.join()
    g.wait()
    return erg


# ======================================================================================================= Teil A
def teil_a():
    print('Teil A: echte misch_buchen/karte_buchen parallel zu Landung und erstem Versuch', flush=True)
    vor = db_race()
    kinder = [11, 12, 13, 14, 15, 16, 17, 18, 19]
    # A1: Landung (karte_buchen) + Mischkarte (misch_buchen, hält die Zeilensperre von ls_a) + erster Versuch des Lerntags + Antwort, gleichzeitig; mehrere Läufe
    for lauf_nr, k in enumerate(kinder):
        d = T.db('gp_race', vor)
        kind_vorbereiten(d, k)
        gleich(sichtbar_ids(d, k), [101], 'Ausgang: eine Expedition')
        r0 = int(sc(d, "select richtig from schule.karte_stand where lernender_id = %d and lernziel = 'ls_b'" % k))
        X = "begin; select schule.misch_buchen(%d, %d, true, 0::smallint, now()); select pg_sleep(0.8); commit;" % (k, AUF['ls_a'][0])
        Y = buchen(k, 'ls_c', 1)
        Z = "begin; insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, %d, now()); %s; commit;" % (k, AUF['ls_b'][0], buchen(k, 'ls_b', 0))
        e = tor(d, [X, Y, Z])
        ok(all(x[0] == 0 for x in e), ('A1 Lauf %d: kein Fehler/Deadlock' % lauf_nr, [x[1][-200:] for x in e]))
        ok(e[1][2] < 0.6 and e[2][2] < 0.6, ('A1: Landung und erster Versuch warten nicht auf die Zeilensperre der Mischkarte (ls_a)', e[1][2], e[2][2]))
        gleich(sc(d, "select (misch_ok_am is not null) || ':' || richtig from schule.karte_stand where lernender_id = %d and lernziel = 'ls_a'" % k), 'true:1', 'A1: Antwort der Mischkarte erhalten')
        gleich(int(sc(d, "select richtig from schule.karte_stand where lernender_id = %d and lernziel = 'ls_b'" % k)), r0 + 1, 'A1: Antwort im ersten Versuch erhalten (ls_b)')
        gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = %d" % k)), 1, 'A1: Versuch gespeichert')
        gleich(sc(d, "select sitzt || ':' || eigene_loesungen from schule.karte_stand where lernender_id = %d and lernziel = 'ls_c'" % k), 'true:2', 'A1: Landung gebucht')
        gleich(sc(d, "select (eingeloest_am is not null) from schule.misch_ausgabe where lernender_id = %d" % k), 't', 'A1: Mischausgabe eingelöst')
        gleich(anzahl_angebote(d, k), 2, 'A1: genau ein neues Angebot (kein Doppelangebot) nach Landung + erstem Versuch')
        gleich(sorted(sichtbar_ids(d, k)), [101, 102], 'A1: das neue ist die am längsten bereite mit kleinster Nr.')
        gleich(int(sc(d, "select count(*) from schule.lerntag where lernender_id = %d and datum = current_date" % k)), 1)
    merke('A1: %d Läufe (Landung per karte_buchen, Mischkarte per misch_buchen mit Zeilensperre 0,8 s, erster Versuch + Antwort) – jeweils exakt ein neues Angebot, alle Antworten erhalten, keine Wartezeit, kein Deadlock' % len(kinder))
    # A2: Landung über misch_buchen selbst (Rückfall -> karte_buchen) parallel zum ersten Versuch
    for k in (11, 12, 13):
        d = T.db('gp_race', vor)
        kind_vorbereiten(d, k)
        X = "begin; select schule.misch_buchen(%d, %d, true, 0::smallint, now()); select pg_sleep(0.8); commit;" % (k, AUF['ls_c'][1])   # keine offene Ausgabe -> Rückfall: normale Buchung = Landung
        Z = "begin; insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, %d, now()); %s; commit;" % (k, AUF['ls_b'][0], buchen(k, 'ls_b', 0))
        e = tor(d, [X, Z])
        ok(all(x[0] == 0 for x in e), ('A2 Fehler', [x[1][-200:] for x in e])); ok(e[1][2] < 0.6, ('A2: erster Versuch wartet nicht auf die Landung in der offenen Transaktion', e[1][2]))
        gleich(sc(d, "select sitzt from schule.karte_stand where lernender_id = %d and lernziel = 'ls_c'" % k), 't', 'A2: Landung über misch_buchen (Rückfall)')
        gleich(anzahl_angebote(d, k), 2, 'A2: genau ein neues Angebot'); gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = %d" % k)), 1, 'A2: Antwort erhalten')
    merke('A2: Landung über misch_buchen (Rückfall in karte_buchen, Sperre der Staffel bis zum Ende der Transaktion gehalten) parallel zum ersten Versuch: genau ein Angebot, keine Wartezeit')
    # A3: ausgelassener Anstoß wird nachgeholt (ein anderer Anstoß hält die Sperre des Kindes): Landung per karte_buchen und erster Versuch werden übersprungen, Antworten bleiben
    for k in (11, 12):
        d = T.db('gp_race', vor)
        kind_vorbereiten(d, k)
        halter = bg(d, "begin; select pg_advisory_xact_lock(hashtext('schule.expedition_staffel'), %d); select pg_sleep(2.5); commit;" % k); time.sleep(0.6)
        e = tor(d, [buchen(k, 'ls_c', 1), "begin; insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, %d, now()); %s; commit;" % (k, AUF['ls_b'][0], buchen(k, 'ls_b', 0))], halte=0.4)
        halter.wait()
        ok(all(x[0] == 0 for x in e) and max(x[2] for x in e) < 1.5, ('A3: nichts blockiert', [(x[0], x[2]) for x in e]))
        gleich(anzahl_angebote(d, k), 1, 'A3: beide Anstöße ausgelassen (nichts vergeben)')
        gleich(sc(d, "select sitzt from schule.karte_stand where lernender_id = %d and lernziel = 'ls_c'" % k), 't', 'A3: Landung trotzdem gebucht')
        gleich(int(sc(d, "select count(*) from schule.versuch where lernender_id = %d" % k)), 1, 'A3: Antwort trotzdem gespeichert')
        # nächster Anstoß 1: nächste Landung (ls_d, über karte_buchen)
        if k == 11:
            psql(d, buchen(k, 'ls_d', 0) + '; ' + buchen(k, 'ls_d', 1))
            gleich(anzahl_angebote(d, k), 2, 'A3: die nächste Landung holt nach (genau eines)'); gleich(sorted(sichtbar_ids(d, k)), [101, 102])
        else:   # nächster Anstoß 2: erster Versuch des nächsten Lerntags
            psql(d, 'select t.tage(1)'); psql(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, %d, now())" % (k, AUF['ls_b'][0]))
            gleich(anzahl_angebote(d, k), 2, 'A3: der erste Versuch des nächsten Lerntags holt nach (genau eines)')
    merke('A3: ausgelassene Anstöße (Sperre des Kindes belegt): Antwort und Landung bleiben, nichts vergeben; nächste Landung bzw. erster Versuch des nächsten Lerntags holt genau ein Angebot nach')
    # A4: dieselbe Zeile: Landung (karte_buchen auf ls_a) wartet auf die Zeilensperre der Mischkarte (wie live), die Staffel selbst wartet nicht; kein Deadlock
    k = 13
    d = T.db('gp_race', vor); kind_vorbereiten(d, k)
    X = "begin; select schule.misch_buchen(%d, %d, true, 0::smallint, now()); select pg_sleep(1.0); commit;" % (k, AUF['ls_a'][0])
    Y = buchen(k, 'ls_a', 1)
    Z = "begin; insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, %d, now()); %s; commit;" % (k, AUF['ls_b'][0], buchen(k, 'ls_b', 0))
    e = tor(d, [X, Y, Z], halte=0.4)
    ok(all(x[0] == 0 for x in e), ('A4 Fehler', [x[1][-200:] for x in e])); ok(e[2][2] < 0.6, ('A4: erster Versuch wartet nicht', e[2][2]))
    merke('A4: Buchung auf DIESELBE Zeile wartet %.2f s auf die Zeilensperre der Mischkarte (bestehendes Verhalten), erster Versuch %.2f s; kein Deadlock' % (e[1][2], e[2][2]))
    gleich(int(sc(d, "select richtig from schule.karte_stand where lernender_id = %d and lernziel = 'ls_a'" % k)), 2, 'A4: beide Antworten auf ls_a erhalten')
    # A5: Zeitanker bei Landung und Lerntag gleich: Landung + erster Versuch im selben Fenster -> höchstens eines (Wiederholung mit Startschuss, 6 Läufe, N = 1)
    erg = []
    for k in (11, 12, 13, 14, 15, 16):
        d = T.db('gp_race', vor); kind_vorbereiten(d, k)
        e = tor(d, [buchen(k, 'ls_c', 1), "insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, %d, now())" % (k, AUF['ls_b'][0])], halte=0.3)
        ok(all(x[0] == 0 for x in e)); erg.append(anzahl_angebote(d, k))
    ok(all(n == 2 for n in erg), ('A5', erg)); merke('A5: Landung + erster Versuch gleichzeitig, 6 Läufe: immer genau ein neues Angebot (%s)' % erg)


def db_race():
    return 'gp_race_vor'


def race_vorlage_bauen():
    d = szenario('gp_race_vor')   # Pakete eingespielt (Regel + Funktionen)
    return d


# ======================================================================================================= Teil B
def liste(d, l):
    return sorted(int(e['id']) for e in json.loads(sc(d, 'select schule.expeditionen_kind(%d)::text' % l)))


def wartende(d, l):
    return sorted(int(x) for x in sc(d, 'select id from schule.expedition_wartend(%d)' % l).split())


def paare(d):
    return set(sc(d, "select lernender_id || ':' || expedition_id from schule.expedition_angebot").split())


def erwartet_alt(d):
    """Unabhängige Erwartung für 'neu angelegte Angebotspaare' (im Zustand mit ALTEN Funktionen): sichtbare Paare, die die alte Funktion 'angeboten' nennt und die noch keine Zeile haben."""
    s = sc(d, "select coalesce(string_agg(l.id || ':' || x.id, ' ' order by l.id, x.id), '') from schule.lernender l cross join schule.expedition x "
              "where schule.expedition_sichtbar(l.id, x) and schule.expedition_zustand(l.id, x) = 'angeboten' "
              "and not exists (select 1 from schule.expedition_angebot a where a.lernender_id = l.id and a.expedition_id = x.id)")
    return set(s.split())


def alle_kinder(d):
    return [int(x) for x in sc(d, 'select id from schule.lernender order by id').split()]


def teil_b():
    print('Teil B: Rücknahme und Zweitlauf (verdeckt / Testkonto / Wartende) × Regelwert 0, 15, 40', flush=True)
    for n, ohne, (art, kid) in [(n, o, a) for n in (0, 15, 40) for o in (False, True) for a in (('verdeckt', 11), ('testkonto', 18), ('wartende', 12))]:
        if True:
            tag = '%s/N=%d/%s' % (art, n, 'Bestand ohne Zeilen' if ohne else 'Zeilen vorhanden')
            d = szenario('gp_b', mit_pakete=False)
            if art in ('verdeckt', 'testkonto'):
                psql(d, T.ENTWURF)   # Entwurf 106 (Voraussetzungen ls_a + ls_b), Konto 18 ist Testkonto
            else:
                psql(d, "update schule.expedition set status = 'entwurf' where id = 102")
            psql(d, "select t.lerne(%d); select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b')" % (kid, kid, kid))
            if ohne:   # Bestand wie nach einem Import: sichtbare Expeditionen ohne Angebotszeile (Rückfüllung wird gebraucht)
                psql(d, "set session_replication_role = replica; delete from schule.expedition_angebot where lernender_id = %d" % kid)
            vorher_alt = {l: liste(d, l) for l in alle_kinder(d)}
            paare0 = paare(d); soll1 = erwartet_alt(d)
            paket(d, 'regel'); setze_n(d, n)
            paket(d, 'funktionen')
            neu1 = paare(d) - paare0
            gleich(neu1, soll1, '%s: neu angelegte Angebotspaare = erwartete Menge (Einspielen)' % tag)
            ok(paare0 <= paare(d), '%s: keine Angebotszeile verschwunden' % tag)
            if art == 'verdeckt':
                ok(not ohne or len(neu1) >= 3, '%s: Rückfüllung hat etwas anzulegen (%s)' % (tag, sorted(neu1)))
                ok('11:106' not in paare(d) and '11:106' not in soll1, '%s: für den verdeckten Entwurf keine Zeile beim normalen Konto' % tag)
                gleich(liste(d, 11), vorher_alt[11], '%s: Sichtbarkeit des normalen Kontos unverändert (Entwurf bleibt verdeckt)' % tag)
            if art == 'testkonto':
                ok('18:106' in paare(d), '%s: Testkonto hat für den sichtbaren Entwurf eine Zeile' % tag)
                if ohne: gleich(('18:106' in neu1, '18:106' in soll1), (True, True), '%s: Rückfüllung legt sie neu an' % tag)
                ok(all(not p.startswith('11:106') for p in neu1), '%s: normales Konto nicht' % tag)
            ok(all(p.split(':')[0] in [str(x) for x in alle_kinder(d)] for p in neu1))
            # nur sichtbare Paare
            gleich(sc(d, "select count(*) from schule.expedition_angebot a join schule.expedition x on x.id = a.expedition_id where a.angeboten_am >= now() - interval '1 minute' and not schule.expedition_sichtbar(a.lernender_id, x)"), '0', '%s: keine Zeile für unsichtbare Paare' % tag)
            if art == 'wartende':
                psql(d, "select t.lande(12, 'ls_c')")   # 104 wird bereit (bei N > 0 wartet sie, bei 0 wird sie vergeben)
                psql(d, "update schule.expedition set status = 'freigegeben' where id = 102")   # Statusfreigabe: vergibt nichts, wartet als bald
                ok(len(wartende(d, 12)) >= 1 and 102 in wartende(d, 12), '%s: Wartende vorhanden (%s)' % (tag, wartende(d, 12)))
            vor_l = {l: liste(d, l) for l in alle_kinder(d)}; wart = {l: wartende(d, l) for l in alle_kinder(d)}; p1 = paare(d)
            f_c = fp(d, ())
            # Probe ändert nichts
            paket(d, 'funktionen', 'probe', ok_fehler='PROBELAUF bestanden – alles zurückgerollt'); gleich(fp(d, ()), f_c, '%s: Probe der Rücknahme-Gegenseite ändert nichts' % tag)
            # Rücknahme
            paket(d, 'funktionen', 'ruecknahme')
            gleich(paare(d), p1, '%s: Rücknahme lässt alle Angebotszeilen unverändert (keine neuen, keine gelöschten)' % tag)
            for l in alle_kinder(d):
                gleich(liste(d, l), sorted(set(vor_l[l]) | set(wart[l])), '%s: Kind %d nach der Rücknahme: bisher Sichtbares plus bisher Wartende (alte Funktion zeigt Wartende als angeboten)' % (tag, l))
            if art == 'wartende':
                ok(wart[12] and set(wart[12]) <= set(liste(d, 12)), '%s: Wartende sind nach der Rücknahme sichtbar' % tag)
            if art == 'verdeckt':
                gleich(liste(d, 11), vor_l[11], '%s: verdeckter Entwurf bleibt nach der Rücknahme verdeckt' % tag)
            gleich(sc(d, "select md5(prosrc) from pg_proc where proname = 'expedition_zustand'"), E.ALT_MD5['expedition_zustand'])
            gleich(meldung(d, 'funktionen', 'ruecknahme').count('schon zurückgenommen'), 1, '%s: Zweitlauf der Rücknahme meldet "schon zurückgenommen"' % tag)
            gleich(paare(d), p1, '%s: Zweitlauf ändert keine Angebotszeile' % tag)
            # Zweitlauf des Einspielens: neue Paare = erwartete Menge im Rücknahme-Zustand
            soll2 = erwartet_alt(d)
            if art == 'wartende':
                ok(len(soll2) >= 1, '%s: Zweitlauf-Einspielen hat etwas zu tun (%s)' % (tag, sorted(soll2)))
            paket(d, 'funktionen')
            neu2 = paare(d) - p1
            gleich(neu2, soll2, '%s: Zweitlauf-Einspielen legt genau die erwartete Menge an (%s)' % (tag, sorted(neu2)))
            gleich(neu2, set('%d:%d' % (l, x) for l in alle_kinder(d) for x in wart[l]), '%s: konkrete Paare = bisher Wartende (Zweitlauf macht sie zu Angeboten)' % tag)
            for l in alle_kinder(d):
                gleich(liste(d, l), sorted(set(vor_l[l]) | set(wart[l])), '%s: Kind %d nach Zweitlauf: Wartende sind jetzt Angebote (blieben sichtbar)' % (tag, l))
            gleich(sc(d, "select schule.wd_regel('expedition_abstand_lerntage', 99)"), str(n), '%s: Regelwert unverändert' % tag)
            # und noch einmal zurück: Regel-Rücknahme geht
            paket(d, 'funktionen', 'ruecknahme'); paket(d, 'regel', 'ruecknahme')
    merke('B: 18 Fälle (verdeckt/Testkonto/Wartende × 0#15#40 × Bestand mit/ohne Angebotszeilen): Einspielen, Probe, Rücknahme, Zweitlauf, Wiedereinspielen; neu angelegte Paare jeweils gleich der unabhängig berechneten Menge')


# ======================================================================================================= Teil C
DEFEKTE = [
    ('Textwert "x"', "update schule.regel set wert = '\"x\"' where schluessel = 'expedition_abstand_lerntage'"),
    ('Textwert "7" (castbar)', "update schule.regel set wert = '\"7\"' where schluessel = 'expedition_abstand_lerntage'"),
    ('JSON-null', "update schule.regel set wert = 'null' where schluessel = 'expedition_abstand_lerntage'"),
    ('Wert 99 (außerhalb)', "update schule.regel set wert = '99' where schluessel = 'expedition_abstand_lerntage'"),
    ('Wert -1', "update schule.regel set wert = '-1' where schluessel = 'expedition_abstand_lerntage'"),
    ('Wert 2.5', "update schule.regel set wert = '2.5' where schluessel = 'expedition_abstand_lerntage'"),
    ('Regelzeile fehlt', "delete from schule.regel where schluessel = 'expedition_abstand_lerntage'"),
    ('Katalog: max geändert', "update schule.regel_katalog set max = '99'::jsonb where schluessel = 'expedition_abstand_lerntage'"),
]


def lauf_datei(d, name, modus, text=None, opts=None):
    tmp = Path('/tmp/gp_%s_%s.sql' % (name, modus))
    tmp.write_text(text if text is not None else lies(name, modus), encoding='utf-8')
    env = dict(T.ENV, PGOPTIONS='-c client_min_messages=notice' + (opts or ''))
    p = subprocess.run(T.PSQL + ['-d', d, '-f', str(tmp)], capture_output=True, text=True, env=env)
    return p


def kurz(p):
    t = (p.stderr or '').strip().replace('\n', ' ')
    m = re.search(r'(EX-STAFFEL[-A-Z]*[: ] ?(?:ABBRUCH|PROBELAUF)[^\n]{0,200}|ERROR:[^\n]{0,160}|invalid input syntax[^\n]{0,80})', t)
    return ('rc=%d ' % p.returncode) + (m.group(1)[:200] if m else t[:160])


def regelpruefung_nachruesten(text):
    """VORSCHLAG (nicht Teil der Pakete): die Regelprüfung des Hinwegs auch im Rückweg, nur im Zustand C (im Zustand A fehlt die Regel nach der Regel-Rücknahme legitim)."""
    pre = E.PRE.replace('@@N@@', 'EX-STAFFEL-F-RUECKNAHME').replace('  if not exists (', "  if v_z = 'C' and not exists (", 1)
    anker = '  v_rows0 := array(select x::text from schule.expedition_angebot x'
    assert text.count(anker) == 1
    return text.replace(anker, pre + anker)


def regelpruefung_schmal(text):
    """VORSCHLAG 2 (nicht Teil der Pakete): nur die Lesbarkeit der Regel im Zustand C prüfen (genau die Bedingung, unter der der erste Fingerabdruck ohnehin mit einem rohen Typfehler scheitert);
    alle Fälle, in denen die Rücknahme heute klaglos durchläuft, bleiben möglich."""
    pre = ("  if v_z = 'C' then begin perform schule.wd_regel('expedition_abstand_lerntage', 15); exception when others then\n"
           "    raise exception 'EX-STAFFEL-F-RUECKNAHME ABBRUCH – nichts geändert: Wert der Regel expedition_abstand_lerntage nicht lesbar (%): erst auf eine Zahl 0 bis 40 setzen (update schule.regel), dann erneut ausführen', sqlerrm; end; end if;\n")
    anker = '  v_rows0 := array(select x::text from schule.expedition_angebot x'
    assert text.count(anker) == 1
    return text.replace(anker, pre + anker)


def teil_c():
    print('Teil C: defekte Regel', flush=True)
    rk = lies('funktionen', 'ruecknahme'); ein = lies('funktionen', 'einspielen'); pr = lies('funktionen', 'probe')
    # C0: Beleg für den Befund "im Rückweg fehlt die Regelprüfung vor dem ersten Fingerabdruck"
    ok('@@PRE@@' not in rk and "Die Regel expedition_abstand_lerntage fehlt oder ist ungültig" not in rk, 'Rücknahme-Paket enthält keine Regelprüfung (Text)')
    ok("Die Regel expedition_abstand_lerntage fehlt oder ist ungültig" in ein and ein.count("Die Regel expedition_abstand_lerntage fehlt oder ist ungültig") == 1, 'Einspielen/Probe enthalten sie genau einmal')
    ok(rk.index('execute v_q into a0') > 0 and 'jsonb_typeof(x.wert)' not in rk[:rk.index('execute v_q into a0')], 'Rückweg: vor dem ersten Fingerabdruck keine Regelprüfung')
    # C1: Verhalten je Defekt bei Rücknahme der Funktionen (Zustand C)
    tab = []
    for was, mut in DEFEKTE:
        d = szenario('gp_c')
        psql(d, mut); f = fp(d, ())
        p = lauf_datei(d, 'funktionen', 'ruecknahme')
        zeile = {'defekt': was, 'ruecknahme': kurz(p)}
        if p.returncode != 0 and f is not None:
            gleich(fp(d, ()), f, 'Abbruch ändert nichts (%s)' % was)
        if p.returncode != 0:   # Wiederherstellung: Wert auf 15 zurücksetzen bzw. Zeile/Katalog wiederherstellen, dann Rücknahme
            psql(d, "insert into schule.regel (schluessel, wert) values ('expedition_abstand_lerntage', '15') on conflict (schluessel) do update set wert = '15'")
            psql(d, "update schule.regel_katalog set max = '40'::jsonb where schluessel = 'expedition_abstand_lerntage'")
            p2 = lauf_datei(d, 'funktionen', 'ruecknahme'); zeile['nach_reparatur'] = kurz(p2)
            ok(p2.returncode == 0, ('Wiederherstellung: Wert/Katalog reparieren, dann geht die Rücknahme', was, kurz(p2)))
            if was == 'Textwert "x"':   # Text wieder gültig: gilt der Wiederherstellungsweg für den Hinweg ebenso (Einspielen)?
                p3 = lauf_datei(d, 'funktionen', 'einspielen'); ok(p3.returncode == 0, ('Einspielen nach Reparatur', kurz(p3)))
        else:
            # Rücknahme ging trotz defekter Regel: wie sieht die Regel-Rücknahme aus?
            pr_ = lauf_datei(d, 'regel', 'ruecknahme'); zeile['regel_ruecknahme'] = kurz(pr_)
            if pr_.returncode != 0:
                psql(d, "insert into schule.regel (schluessel, wert) values ('expedition_abstand_lerntage', '15') on conflict (schluessel) do update set wert = '15'")
                psql(d, "update schule.regel_katalog set max = '40'::jsonb where schluessel = 'expedition_abstand_lerntage'")
                pr2 = lauf_datei(d, 'regel', 'ruecknahme'); zeile['regel_ruecknahme_nach_reparatur'] = kurz(pr2)
        tab.append(zeile)
    for z in tab:
        merke('C1 %s' % json.dumps(z, ensure_ascii=False))
    # C2: Hinweg (Einspielen/Probe) bei defekter Regel: erwartet Abbruch mit klarer Meldung in A und C (bestehender Test deckt es ab; hier Gegenprobe mit Text/JSON-null)
    for was, mut in DEFEKTE[:3] + DEFEKTE[6:7]:
        d = szenario('gp_c2', mit_pakete=False); paket(d, 'regel'); psql(d, mut)
        p = lauf_datei(d, 'funktionen', 'einspielen'); ok(p.returncode != 0 and 'fehlt oder ist ungültig' in p.stderr, ('Hinweg bricht klar ab', was, kurz(p)))
    # C3: Kosten des Nachrüstens (Vorschlag): Paketgröße
    neu = regelpruefung_nachruesten(rk); b0, b1 = len(rk.encode()), len(neu.encode())
    merke('C3 Paketgröße Rücknahme: %d Bytes, mit nachgerüsteter Regelprüfung (nur Zustand C): %d Bytes (+%d), Grenze 20000; Einspielen unverändert %d Bytes' % (b0, b1, b1 - b0, len(ein.encode())))
    ok(b1 < 20000, 'mit Nachrüstung unter 20 000 Bytes')
    # Verhalten der nachgerüsteten Fassung je Defekt (Zustand C), und Zweitlauf nach Regel-Rücknahme (Zustand A, Regel fehlt legitim)
    for was, mut in DEFEKTE:
        d = szenario('gp_c3'); psql(d, mut); f = fp(d, ())
        p = lauf_datei(d, 'funktionen', 'ruecknahme', text=neu)
        merke('C3 nachgerüstet bei %s: %s' % (was, kurz(p)))
        if p.returncode != 0 and f is not None: gleich(fp(d, ()), f, 'nachgerüstet: Abbruch ändert nichts (%s)' % was)
    schmal = regelpruefung_schmal(rk); b2 = len(schmal.encode())
    merke('C4 Paketgröße Rücknahme mit schmaler Prüfung (nur "Wert lesbar", Zustand C): %d Bytes (+%d)' % (b2, b2 - b0)); ok(b2 < 20000)
    for was, mut in DEFEKTE + [('JSON true', "update schule.regel set wert = 'true' where schluessel = 'expedition_abstand_lerntage'"), ('Wert 1e10', "update schule.regel set wert = '10000000000' where schluessel = 'expedition_abstand_lerntage'")]:
        d = szenario('gp_c4'); psql(d, mut); f = fp(d, ())
        p = lauf_datei(d, 'funktionen', 'ruecknahme', text=schmal); pass
        merke('C4 schmal bei %s: %s' % (was, kurz(p)))
        if p.returncode != 0:
            gleich(fp(d, ()), f, 'schmal: Abbruch ändert nichts (%s)' % was); ok('nicht lesbar' in p.stderr, ('klare Meldung', was))
            psql(d, "update schule.regel set wert = '15' where schluessel = 'expedition_abstand_lerntage'"); p2 = lauf_datei(d, 'funktionen', 'ruecknahme', text=schmal); ok(p2.returncode == 0, ('schmal: nach Reparatur geht die Rücknahme', was, kurz(p2)))
        else:
            ok(was in ('Textwert "7" (castbar)', 'JSON-null', 'Wert 99 (außerhalb)', 'Wert -1', 'Regelzeile fehlt', 'Katalog: max geändert'), ('schmal blockiert nur, wo das Original roh scheitert', was))
    d = szenario('gp_c3'); lauf_datei(d, 'funktionen', 'ruecknahme', text=neu); paket(d, 'regel', 'ruecknahme')
    p = lauf_datei(d, 'funktionen', 'ruecknahme', text=neu); ok(p.returncode == 0 and 'schon zurückgenommen' in p.stderr, ('Zustand A ohne Regel: nachgerüstete Fassung bleibt idempotent', kurz(p)))
    p = lauf_datei(d, 'funktionen', 'ruecknahme'); ok(p.returncode == 0 and 'schon zurückgenommen' in p.stderr, 'Zustand A ohne Regel: bestehendes Paket idempotent')


# ======================================================================================================= Teil D
LANGSAM = "create function public.langsam() returns trigger language plpgsql as $$ begin perform pg_sleep(%s); return new; end $$; create trigger langsam before insert on schule.expedition_angebot for each row execute function public.langsam()"
REST = "create function public.rest() returns trigger language plpgsql as $$ begin perform pg_sleep(%s); return new; end $$; create trigger zzz_rest after insert on schule.versuch for each row execute function public.rest()"


def zeit_db(name, k, langsam, rest=None):
    d = szenario(name)
    psql(d, "select t.lerne(%d); select t.lande(%d, 'ls_a'); select t.lande(%d, 'ls_b')" % (k, k, k)); setze_n(d, 1); psql(d, 'select t.tage(2)')
    psql(d, LANGSAM % langsam)
    if rest: psql(d, REST % rest)
    return d


def abbrechen(d, nach, muster="insert into schule.versuch (lernender_id%"):
    time.sleep(nach)
    psql(d, "select pg_cancel_backend(pid) from pg_stat_activity where datname = '%s' and query like '%s' and pid <> pg_backend_pid()" % (d, muster))


def teil_d():
    print('Teil D: Zeitgrenze und Abbruch', flush=True)
    K = 17
    W = "insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, 9001, now())" % K
    env = dict(T.ENV, PGOPTIONS='-c client_min_messages=warning')

    def lauf_abbruch(d, grenze, nach):
        t0 = time.time(); p = subprocess.Popen(T.PSQL + ['-d', d, '-c', W], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=dict(env, PGOPTIONS=env['PGOPTIONS'] + ' -c statement_timeout=' + grenze.replace('ms', '').replace('10s', '10000')))
        abbrechen(d, nach); o, e = p.communicate(); return p.returncode, e, time.time() - t0

    def zustand(d):
        return (int(sc(d, 'select count(*) from schule.versuch where lernender_id = %d' % K)), anzahl_angebote(d, K), int(sc(d, "select count(*) from schule.lerntag where lernender_id = %d and datum = current_date" % K)))
    # D1 früher Nutzerabbruch (nach 0,8 s bei Grenze 10 s = 8 Prozent): läuft durch, alles zurückgerollt
    d = zeit_db('gp_d1', K, 3)
    rc, err, dauer = lauf_abbruch(d, '10s', 0.8)
    ok(rc != 0 and 'user request' in err and 'Zeitgrenze erreicht' not in err, ('D1 früher Abbruch wird nicht verschluckt', rc, err[-200:])); gleich(zustand(d), (0, 1, 0), 'D1: alles zurückgerollt')
    merke('D1 früher Nutzerabbruch (8 %% der Grenze): Abbruch läuft durch (57014 user request), Antwort+Lerntag+Angebot zurückgerollt, Dauer %.1f s' % dauer)
    # D2 später Nutzerabbruch bei 95 Prozent der Grenze (Grenze 3 s, Abbruch bei 2,85 s), danach KURZER Rest: Abbruch wird als Zeitgrenze behandelt, Anweisung läuft zu Ende
    d = zeit_db('gp_d2', K, 6, rest=0.05)
    rc, err, dauer = lauf_abbruch(d, '3000ms', 2.85)
    merke('D2 später Nutzerabbruch (95 %% der Grenze), kurzer Rest: rc=%d, Dauer %.1f s, Warnung "Zeitgrenze erreicht": %s, Zustand (Versuch, Angebote, Lerntag heute) = %s' % (rc, dauer, 'Zeitgrenze erreicht' in err, zustand(d)))
    ok('Zeitgrenze erreicht' in err and rc == 0, ('D2: später Nutzerabbruch wird wie Zeitgrenze behandelt (Warnung, Antwort bleibt)', rc, err[-200:])); gleich(zustand(d), (1, 1, 1), 'D2: Antwort und Lerntag bleiben, kein Angebot (nächster Anstoß holt nach)')
    psql(d, "drop trigger langsam on schule.expedition_angebot"); psql(d, 'select t.tage(1)'); psql(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, 9001, now())" % K)
    ok(anzahl_angebote(d, K) >= 2, 'D2: nachgeholt beim nächsten Anstoß (%d Angebote)' % anzahl_angebote(d, K))
    # D3 später Nutzerabbruch, danach LANGER Rest: die noch laufende Zeitgrenze der Anweisung greift im Rest -> alles zurückgerollt (echte Zeitgrenze)
    d = zeit_db('gp_d3', K, 6, rest=2.0)
    rc, err, dauer = lauf_abbruch(d, '3000ms', 2.85)
    merke('D3 später Nutzerabbruch (95 %%) + langer Rest (2 s): rc=%d, Dauer %.1f s, Meldung: %s, Zustand = %s' % (rc, dauer, err.strip().replace('\n', ' ')[-110:], zustand(d)))
    ok(rc != 0 and 'statement timeout' in err, ('D3: der Rest läuft in die Zeitgrenze, alles zurückgerollt', rc, err[-200:])); gleich(zustand(d), (0, 1, 0))
    # D4 echte Zeitgrenze im Nachziehen (Grenze 400 ms, Angebot-Trigger 1,5 s), kurzer Rest und langer Rest
    for rest, name in ((0.05, 'kurz'), (1.5, 'lang')):
        d = zeit_db('gp_d4', K, 1.5, rest=rest)
        t0 = time.time(); p = subprocess.run(T.PSQL + ['-d', d, '-c', W], capture_output=True, text=True, env=dict(env, PGOPTIONS=env['PGOPTIONS'] + ' -c statement_timeout=400')); dauer = time.time() - t0
        ok(p.returncode == 0 and 'Zeitgrenze erreicht' in p.stderr, ('D4 echte Zeitgrenze (%s): Antwort bleibt, Warnung' % name, p.returncode, p.stderr[-200:])); gleich(zustand(d), (1, 1, 1))
        merke('D4 echte Zeitgrenze (400 ms) im Nachziehen, Rest %s (%s s): rc=%d, Dauer %.1f s (Grenze der Anweisung %s), Zustand (Versuch, Angebote, Lerntag heute) = %s' % (name, rest, p.returncode, dauer, 'überschritten: nach der abgefangenen Zeitgrenze läuft der Rest der Anweisung OHNE Zeitgrenze weiter' if dauer > 0.9 else 'eingehalten', zustand(d)))
        psql(d, "drop trigger langsam on schule.expedition_angebot"); psql(d, 'select t.tage(1)'); psql(d, "insert into schule.versuch (lernender_id, aufgabe_id, am) values (%d, 9001, now())" % K)
        gleich(anzahl_angebote(d, K), 2, 'D4: nächster Anstoß holt nach (%s)' % name)
    # D5 Abbruch bei 85 Prozent (unter der Schwelle): läuft durch; bei 91 Prozent: wird als Zeitgrenze behandelt (Schwellenverhalten)
    for anteil, erwartet_durchlauf in ((2.5, True), (2.9, False)):
        d = zeit_db('gp_d5', K, 6)
        rc, err, dauer = lauf_abbruch(d, '3000ms', anteil)
        ok((rc != 0 and 'user request' in err) == erwartet_durchlauf, ('D5 Schwelle bei Abbruch nach %.2f s von 3 s' % anteil, rc, err[-160:]))
        merke('D5 Nutzerabbruch nach %.0f %% der Grenze: %s' % (anteil / 3 * 100, 'läuft durch (Abbruch, zurückgerollt)' if erwartet_durchlauf else 'wird als Zeitgrenze behandelt (Warnung, Antwort bleibt)'))


# ======================================================================================================= Hauptteil
def rot():
    """Negativkontrolle: eine WARTENDE Kind-Sperre statt der nie wartenden muss Teil A rot machen (A3)."""
    vorlage(); race_vorlage_bauen()
    alt = "pg_try_advisory_xact_lock(hashtext('schule.expedition_staffel'), (p_l % 2000000000)::int)"
    mut = "(select true from (select pg_advisory_xact_lock(hashtext('schule.expedition_staffel'), (p_l % 2000000000)::int)) z)"
    psql(db_race(), "update pg_proc set prosrc = replace(prosrc, %s, %s) where proname = 'expedition_staffel_nachziehen'" % (q(alt), q(mut)))
    ok(int(sc(db_race(), "select count(*) from pg_proc where proname = 'expedition_staffel_nachziehen' and prosrc like '%pg_advisory_xact_lock(%'")) == 1, 'Mutation angewendet')
    try:
        teil_a()
    except AssertionError as e:
        print('ROT wie erwartet:', str(e)[:200]); return 0
    print('FEHLER: Mutation blieb unbemerkt'); return 1


if __name__ == '__main__':
    if '--rot' in sys.argv:
        sys.exit(rot())
    teile = [a for a in sys.argv[1:] if a in 'ABCD'] or list('ABCD')
    t0 = time.time()
    vorlage()
    if 'A' in teile:
        race_vorlage_bauen(); teil_a(); print('Teil A ok:', T.N['ok'], flush=True)
    if 'B' in teile:
        teil_b(); print('Teil B ok:', T.N['ok'], flush=True)
    if 'C' in teile:
        teil_c(); print('Teil C ok:', T.N['ok'], flush=True)
    if 'D' in teile:
        teil_d(); print('Teil D ok:', T.N['ok'], flush=True)
    print('OK', T.N['ok'], 'Prüfungen (%.0f s)' % (time.time() - t0))
