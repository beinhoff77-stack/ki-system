#!/usr/bin/env python3
"""MP-Pakete: Einspiel-, Probe- und Rücknahme-SQL für die drei fertigen Pakete des Mathe-Profis vom 8.12.2026
(Postfach inhalte/postfach/mathe-profi.md; Stand origin/mathe-profi 993caffb). Je Paket EIN do-Block je Datei, EINE Transaktion, nichts ohne den Satz des Nutzers einspielen.

  fbr  FB-ROLLEN   inhalte/mathe-profi/fachbegriffe-rollen/ergaenzungen.json   21 Einträge (20 Wörter + 1 Schritt) in 7 Etappen -> 8 Feldänderungen in schule.einheit.inhalt
                   EIGENSTÄNDIG, ohne die EE1-Einträge (inhalte/plan/erklaerung-ergaenzungen-vorschlag.json wird nur gelesen, nie geändert; EE1 ist nicht freigegeben).
                   Baut auf dem Paket von tools/erklaerung_sql.py (gleiche Prüfungen, gleiche Bindung „Ist = Themen-Datei“), ändert die EE1-Eingabe nicht.
  sm1  SM1         inhalte/mathe-profi/schwer-1/*.json          14 von 20 Aufgaben (Auswahl SM1-A) Stufe 3, Art verknuepfen, Antwort Zahl, 4 Lernkarten in 3 Themen (Runde 52)
  ss1  SS1         inhalte/mathe-profi/schulsprache-1/*.json    21 von 24 Aufgaben (Auswahl SS1-A) terme.aufstellen, 6 Lernkarten (Runde 53)

Aufruf:  python3 -I tools/mp_pakete_sql.py [--pruefen]     schreibt (bzw. prüft) je Paket  tools/tests/aus/<paket>_{einspielen,probe,ruecknahme}.sql
                                                            und die Migrationen supabase/migrations/2027010{4,5,6}_*.sql (= Einspiel-Datei).
         python3 -I tools/mp_pakete_sql.py --themen-fbr [--pruefen]   NACH dem Einspielen von FB-ROLLEN: die Ergänzungen in die Themen-Dateien (sonst schriebe ein
                                                            späterer Abgleich die alten Erklärungen zurück; wie erklaerung_sql.py --themen)

Aufgaben-Pakete (sm1, ss1) – nach dem Muster des jüngsten Vorrats-Pakets tools/heft7_sql.py, mit den Eigenschaften der Runden-Pakete (rollend_paket_sql.py):
  - Plätze NEGATIV, vor dem Bestand: reihenfolge = −1000·Runde + Platz (Runde 52 bzw. 53; Platz = Slot der Quelldatei, je Thema gezählt, zurückgestellte Kennungen behalten ihren Slot frei).
    Der Server liefert die Übungen einer Einheit nach (stufe, reihenfolge) (schule.einheit_lesen_intern); der kleinste Platz im Bestand ist 1, die neuen Aufgaben kommen also je Stufe zuerst.
    Der Tausenderblock −1000·Runde … −1000·Runde + 999 muss in der Einheit ganz frei sein, und es darf keine Übung mit Platz ≤ 0 geben.
  - Bindung an den erwarteten Ausgangszustand (gelesen am 8.12.2026): Einheit freigegeben und zum Thema passend, Etappe genau einmal, Bestand bis max_r unverändert,
    Plätze frei, Zahl freigegebener Übungen je Lernkarte und Stufe wie erwartet – sonst Abbruch „nichts geändert“.
  - Zustand: keine der Aufgaben da -> einspielen; alle da (gleicher Platz, gleiche Frage, Fehlbilder vollständig) -> „schon eingespielt, nichts geändert“; sonst Abbruch.
  - Selbstprüfung (Abbruch = alles zurück): jede Aufgabe Feld für Feld wie im Paket; richtige Lösung wird richtig bewertet; bei Auswahl ist GENAU die Soll-Option richtig;
    jedes Fehlbild an der Datenbank nachgeprüft (fehlbild_probeantwort, antwort_bewerten falsch, fehlbild_finden); Fingerabdrücke aller bestehenden Daten gleich;
    Karten-Regeln je Etappe gleich; je Kind Stufen aller Flüge, Schuljahr, Ziel, nachbessern gleich; neue Verstehens-Pflicht für ein Kind -> Abbruch.
  - Rücknahme: nur, wenn kein Versuch/keine Wiederholung/Rückmeldung/Mischausgabe/Test an den Aufgaben hängt; Einheit kurz auf 'geprueft' und zurück (aufgabe_schutz),
    Aufgaben samt Fehlbildern löschen; danach Zahlen je Lernkarte wie vor dem Einspielen. Zweiter Lauf: „schon zurückgenommen, nichts geändert“.
Nicht ohne den ausdrücklichen Satz des Nutzers ausführen.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
AUS = WURZEL / 'tools/tests/aus'
MIG = WURZEL / 'supabase/migrations'
sys.path.insert(0, str(WURZEL / 'tools'))
import erklaerung_sql as E  # noqa: E402
import heft7_sql as H7  # noqa: E402
import regelbezug_sql as R  # noqa: E402
import rollend_sql as RS  # noqa: E402

MP = WURZEL / 'inhalte/mathe-profi'
FASSUNG1 = WURZEL / 'tools/tests/fassung1'   # SM1/SS1 wie am 9.12.2026 eingespielt (Fassung 1, origin/mathe-profi 993caffb)
FBR_DATEI = MP / 'fachbegriffe-rollen/ergaenzungen.json'
# Formen: leer = Bestand (FT-S, form-takt.md Regel 1). Keine der acht Formen passt zu „Verknüpfen“/„Schulsprache“ (tools/rollend_sql.py FORM kennt beide Namen nicht).
# Ohne Form zieht die App die Aufgaben nach Platz (hinter den Aufgaben der Runden 1–15); mit Form kämen sie über den Takt (jede dritte Aufgabe) früher dran.
# Entscheidung des Projektleiters; Umstellen = FORM ändern, Pakete neu erzeugen.
FORM = {'sm1': None, 'ss1': None}

PAKETE = {
    'sm1': dict(titel='SM1', ordner='schwer-1', runde=52, migration='20270105_sm1_schwer_vorrat.sql', n=14,
                ausschluss=('SM1-V005', 'SM1-V012', 'SM1-V013', 'SM1-V014', 'SM1-V015', 'SM1-V016'),
                beschreibung='14 Aufgaben Stufe 3 (Art verknuepfen, Antwort Zahl) für 4 Lernkarten in 3 Themen (Auswahl SM1-A: 6 der 20 zurückgestellt)',
                erwartet={  # (Einheit, Lernkarte) -> (Stufe 1, 2, 3 freigegebene Übungen) – gelesen am 8.12.2026 an der echten Datenbank (nur SELECT)
                    (34, 'erweitern'): (7, 9, 12), (34, 'multiplizieren'): (6, 8, 11), (112, 'exponent_und_potenz'): (7, 12, 10),
                    (21, 'geometrie'): (7, 15, 12)}),   # Lernkarte produkte (3) entfällt: alle vier Aufgaben (V013–V016) zurückgestellt
    'ss1': dict(titel='SS1', ordner='schulsprache-1', runde=53, migration='20270106_ss1_schulsprache_vorrat.sql', n=21,
                ausschluss=('SS1-V015', 'SS1-V021', 'SS1-V023'),
                beschreibung='21 Aufgaben terme.aufstellen in Schulsprache für 6 Lernkarten (Auswahl SS1-A: 3 der 24 zurückgestellt)',
                erwartet={(59, 'struktur'): (8, 10, 10), (59, 'termwert'): (6, 15, 10), (59, 'uebersetzen'): (6, 14, 10),
                          (59, 'sachsituation'): (10, 12, 10), (59, 'muster'): (6, 12, 10), (59, 'deuten'): (6, 10, 11)}),
}
PAKETE['nachtrag'] = dict(
    titel='NACHTRAG', quellen=(('sm1', ('SM1-V005', 'SM1-V012', 'SM1-V013', 'SM1-V014', 'SM1-V015', 'SM1-V016')), ('ss1', ('SS1-V015', 'SS1-V021', 'SS1-V023'))), ausschluss=(), runde=None,
    migration='20270107_mp_nachtrag.sql', n=9,
    beschreibung='alle 9 am 9.12.2026 zurückgestellten Aufgaben in Fassung 2 mit den Korrekturen des Projektleiters (SM1-V005, V012 bis V016, SS1-V015, V021, V023)',
    erwartet={})   # Stufenzahlen: KARTEN_VOR in tools/mp_nachtrag_sql.py
NOCH_NICHT = ('nachtrag',)   # C1 wird nach C2 (KORREKTUR) fertig
FBR_MIGRATION = '20270104_fbr_fachbegriffe_rollen.sql'


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


# ---------------------------------------------------------------- Aufgaben-Pakete (sm1, ss1)
def zeilen(pk, wurzel=None):
    """Zeilen wie tools/heft7_sql.daten(), aber aus den Dateien des Mathe-Profis (kein Ordner rollend-*): Platz, Fehlbilder (R.fehlbilder), Form aus FORM.
    sm1/ss1 lesen die Fassung 1 (eingespielt am 9.12.2026: tools/tests/fassung1/); wurzel = anderer Ordner mit schwer-1/ und schulsprache-1/ (z. B. Fassung 2).
    nachtrag: die Aufgaben aus cfg['quellen'] (Fassung 2, nur die ausgewählten Kennungen), Platz weiter nach der VOLLEN Datei gezählt."""
    cfg = PAKETE[pk]
    if 'quellen' in cfg:
        out, weg_alle = [], {}
        for qk, behalte in cfg['quellen']:
            q = PAKETE[qk]
            o, w = _zeilen(wurzel or MP, q['ordner'], q['runde'], lambda k, b=behalte: k in b)
            out += o
            for g, c in w.items(): weg_alle[g] = weg_alle.get(g, 0) + c
        assert len(out) == cfg['n'], (pk, len(out))
        return out, weg_alle
    out, weg_alle = _zeilen(wurzel or FASSUNG1, cfg['ordner'], cfg['runde'], lambda k: k not in cfg['ausschluss'])
    assert len(out) == cfg['n'], (pk, len(out))
    return out, weg_alle


KORREKTUREN = MP / 'projektleiter-korrekturen.json'


def korrigiere(e):
    """Wendet die Korrekturen des Projektleiters (inhalte/mathe-profi/projektleiter-korrekturen.json) auf eine Aufgabe der Mathe-Profi-Dateien an; der alte Wert muss mit der Quelle übereinstimmen."""
    for k in json.loads(KORREKTUREN.read_text(encoding='utf-8'))['korrekturen']:
        if k['kennung'] != e['kennung']: continue
        pfad = k['feld'].split('.')
        ziel = e
        for teil in pfad[:-1]: ziel = ziel[int(teil) if isinstance(ziel, list) else teil]
        letzt = int(pfad[-1]) if isinstance(ziel, list) else pfad[-1]
        assert ziel[letzt] == k['alt'], f"{k['kennung']} {k['feld']}: Quelle weicht ab ({ziel[letzt]!r} statt {k['alt']!r})"
        ziel[letzt] = k['neu']


def _zeilen(wurzel, ordner, runde, behalte):
    plan = json.loads((WURZEL / 'inhalte/plan/rollend-einheiten.json').read_text(encoding='utf-8'))
    slots, out, weg_alle, gesehen = {}, [], {}, set()
    for pfad in sorted((Path(wurzel) / ordner).glob('*.json')):
        d = json.loads(pfad.read_text(encoding='utf-8'))
        for e in d['aufgaben']:
            if Path(wurzel) == MP: korrigiere(e)   # nur Fassung 2; Fassung 1 (eingespielt) bleibt, wie sie war
            k, a, t = e['kennung'], e['aufgabe'], e['thema']
            assert k not in gesehen, f'{k} doppelt'
            gesehen.add(k)
            ein = plan['einheiten'][t]
            assert a['l'] in ein['lz'] and a['t'] in ein['tf'] and a['p'] == 'uebung' and a['y'] in RS.ALT, k
            assert e['zaehlt'] in ('ja', 'nein') and a.get('h') and a.get('w'), k
            slots[t] = slots.get(t, 0) + 1   # Platz-Nummer immer nach der VOLLEN Datei: zurückgestellte Kennungen behalten ihren Platz frei
            if not behalte(k): continue
            max_r = ein.get('max_r', 0)
            r = {f: a[f] for f in RS.FELDER if a.get(f) is not None}
            r['form'], r['zaehlt'] = None, e['zaehlt']
            r['r'] = -RS.BLOCK * runde + slots[t]   # NEGATIV: vor jeder Übung des Bestands (kleinster Platz dort 1); innerhalb der Stufe nach Slot der Quelldatei
            gut, weg = R.fehlbilder(e, r)
            for g, c in weg.items(): weg_alle[g] = weg_alle.get(g, 0) + c
            regel = e.get('regel') or None
            assert regel is None or R.KENNUNG.match(regel), (k, regel)
            out.append({'k': k, 'e': ein['id'], 't': t, 'max_r': max_r, 'r': r['r'], 'lz': a['l'], 'regel': regel, 'fb': gut, 'a': r, 'runde': runde,
                        'block_frei': True})   # Block −1000·Runde … +999 ist in jeder Einheit zu prüfen
    return out, weg_alle


def bindung(pk, z, erwartet=None):
    """Erwarteter Ausgangszustand: Einheiten (id, Thema, max_r, Platzblock) und je Lernkarte die Übungen je Stufe."""
    cfg = PAKETE[pk]
    ein = sorted({(x['e'], x['t'], x['max_r'], x['block_frei']) for x in z})
    erw = erwartet if erwartet is not None else cfg['erwartet']
    karten = {(x['e'], x['lz']) for x in z}
    assert karten == set(erw), (karten ^ set(erw))
    runde = {x['e']: x['runde'] for x in z}
    out = {'einheiten': [{'e': e, 't': t, 'max_r': m, 'block_frei': b, 'lo': -RS.BLOCK * runde[e]} for e, t, m, b in ein],
           'karten': {f'{e}:{lz}': list(v) for (e, lz), v in sorted(erw.items())}}
    if 'quellen' in cfg:   # NACHTRAG: die 35 am 9.12.2026 eingespielten Aufgaben müssen an ihren Plätzen stehen (Fassung 1 ODER Fassung 2 der Frage)
        out['vorhanden'] = vorhanden()
    return out


HILFEN = H7.HILFEN.split('create or replace function pg_temp.hk_fp()', 1)[1]
HILFEN = 'create or replace function pg_temp.hk_fp()' + HILFEN
HILFEN = HILFEN.replace('hk_', 'mp_')


def vorhanden():
    """Die 35 eingespielten Aufgaben: Platz und Fragetext in Fassung 1 und Fassung 2."""
    out = []
    for qk in ('sm1', 'ss1'):
        z1, _ = zeilen(qk)
        z2, _ = zeilen(qk, MP)
        f2 = {x['k']: x for x in z2}
        for x in z1:
            y = f2[x['k']]
            assert (x['e'], x['r']) == (y['e'], y['r'])
            out.append({'k': x['k'], 'e': x['e'], 'r': x['r'], 'f': sorted({x['a']['f']['text'], y['a']['f']['text']})})
    assert len(out) == 35
    return out


def kopf(pk, modus, z, bind):
    cfg = PAKETE[pk]
    t = cfg['titel']
    if 'quellen' in cfg:
        return kopf_nachtrag(pk, modus, z, bind)
    titel = {'einspielen': 'Einspielen', 'probe': 'Probelauf – rollt am Ende ALLES zurück', 'ruecknahme': 'Rücknahme'}[modus]
    einh = ', '.join(f"{b['e']} ({b['t']}, max_r {b['max_r']})" for b in bind['einheiten'])
    ab = sum(1 for x in z if x['a']['y'] == 'auswahl')
    zahl = sum(1 for x in z if x['a']['y'] == 'zahl')
    nfb = sum(len(x['fb']) for x in z)
    s = f"""-- {t} Vorrats-Aufgaben des Mathe-Profis ({titel}). Erzeugt von tools/mp_pakete_sql.py – nicht von Hand ändern. Test: tools/tests/mp_pakete_test.py.
