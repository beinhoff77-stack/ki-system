"""Gemeinsamer Stand: Expeditions-Staffelung (Zustand C) + Klasse-7-Expeditionen K7a. Aufruf: python3 -I -B tools/tests/expedition_k7a_gemeinsam_test.py  (Ende: OK, Rückgabewert 0)

Lokale, leere PostgreSQL-Instanz (eigener Cluster, NICHT die echte Datenbank). Aufbau: der Nachbau von tools/tests/expedition_paket_test.py (Tabellen wie live, Expeditions-Funktionen aus den
Migrationen = Zustand A der echten Datenbank), darauf die AUSGELIEFERTEN Staffel-Pakete (ex_staffel_regel_einspielen.sql, ex_staffel_funktionen_einspielen.sql) = Zustand C, darauf die
AUSGELIEFERTEN K7a-Pakete (nur die vier Bindungswerte der übrigen Bestandszeilen stammen aus dem Nachbau).

ECHT (Text aus der echten Datenbank oder aus den ausgelieferten Paketen): expedition_importieren, expedition_sichtbar, expedition_voraussetzungen_ok, expedition_zustand (neu), expedition_stand (neu),
  expedition_wartend, expedition_staffel, expedition_staffel_nachziehen, expedition_angebot_pruefen (neu), expedition_angebot_ausloesen (+ Trigger karte_expedition_angebot auf karte_stand),
  expedition_lerntag_ausloesen (+ Trigger expedition_lerntag_angebot auf lerntag), lerntage_seit, lern_datum, lerntag_aus_versuch (+ Trigger versuch_lerntag), karte_buchen, karte_faellig, karte_faellig_machen,
  karte_ziel, aufgabe_zaehlt, expedition_buchen, expeditionen_kind, expedition_angebot_json.
STAND-IN (nicht echt): der Trigger versuch_karte (ruft karte_buchen wie live, vereinfacht: nur testsitzung_id is null), karte_landet (nur Kriterium eigene_loesungen >= Ziel), landung_speichern (leer),
  die Zeit (t.tage verschiebt alles Bisherige in die Vergangenheit), Lerntage der Zeitreise (direkt eingefügt). NICHT nachgebaut: BEFORE-Trigger auf karte_stand (karte_np_takt, karte_wdh_ereignis,
  karte_wdh_zaehler), zusatz_landung_ausloesen, die API-Hüllen, die Anmeldung, misch_buchen (die echte steht im Staffel-Gegenprüfungstest), Kinderdaten (alle Kinder erfunden)."""
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import expedition_paket as P  # noqa: E402
import expedition_paket_test as K  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
NB = WURZEL / 'tools/tests/expedition_staffel'
ZAEHLER = K.ZAEHLER
DREI = P.DREI
ALLE_K7 = "array['7-spielplatz','7-preisentwicklung','7-pflasterplatz']"
BERICHT = []


def ok(t):
    K.ok(t)


def merke(zeile):
    BERICHT.append(zeile)
    print('  ·', zeile, flush=True)


def ausschnitt(sql, art, name):
    if art == 'tabelle':
        m = re.search(r'create table schule\.' + name + r' \(.*?\);\n', sql, re.S)
    else:
        m = re.search(r'CREATE OR REPLACE FUNCTION schule\.' + name + r'\(.*?AS \$function\$.*?\$function\$;\n', sql, re.S)
    assert m, (art, name)
    return m.group(0)


