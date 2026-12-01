"""NB-S2 (Nachbessern, zweite Fassung): eine früher gelandete, wieder offene Lernkarte sitzt wieder nach eigenen richtigen Lösungen in Folge.
Ersetzt die nicht eingespielte Migration 20261201_nb_s_nachbessern_drei_in_folge.sql (Commit aea268d4; Gegenprüfung Werkstatt 1292/1293: Nein).

Erzeugt die Migration supabase/migrations/20261201_nb_s2_nachbessern_drei_in_folge.sql und die Pakete
  tools/tests/aus/nb_s2_probe.sql       Probelauf: ändert, prüft an einer NUR in der Transaktion angelegten Karte des Testkinds und endet IMMER mit
                                        „NB-S2 PROBELAUF bestanden … ALLES zurückgerollt“ (oder „NB-S2 ABBRUCH …“ / „NB-S2 PROBELAUF ABBRUCH …“)
  tools/tests/aus/nb_s2_einspielen.sql  dieselben Änderungen ohne Selbsttests, bleibt bei Erfolg eingespielt („NB-S2 eingespielt …“ bzw.
                                        „NB-S2 schon eingespielt, nichts geändert“)
Die Migration ist byteidentisch zur Einspiel-Datei. Jedes Paket ist EINE do-Anweisung (= eine Transaktion), lock_timeout am Anfang, kein DROP/DELETE.

Je Funktion genau zwei zulässige Zustände (prosrc-md5): alt -> ersetzen, neu -> nichts; die neue Hilfsfunktion: fehlt -> anlegen, neu -> nichts.
Alles andere (abweichender Live-Stand, alte NB-S-Fassung eingespielt, Zwischenzustand) = Abbruch ohne Änderung.
Aufruf:  python3 -I tools/tests/nb_s2_einspielen.py            -> schreibt Migration und Pakete, druckt Größe/md5
         python3 -I tools/tests/nb_s2_einspielen.py --pruefen  -> schreibt nichts; Rückgabe 1, wenn eine Datei nicht dem Stand entspricht
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261201_nb_s2_nachbessern_drei_in_folge.sql'
ALTE_MIGRATION = MIG / '20261201_nb_s_nachbessern_drei_in_folge.sql'

KB = 'schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)'
KW = 'schule.karten_wiederherstellen(bigint, jsonb, timestamp with time zone)'
NB = 'schule.nachbessern(bigint)'
HF = 'schule.nachbessern_folge_noetig(bigint, text)'
KB_LIVE_MD5 = 'e4c479c2c50b33c73548aa5a94e6ef4c'   # live gültige karte_buchen (Vorgabe des Auftrags; aus dem Repo nachgerechnet, siehe karte_buchen_alt)
VTEST_ANKER = 'if not v_war_gelandet and schule.karte_landet(k) then'   # VTEST-S (in Arbeit) verlangt diese Stelle genau einmal


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def rep(b, alt, neu, n=1):
    assert b.count(alt) == n, (alt[:80], b.count(alt))
    return b.replace(alt, neu)


def body(datei, anfang, q='$function$'):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    j = s.index('as ' + q, i) + len('as ' + q)
    return s[j:s.index(q, j)]


# ---------- Alt-Stände aus dem Repo nachrechnen (Grundfassung + dokumentierte Text-Patches in Einspiel-Reihenfolge) ----------
def karte_buchen_alt():
    """H-Muss (19.11.) -> AB-S (landung_speichern) -> LB-3 Nachbesserung (Muss 2) -> FT-S (aufgabe_zaehlt). md5 = Live-Stand."""
    b = body('20261119_w176_h_muss.sql', 'create or replace function schule.karte_buchen(')
    b = rep(b, 'v_ziel int; v_eigen boolean; v_neu boolean;', 'v_ziel int; v_eigen boolean; v_neu boolean; v_landet boolean := false;')
    b = rep(b, 'k.wdh_ab := p_zeit; k.wdh_lerntage := v_tage[1];\n    end if;',
            'k.wdh_ab := p_zeit; k.wdh_lerntage := v_tage[1];\n      v_landet := true; -- AB-S\n    end if;')
    b = rep(b, '   where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;\nend ',
            '   where lernender_id = p_l and einheit_id = a.einheit_id and lernziel = a.variante_gruppe;\n'
            '  if v_landet then perform schule.landung_speichern(p_l, a.einheit_id, a.variante_gruppe); end if; -- AB-S\nend ')
    b = rep(b, 'v_landet boolean := false;', 'v_landet boolean := false; v_war_gelandet boolean;')
    b = rep(b, '  if not k.sitzt then\n    if v_eigen then',
            '  v_war_gelandet := k.sitzt;\n  if not k.sitzt or k.gesetzt_am is not null then -- LB-3 Nachbesserung: in gesetzten Etappen zählen eigene '
            'Lösungen, Typen, schwere und Folge weiter (für die Rücknahme)\n    if v_eigen then')
    b = rep(b, '    if k.eigene_loesungen >= v_ziel\n       and coalesce(array_length(k.typen, 1), 0) >= schule.karte_typen_noetig(a.einheit_id, a.variante_gruppe)\n'
               '       and (k.schwer_ok or not schule.karte_schwer_noetig(a.einheit_id, a.variante_gruppe))\n       and k.folge >= least(3, v_ziel) then',
            '    if not v_war_gelandet and schule.karte_landet(k) then -- gemeinsame Landeregel')
    b = rep(b, '  else\n    if not p_richtig then\n      if k.wdh_fehler >= 1 then',
            '  end if;\n  if v_war_gelandet then -- Wiederholung (gelandete und gesetzte Etappen)\n    if not p_richtig then\n      if k.wdh_fehler >= 1 then')
    b = rep(b, "if a.id is null or a.pool <> 'uebung' then return; end if;",
            "if a.id is null or a.pool <> 'uebung' or not schule.aufgabe_zaehlt(a) then return; end if;")
    return b


def wiederherstellen_alt():
    return body('20261120_lb3_nachbesserung.sql', 'create or replace function schule.karten_wiederherstellen(')


def nachbessern_alt():
    return body('20261127_nb_s_nachbessern.sql', 'create or replace function schule.nachbessern(', '$$')


# ---------- Änderungen ----------
# Punkt 1/3: Abkürzung nur bei EIGENER Lösung (v_eigen = richtig und ohne Tipp; der 2. Anlauf kommt aus uebung_pruefen_intern mit hilfe >= 1),
# nur für früher gelandete, wieder offene Karten (sitzt_am gesetzt), Zahl aus der gemeinsamen Quelle. Die Stelle für VTEST-S bleibt (im elsif) erhalten.
KB_ALT_STELLE = '    if not v_war_gelandet and schule.karte_landet(k) then -- gemeinsame Landeregel\n'
KB_NEU_STELLE = (
    '    if not v_war_gelandet and v_eigen and k.sitzt_am is not null\n'
    '       and k.folge >= schule.nachbessern_folge_noetig(k.einheit_id, k.lernziel) then -- NB-S2: früher gelandet, wieder offen (Nachbessern): sitzt wieder\n'
    '      v_landet := true; -- nach eigenen richtigen Lösungen in Folge seit dem Wiederöffnen (dieselbe Zahl wie schule.nachbessern.folge_noetig)\n'
    '    elsif not v_war_gelandet and schule.karte_landet(k) then -- gemeinsame Landeregel\n'
    '      v_landet := true;\n'
    '    end if;\n'
    '    if v_landet then -- NB-S2: Landung nach der gemeinsamen Landeregel oder nach dem Nachbessern\n')

# Punkt 2: Rückgängig zurück in „Nachbessern“ (nicht gelandet, aber sitzt_am gesetzt) ist ein Wiederöffnen: Folge 0, geoeffnet_am gesetzt.
KW_ALT_STELLE = ("             wdh_gesetzt_am = (v_vor->>'wdh_gesetzt_am')::timestamptz\n"
                 "       where lernender_id = p_l and einheit_id = v_e and lernziel = v_lz;")
KW_NEU_STELLE = ("             wdh_gesetzt_am = (v_vor->>'wdh_gesetzt_am')::timestamptz,\n"
                 "             -- NB-S2: zurück in „Nachbessern“ (nicht gelandet, schon einmal gelandet) = wie ein Wiederöffnen: keine alte Folge\n"
                 "             folge = case when not coalesce((v_vor->>'sitzt')::boolean, false) and v_vor->>'sitzt_am' is not null then 0 else folge end,\n"
                 "             geoeffnet_am = case when not coalesce((v_vor->>'sitzt')::boolean, false) and v_vor->>'sitzt_am' is not null\n"
                 "                                 then coalesce(geoeffnet_am, now()) else geoeffnet_am end\n"
                 "       where lernender_id = p_l and einheit_id = v_e and lernziel = v_lz;")

# Punkt 3: eine Quelle für „Folge nötig“
NB_ALT_STELLE = 'cross join lateral (select least(3, schule.karte_ziel(k.einheit_id, k.lernziel)) noetig) n'
NB_NEU_STELLE = 'cross join lateral (select schule.nachbessern_folge_noetig(k.einheit_id, k.lernziel) noetig) n -- NB-S2: gemeinsame Quelle mit karte_buchen'

HF_BODY = '\n  select least(3, schule.karte_ziel(p_einheit, p_lz));\n'
HF_KOMMENTAR = ('NB-S2: eigene richtige Lösungen in Folge, nach denen eine wieder offene (früher gelandete) Lernkarte wieder sitzt – '
                'eine Quelle für karte_buchen (Schließen) und nachbessern (folge_noetig)')


def karte_buchen_neu():
    return rep(karte_buchen_alt(), KB_ALT_STELLE, KB_NEU_STELLE)


def wiederherstellen_neu():
    return rep(wiederherstellen_alt(), KW_ALT_STELLE, KW_NEU_STELLE)


def nachbessern_neu():
    return rep(nachbessern_alt(), NB_ALT_STELLE, NB_NEU_STELLE)


def karte_buchen_alte_nbs():
    """Stand nach der ersetzten Fassung 20261201_nb_s_… (falls sie doch eingespielt wurde: Abbruch mit eigener Meldung)."""
    s = ALTE_MIGRATION.read_text(encoding='utf-8')
    alt = s[s.index("v_alt constant text := '") + 24:s.index("';", s.index("v_alt constant text := '"))].replace("''", "'")
    neu = s[s.index("v_neu constant text := '") + 24:s.index("';", s.index("v_neu constant text := '"))].replace("''", "'")
    return rep(karte_buchen_alt(), alt, neu)


def sq(s):
    return "'" + s.replace("'", "''") + "'"


def stand():
    kb_a, kb_n, kw_a, kw_n, nb_a, nb_n = karte_buchen_alt(), karte_buchen_neu(), wiederherstellen_alt(), wiederherstellen_neu(), nachbessern_alt(), nachbessern_neu()
    assert md5(kb_a) == KB_LIVE_MD5, 'Repo-Nachrechnung von karte_buchen passt nicht zum Live-md5'
    assert kb_n.count(VTEST_ANKER) == 1 and kb_a.count(VTEST_ANKER) == 1
    for t in (kb_n, kw_n, nb_n, HF_BODY):
        assert '$nbs2' not in t and '$nbx$' not in t
    return {'kb': (md5(kb_a), md5(kb_n)), 'kw': (md5(kw_a), md5(kw_n)), 'nb': (md5(nb_a), md5(nb_n)), 'hf': md5(HF_BODY),
            'kb_alte_nbs': md5(karte_buchen_alte_nbs())}


SELBSTTEST = r"""
  -- ---------- Selbsttests (nur im Probelauf): eine NUR in dieser Transaktion angelegte Lernkarte des Testkinds ----------
  select l.id into v_l from schule.lernender l where l.ist_test order by l.id limit 1;
  if v_l is null then raise exception 'NB-S2 PROBELAUF ABBRUCH: kein Testkind (lernender.ist_test) – nichts eingespielt'; end if;
  select a.einheit_id, a.variante_gruppe into v_e, v_lz
    from schule.aufgabe a join schule.einheit e on e.id = a.einheit_id
   where a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a) and a.variante_gruppe is not null
     and e.id = schule.thema_einheit(e.thema_id)
     and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where x->>'lernziel' = a.variante_gruppe)
     and not exists (select 1 from schule.karte_stand ks where ks.lernender_id = v_l and ks.einheit_id = a.einheit_id and ks.lernziel = a.variante_gruppe)
   group by a.einheit_id, a.variante_gruppe having count(*) >= 3
   order by a.einheit_id, a.variante_gruppe limit 1;
  if v_e is null then raise exception 'NB-S2 PROBELAUF ABBRUCH: keine Lernkarte ohne Karte des Testkinds mit 3 zählenden Übungen gefunden – nichts eingespielt'; end if;
  select min(a.id) into v_a from schule.aufgabe a
   where a.einheit_id = v_e and a.variante_gruppe = v_lz and a.pool = 'uebung' and a.freigegeben and schule.aufgabe_zaehlt(a);
  v_n := schule.nachbessern_folge_noetig(v_e, v_lz);
  if v_n is distinct from least(3, schule.karte_ziel(v_e, v_lz)) or v_n < 2 then raise exception 'NB-S2 PROBELAUF ABBRUCH: folge_noetig % unerwartet', v_n; end if;
  insert into schule.karte_stand(lernender_id, einheit_id, lernziel) values (v_l, v_e, v_lz);   -- Testkarte (gibt es vorher nicht, verschwindet mit dem Zurückrollen)
  t := clock_timestamp();
  -- (b)(c)(d) Nachbessern: früher gelandet, wieder offen; dieselbe Aufgabe immer wieder -> eigene_loesungen bleibt 1, die volle Landeregel greift nie
  update schule.karte_stand set sitzt = false, sitzt_am = t - interval '10 days', geoeffnet_am = t - interval '1 day', folge = 0, fehler_folge = 0,
         eigene_loesungen = 0, gezaehlt = '{}'::jsonb, typen = '{}', schwer_ok = false
   where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  for i in 1 .. v_n - 1 loop perform schule.karte_buchen(v_l, v_a, true, 0::smallint, t + i * interval '1 second'); end loop;
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if k.sitzt or k.folge <> v_n - 1 then raise exception 'NB-S2 PROBELAUF ABBRUCH (b): nach % eigenen schon sitzt=% folge=%', v_n - 1, k.sitzt, k.folge; end if;
  select x into v_eintrag from jsonb_array_elements(schule.nachbessern(v_l)) x where (x->>'einheit_id')::bigint = v_e and x->>'lernziel' = v_lz;
  if v_eintrag is null or (v_eintrag->>'folge_noetig')::int <> v_n or (v_eintrag->>'folge')::int <> v_n - 1 then
    raise exception 'NB-S2 PROBELAUF ABBRUCH (3): nachbessern-Eintrag passt nicht: %', v_eintrag; end if;
  perform schule.karte_buchen(v_l, v_a, true, 1::smallint, t + interval '20 seconds');     -- (d) mit Tipp / 2. Anlauf (hilfe >= 1): zählt nicht, schließt nicht
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if k.sitzt or k.folge <> v_n - 1 then raise exception 'NB-S2 PROBELAUF ABBRUCH (d): Tipp schließt/zählt: sitzt=% folge=%', k.sitzt, k.folge; end if;
  perform schule.karte_buchen(v_l, v_a, false, 0::smallint, t + interval '21 seconds');    -- (c) Fehler: Folge 0
  for i in 1 .. v_n - 1 loop perform schule.karte_buchen(v_l, v_a, true, 0::smallint, t + interval '30 seconds' + i * interval '1 second'); end loop;
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if k.sitzt or k.folge <> v_n - 1 then raise exception 'NB-S2 PROBELAUF ABBRUCH (c): nach Fehler sitzt=% folge=%', k.sitzt, k.folge; end if;
  perform schule.karte_buchen(v_l, v_a, true, 0::smallint, t + interval '40 seconds');
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if not k.sitzt or k.sitzt_am <> t + interval '40 seconds' or schule.karte_landet(k) then
    raise exception 'NB-S2 PROBELAUF ABBRUCH (b): nach % eigenen in Folge sitzt=% (Landeregel %)', v_n, k.sitzt, schule.karte_landet(k); end if;
  if exists (select 1 from jsonb_array_elements(schule.nachbessern(v_l)) x where (x->>'einheit_id')::bigint = v_e and x->>'lernziel' = v_lz) then
    raise exception 'NB-S2 PROBELAUF ABBRUCH (3): sitzende Karte steht noch in nachbessern'; end if;
  -- (e) Rückgängig eines Setzens zurück in „Nachbessern“: alte Folge zählt nicht, keine Sofort-Schließung
  update schule.karte_stand set sitzt = true, sitzt_am = t + interval '50 seconds', gesetzt_am = t + interval '50 seconds', gesetzt_von = 'NB-S2 Probe', folge = v_n + 4
   where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if schule.karten_wiederherstellen(v_l, jsonb_build_array(jsonb_build_object('einheit_id', v_e, 'lernziel', v_lz, 'vorher',
       jsonb_build_object('sitzt', false, 'sitzt_am', t - interval '10 days', 'wdh_stufe', 0, 'faellig_am', null, 'wdh_fehler', 0, 'wdh_ab', null,
                          'wdh_lerntage', null, 'gesetzt_am', null, 'gesetzt_von', null, 'wdh_gesetzt_am', null))), t + interval '45 seconds') <> 1 then
    raise exception 'NB-S2 PROBELAUF ABBRUCH (e): karten_wiederherstellen hat die Testkarte nicht zurückgesetzt'; end if;
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if k.sitzt or k.sitzt_am is null or k.folge <> 0 or k.geoeffnet_am is null or k.gesetzt_am is not null then
    raise exception 'NB-S2 PROBELAUF ABBRUCH (e): nach Wiederherstellen sitzt=% sitzt_am=% folge=% geoeffnet_am=%', k.sitzt, k.sitzt_am, k.folge, k.geoeffnet_am; end if;
  perform schule.karte_buchen(v_l, v_a, true, 0::smallint, t + interval '60 seconds');
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if k.sitzt then raise exception 'NB-S2 PROBELAUF ABBRUCH (e): Sofort-Schließung nach Wiederherstellen'; end if;
  for i in 2 .. v_n loop perform schule.karte_buchen(v_l, v_a, true, 0::smallint, t + interval '60 seconds' + i * interval '1 second'); end loop;
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if not k.sitzt then raise exception 'NB-S2 PROBELAUF ABBRUCH (e): nach % eigenen seit dem Wiederherstellen nicht gelandet', v_n; end if;
  -- (a) nie gelandete Karte: Abkürzung greift nicht, auch mit langer Folge (volle Landeregel unverändert)
  update schule.karte_stand set sitzt = false, sitzt_am = null, geoeffnet_am = null, gesetzt_am = null, gesetzt_von = null, folge = 0, fehler_folge = 0,
         eigene_loesungen = 0, gezaehlt = '{}'::jsonb, typen = '{}', schwer_ok = false, wdh_stufe = 0, faellig_am = null, wdh_fehler = 0, wdh_ab = null, wdh_lerntage = null
   where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  for i in 1 .. v_n + 2 loop perform schule.karte_buchen(v_l, v_a, true, 0::smallint, t + interval '90 seconds' + i * interval '1 second'); end loop;
  select * into k from schule.karte_stand where lernender_id = v_l and einheit_id = v_e and lernziel = v_lz;
  if k.sitzt or k.folge <> v_n + 2 then raise exception 'NB-S2 PROBELAUF ABBRUCH (a): nie gelandete Karte sitzt=% folge=%', k.sitzt, k.folge; end if;
  v_kurz := format('Selbsttests a, b, c, d, e an einer Testkarte (Einheit %s, Etappe %s, folge_noetig %s) bestanden', v_e, v_lz, v_n);