-- {cfg['beschreibung']}; Quelle inhalte/mathe-profi/{cfg['ordner']}/ (Kennungen {t}-V001…V{cfg['n']+len(cfg['ausschluss']):03d} ohne zurückgestellte: {', '.join(k.split('-')[1] for k in cfg['ausschluss'])}; deren Plätze bleiben frei); Einheiten {einh}.
--   {ab} Auswahl, {zahl} Zahl, {nfb} Fehlbilder, {sum(1 for x in z if x['regel'])} Regelzuordnungen. Plätze −1000·{cfg['runde']} + Platz (vor dem Bestand). form = {FORM[pk]!r} (leer = Bestand), zaehlt wie in der Datei.
"""
    if modus in ('einspielen', 'probe'):
        s += f"""--   Nur INSERT: schule.aufgaben_einfuegen, schule.aufgabe_fehlbild{', schule.aufgabe_regel' if any(x['regel'] for x in z) else ''}. Kein DROP, kein UPDATE bestehender Zeilen, kein DELETE.
-- BINDUNG (Abbruch „nichts geändert“): Einheit freigegeben, zum Thema passend, Etappe genau einmal, Bestand bis max_r unverändert, Plätze frei,
--   freigegebene Übungen je Lernkarte und Stufe wie am 8.12.2026 gelesen: {', '.join(f'{k} = {v[0]}/{v[1]}/{v[2]}' for k, v in bind['karten'].items())}.
-- PRÜFUNGEN: jede Aufgabe Feld für Feld wie im Paket; richtige Lösung richtig; Auswahl: genau die Soll-Option richtig; jedes Fehlbild an der Datenbank nachgeprüft;
--   Fingerabdrücke aller bestehenden Daten gleich; Karten-Regeln je Etappe gleich; je Kind Stufen aller Flüge, Schuljahr, Ziel, nachbessern gleich.
-- Zustand: keine da -> einspielen; alle da -> „{t} schon eingespielt, nichts geändert“; sonst Abbruch. Eine Transaktion, lock_timeout 3 s, statement_timeout 300 s.
-- Rücknahme: tools/tests/aus/{pk}_ruecknahme.sql. Reihenfolge der drei Pakete egal (eigene Plätze, eigene Einheiten bzw. Lernkarten).
"""
    else:
        s += f"""-- RÜCKNAHME (nur der Aufgaben dieses Pakets): löscht die {cfg['n']} Aufgaben samt Fehlbildern. Bricht ab (nichts geändert), wenn an einer Aufgabe ein Versuch, eine Wiederholung,