def staffel_schicht(pg):
    """Voraussetzungen der Staffel-Pakete (Tabellen lerntag/regel_katalog, lern_datum, lerntage_seit) und der echte Versuchs-Lerntag-Trigger; dann die ausgelieferten Pakete."""
    sch = (NB / 'nachbau_schema.sql').read_text(encoding='utf-8')
    teile = ['set search_path = \'\';', ausschnitt(sch, 'tabelle', 'lerntag'), ausschnitt(sch, 'tabelle', 'regel_katalog')]
    teile += [ausschnitt(sch, 'tabelle', 'regel_protokoll'), ausschnitt(sch, 'tabelle', 'regel_schreibauftrag')]
    for f in ('einst_lesen', 'einst_wert_fehler', 'einst_regel_geaendert'):
        teile.append(ausschnitt(sch, 'funktion', f))
    teile.append('create trigger regel_einst_revision after insert or delete or update on schule.regel for each row execute function schule.einst_regel_geaendert();')
    for f in ('wd_regel', 'kind_heute', 'thema_familie', 'lern_datum', 'lerntage_seit', 'lerntag_aus_versuch'):   # echte Texte (ersetzen die Migrations-Fassungen des K7-Nachbaus)
        teile.append(ausschnitt(sch, 'funktion', f))
    teile.insert(1, 'create schema api;')
    teile.append('create trigger versuch_lerntag after insert on schule.versuch for each row execute function schule.lerntag_aus_versuch();')
    pg.sql('\n'.join(teile))
    for f in ('nachbau_einst_setzen.sql', 'nachbau_einst_api.sql'):   # echte Schreibfunktion der Einstellungsseite und ihre Hülle (Anmelde-Hilfen nachgebaut), die das Regel-Paket prüft
        pg.sql((NB / f).read_text(encoding='utf-8'))
    ms = (NB / 'nachbau_misch.sql').read_text(encoding='utf-8')
    ms = ms[ms.index('CREATE OR REPLACE FUNCTION'):]   # nur die Funktionen (Tabellen/Spalten hat der K7-Nachbau schon wie live)
    pg.sql("set search_path = '';\n" + ms)
    # Stand-in: versuch_karte (live: Trigger auf versuch ruft karte_buchen; hier vereinfacht)
    pg.sql("""create function schule.versuch_karte() returns trigger language plpgsql set search_path to '' as $$
      begin if new.testsitzung_id is null then perform schule.karte_buchen(new.lernender_id, new.aufgabe_id, new.richtig, coalesce(new.hilfe, 0)::smallint, now()); end if; return new; end $$;
      create trigger versuch_karte after insert on schule.versuch for each row execute function schule.versuch_karte();
      create schema t;
      create function t.tage(p_tage int) returns void language plpgsql as $$ begin
        update schule.lerntag set datum = datum - 1000000; update schule.lerntag set datum = datum + 1000000 - p_tage;
        update schule.expedition_angebot set angeboten_am = angeboten_am - make_interval(days => p_tage), spaeter_am = spaeter_am - make_interval(days => p_tage), spaeter_bis = spaeter_bis - p_tage;
        update schule.karte_stand set sitzt_am = sitzt_am - make_interval(days => p_tage); update schule.versuch set am = am - make_interval(days => p_tage); end $$;""")
    for n in ('ex_staffel_regel_einspielen.sql', 'ex_staffel_funktionen_einspielen.sql'):
        pg.paket((AUS / n).read_text(encoding='utf-8'))
    ist = pg.q("select md5(pg_get_functiondef('schule.expedition_zustand(bigint, schule.expedition)'::regprocedure))")
    soll = json.loads((WURZEL / 'tools/expedition_real.json').read_text(encoding='utf-8'))['funktion']['schule.expedition_zustand(bigint, schule.expedition)']
    assert ist == soll, (ist, soll)
    ok('Zustand C im Nachbau: Staffel-Regel und -Funktionen mit den ausgelieferten Paketen eingespielt; md5(expedition_zustand) = Wert der echten Datenbank vom 14.12. (tools/expedition_real.json)')


def kind_stand(pg, l):
    return json.loads(pg.q(f"select schule.expedition_stand({l})::text"))


def kind_liste(pg, l):
    return sorted((x['schluessel'], x['zustand']) for x in json.loads(pg.q(f"select schule.expeditionen_kind({l})::text")) if x['schluessel'].startswith('7-'))


def kurz(s):
    return {k: s[k] for k in ('stationen_gesamt', 'stationen_geschafft', 'angeboten', 'vorn', 'wartend', 'bald_lerntage', 'abstand_lerntage')}