"""


def paket(probe):
    st = stand()
    kb_a, kb_n = st['kb']
    kw_a, kw_n = st['kw']
    nb_a, nb_n = st['nb']
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    s = f"""-- NB-S2 Nachbessern: wieder offene Lernkarte sitzt nach eigenen richtigen Lösungen in Folge ({titel}).
-- Erzeugt von tools/tests/nb_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/nb_s2_test.py.
-- ERSETZT die nicht eingespielte Fassung 20261201_nb_s_nachbessern_drei_in_folge.sql (Commit aea268d4; Gegenprüfung Werkstatt 1292/1293: Nein).
-- Die alte Datei bleibt unverändert im Repo und darf NICHT mehr eingespielt werden (dieses Paket bricht ab, wenn sie schon eingespielt ist).
--
-- WAS (Regel): Eine Lernkarte in „Nachbessern“ (nicht gelandet, früher schon gelandet: sitzt = false, sitzt_am gesetzt; die App-Liste
-- schule.nachbessern nimmt genau diese Karten) sitzt wieder, sobald folge >= schule.nachbessern_folge_noetig(einheit, lernziel)
-- (= least(3, karte_ziel)) – geprüft NUR bei einer gerade gebuchten EIGENEN Lösung (v_eigen in karte_buchen: richtig und hilfe = 0).
-- Nie gelandete Karten: unverändert die volle Landeregel schule.karte_landet (eigene Lösungen >= Ziel, Typen, schwere, Folge, FT-S/VTEST-Pflichten).
--
-- Punkt 1 (nur eigene Lösungen nach dem Wiederöffnen), Befund im Code:
--   * karte_buchen: v_eigen := p_richtig and coalesce(p_hilfe, 0) = 0. Nur v_eigen erhöht folge (+1); ein endgültiger Fehler setzt folge = 0;
--     richtig mit Tipp bzw. im 2. Anlauf lässt folge stehen. Den 2. Anlauf bucht uebung_pruefen_intern mit hilfe >= 1
--     (20261116_w150_r2: „if v_anlauf = 2 then v_hilfe := greatest(v_hilfe, 1)“), ein falscher 1. Anlauf wird erst als endgültig falsch gebucht.
--   * Wiederöffnen gibt es nur an EINER Stelle: karte_buchen, zwei Fehler in der fälligen Wiederholung -> sitzt = false, geoeffnet_am, folge = 0
--     (im selben Schritt). Solange die Karte sitzt (ohne gesetzt_am), zählt folge nicht; in gesetzten Karten zählt sie weiter (LB-3), wird aber
--     beim Wiederöffnen ebenso auf 0 gesetzt. karte_wdh_ereignis (WD-S 3) kann sitzt/geoeffnet_am zurückdrehen, dann bleibt die Karte gelandet.
--   * Die einzige andere Stelle, die eine Karte in „Nachbessern“ bringt, ist Rückgängig (karten_wiederherstellen) – dort wurde folge NICHT
--     zurückgesetzt. Darum Punkt 2.
--   * Zusätzlich verlangt die Abkürzung v_eigen: sie greift nie bei einer Antwort mit Tipp, im 2. Anlauf oder bei einem Fehler.
-- Punkt 2 (Rücknahme / Wiederherstellen), Befund und Verhalten:
--   * schule.karten_wiederherstellen (neueste Fassung 20261120_lb3_nachbesserung.sql) stellt sitzt, sitzt_am, Wiederholung und Setzung aus der
--     gespeicherten Lage (karte_lage) her; folge und geoeffnet_am sind nicht in der Lage. Nach „Kann er“ setzen (folge zählt weiter) und Rückgängig
--     konnte eine Karte so mit alter, hoher Folge in „Nachbessern“ zurückkommen und wäre bei der nächsten eigenen Lösung sofort gelandet.
--   * NEU: Führt das Wiederherstellen in „Nachbessern“ (vorher nicht gelandet, sitzt_am gesetzt), gilt es als Wiederöffnen: folge = 0,
--     geoeffnet_am bleibt bzw. wird now(), falls leer. Danach sind wieder volle folge_noetig eigene Lösungen in Folge nötig. Andere Ergebnisse
--     (wieder gelandet; nie gelandet, sitzt_am leer; Karte seither geübt -> unverändert) bleiben wie bisher.
--   * schule.flug_wdh_zuruecknehmen (Rücknahme gesetzter Landungen) setzt sitzt_am = null -> Karte gilt als nie gelandet, die Abkürzung greift
--     nicht (volle Landeregel, wie bisher). Eine Rücknahme von Versuchen gibt es nicht.
-- Punkt 3 (eine Quelle): neue Funktion schule.nachbessern_folge_noetig(einheit, lernziel); karte_buchen (Schließen) und schule.nachbessern
--   (folge_noetig, noch) benutzen nur noch sie. Die Folge-Bedingung in karte_landet (least(3, karte_ziel)) ist dieselbe Zahl, bleibt aber
--   unverändert (VTEST-S prüft karte_landet per md5). Ob die Karte nach einer Antwort sitzt, steht in der Antwort von schule_uebung_pruefen
--   (karte.sitzt, nach karte_buchen gelesen); eine sitzende Karte steht nicht mehr in nachbessern (Bedingung dort: not sitzt).
--
-- Geändert (je Funktion prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
--   {KB}  alt {kb_a} -> neu {kb_n} (eine Stelle: Landebedingung; die Stelle
--     „{VTEST_ANKER}“ bleibt genau einmal erhalten, im elsif)
--   {KW}  alt {kw_a} -> neu {kw_n}
--   {NB}  alt {nb_a} -> neu {nb_n}
--   neu {HF}  md5 {st['hf']}
-- Kein DROP, kein DELETE, keine Daten- oder Tabellenänderung. Rechte der geänderten Funktionen bleiben (create or replace aus pg_get_functiondef);
-- die neue Hilfsfunktion ohne Rechte für public, anon, authenticated. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 60 s.
-- Zweiter Lauf: „NB-S2 schon eingespielt, nichts geändert“.
do $nbs2$
declare
  m_kb_alt constant text := '{kb_a}'; m_kb_neu constant text := '{kb_n}'; m_kb_nbs1 constant text := '{st['kb_alte_nbs']}';
  m_kw_alt constant text := '{kw_a}'; m_kw_neu constant text := '{kw_n}';
  m_nb_alt constant text := '{nb_a}'; m_nb_neu constant text := '{nb_n}';
  m_hf constant text := '{st['hf']}';
  fehler text[] := '{{}}'; z_kb text; z_kw text; z_nb text; z_hf text; d text; n_neu int; n_alt int; r record;
  v_l bigint; v_e bigint; v_lz text; v_a bigint; v_n int; k schule.karte_stand; t timestamptz; v_eintrag jsonb; v_kurz text := '';
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '60s', true);
  -- Vorbedingungen
  for r in select * from (values ('karte_stand', 'folge'), ('karte_stand', 'sitzt'), ('karte_stand', 'sitzt_am'), ('karte_stand', 'geoeffnet_am'),
                                 ('karte_stand', 'gesetzt_am')) x(t, s) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.s) then
      fehler := fehler || format('Spalte fehlt: schule.%s.%s', r.t, r.s); end if;
  end loop;
  for r in select * from (values ('schule.karte_ziel(bigint, text)'), ('schule.karte_landet(schule.karte_stand)'),
                                 ('schule.landung_speichern(bigint, bigint, text)'), ('schule.karte_lage(schule.karte_stand)')) x(f) loop
    if to_regprocedure(r.f) is null then fehler := fehler || format('Bezugsfunktion fehlt: %s', r.f); end if;
  end loop;
  -- Zustände
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(KB)});
  z_kb := case when d is null then 'fehlt' when d = m_kb_alt then 'alt' when d = m_kb_neu then 'neu' when d = m_kb_nbs1 then 'nbs1' else 'sonst' end;
  if z_kb = 'nbs1' then fehler := fehler || 'karte_buchen: die ersetzte Fassung 20261201_nb_s_nachbessern_drei_in_folge.sql ist eingespielt – erst klären';
  elsif z_kb in ('fehlt', 'sonst') then fehler := fehler || format('karte_buchen hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', d, m_kb_alt, m_kb_neu); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(KW)});
  z_kw := case when d is null then 'fehlt' when d = m_kw_alt then 'alt' when d = m_kw_neu then 'neu' else 'sonst' end;
  if z_kw in ('fehlt', 'sonst') then fehler := fehler || format('karten_wiederherstellen hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', d, m_kw_alt, m_kw_neu); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(NB)});
  z_nb := case when d is null then 'fehlt' when d = m_nb_alt then 'alt' when d = m_nb_neu then 'neu' else 'sonst' end;
  if z_nb in ('fehlt', 'sonst') then fehler := fehler || format('nachbessern hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', d, m_nb_alt, m_nb_neu); end if;
  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(HF)});
  z_hf := case when d is null then 'alt' when d = m_hf then 'neu' else 'sonst' end;
  if z_hf = 'sonst' then fehler := fehler || format('nachbessern_folge_noetig ist vorhanden, aber nicht im neuen Stand (md5 %s)', d); end if;
  if cardinality(fehler) = 0 then
    n_neu := (z_kb = 'neu')::int + (z_kw = 'neu')::int + (z_nb = 'neu')::int + (z_hf = 'neu')::int;
    n_alt := (z_kb = 'alt')::int + (z_kw = 'alt')::int + (z_nb = 'alt')::int + (z_hf = 'alt')::int;
    if n_neu > 0 and n_alt > 0 then
      fehler := fehler || format('Zwischenzustand: karte_buchen %s, karten_wiederherstellen %s, nachbessern %s, nachbessern_folge_noetig %s', z_kb, z_kw, z_nb, z_hf); end if;
  end if;
  if cardinality(fehler) > 0 then
    raise exception 'NB-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    -- 1. gemeinsame Quelle
    execute $nbx$