--   Rückmeldung, Mischausgabe, ein Test oder „nicht schwer“ hängt (dann gesperrt statt gelöscht: von Hand entscheiden), wenn eine Aufgabe nicht dem Paket entspricht, oder wenn
--   danach die Zahlen je Lernkarte nicht wieder die erwarteten sind. Einheit wird kurz auf 'geprueft' und zurückgesetzt (aufgabe_schutz); Einheitszeile danach unverändert.
-- Alle {cfg['n']} nicht mehr da -> „{t} schon zurückgenommen, nichts geändert“.
"""
    return s


def kopf_nachtrag(pk, modus, z, bind):
    cfg = PAKETE[pk]
    t = cfg['titel']
    titel = {'einspielen': 'Einspielen', 'probe': 'Probelauf – rollt am Ende ALLES zurück', 'ruecknahme': 'Rücknahme'}[modus]
    nfb = sum(len(x['fb']) for x in z)
    s = f"""-- {t} Vorrats-Aufgaben des Mathe-Profis, Fassung 2 ({titel}). Erzeugt von tools/mp_pakete_sql.py – nicht von Hand ändern. Test: tools/tests/mp_nachtrag_test.py.
-- {cfg['beschreibung']}.
--   Aufgaben: {', '.join(x['k'] for x in z)}; {nfb} Fehlbilder, {sum(1 for x in z if x['regel'])} Regelzuordnungen. Plätze −1000·Runde + Platz (SM1 −52000, SS1 −53000), die bei SM1-A/SS1-A freigehaltenen.
"""
    if modus in ('einspielen', 'probe'):
        s += f"""--   Nur INSERT: schule.aufgaben_einfuegen, schule.aufgabe_fehlbild, schule.aufgabe_regel. Kein DROP, kein UPDATE bestehender Zeilen, kein DELETE.