def zeile(pg, l, name):
    s = kind_stand(pg, l)
    merke(f'{name}: von {s["stationen_gesamt"]}, geschafft {s["stationen_geschafft"]}, angeboten {s["angeboten"]}, vorn {s["vorn"]}, wartend {s["wartend"]}, bald_lerntage {s["bald_lerntage"]}')
    return s


def versuch(pg, l, aufgabe, richtig=True, cid=None):
    pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, anlauf) values ({l}, {aufgabe}, '{cid or ('v-%d-%d-%s' % (l, aufgabe, pg.q('select clock_timestamp()::text').replace(' ', '')))}', {str(richtig).lower()}, 1);")


def uebung_ids(pg, thema, lz):
    return [int(x) for x in pg.q(f"select a.id from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id join schule.thema t on t.id = e.thema_id "
                                 f"where t.schluessel = '{thema}' and e.status = 'freigegeben' and a.variante_gruppe = '{lz}' and a.pool = 'uebung' order by a.id").split()]


def lande_echt(pg, l, thema, lz):
    """Landung über den echten Pfad: drei richtige Übungsantworten -> Trigger versuch_karte (Stand-in) -> echte karte_buchen -> karte_stand.sitzt -> echter Trigger karte_expedition_angebot."""
    ids = uebung_ids(pg, thema, lz)
    if len(ids) < 3:   # der Nachbau hat je Etappe nur eine Übungsaufgabe: Kopien dazu, damit das Landeziel (>= 2 eigene Lösungen, verschiedene Aufgaben) erreichbar ist
        pg.sql(f"insert into schule.aufgabe (einheit_id, thema_id, art, variante_gruppe, antworttyp, frage, loesung, pool) select einheit_id, thema_id, art, variante_gruppe, antworttyp, frage, loesung, pool "
               f"from schule.aufgabe where id = {ids[0]}, generate_series(1, {3 - len(ids)});".replace(f"where id = {ids[0]}, generate_series(1, {3 - len(ids)})", f"cross join generate_series(1, {3 - len(ids)}) g where id = {ids[0]}"))
        ids = uebung_ids(pg, thema, lz)
    for a in ids:
        versuch(pg, l, a, True)
    assert pg.q(f"select sitzt from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id join schule.thema t on t.id = e.thema_id where k.lernender_id = {l} and t.schluessel = '{thema}' and k.lernziel = '{lz}'") == 't', (l, thema, lz)


def _kopf_der_meldung():
    """Fehlermeldungen von psql zeigen den Anfang (die ERROR-Zeile), nicht nur das Ende des Quelltexts."""
    import subprocess as sp
    alt = T.PG.sql

    def sql(self, text, erwartet_fehler=None):
        try:
            return alt(self, text, erwartet_fehler)
        except AssertionError:
            p = sp.run([f'{self.bin}/psql', '-h', self.dir, '-p', self.port, '-U', 'postgres', '-X', '-q', '-v', 'ON_ERROR_STOP=1', '-1', '-f', str(Path(self.dir) / 'x.sql')], capture_output=True, text=True)
            print('PSQL-ERROR:', [l[:500] for l in p.stderr.splitlines() if 'ERROR' in l or 'DETAIL' in l or 'HINT' in l][:3]); raise
    T.PG.sql = sql