create function schule.nachbessern_folge_noetig(p_einheit bigint, p_lz text)
 returns integer language sql stable set search_path to ''
as $function${HF_BODY}$function$
$nbx$;
    execute $nbx$revoke all on function schule.nachbessern_folge_noetig(bigint, text) from public$nbx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $nbx$revoke all on function schule.nachbessern_folge_noetig(bigint, text) from anon$nbx$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then
      execute $nbx$revoke all on function schule.nachbessern_folge_noetig(bigint, text) from authenticated$nbx$; end if;
    execute $nbx$comment on function schule.nachbessern_folge_noetig(bigint, text) is {sq(HF_KOMMENTAR)}$nbx$;
    -- 2. gezielte Stellen (je genau einmal)
    for r in select * from (values
        ({sq(KB)}, {sq(KB_ALT_STELLE)}, {sq(KB_NEU_STELLE)}),
        ({sq(KW)}, {sq(KW_ALT_STELLE)}, {sq(KW_NEU_STELLE)}),
        ({sq(NB)}, {sq(NB_ALT_STELLE)}, {sq(NB_NEU_STELLE)})) x(f, alt, neu) loop
      d := pg_get_functiondef(to_regprocedure(r.f));
      if (length(d) - length(replace(d, r.alt, ''))) / length(r.alt) <> 1 then
        raise exception 'NB-S2 ABBRUCH – nichts geändert: Stelle in % nicht genau einmal', r.f; end if;
      execute replace(d, r.alt, r.neu);
    end loop;
    v_kurz := 'eingespielt';
  end if;
  -- Nachher: alles im neuen Stand
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(KB)})) is distinct from m_kb_neu
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(KW)})) is distinct from m_kw_neu
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(NB)})) is distinct from m_nb_neu
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(HF)})) is distinct from m_hf then
    raise exception 'NB-S2 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if (select (length(p.prosrc) - length(replace(p.prosrc, {sq(VTEST_ANKER)}, ''))) / length({sq(VTEST_ANKER)}) from pg_proc p where p.oid = to_regprocedure({sq(KB)})) <> 1 then
    raise exception 'NB-S2 ABBRUCH – nichts geändert: Landeregel-Stelle (VTEST-S) nicht genau einmal'; end if;
"""
    if probe:
        s += SELBSTTEST
        s += "  raise exception 'NB-S2 PROBELAUF bestanden – Änderung % – % – ALLES zurückgerollt (nichts eingespielt)', case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, v_kurz;\n"
    else:
        s += "  if n_alt = 0 then raise notice 'NB-S2 schon eingespielt, nichts geändert';\n  else raise notice 'NB-S2 eingespielt – karte_buchen, karten_wiederherstellen, nachbessern, nachbessern_folge_noetig im neuen Stand'; end if;\n"
    s += 'end $nbs2$;\n'
    return s


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'nb_s2_einspielen.sql': e, AUS / 'nb_s2_probe.sql': paket(True)}


def main():
    pruefen = '--pruefen' in sys.argv
    falsch = 0
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'{pfad.relative_to(WURZEL)}  {len(inhalt.encode())} Bytes  md5 {md5(inhalt)}')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