-- BINDUNG (Abbruch „nichts geändert“): Einheit GENAU 'freigegeben' und zum Thema passend, Etappe genau einmal, Bestand bis max_r unverändert, die 35 am 9.12.2026 eingespielten Aufgaben stehen
--   an ihren Plätzen (Fassung 1 ODER 2 der Frage – das Paket KORREKTUR darf vorher oder nachher laufen), die {cfg['n']} Plätze sind frei, freigegebene Übungen je Lernkarte und Stufe wie am 9.12.2026 gelesen:
--   {', '.join(f'{k} = {v[0]}/{v[1]}/{v[2]}' for k, v in bind['karten'].items())}.
-- PRÜFUNGEN und Zustand wie bei SM1/SS1 (alt -> einspielen, alle da -> „{t} schon eingespielt, nichts geändert“, sonst Abbruch). Eine Transaktion, lock_timeout 3 s, statement_timeout 300 s.
-- Rücknahme: tools/tests/aus/nachtrag_ruecknahme.sql.
"""
    else:
        s += f"""-- RÜCKNAHME (nur der {cfg['n']} Aufgaben dieses Pakets): löscht sie samt Fehlbildern und Regeln. Bricht ab (nichts geändert), wenn an einer Aufgabe ein Versuch, eine Wiederholung,
--   Rückmeldung, Mischausgabe, ein Test oder „nicht schwer“ hängt oder wenn die Einheit nicht GENAU 'freigegeben' ist. Einheit kurz auf 'geprueft' und zurück (aufgabe_schutz); Einheitszeile danach unverändert.
"""
    return s


def aufgaben_paket(pk, modus, erwartet=None):
    cfg = PAKETE[pk]
    t = cfg['titel']
    z, weg = zeilen(pk)
    bind = bindung(pk, z, erwartet)
    js = json.dumps([{'nr': i + 1, **{k: x[k] for k in ('k', 'e', 't', 'max_r', 'r', 'lz', 'regel', 'fb', 'a')}} for i, x in enumerate(z)], ensure_ascii=False, separators=(',', ':'))
    bj = json.dumps(bind, ensure_ascii=False, separators=(',', ':'))
    assert '$mpj$' not in js + bj and '$mp$' not in js and '$mph$' not in HILFEN
    n = cfg['n']
    ruecknahme = modus == 'ruecknahme'
    probe = modus == 'probe'
    s = kopf(pk, modus, z, bind)
    vorh_check = '''  for r in select * from jsonb_to_recordset(v_bind->'vorhanden') as y(k text, e bigint, r int, f jsonb) loop
    if not exists (select 1 from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r and t.pool = 'uebung' and t.freigegeben
                    and t.frage->>'text' in (select jsonb_array_elements_text(r.f))) then
      fehler := fehler || format('%s: die eingespielte Aufgabe an Platz %s (Einheit %s) fehlt oder weicht ab', r.k, r.r, r.e); end if;
  end loop;
''' if 'quellen' in cfg else ''
    s += f"""do $mp$
declare
  v_d constant jsonb := $mpj${js}$mpj$::jsonb;
  v_bind constant jsonb := $mpj${bj}$mpj$::jsonb;
  v_probe constant boolean := {'true' if probe else 'false'};
  x jsonb; f jsonb; r record; q record; fehler text[] := '{{}}'; v_stop text[] := '{{}}'; v_n int; v_id bigint; v_da int := 0; v_zustand text; v_b jsonb; v_v jsonb;
  v_fp text; v_reg_vor jsonb; v_reg_nach jsonb; v_kind_vor jsonb; v_kind_nach jsonb; v_n_rg int := 0; v_n_fb int := 0; v_vp jsonb := '[]'::jsonb; v_kurz jsonb;
  v_takt_vor jsonb; v_takt_nach jsonb; v_st text; v_ids bigint[]; v_ref bigint; v_einheit jsonb; v_pruef int := 0;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '300s', true);
  -- 0. Vorbedingungen
  if to_regclass('schule.aufgabe_fehlbild') is null or to_regclass('schule.aufgabe_regel') is null
     or to_regprocedure('schule.aufgaben_einfuegen(bigint, jsonb)') is null or to_regprocedure('schule.aufgabe_zaehlt(schule.aufgabe)') is null
     or to_regprocedure('schule.fehlbild_probeantwort(schule.aufgabe, text, integer, text)') is null or to_regprocedure('schule.fehlbild_finden(schule.aufgabe, jsonb)') is null
     or to_regprocedure('schule.antwort_bewerten(schule.aufgabe, jsonb)') is null or to_regprocedure('schule.karte_ziel(bigint, text)') is null
     or not exists (select 1 from information_schema.columns where table_schema = 'schule' and table_name = 'aufgabe' and column_name = 'zaehlt')
     or position('zaehlt' in pg_get_functiondef('schule.aufgaben_einfuegen(bigint, jsonb)'::regprocedure)) = 0 then
    raise exception '{t} ABBRUCH – nichts geändert: Voraussetzung fehlt (RB-S, FT-S: form/zaehlt in aufgaben_einfuegen)'; end if;
  create temp table if not exists mp_zeile (nr int primary key, k text, e bigint, t text, max_r int, r int, lz text, regel text, fb jsonb, a jsonb) on commit drop;
  create temp table if not exists mp_neu (id bigint primary key, nr int) on commit drop;
  truncate mp_zeile; truncate mp_neu;   -- nur die Hilfstabellen dieser Sitzung
  insert into mp_zeile select (z->>'nr')::int, z->>'k', (z->>'e')::bigint, z->>'t', (z->>'max_r')::int, (z->>'r')::int, z->>'lz', z->>'regel', z->'fb', z->'a'
    from jsonb_array_elements(v_d) z;
  execute $mph${HILFEN}$mph$;
  -- 1. Einheiten, Etappen, Bestand bis max_r (nur wenn noch nichts da ist: sonst stimmt der Bestand an den Karten nicht mehr)
  for r in select * from jsonb_to_recordset(v_bind->'einheiten') as y(e bigint, t text, max_r int, block_frei boolean, lo int) order by e loop
    perform 1 from schule.einheit en join schule.thema th on th.id = en.thema_id where en.id = r.e and th.schluessel = r.t and en.status = 'freigegeben' for share of en;   -- GENAU 'freigegeben' (Sperre bis zum Ende)
    if not found then
      fehler := fehler || format('Einheit %s gehört nicht zu %s oder ist nicht freigegeben (Status: %s)', r.e, r.t, coalesce((select en.status from schule.einheit en where en.id = r.e), 'nicht vorhanden')); continue; end if;
    if (select coalesce(max(reihenfolge), 0) from schule.aufgabe where einheit_id = r.e and pool = 'uebung' and reihenfolge <= r.max_r and reihenfolge not between r.lo and r.lo + 999) <> r.max_r then
      fehler := fehler || format('Einheit %s: Bestand bis max_r %s nicht wie erwartet', r.e, r.max_r); end if;
    for q in select distinct lz from mp_zeile where e = r.e loop
      if (select count(*) from schule.einheit en, jsonb_array_elements(en.inhalt->'etappen') y where en.id = r.e and y->>'lernziel' = q.lz) <> 1 then
        fehler := fehler || format('Einheit %s: Etappe %s nicht genau einmal', r.e, q.lz); end if;
    end loop;
  end loop;
{vorh_check}  -- 2. Zustand
  for r in select * from mp_zeile loop
    select count(*), min(t.id) into v_n, v_id from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r;
    if v_n = 0 then continue; end if;
    if v_n = 1 and exists (select 1 from schule.aufgabe t where t.id = v_id and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz
                              and t.antworttyp = r.a->>'y' and t.loesung = r.a->'o' and t.stufe = (r.a->>'s')::smallint) then
      v_da := v_da + 1; insert into mp_neu values (v_id, r.nr);
    else fehler := fehler || format('%s: Platz %s in Einheit %s schon belegt (fremde Aufgabe)', r.k, r.r, r.e); end if;
  end loop;
  v_zustand := case when v_da = 0 then 'alt' when v_da = {n} then 'neu' else 'teil' end;
  if v_zustand = 'teil' then fehler := fehler || format('Teilstand: %s von {n} schon da', v_da); end if;
  if cardinality(fehler) > 0 then raise exception '{t} ABBRUCH – nichts geändert: %', array_to_string(fehler[1:30], ' | '); end if;