def main():
    _kopf_der_meldung()
    b = T.pg_bin()
    if not b:
        print('FEHLER: kein Postgres gefunden'); return 1
    out = P.pakete()
    K.pruefe_formal(out)
    pg = K.PGX(b)
    K.PAK.clear()
    try:
        K.nachbau(pg)
        s_a = K.zustand(pg)
        staffel_schicht(pg)
        # Bindungswerte der übrigen Bestandszeilen aus dem Nachbau (wie im Paket-Test)
        fx = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(x::text), ',' order by x.id), '')) from schule.expedition x where x.schluessel <> all(" + ALLE_K7 + ")")
        fa = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(a::text), ',' order by a.id), '')) from schule.aufgabe a where a.pool = 'expedition'")
        fs = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(t::text), ',' order by t.id), '')) from schule.reise_station t where t.name <> all(array['Concordia-Station','Kunlun-Station','Dome-Fuji-Station'])")
        fse = pg.q("select count(*) || '|' || md5(coalesce(string_agg(md5(t::text), ',' order by t.expedition_id), '')) from schule.reise_station_expedition t")
        K.PAK.update(P.pakete(fremd_x=fx, fremd_a=fa, fremd_station=fs, fremd_se=fse))
        for n, t in K.PAK.items():
            real = out[n]
            assert t.replace(fx, '%d|%s' % P.REAL_FREMD_EXPEDITION, 1).replace(fa, '%d|%s' % P.REAL_FREMD_AUFGABE, 1).replace(fs, '%d|%s' % P.REAL_FREMD_STATION, 1).replace(fse, '%d|%s' % P.REAL_FREMD_SE, 1) == real, n
        ok('K7a-Pakete = ausgelieferte Pakete bis auf die vier Bindungswerte der übrigen Bestandszeilen; die Funktionsbindungen (auch expedition_zustand neu) stimmen im Zustand C ohne Ersatz')
        pg.sql("alter table schule.aufgabe alter column id set generated by default;") if False else None
        s0 = K.zustand(pg)
        ES, ST, FG = ['expedition_k7_' + k.split('-', 1)[1] for k in DREI], 'expedition_k7_stationen', 'expedition_k7_freigabe'

        # ---- 1. Entwürfe einspielen (Reihenfolge: Entwürfe, Stationen, Freigabe), Zwischenzustände je Konto
        for n in ES:
            pg.datei(n + '_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert K.zustand(pg) == s0
        for n in ES:
            o = pg.datei(n + '_einspielen.sql')
            assert 'K7 eingespielt' in o, o[-500:]
        z_entwurf = K.zustand(pg)
        ok('Zustand C + drei Entwürfe: Probelauf ändert nichts, Einspielen meldet "K7 eingespielt" je Expedition')
        for l in (1, 2, 5):
            s = kind_stand(pg, l); assert s['stationen_gesamt'] == 21 and s['wartend'] == [] and kind_liste(pg, l) == [], (l, s)
        s3 = zeile(pg, 3, 'Testkonto (Kind 3), Entwurf, vor jedem Anstoß')
        assert s3['stationen_gesamt'] == 24 and sorted(s3['wartend']) == sorted(DREI) and s3['angeboten'] == 0, s3
        assert kind_liste(pg, 3) == [], kind_liste(pg, 3)
        ok('Entwürfe: normale Konten (Kind A, B, C) sehen nichts, Zähler 21, wartend []; Testkonto sieht die drei als WARTEND (Zähler 24), nicht als angeboten (Staffelung gilt auch für das Testkonto)')
        # ---- 2. Stationen
        pg.datei(ST + '_probe.sql', erwartet_fehler='PROBELAUF bestanden'); pg.datei(ST + '_einspielen.sql')
        for l in (1, 2, 5):
            s = kind_stand(pg, l); assert s['stationen_gesamt'] == 21, s
        assert pg.q("select count(*) from schule.reise_station") == '24'
        ok('Stationen eingespielt (24 Zeilen): Zähler normaler Konten bleibt 21 (Stationszeilen ändern die Sicht nicht)')
        z_station = K.zustand(pg)

        # ---- 3. Freigabe: wartend je Konto
        o = pg.datei(FG + '_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        pg.datei(FG + '_einspielen.sql')
        s1 = zeile(pg, 1, 'Kind A (Klasse 5, keine Etappen), nach Freigabe'); s2 = zeile(pg, 2, 'Kind B (zwei Expeditionen bereit), nach Freigabe')
        s5 = zeile(pg, 5, 'Kind C (eine Expedition bereit), nach Freigabe'); s3 = zeile(pg, 3, 'Testkonto (alle bereit), nach Freigabe')
        assert s1['stationen_gesamt'] == 24 and s1['wartend'] == [] and s1['angeboten'] == 0, s1   # sichtbar (freigegeben) und gezählt; nichts bereit
        assert s2['wartend'] == ['7-spielplatz', '7-preisentwicklung'] or sorted(s2['wartend']) == ['7-preisentwicklung', '7-spielplatz'], s2
        assert s5['wartend'] == ['7-pflasterplatz'] and s3['angeboten'] == 0 and sorted(s3['wartend']) == sorted(DREI), (s5, s3)
        assert all(z != 'angeboten' for _, z in kind_liste(pg, 2)) and kind_liste(pg, 2) == [], kind_liste(pg, 2)
        ok('Nach der Freigabe: niemand bekommt sofort ein Angebot; wartend je Kind (B: zwei, C: eine, Testkonto: drei), Liste des Kindes ohne die Wartenden (nur "bald" im Stand); Zähler wie die Datenbank ihn liefert')
        for l in (2, 5, 3):
            s = kind_stand(pg, l)
            assert s['bald_lerntage'] == 1 and s['abstand_lerntage'] == 15, s   # erstes Angebot eines Kindes: ab dem nächsten Anstoß (Anzeige "beim nächsten Lerntag")

        # ---- 4. Anstoß 1: ECHTER Landepfad (Kind C): neue Etappe landet -> echter Trigger -> Staffel
        lande_echt(pg, 5, 'terme.umformen', 'ausmultiplizieren')   # irgendeine Landung (Kind C hat diese Etappe noch nicht)
        s5 = zeile(pg, 5, 'Kind C nach Landung (Anstoß)')
        assert s5['angeboten'] == 1 and s5['wartend'] == [] and s5['bald_lerntage'] is None and kind_liste(pg, 5) == [('7-pflasterplatz', 'angeboten')], s5
        ok('Landung (echter Pfad: Versuche -> karte_buchen -> karte_stand.sitzt -> Trigger karte_expedition_angebot -> Staffel): die wartende Expedition wird angeboten (erstes Angebot sofort), nichts mehr wartend')
        # ---- 5. Anstoß 2: ECHTER Versuchspfad (Kind B): erster Versuch des Lerntags -> Trigger versuch_lerntag -> lerntag -> Trigger expedition_lerntag_angebot
        assert pg.q("select count(*) from schule.lerntag where lernender_id = 2") == '0'
        versuch(pg, 2, uebung_ids(pg, 'terme.umformen', 'ausmultiplizieren')[0], True)   # richtig auf eine gelandete Etappe: keine neue Landung; nur der Lerntag-Anstoß
        s2 = zeile(pg, 2, 'Kind B nach erstem Versuch des Lerntags')
        assert pg.q("select count(*) from schule.lerntag where lernender_id = 2") == '1'
        assert s2['angeboten'] == 1 and len(s2['wartend']) == 1 and s2['bald_lerntage'] == 15, s2
        erste = [k for k, z in kind_liste(pg, 2)]
        assert len(erste) == 1 and erste[0] in ('7-spielplatz', '7-preisentwicklung')
        ok('Erster Versuch eines Lerntags (echter Pfad über Trigger versuch_lerntag): genau EINE der zwei Wartenden wird angeboten, die andere wartet, bald_lerntage = 15 (Abstand 15)')
        zweite = [k for k in ('7-spielplatz', '7-preisentwicklung') if k not in erste][0]
        # weitere Versuche am selben Tag lösen nichts aus
        versuch(pg, 2, uebung_ids(pg, 'terme.umformen', 'ausmultiplizieren')[1], True)
        s = kind_stand(pg, 2); assert s['angeboten'] == 1 and s['wartend'] == [zweite], s
        # Entwürfe: die Staffelung blockiert nie, Antworten des Kindes bleiben erhalten
        assert pg.q("select count(*) from schule.versuch where lernender_id = 2") == '2'

        # ---- 6. Nachholen eines ausgelassenen Anstoßes
        # Kind B: 20 Tage vergehen, an 16 davon gelernt (Lerntage direkt eingefügt), aber KEIN Versuch (kein Anstoß): die zweite wartet weiter, Anzeige sagt "ab dem nächsten Lerntag"
        # der Anstoß fällt aus (Stand-in: Trigger auf lerntag für diese Einfügung abgeschaltet; live entspräche das einer Sperr-/Zeitgrenzen-Warnung der Staffel)
        pg.sql("select t.tage(20); alter table schule.lerntag disable trigger expedition_lerntag_angebot; insert into schule.lerntag select 2, 'Mathematik', current_date - g, 'Europe/Berlin' from generate_series(1, 16) g on conflict do nothing; alter table schule.lerntag enable trigger expedition_lerntag_angebot;")
        s = zeile(pg, 2, 'Kind B nach 16 Lerntagen ohne Anstoß')
        assert s['wartend'] == [zweite] and s['angeboten'] == 1 and s['bald_lerntage'] == 1, s
        assert kind_liste(pg, 2) == [(erste[0], 'angeboten')]
        # nächster Anstoß (Versuch heute; Lerntag heute neu) holt nach
        versuch(pg, 2, uebung_ids(pg, 'terme.umformen', 'ausmultiplizieren')[2], True)
        s = zeile(pg, 2, 'Kind B nach dem nächsten Anstoß')
        assert s['wartend'] == [] and s['angeboten'] == 2 and s['bald_lerntage'] is None, s
        assert sorted(kind_liste(pg, 2)) == [('7-preisentwicklung', 'angeboten'), ('7-spielplatz', 'angeboten')]
        ok('Nachholen: 16 Lerntage vergingen ohne Anstoß (die zweite wartet, Anzeige "beim nächsten Lerntag"); der erste Versuch des nächsten Lerntags gibt sie frei')
        # Testkonto (Kind 3): gleiche Regel, eine nach der anderen
        pg.sql("select schule.expedition_angebot_pruefen(3)")
        s = zeile(pg, 3, 'Testkonto nach einem Anstoß'); assert s['angeboten'] == 1 and len(s['wartend']) == 2, s
        pg.sql("select t.tage(20); alter table schule.lerntag disable trigger expedition_lerntag_angebot; insert into schule.lerntag select 3, 'Mathematik', current_date - g, 'Europe/Berlin' from generate_series(1, 16) g on conflict do nothing; alter table schule.lerntag enable trigger expedition_lerntag_angebot; select schule.expedition_angebot_pruefen(3)")
        s = zeile(pg, 3, 'Testkonto nach 16 Lerntagen und Anstoß'); assert s['angeboten'] == 2 and len(s['wartend']) == 1, s
        pg.sql("select t.tage(20); alter table schule.lerntag disable trigger expedition_lerntag_angebot; insert into schule.lerntag select 3, 'Mathematik', current_date - g, 'Europe/Berlin' from generate_series(1, 16) g on conflict do nothing; alter table schule.lerntag enable trigger expedition_lerntag_angebot; select schule.expedition_angebot_pruefen(3)")
        s = zeile(pg, 3, 'Testkonto nach weiteren 16 Lerntagen'); assert s['angeboten'] == 3 and s['wartend'] == [] and s['bald_lerntage'] is None, s
        ok('Testkonto: dieselbe Staffelung (eine je 15 Lerntage); nach 2 x 16 Lerntagen sind alle drei angeboten, Zähler 24')

        # ---- 7. Abschluss und Zähler ("von 24", geschafft)
        for k in ('7-spielplatz',):
            teile = [t['k'] for t in P.lade(k)['teile']]
            for t in teile:
                a = pg.q(f"select a.id from schule.aufgabe a join schule.expedition x on x.id = a.expedition_id where x.schluessel = '{k}' and a.teil = '{t}'")
                pg.sql(f"insert into schule.versuch (lernender_id, aufgabe_id, client_id, richtig, anlauf) values (3, {a}, 'k7a-{t}', true, 1); select schule.expedition_buchen(3, {a}, true, 0::int2, 1::int2, now());")
        s = zeile(pg, 3, 'Testkonto: 7-spielplatz abgeschlossen, zwei offen')
        assert s['stationen_geschafft'] == 1 and s['stationen_gesamt'] == 24 and s['angeboten'] == 2, s
        assert dict(kind_liste(pg, 3))['7-spielplatz'] == 'geschafft'
        ok('Abgeschlossene Expedition: geschafft 1 von 24, zwei angeboten; Sterne gebucht (expedition_buchen echt)')
        s2 = kind_stand(pg, 2)
        merke('Nadeln/Stationen je Zustand (Datenbank-Sicht): Station gehört zur Expedition über reise_station_expedition: ' +
              pg.q("select string_agg(x.schluessel || '->' || st.name, ', ' order by st.id) from schule.reise_station_expedition se join schule.reise_station st on st.id = se.station_id join schule.expedition x on x.id = se.expedition_id where x.schluessel like '7-%'"))

        # ---- 8. Rücknahme umgekehrt. Kinder haben Angebote (Zeitanker) -> Freigabe-Rücknahme bricht ab; Testkonto-Angebote werden mitgelöscht
        zf = K.zustand(pg)
        pg.datei(FG + '_ruecknahme.sql', erwartet_fehler='versuch.aufgabe_id') if False else None
        # Zurück in den Zustand "frisch freigegeben, noch niemand angestoßen": Daten der Kinder löschen (Stand-in für ein Kind-Reset), dann den echten Rückweg gehen
        pg.sql("delete from schule.sterne where grund = 'expedition'; delete from schule.versuch where lernender_id in (2, 3) or aufgabe_id in (select id from schule.aufgabe where pool = 'expedition' and expedition_id >= 95);"
               "delete from schule.expedition_angebot where expedition_id in (select id from schule.expedition where schluessel = any(" + ALLE_K7 + "));")
        z_frei = K.zustand(pg)
        pg.datei(FG + '_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        assert K.zustand(pg) == z_frei
        o = pg.datei(FG + '_ruecknahme.sql')
        s1 = kind_stand(pg, 5)
        assert s1['stationen_gesamt'] == 21 and s1['wartend'] == [], s1
        for l in (2, 3, 5):
            s = kind_stand(pg, l)
            assert (s['stationen_gesamt'], sorted(s['wartend'])) == ((24, sorted(DREI)) if l == 3 else (21, [])), (l, s)
        ok('Rücknahme der Freigabe (Probe ändert nichts): wieder Entwurf; normale Konten Zähler 21, nichts wartend; Testkonto 24 und drei wartend (Entwurf, ohne Angebotszeilen)')
        pg.datei(ST + '_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden'); pg.datei(ST + '_ruecknahme.sql')
        for n in reversed(ES):
            pg.datei(n + '_ruecknahme_probe.sql', erwartet_fehler='PROBELAUF bestanden')
        for n in reversed(ES):
            pg.datei(n + '_ruecknahme.sql')
        s3 = kind_stand(pg, 3); assert s3['stationen_gesamt'] == 21 and s3['wartend'] == [], s3
        ok('Rücknahme Stationen und Entwürfe in umgekehrter Reihenfolge: Zähler aller Konten 21, nichts wartend, keine Reste im Stand')
        # Entwurf wieder da -> Freigabe -> Zeitanker-Abbruch bei Angebot eines echten Kindes
        for n in ES: pg.datei(n + '_einspielen.sql')
        pg.datei(ST + '_einspielen.sql'); pg.datei(FG + '_einspielen.sql')
        pg.sql("select schule.expedition_angebot_pruefen(2)")   # Kind B: erstes Angebot
        assert kind_stand(pg, 2)['angeboten'] == 1
        zz = K.zustand(pg)
        pg.datei(FG + '_ruecknahme.sql', erwartet_fehler='Zeitanker')
        assert K.zustand(pg) == zz
        ok('Freigabe-Rücknahme bricht ab ("Zeitanker einer Staffelung"), sobald ein echtes Kind ein Angebot hat; nichts geschrieben')
        pg.sql("delete from schule.expedition_angebot where lernender_id = 2")
        pg.datei(FG + '_ruecknahme.sql')
        pg.datei(ST + '_ruecknahme.sql')
        for n in reversed(ES): pg.datei(n + '_ruecknahme.sql')
        print(f'\nOK ({ZAEHLER["faelle"]} Prüfpunkte, lokaler Nachbau PostgreSQL {pg.q("show server_version")})')
        return 0
    finally:
        pg.ende()


if __name__ == '__main__':
    sys.exit(main())