"""
    if not ruecknahme:
        s += f"""  if v_zustand = 'alt' then
    -- Platzblock der Einheit ohne max_r muss ganz frei sein; Zahl freigegebener Übungen je Lernkarte und Stufe wie erwartet
    for r in select * from jsonb_to_recordset(v_bind->'einheiten') as y(e bigint, t text, max_r int, block_frei boolean, lo int) loop
      if exists (select 1 from schule.aufgabe a where a.einheit_id = r.e and a.reihenfolge between r.lo and r.lo + 999) then
        fehler := fehler || format('Einheit %s: im Platzblock %s–%s liegt schon eine Aufgabe', r.e, r.lo, r.lo + 999); end if;
      if exists (select 1 from schule.aufgabe a where a.einheit_id = r.e and a.pool = 'uebung' and a.reihenfolge <= 0) then
        fehler := fehler || format('Einheit %s: es gibt schon eine Übung mit Platz <= 0 (die neuen Plätze kämen nicht mehr vor den Bestand)', r.e); end if;
    end loop;
    for q in select key k, value v from jsonb_each(v_bind->'karten') loop
      select jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), count(*) filter (where a.stufe = 3)) into v_v
        from schule.aufgabe a where a.einheit_id = split_part(q.k, ':', 1)::bigint and a.variante_gruppe = split_part(q.k, ':', 2) and a.pool = 'uebung' and a.freigegeben;
      if v_v is distinct from q.v then fehler := fehler || format('Lernkarte %s: Übungen je Stufe %s statt erwartet %s', q.k, v_v, q.v); end if;
    end loop;
    if cardinality(fehler) > 0 then raise exception '{t} ABBRUCH – nichts geändert (Ausgangszustand weicht ab): %', array_to_string(fehler[1:30], ' | '); end if;
  end if;

  -- 3. Stand vorher
  v_fp := pg_temp.mp_fp(); v_reg_vor := pg_temp.mp_regeln(); v_kind_vor := pg_temp.mp_kinder();
  select jsonb_object_agg(qq.k, qq.w) into v_takt_vor from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'stufe', jsonb_build_array(count(a.id) filter (where a.stufe = 1), count(a.id) filter (where a.stufe = 2), count(a.id) filter (where a.stufe = 3))) w
      from (select distinct e, lz from mp_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;

  -- 4. Einspielen
  if v_zustand = 'alt' then
    for r in select e, jsonb_agg(a order by nr) auf, count(*) n from mp_zeile group by e order by e loop
      v_n := schule.aufgaben_einfuegen(r.e, r.auf);
      if v_n <> r.n then raise exception '{t} ABBRUCH – nichts geändert: Einheit %: % von % Aufgaben eingefügt', r.e, v_n, r.n; end if;
    end loop;
    for r in select * from mp_zeile loop
      select count(*), min(t.id) into v_n, v_id from schule.aufgabe t
       where t.einheit_id = r.e and t.reihenfolge = r.r and t.pool = 'uebung' and t.frage = r.a->'f' and t.variante_gruppe = r.lz;
      if v_n <> 1 then raise exception '{t} ABBRUCH – nichts geändert: % nicht genau einmal gefunden', r.k; end if;
      insert into mp_neu values (v_id, r.nr);
      if r.regel is not null then insert into schule.aufgabe_regel (aufgabe_id, regel) values (v_id, r.regel); v_n_rg := v_n_rg + 1; end if;
      for f in select * from jsonb_array_elements(r.fb) loop
        insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung, fehlbild, regel)
        values (v_id, (f->>'nr')::smallint, f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel');
        v_n_fb := v_n_fb + 1;
      end loop;
    end loop;
  end if;
  -- 5. Prüfen: Felder, Regel, Fehlbilder, Lösung, Auswahl-Optionen
  for r in select z.*, n.id, ag as aufg from mp_zeile z join mp_neu n on n.nr = z.nr join schule.aufgabe ag on ag.id = n.id loop
    v_pruef := v_pruef + 1;
    if (r.aufg).form is distinct from r.a->>'form' or (r.aufg).zaehlt is distinct from r.a->>'zaehlt' or (r.aufg).loesung is distinct from r.a->'o' or (r.aufg).antworttyp is distinct from r.a->>'y'
       or (r.aufg).stufe is distinct from (r.a->>'s')::smallint or not (r.aufg).freigegeben or (r.aufg).frage is distinct from r.a->'f' or (r.aufg).pool <> 'uebung'
       or (r.aufg).antworten is distinct from r.a->'a' or (r.aufg).tipp is distinct from r.a->>'h' or (r.aufg).loesungsweg is distinct from r.a->>'w' then
      fehler := fehler || format('%s: Felder der Aufgabe %s nicht wie im Paket', r.k, r.id); end if;
    if (select g.regel from schule.aufgabe_regel g where g.aufgabe_id = r.id) is distinct from r.regel then fehler := fehler || format('%s: Regel fehlt/anders', r.k); end if;
    if (select count(*) from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id) <> jsonb_array_length(r.fb) then fehler := fehler || format('%s: Zahl der Fehlbilder', r.k); end if;
    for f in select * from jsonb_array_elements(r.fb) loop
      if not exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = r.id and y.nr = (f->>'nr')::smallint
                      and (y.art, y.luecke, y.wert, y.beschreibung, y.fehlbild, y.regel) is not distinct from (f->>'art', (f->>'luecke')::smallint, f->>'wert', f->>'text', f->>'fehlbild', f->>'regel')) then
        fehler := fehler || format('%s: Fehlbild %s fehlt/anders', r.k, f->>'nr'); continue; end if;
      v_v := schule.fehlbild_probeantwort(r.aufg, f->>'art', (f->>'luecke')::int, f->>'wert');
      v_b := schule.antwort_bewerten(r.aufg, v_v);
      if not coalesce((v_b->>'format_ok')::boolean, false) or coalesce((v_b->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Fehlbild %s – %s nicht gültig und falsch (%s)', r.k, f->>'nr', v_v, v_b); continue; end if;
      if schule.fehlbild_finden(r.aufg, v_v) is distinct from (f->>'nr')::smallint then fehler := fehler || format('%s: Fehlbild %s nicht wiedererkannt', r.k, f->>'nr'); end if;
    end loop;
    if (r.aufg).antworttyp = 'zahl' then   -- richtige Lösung (Komma als Dezimalzeichen) richtig, eine um 1 verschobene falsch
      if not coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace(((r.aufg).loesung->>'wert'), '.', ',')))->>'richtig')::boolean, false) then
        fehler := fehler || format('%s: Lösung nicht richtig bewertet', r.k); end if;
      if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('wert', replace((((r.aufg).loesung->>'wert')::numeric + 1)::text, '.', ',')))->>'richtig')::boolean, true) then
        fehler := fehler || format('%s: Lösung + 1 als richtig bewertet', r.k); end if;
    elsif (r.aufg).antworttyp = 'auswahl' then   -- genau die Soll-Option ist richtig
      for v_n in 0 .. jsonb_array_length((r.aufg).antworten) - 1 loop
        if coalesce((schule.antwort_bewerten(r.aufg, jsonb_build_object('index', v_n))->>'richtig')::boolean, false) is distinct from (v_n = ((r.aufg).loesung->>'index')::int) then
          fehler := fehler || format('%s: Option %s falsch bewertet', r.k, v_n); end if;
      end loop;
    end if;
  end loop;
  if (select count(*) from mp_neu) <> {n} then fehler := fehler || format('%s statt {n} Aufgaben', (select count(*) from mp_neu)); end if;
  if cardinality(fehler) > 0 then raise exception '{t} ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;

  -- 6. Stand nachher: Bestand, Karten-Regeln, je Kind
  if pg_temp.mp_fp() is distinct from v_fp then raise exception '{t} ABBRUCH – nichts geändert: bestehende Daten verändert: %', pg_temp.mp_fp_diff(v_fp); end if;
  v_reg_nach := pg_temp.mp_regeln(); v_kind_nach := pg_temp.mp_kinder();
  for q in select k, v_reg_vor->k vor, v_reg_nach->k nach from jsonb_object_keys(v_reg_nach) k loop
    if (q.vor - 'verstehen_noetig') is distinct from (q.nach - 'verstehen_noetig') then fehler := fehler || format('Etappe %s: Karten-Regel geändert %s -> %s', q.k, q.vor, q.nach); end if;
  end loop;
  for x in select jsonb_array_elements(v_kind_nach) loop
    v_v := (select y from jsonb_array_elements(v_kind_vor) y where y->'l' = x->'l');
    for q in select k from unnest(array['stufen', 'schuljahr', 'schuljahr_stand', 'ziel', 'nachbessern']) k loop
      if v_v->q.k is distinct from x->q.k then fehler := fehler || format('Kind %s: %s geändert', x->>'l', q.k); end if;
    end loop;
    for q in select k from jsonb_object_keys(x->'verstehen_pflicht') k loop
      if (v_v#>array['verstehen_pflicht', q.k]) is distinct from (x#>array['verstehen_pflicht', q.k]) then
        v_vp := v_vp || jsonb_build_object('kind', x->'l', 'etappe', q.k, 'vorher', v_v#>array['verstehen_pflicht', q.k], 'nachher', x#>array['verstehen_pflicht', q.k]); end if;
    end loop;
  end loop;
  if cardinality(fehler) > 0 then raise exception '{t} ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  select jsonb_object_agg(qq.k, qq.w) into v_takt_nach from (
    select z.e || ':' || z.lz k, jsonb_build_object('uebung', count(a.id), 'zaehlend', count(a.id) filter (where schule.aufgabe_zaehlt(a)),
             'stufe', jsonb_build_array(count(a.id) filter (where a.stufe = 1), count(a.id) filter (where a.stufe = 2), count(a.id) filter (where a.stufe = 3))) w
      from (select distinct e, lz from mp_zeile) z left join schule.aufgabe a on a.einheit_id = z.e and a.variante_gruppe = z.lz and a.pool = 'uebung' and a.freigegeben
     group by z.e, z.lz) qq;
  if jsonb_array_length(v_vp) > 0 then v_stop := v_stop || format('Verstehens-Pflicht ändert sich für Kinder: %s', v_vp); end if;
  v_kurz := jsonb_build_object('zustand', case v_zustand when 'alt' then 'eingespielt' else 'schon eingespielt, nichts geändert' end, 'runde', {cfg['runde']},
    'aufgaben', (select count(*) from mp_neu), 'geprueft', v_pruef, 'regeln_neu', v_n_rg, 'fehlbilder_neu', v_n_fb,
    'verstehen_noetig_geaendert',
      (select coalesce(jsonb_agg(k), '[]'::jsonb) from jsonb_object_keys(v_reg_nach) k where v_reg_vor#>array[k, 'verstehen_noetig'] is distinct from v_reg_nach#>array[k, 'verstehen_noetig']),
    'verstehen_pflicht_neu', v_vp, 'uebungen_je_karte_vorher', v_takt_vor, 'uebungen_je_karte_nachher', v_takt_nach);
  if v_probe then
    raise exception '{t} PROBELAUF % – % – ALLES zurückgerollt (nichts eingespielt)',
      case when cardinality(v_stop) = 0 then 'bestanden' else 'NICHT bestanden (Einspielen würde abbrechen: ' || array_to_string(v_stop, ' | ') || ')' end, v_kurz::text;
  end if;
  if cardinality(v_stop) > 0 then raise exception '{t} ABBRUCH – nichts geändert: %', array_to_string(v_stop, ' | '); end if;
  if v_zustand = 'neu' then raise notice '{t} schon eingespielt, nichts geändert – %', v_kurz::text;
  else raise notice '{t} eingespielt – %', v_kurz::text; end if;
end $mp$;
"""
    else:
        s += f"""  if v_zustand = 'alt' then raise notice '{t} schon zurückgenommen, nichts geändert'; return; end if;
  select array_agg(id order by id) into v_ids from mp_neu;
  -- Referenzen: hängt irgendetwas an den Aufgaben, wird nicht gelöscht
  for q in select tab, col from (values ('versuch', 'aufgabe_id'), ('wiederholung', 'aufgabe_id'), ('rueckmeldung', 'aufgabe_id'), ('misch_ausgabe', 'aufgabe_id'),
                                   ('aufgabe_vtest', 'aufgabe_id'), ('aufgabe_vtest', 'ersetzt_test'), ('aufgabe_nicht_schwer', 'aufgabe_id')) y(tab, col) loop
    if to_regclass('schule.' || q.tab) is not null then
      execute format('select count(*) from schule.%I where %I = any($1)', q.tab, q.col) into v_ref using v_ids;
      if v_ref > 0 then fehler := fehler || format('%s.%s: %s Verweise auf die Aufgaben', q.tab, q.col, v_ref); end if;
    end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception '{t} RÜCKNAHME ABBRUCH – nichts geändert: % (die Aufgaben sind schon in Gebrauch: von Hand sperren statt löschen)', array_to_string(fehler, ' | '); end if;
  v_fp := pg_temp.mp_fp();
  -- Löschen unter kurzer Entsperrung der Einheit (aufgabe_schutz, regelbezug_schutz), Einheitszeile danach unverändert
  for r in select distinct e from mp_zeile order by e loop
    select to_jsonb(en) into v_einheit from schule.einheit en where en.id = r.e;
    if v_einheit->>'status' is distinct from 'freigegeben' then raise exception '{t} RÜCKNAHME ABBRUCH – nichts geändert: Einheit % ist nicht freigegeben (Status: %)', r.e, v_einheit->>'status'; end if;
    update schule.einheit set status = 'geprueft' where id = r.e;
    delete from schule.aufgabe where id in (select n.id from mp_neu n join mp_zeile z on z.nr = n.nr where z.e = r.e);
    update schule.einheit set status = 'freigegeben' where id = r.e;
    if (select to_jsonb(en) from schule.einheit en where en.id = r.e) is distinct from v_einheit then fehler := fehler || format('Einheit %s: Zeile nach der Rücknahme verändert', r.e); end if;
  end loop;
  truncate mp_neu;
  if pg_temp.mp_fp() is distinct from v_fp then fehler := fehler || format('bestehende Daten verändert: %s', pg_temp.mp_fp_diff(v_fp)); end if;
  for r in select * from mp_zeile loop
    if exists (select 1 from schule.aufgabe t where t.einheit_id = r.e and t.reihenfolge = r.r) then fehler := fehler || format('%s: noch da', r.k); end if;
  end loop;
  if exists (select 1 from schule.aufgabe_fehlbild y where y.aufgabe_id = any(v_ids)) or exists (select 1 from schule.aufgabe_regel y where y.aufgabe_id = any(v_ids)) then
    fehler := fehler || 'Fehlbilder/Regeln der Aufgaben noch da'; end if;
  for q in select key k, value v from jsonb_each(v_bind->'karten') loop
    select jsonb_build_array(count(*) filter (where a.stufe = 1), count(*) filter (where a.stufe = 2), count(*) filter (where a.stufe = 3)) into v_v
      from schule.aufgabe a where a.einheit_id = split_part(q.k, ':', 1)::bigint and a.variante_gruppe = split_part(q.k, ':', 2) and a.pool = 'uebung' and a.freigegeben;
    if v_v is distinct from q.v then fehler := fehler || format('Lernkarte %s: Übungen je Stufe %s statt erwartet %s', q.k, v_v, q.v); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception '{t} RÜCKNAHME ABBRUCH – nichts geändert (% Befunde): %', cardinality(fehler), array_to_string(fehler[1:30], ' | '); end if;
  raise notice '{t} zurückgenommen: % Aufgaben samt Fehlbildern gelöscht', cardinality(v_ids);
end $mp$;
"""
    if 'quellen' in cfg:   # NACHTRAG: Plätze der 35 eingespielten liegen im Block -> die Block-/Platz<=0-Prüfung entfällt; Zustand je Platz prüft die eigenen 7
        a_ = s.find("      if exists (select 1 from schule.aufgabe a where a.einheit_id = r.e and a.reihenfolge between r.lo")
        if a_ >= 0:
            b_ = s.index("    end loop;", a_)
            s = s[:a_] + s[b_:]
        s = s.replace("'runde', None,", "'runde', '52/53',")
        assert 'Platz <= 0' not in s and 'im Platzblock' not in s
    return s


# ---------------------------------------------------------------- FB-ROLLEN (eigenständig, nur die 21 Einträge)
def fbr_aenderungen():
    """Die 21 Einträge, zusammengefasst je (Thema, Etappe, Feld): 7 Wörterlisten + 1 Schritt = 8 Änderungen. Reihenfolge der Wörter wie in der Datei."""
    d = json.loads(FBR_DATEI.read_text(encoding='utf-8'))
    assert len(d['ergaenzungen']) == 21 and d['zahlen']['woerter'] == 20
    gruppen = {}
    for x in d['ergaenzungen']:
        gruppen.setdefault((x['thema'], x['etappe'], x['ort']), []).append(x['neuer_wortlaut'])
    out = []
    for n, ((th, lz, ort), v) in enumerate(gruppen.items(), 1):
        zusatz = v[0] if ort == 'schritte' else v
        assert ort != 'schritte' or len(v) == 1
        dd = E.lesen(E.datei(th))
        e = E.etappe(dd, lz)
        feld = E.FELD[ort]
        alt = E.ursprung(ort, e.get(feld), zusatz)
        out.append({'k': f'FBR-{n:02d}', 'thema': th, 'themen': sorted({E.basis(th), E.basis(th) + '_teil2', E.basis(th) + '_teil3', th}), 'lernziel': lz,
                    'art': ort, 'feld': feld, 'alt': alt, 'neu': E.neu_wert(ort, alt, zusatz), 'zusatz': zusatz})
    assert sum(len(a['zusatz']) if a['art'] == 'woerter' else 1 for a in out) == 21
    # kein Wort doppelt, keines schon in der Wortliste
    for a in out:
        if a['art'] == 'woerter':
            ist = [w[0].lower() for w in (a['alt'] or [])]
            neu = [w[0].lower() for w in a['zusatz']]
            assert not set(ist) & set(neu) and len(neu) == len(set(neu)), (a['k'], ist, neu)
    return out


def fbr_umbenennen(t, titel, kopf_text):
    """Das EE1-Paket (tools/erklaerung_sql.py) trägt EE1 im Namen und im Kopf; hier unter eigenem Namen, ein do-Block, mit Meldungen „schon eingespielt/zurückgenommen“."""
    t = t[t.index('select set_config'):]
    t = t.replace("select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);\ndo $ee1$",
                  "do $fbr$").replace('end $ee1$;', 'end $fbr$;')
    t = t.replace("begin\n  create temp table ee1_p", "begin\n  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '120s', true);\n  create temp table ee1_p", 1)
    t = t.replace('EE1 ABBRUCH, alles zurückgerollt', 'FBR ABBRUCH – nichts geändert').replace('EE1 ABBRUCH', 'FBR ABBRUCH – nichts geändert')
    # Status-Bindung: GENAU 'freigegeben' (nicht nur „nicht ersetzt“); Statuswechsel auf 'geprueft' und zurück nur von 'freigegeben' aus
    assert t.count("e.status <> 'ersetzt'") == 2
    t = t.replace("e.status <> 'ersetzt'", "e.status = 'freigegeben'")
    t = t.replace("erwartet 1'", "erwartet 1 (die Einheit muss genau den Status freigegeben haben)'")
    a_ = "    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = r.e_id; end if;"
    c_ = "    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = r.e_id; end if;"
    assert t.count(a_) == 1 and t.count(c_) == 1
    t = t.replace(a_, "    if (v_vor->>'status') is distinct from 'freigegeben' then raise exception 'FBR ABBRUCH – nichts geändert: Einheit % ist nicht freigegeben (Status: %)', r.e_id, v_vor->>'status'; end if;\n    update schule.einheit set status = 'geprueft' where id = r.e_id;")
    t = t.replace(c_, "    update schule.einheit set status = 'freigegeben' where id = r.e_id;")
    t = t.replace('ee1_p', 'fbr_p').replace('EE1', 'FBR').replace("raise exception 'PROBELAUF bestanden", "raise exception 'FBR PROBELAUF bestanden")
    return kopf_text + t


def fbr_paket(modus):
    ae = fbr_aenderungen()
    probe = modus == 'probe'
    if modus == 'ruecknahme':
        ae = [dict(a, alt=a['neu'], neu=a['alt']) for a in ae]
    roh = E.paket(ae, probe)
    titel = {'einspielen': 'Einspielen', 'probe': 'Probelauf – rollt am Ende ALLES zurück', 'ruecknahme': 'Rücknahme'}[modus]
    kopf_text = f"""-- FB-ROLLEN Fachbegriffe-Rollen ({titel}): 21 Einträge (20 Wörter + 1 Schritt) in 7 Etappen = 8 Felder in schule.einheit.inhalt. Erzeugt von tools/mp_pakete_sql.py – nicht von Hand ändern.
-- Quelle inhalte/mathe-profi/fachbegriffe-rollen/ergaenzungen.json (Stand origin/mathe-profi 993caffb). EIGENSTÄNDIG: die EE1-Einträge (inhalte/plan/erklaerung-ergaenzungen-vorschlag.json,
--   vom Nutzer nicht freigegeben) sind NICHT enthalten; die EE1-Datei wird nicht geändert. Prüfungen und Bindung wie tools/erklaerung_sql.py:
--   je Änderung genau eine Einheit mit genau einer Etappe; Ist-Wert des Feldes = Wert der Themen-Datei (sonst Abbruch „weicht von der Themen-Datei ab“ – nichts geändert);
--   {'schon ergänzt = fertig (zweiter Lauf schreibt nichts)' if modus != 'ruecknahme' else 'schon zurückgenommen = fertig (zweiter Lauf schreibt nichts)'}; Einheit kurz 'geprueft' und zurück (einheit_schutz), Einheitszeile außer inhalt unverändert; inhalt nachher = vorher mit genau diesen Feldern;
--   Fingerabdruck von aufgabe, aufgabe_fehlbild, aufgabe_regel und aller übrigen Einheiten gleich; Schreibprüfung über alle Tabellen von schule (nur einheit).
-- {'RÜCKNAHME: setzt die 8 Felder auf den Wortlaut der Themen-Dateien vor der Ergänzung zurück.' if modus == 'ruecknahme' else 'Danach (Schritt 2, nur nach dem Einspielen): python3 -I tools/mp_pakete_sql.py --themen-fbr – sonst schriebe ein späterer Abgleich (einheit_abgleichen) die alten Texte zurück.'}
-- AUFRUF: der gesamte Dateiinhalt in EINEM execute (kein psql-Meta, kein eigenes BEGIN/COMMIT). Nicht ohne den ausdrücklichen Satz des Nutzers.
"""
    t = fbr_umbenennen(roh, 'FBR', kopf_text)
    if modus == 'ruecknahme':
        t = t.replace("raise notice 'FBR eingespielt: %', v_bericht::text;",
                      "raise notice '%', case when n_neu = 0 then 'FBR schon zurückgenommen, nichts geändert: ' else 'FBR zurückgenommen: ' end || v_bericht::text;")
    else:
        t = t.replace("raise notice 'FBR eingespielt: %', v_bericht::text;",
                      "raise notice '%', case when n_neu = 0 then 'FBR schon eingespielt, nichts geändert: ' else 'FBR eingespielt: ' end || v_bericht::text;")
    assert t.count('do $fbr$') == 1 and 'ee1' not in t[t.index('do $fbr$'):].lower(), 'Umbenennung unvollständig'
    return t


def fbr_themen(pruefen):
    """Schritt 2 nach dem Einspielen: Ergänzungen in die Themen-Dateien (wie erklaerung_sql.themen, aber für die FBR-Änderungen)."""
    offen, geschrieben = [], set()
    for a in fbr_aenderungen():
        p = E.datei(a['thema'])
        d = E.lesen(p)
        e = E.etappe(d, a['lernziel'])
        if e.get(a['feld']) == a['neu']: continue
        assert e.get(a['feld']) == a['alt'], (a['k'], 'Themen-Datei weder alt noch neu')
        offen.append(a['k'])
        if not pruefen:
            e[a['feld']] = a['neu']
            ende = '\n' if p.read_text(encoding='utf-8').endswith('\n') else ''
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ende, encoding='utf-8')
            geschrieben.add(p.name)
    return offen, geschrieben


# ---------------------------------------------------------------- Dateien
def dateien():
    d = {}
    for modus, name in (('einspielen', 'einspielen'), ('probe', 'probe'), ('ruecknahme', 'ruecknahme')):
        d[AUS / f'fbr_{name}.sql'] = fbr_paket(modus)
    d[MIG / FBR_MIGRATION] = d[AUS / 'fbr_einspielen.sql']
    for pk, cfg in PAKETE.items():
        if pk in NOCH_NICHT: continue
        for modus in ('einspielen', 'probe', 'ruecknahme'):
            d[AUS / f'{pk}_{modus}.sql'] = aufgaben_paket(pk, modus)
        d[MIG / cfg['migration']] = d[AUS / f'{pk}_einspielen.sql']
    return d


def main(argv):
    if '--themen-fbr' in argv:
        offen, g = fbr_themen('--pruefen' in argv)
        if '--pruefen' in argv:
            print(f'{8 - len(offen)} von 8 Änderungen stehen in den Themen-Dateien' + (f'; offen: {", ".join(offen)}' if offen else ''))
            return 0 if not offen else 1
        print(f'{len(offen)} Änderungen geschrieben in {", ".join(sorted(g)) or "keine Datei"}')
        return 0
    pruefen = '--pruefen' in argv
    falsch = 0
    print('| Datei | Bytes | md5 |\n|---|---|---|')
    for pfad, inhalt in dateien().items():
        if pruefen:
            if not pfad.exists() or pfad.read_text(encoding='utf-8') != inhalt:
                print(f'nicht auf dem Stand: {pfad.relative_to(WURZEL)}', file=sys.stderr); falsch += 1
        else:
            pfad.write_text(inhalt, encoding='utf-8')
            print(f'| `{pfad.relative_to(WURZEL)}` | {len(inhalt.encode())} | `{md5(inhalt)}` |')
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
