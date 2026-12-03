"""COCKPIT-S3 – Lehrer-Cockpit „Was wackelt“, Fassung A (Entwurf 6): je Etappe Landung, Wiederholung, Antworten insgesamt; je Flug der Stand.

Grundlage: inhalte/design/cockpit/entwurf6/daten.md (Zweig helfer-cockpit-entwurf6), Schnittstelle inhalte/plan/cockpit-s3-schnittstelle.md.
Setzt COCKPIT-S2 (live) und KIND-S1 (live: schule.kind_s1_flug_gesetzt) voraus. Rein additiv: schule.cockpit_lesen bekommt an GENAU ZWEI Stellen
zusätzliche Felder (je Etappe über schule.cockpit_s3_etappe, je Flug „stand“ über schule.cockpit_s3_flug); alle bisherigen Felder bleiben gleich
(die Selbstprüfung vergleicht je aktivem Kind die ganze Ausgabe ohne die neuen Felder vorher/nachher). Keine Änderung an Wertung, Fenster, Regeln.
Harte Bindung: schule.cockpit_lesen vorher genau im COCKPIT-S2-Stand (prosrc-md5 aus tools/tests/cockpit_s2_einspielen.py; KIND-S1 und STUFE3-REGEL
fassen die Funktion nicht an). Zweitlauf: neuer Stand -> nichts.
Erzeugt
  supabase/migrations/20261225_cockpit_s3.sql = tools/tests/aus/cockpit_s3_einspielen.sql   Einspielen
  tools/tests/aus/cockpit_s3_probe.sql      Probelauf: Vorbedingungen, Einbau, Prüfungen an echten Daten je aktivem Kind, Laufzeit vorher/nachher –
                                            rollt ALLES zurück, Meldung < 600 Zeichen („bestanden“ nur, wenn alles geprüft ist)
  tools/tests/aus/cockpit_s3_lesen.sql      reine SELECT-Abfrage zum Gegenprüfen (md5, Stellen, Voraussetzungen, Landungen je Kind, Indizes)
Aufruf:  python3 -I tools/tests/cockpit_s3_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s2_einspielen as S2  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261225_cockpit_s3.sql'
sq = S2.sq


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


LESEN_F = S2.LESEN_F                                  # schule.cockpit_lesen(bigint)
LESEN_ALT = S2.GEAENDERT[LESEN_F][2]                  # COCKPIT-S2-Stand (live seit dem Einspielen von S2)

# Leer-Erkennung (Gegenprüfung 1400): DIESELBE wie die Nachprüfung (Trigger schule.cockpit_versuch_erstwert, COCKPIT-S2) – vom Server beim Testabschluss
# angelegte Zeile für eine ausgelassene Testaufgabe. Wörtlich aus dem S2-Erzeuger übernommen (new. -> v.), nicht neu formuliert.
LEER_NEW = "coalesce(new.client_id, '') like 'srv:leer%' or (new.testsitzung_id is not null and new.antwort is null)"
assert S2.VORHER[2].count(LEER_NEW) == 1
LEER_V = LEER_NEW.replace('new.', 'v.')
# tatsächlich bearbeitete Aufgaben: dieselbe Menge wie schule.cockpit_bearbeitungen (eine Zeile je Bordkarte; der 2. Anlauf gehört zur Bordkarte), ohne Fenster
# und OHNE leere Testzeilen
ANTWORTEN = f"""(select count(*)::int from schule.aufgabe a join schule.versuch v on v.aufgabe_id = a.id
                          where a.einheit_id = p_e and a.variante_gruppe = p_lz and v.lernender_id = p_l and coalesce(v.anlauf, 1) <> 2
                            and a.pool in ('uebung', 'test', 'korrektur', 'sicherung') and coalesce(a.typ, '') <> 'knobel'
                            and not ({LEER_V}))"""

ETAPPE = ('schule.cockpit_s3_etappe(bigint, bigint, text)',
          "create or replace function schule.cockpit_s3_etappe(p_l bigint, p_e bigint, p_lz text)\n"
          " returns jsonb language sql stable set search_path to '' set jit to 'off'\n", f"""
  -- COCKPIT-S3: Zusatzfelder je Etappe (alle Schlüssel immer da, null = nicht zutreffend). Quellen, keine eigene Regel:
  --   gelandet_am  Ortstag (schule.lern_datum) von karte_stand.sitzt_am, solange die Etappe sitzt; sonst null (nie oder wieder offen).
  --   landung_art  direkt|sauber|sturm = gespeicherte Art der letzten EIGENEN Landung (Regel wie KIND-S1/ZD-S2: nicht gesetzt, landung_art da,
  --                landung.am = sitzt_am); gesetzt = „Kann er“ gesetzt (gesetzt_am); unbekannt = sitzt, aber keine eigene Landung gespeichert
  --                (vor AB-S gelandet oder „Sitzt wieder“ ohne neue Zählung).
  --   bordkarten   Zählung der letzten eigenen Landung (karte_stand.landung->bordkarten, schule.landung_zaehlen), nur bei eigener Landung einer
  --                sitzenden Etappe (wieder offen: null, wie gelandet_am).
  --   wdh_stufe, faellig_am (Ortstag des gespeicherten Kalenderdatums), wdh_in_lerntagen (schule.karte_wdh_in) – nur solange die Etappe sitzt.
  --   wdh_faellig  schule.karte_faellig(karte_stand) – dieselbe Entscheidung wie Mischkarten und Reisekarte.
  --   antworten_gesamt  tatsächlich bearbeitete Bordkarten des Kindes zu dieser Etappe überhaupt: Menge wie „bearbeitet“ (schule.cockpit_bearbeitungen),
  --                ohne Fenster und ohne leere Testzeilen (ausgelassene Testaufgabe; Leer-Erkennung der Nachprüfung, Gegenprüfung 1400).
  select jsonb_build_object(
    'gelandet_am', case when k.sitzt and k.sitzt_am is not null then schule.lern_datum(p_l, k.sitzt_am) end,
    'landung_art', case when not coalesce(k.sitzt, false) or k.sitzt_am is null then null
                        when x.eigene then k.landung_art when k.gesetzt_am is not null then 'gesetzt' else 'unbekannt' end,
    'bordkarten', case when k.sitzt and x.eigene and coalesce(k.landung->>'bordkarten', '') ~ '^[0-9]{{1,9}}$' then (k.landung->>'bordkarten')::int end,
    'wdh_stufe', case when k.sitzt then k.wdh_stufe end,
    'faellig_am', case when k.sitzt and k.faellig_am is not null then schule.lern_datum(p_l, k.faellig_am) end,
    'wdh_faellig', coalesce(schule.karte_faellig(k), false),
    'wdh_in_lerntagen', case when k.sitzt then schule.karte_wdh_in(k) end,
    'antworten_gesamt', {ANTWORTEN})
    from (select 1) d
    left join schule.karte_stand k on k.lernender_id = p_l and k.einheit_id = p_e and k.lernziel = p_lz
    cross join lateral (select coalesce(k.gesetzt_am is null and k.landung_art is not null and (k.landung->>'am') is not null
                                        and (k.landung->>'am')::timestamptz = k.sitzt_am, false) eigene) x;
""", 'COCKPIT-S3: Zusatzfelder je Etappe im Cockpit (Landung, Wiederholung, Antworten insgesamt) – nur lesen')

FLUG = ('schule.cockpit_s3_flug(bigint, bigint, bigint)',
        "create or replace function schule.cockpit_s3_flug(p_l bigint, p_e bigint, p_thema bigint)\n"
        " returns jsonb language plpgsql stable set search_path to '' set jit to 'off'\n", """
-- COCKPIT-S3: Stand eines Flugs. Eine Wahrheit mit Reisekarte und Lehrplan-Matrix: schule.thema_stufe (Stufe, Etappen, gelandet, test_offen);
-- fertig = Stufe komplett oder wiederholung (wie schule.lehrplan_schuljahr/SJ-S). fertig_am = Stempel (schule.flug_erstabschluss, wie reise_karte),
-- sonst „Kann er“-Datum (schule.kind_s1_flug_gesetzt, KIND-S1), sonst null. null, wenn der Flug nicht die Einheit seines Themas ist.
-- Fortschritt = gelandet von etappen_gesamt (keine Etappennummer: freie Reihenfolge, Setzen, Wiederöffnen; Gegenprüfung 1400).
declare v_st jsonb; v_fertig boolean; v_test boolean; v_n int; v_g int; v_am timestamptz; v_q text; v_ges jsonb;
begin
  if p_thema is null or schule.thema_einheit(p_thema) is distinct from p_e then return null; end if;
  v_st := schule.thema_stufe(p_l, p_thema);
  v_n := coalesce((v_st->>'etappen')::int, 0); v_g := coalesce((v_st->>'gelandet')::int, 0);
  v_fertig := coalesce(v_st->>'stufe' in ('komplett', 'wiederholung'), false);
  v_test := not v_fertig and coalesce((v_st->>'test_offen')::boolean, false);
  if v_fertig then
    select fe.am into v_am from schule.flug_erstabschluss fe where fe.lernender_id = p_l and fe.einheit_id = p_e;
    if v_am is not null then v_q := 'flugtest';
    else
      v_ges := schule.kind_s1_flug_gesetzt(p_l, p_e);
      v_am := coalesce((v_ges->>'kann_schon_am')::timestamptz, (v_ges->>'wdh_gesetzt_am')::timestamptz);
      if v_am is not null then v_q := 'gesetzt'; end if;
    end if;
  end if;
  return jsonb_build_object('art', case when v_fertig then 'fertig' when v_test then 'flugtest_offen' else 'bei_etappe' end,
    'etappen_gesamt', v_n, 'gelandet', v_g, 'stufe', v_st->>'stufe',
    'fertig_am', case when v_am is not null then schule.lern_datum(p_l, v_am) end, 'fertig_quelle', v_q);
end """, 'COCKPIT-S3: Stand eines Flugs im Cockpit (bei Etappe / Flugtest offen / fertig) aus schule.thema_stufe – nur lesen')

NEU = [ETAPPE, FLUG]

# die zwei Stellen in schule.cockpit_lesen
STELLEN = [
    ("""                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt)))) j
           from ec where ec.bereich2 is not null),""",
     """                              where b.einheit_id = ec.einheit_id and b.lernziel = ec.lz and (b.falsch or b.selbst_berichtigt))))
                || schule.cockpit_s3_etappe(p_l, ec.einheit_id, ec.lz) j   -- COCKPIT-S3: Zusatzfelder je Etappe (auch Beobachten/Besprechung)
           from ec where ec.bereich2 is not null),"""),
    # „etappen“ und „stand“ außerhalb von jsonb_strip_nulls des Flugs (das entfernt verschachtelt alle null-Werte, auch die neuen Etappenfelder);
    # jede Etappe ist schon für sich gestrippt (ej), der bisherige Inhalt bleibt also gleich
    ("""from generate_series(1, 3) s),
                 'etappen', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id)))
               order by""",
     """from generate_series(1, 3) s)))
                 || jsonb_build_object('etappen', (select jsonb_agg(ej.j order by ej.bereich, ej.gewicht desc, ej.falsch desc, ej.lz) from ej where ej.einheit_id = fx.einheit_id),
                                       'stand', schule.cockpit_s3_flug(p_l, fx.einheit_id, fx.thema_id))   -- COCKPIT-S3: Stand des Flugs; Etappen mit null-Feldern
               order by"""),
]
NEUE_FELDER = ['gelandet_am', 'landung_art', 'bordkarten', 'wdh_stufe', 'faellig_am', 'wdh_faellig', 'wdh_in_lerntagen', 'antworten_gesamt']


def lesen_neu():
    b = LESEN_ALT
    for a, n in STELLEN:
        assert b.count(a) == 1 and b.count(n) == 0, a[:80]
        b = b.replace(a, n)
    return b


LESEN_NEU = lesen_neu()
VORAUS_F = ['schule.cockpit_bearbeitungen(bigint, date)', 'schule.lern_datum(bigint, timestamp with time zone)', 'schule.karte_faellig(schule.karte_stand)',
            'schule.karte_wdh_in(schule.karte_stand)', 'schule.thema_stufe(bigint, bigint)', 'schule.thema_einheit(bigint)', 'schule.kind_s1_flug_gesetzt(bigint, bigint)']
VORAUS_SPALTEN = [('karte_stand', 'sitzt_am'), ('karte_stand', 'landung_art'), ('karte_stand', 'landung'), ('karte_stand', 'gesetzt_am'),
                  ('karte_stand', 'wdh_stufe'), ('karte_stand', 'faellig_am'), ('flug_erstabschluss', 'am'), ('versuch', 'anlauf')]


def stand():
    for _, _, t, _ in NEU:
        assert '$c3x$' not in t and '$function$' not in t
    return {'neu': {f: md5(t) for f, _, t, _ in NEU}, 'alt': md5(LESEN_ALT), 'lesen_neu': md5(LESEN_NEU)}


def ohne_neu(x):
    """SQL-Ausdruck: Cockpit-Ausgabe x ohne die neuen Felder (je Flug stand, je Etappe NEUE_FELDER) – für den Vergleich vorher/nachher."""
    felder = 'array[' + ', '.join(sq(f) for f in NEUE_FELDER) + ']'
    return (f"case when jsonb_typeof({x}->'fluege') = 'array' then jsonb_set({x}, '{{fluege}}', coalesce((select jsonb_agg(case when f ? 'etappen' "
            f"then jsonb_set(f - 'stand', '{{etappen}}', coalesce((select jsonb_agg(e - {felder} order by i) from jsonb_array_elements(f->'etappen') with ordinality q(e, i)), '[]'::jsonb)) "
            f"else f - 'stand' end order by fi) from jsonb_array_elements({x}->'fluege') with ordinality p(f, fi)), '[]'::jsonb)) else {x} end")


def zahl(ausdruck, text):
    return f"((length({ausdruck}) - length(replace({ausdruck}, {sq(text)}, ''))) / {len(text)})"


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    anlegen = '\n'.join(f"""    execute $c3x${kopf}as $function${t}$function$
$c3x$;
    execute $c3x$revoke all on function {f} from public$c3x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $c3x$revoke all on function {f} from anon$c3x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $c3x$revoke all on function {f} from authenticated$c3x$; end if;
    execute $c3x$comment on function {f} is {sq(k)}$c3x$;""" for f, kopf, t, k in NEU)
    stellen_alt = ' and '.join(f"{zahl('d_alt', a)} = 1" for a, _ in STELLEN)
    ersetzen = ''.join(f"\n    d := replace(d, {sq(a)}, {sq(n)});" for a, n in STELLEN)
    voraus = ', '.join(sq(x) for x in VORAUS_F)
    spalten = ', '.join(f"({sq(t)}, {sq(c)})" for t, c in VORAUS_SPALTEN)
    s = f"""-- COCKPIT-S3 – Lehrer-Cockpit „Was wackelt“ Fassung A: je Etappe Landung/Wiederholung/Antworten insgesamt, je Flug der Stand ({titel}).
-- Erzeugt von tools/tests/cockpit_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/cockpit_s3_test.py. Schnittstelle: inhalte/plan/cockpit-s3-schnittstelle.md.
-- Voraussetzung: COCKPIT-S2 (live), KIND-S1 (live). Neu (md5 prosrc): {ETAPPE[0]} {st['neu'][ETAPPE[0]]}, {FLUG[0]} {st['neu'][FLUG[0]]}.
-- Geändert: {LESEN_F} an GENAU ZWEI Stellen (Zusatzfelder je Etappe, „stand“ je Flug), harte Bindung: vorher prosrc-md5 {st['alt']} (COCKPIT-S2),
--   nachher {st['lesen_neu']}. Alle bisherigen Felder unverändert (Selbstprüfung je aktivem Kind: Ausgabe ohne neue Felder vorher = nachher).
-- Unverändert: Wertung, Fenster, Regeln, cockpit_bearbeitungen, thema_stufe, reise_karte, Edge. Keine Tabelle, keine Daten, kein Trigger, kein DROP/DELETE.
-- Weiche: alles alt -> anlegen/ändern; alles neu -> nichts; sonst Abbruch. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $ck3$
declare
  fehler text[] := '{{}}'; z text[] := '{{}}'; d text; d_alt text; d_neu text; n_alt int; n_neu int; v_kurz text; r record; v_x jsonb; v_y jsonb;
  v_vorher jsonb := '{{}}'::jsonb; v_ms_vor jsonb := '{{}}'::jsonb; v_t timestamptz; v_kinder text := ''; v_nicht text[] := '{{}}'; n int; n_k int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  foreach d in array array[{sq(LESEN_F)}, {voraus}] loop
    if to_regprocedure(d) is null then fehler := fehler || format('Voraussetzung fehlt: %s', d); end if;
  end loop;
  for r in select * from (values {spalten}) v(t, c) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.c) then
      fehler := fehler || format('Voraussetzung fehlt: schule.%s.%s', r.t, r.c); end if;
  end loop;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- Zustand
  d_alt := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(LESEN_F)}));
  z := z || case when md5(d_alt) = {sq(st['alt'])} and {stellen_alt} then 'alt' when md5(d_alt) = {sq(st['lesen_neu'])} then 'neu' else 'sonst' end;
  if z[1] = 'sonst' then fehler := fehler || format('{LESEN_F} hat nicht den geprüften Stand (md5 %s, erwartet {st['alt']} oder {st['lesen_neu']})', md5(d_alt)); end if;
""" + ''.join(f"""  z := z || case when to_regprocedure({sq(f)}) is null then 'alt'
                 when (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) = {sq(st['neu'][f])} then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || text {sq(f + ' vorhanden, aber nicht im geprüften Stand')}; end if;
""" for f, _, _, _ in NEU) + f"""  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- vorher: Ausgabe und Laufzeit je aktivem Kind (zweiter Aufruf gemessen)
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_x := schule.cockpit_lesen(r.id);
    v_t := clock_timestamp(); v_x := schule.cockpit_lesen(r.id);
    v_ms_vor := v_ms_vor || jsonb_build_object(r.id::text, round(extract(epoch from clock_timestamp() - v_t) * 1000));
    v_vorher := v_vorher || jsonb_build_object(r.id::text, ({ohne_neu('v_x')}));   -- im Zweitlauf schon mit neuen Feldern: ohne sie vergleichen
  end loop;
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
{anlegen}
    d := pg_get_functiondef(to_regprocedure({sq(LESEN_F)})); {ersetzen}
    execute d;
    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung: Stände, Felder, bisherige Ausgabe unverändert
  d_neu := (select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(LESEN_F)}));
  if md5(d_neu) <> {sq(st['lesen_neu'])} or md5(replace(replace(d_neu, {sq(STELLEN[0][1])}, {sq(STELLEN[0][0])}), {sq(STELLEN[1][1])}, {sq(STELLEN[1][0])})) <> {sq(st['alt'])}
""" + ''.join(f"""     or (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st['neu'][f])}
""" for f, _, _, _ in NEU) + f"""     or not coalesce((select p.proconfig @> array['jit=off'] from pg_proc p where p.oid = to_regprocedure({sq(LESEN_F)})), false) then
    raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen (md5 %)', md5(d_neu); end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_t := clock_timestamp(); v_x := schule.cockpit_lesen(r.id);
    v_t := clock_timestamp(); v_x := schule.cockpit_lesen(r.id); n := round(extract(epoch from clock_timestamp() - v_t) * 1000);
    v_y := v_vorher->(r.id::text);
    if ({ohne_neu('v_x')}) is distinct from v_y then
      raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: bisherige Felder für Kind-ID % verändert', r.id; end if;
    if exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f, jsonb_array_elements(coalesce(f->'etappen', '[]'::jsonb)) e
                where not (e ?& array[{', '.join(sq(f) for f in NEUE_FELDER)}]))
       or exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f where not (f ? 'stand')) then
      raise exception 'COCKPIT-S3 ABBRUCH – nichts geändert: neue Felder fehlen für Kind-ID %', r.id; end if;
    -- Kurzbericht je Kind: Flüge, Etappen, gelandet (davon gesetzt / unbekannt), fällig, Antworten insgesamt, Flug-Stände, ms vorher->nachher
    select format('K%s: F%s E%s gel%s(ges%s,unb%s) fäl%s ant%s st%s/%s/%s ms%s>%s', r.id, (select count(*) from jsonb_array_elements(v_x->'fluege')),
                  count(e), count(e) filter (where e->>'gelandet_am' is not null), count(e) filter (where e->>'landung_art' = 'gesetzt'),
                  count(e) filter (where e->>'landung_art' = 'unbekannt'), count(e) filter (where (e->>'wdh_faellig')::boolean), coalesce(sum((e->>'antworten_gesamt')::int), 0),
                  (select count(*) from jsonb_array_elements(v_x->'fluege') f where f->'stand'->>'art' = 'bei_etappe'),
                  (select count(*) from jsonb_array_elements(v_x->'fluege') f where f->'stand'->>'art' = 'flugtest_offen'),
                  (select count(*) from jsonb_array_elements(v_x->'fluege') f where f->'stand'->>'art' = 'fertig'), v_ms_vor->>(r.id::text), n)
      into d from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f, jsonb_array_elements(coalesce(f->'etappen', '[]'::jsonb)) e;
    v_kinder := v_kinder || '; ' || d; n_k := n_k + 1;
"""
    if probe:
        s += f"""    -- nur Probe: antworten_gesamt = Bearbeitungen ohne Fenster (schule.cockpit_bearbeitungen ab 1900) minus leere Testzeilen, je Etappe;
    -- >= im Fenster tatsächlich beantwortete; gelandet_am nur bei sitzender Etappe; Flug-Stand: gelandet <= etappen_gesamt; fertig_am nur bei fertig
    begin
      if exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f, jsonb_array_elements(coalesce(f->'etappen', '[]'::jsonb)) e
                  where (e->>'antworten_gesamt')::int <> (select count(*) from schule.cockpit_bearbeitungen(r.id, date '1900-01-01') b
                                                           join schule.versuch v on v.id = b.versuch_id
                                                           where b.einheit_id = (f->>'einheit_id')::bigint and b.lernziel = e->>'lernziel' and not ({LEER_V}))
                     or (e->>'antworten_gesamt')::int < (select count(*) from schule.cockpit_bearbeitungen(r.id, schule.cockpit_fenster(r.id)) b
                                                           join schule.versuch v on v.id = b.versuch_id
                                                           where b.einheit_id = (f->>'einheit_id')::bigint and b.lernziel = e->>'lernziel' and not ({LEER_V}))
                     or (e->>'gelandet_am' is not null) is distinct from exists (select 1 from schule.karte_stand k where k.lernender_id = r.id
                          and k.einheit_id = (f->>'einheit_id')::bigint and k.lernziel = e->>'lernziel' and k.sitzt and k.sitzt_am is not null)
                     or ((e->>'wdh_faellig')::boolean and e->>'gelandet_am' is null)) then
        v_nicht := v_nicht || format('Etappenfelder K%s', r.id); end if;
      if exists (select 1 from jsonb_array_elements(coalesce(v_x->'fluege', '[]'::jsonb)) f where f->'stand' <> 'null'::jsonb and (
                   (f->'stand'->>'gelandet')::int > (f->'stand'->>'etappen_gesamt')::int
                   or (f->'stand'->>'fertig_am' is not null and f->'stand'->>'art' <> 'fertig'))) then
        v_nicht := v_nicht || format('Flugstand K%s', r.id); end if;
    exception when others then v_nicht := v_nicht || format('K%s: %s', r.id, left(sqlerrm, 60));
    end;
"""
    s += f"""  end loop;
  if n_k = 0 then v_nicht := v_nicht || text 'kein aktives Kind'; end if;
  v_kurz := format('%s; cl %s>%s%s', v_kurz, left(md5(d_alt), 8), left(md5(d_neu), 8), v_kinder);
"""
    if probe:
        s += """  raise exception '%', left(format('COCKPIT-S3 PROBELAUF %s – %s – ALLES zurückgerollt',
    case when cardinality(v_nicht) = 0 then 'bestanden' else 'NICHT vollständig (' || array_to_string(v_nicht, ', ') || ')' end, v_kurz), 595);
"""
    else:
        s += "  raise notice 'COCKPIT-S3 %', v_kurz;\n"
    return s + 'end $ck3$;\n'


def lesen():
    st = stand()
    return f"""-- COCKPIT-S3: Gegenprüfen an der echten Datenbank – REINE SELECT-Abfrage, ändert nichts. Ein JSON.
-- Erzeugt von tools/tests/cockpit_s3_einspielen.py. Inhalt: md5 von {LESEN_F} (erwartet vorher {st['alt']}, nachher {st['lesen_neu']}), beide Stellen,
-- Voraussetzungen, je aktivem Kind (nur IDs) die gespeicherten Landungen nach Art, Flüge im Cockpit ohne passende Einheit des Themas, Indizes auf schule.versuch,
-- und – nur wenn COCKPIT-S3 schon eingespielt ist – je Kind die Zahl der Etappen/Flüge mit neuen Feldern.
select jsonb_build_object(
  'cockpit_lesen', (select jsonb_build_object('md5', md5(p.prosrc), 'erwartet_vorher', md5(p.prosrc) = {sq(st['alt'])}, 'erwartet_nachher', md5(p.prosrc) = {sq(st['lesen_neu'])},
                                              'stelle1_alt', {zahl('p.prosrc', STELLEN[0][0])}, 'stelle2_alt', {zahl('p.prosrc', STELLEN[1][0])},
                                              'config', p.proconfig, 'eigentuemer', pg_get_userbyid(p.proowner))
                      from pg_proc p where p.oid = to_regprocedure({sq(LESEN_F)})),
  'voraussetzungen_fehlen', (select coalesce(jsonb_agg(x), '[]') from unnest(array[{', '.join(sq(x) for x in VORAUS_F)}]) x where to_regprocedure(x) is null),
  'neu_vorhanden', jsonb_build_object({', '.join(f"{sq(f)}, to_regprocedure({sq(f)}) is not null" for f, _, _, _ in NEU)}),
  'kinder', (select coalesce(jsonb_object_agg(l.id, jsonb_build_object(
       'sitzt', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null),
       'eigene', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null and k.gesetzt_am is null
                    and k.landung_art is not null and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am),
       'gesetzt', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.sitzt_am is not null and k.gesetzt_am is not null),
       'eigene_mit_bordkarten', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
                    and (k.landung->>'am')::timestamptz = k.sitzt_am and coalesce(k.landung->>'bordkarten', '') ~ '^[0-9]+$'),
       'faellig', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and schule.karte_faellig(k)),
       'leere_testzeilen', (select count(*) from schule.versuch v where v.lernender_id = l.id and ({LEER_V})),
       'testzeilen', (select count(*) from schule.versuch v where v.lernender_id = l.id and v.testsitzung_id is not null),
       'wdh_lerntage_null', (select count(*) from schule.karte_stand k where k.lernender_id = l.id and k.sitzt and (k.wdh_lerntage is null or k.wdh_ab is null)),
       'fluege_ohne_eigene_einheit', (select count(distinct k.einheit_id) from schule.karte_stand k join schule.einheit e on e.id = k.einheit_id
                    where k.lernender_id = l.id and schule.thema_einheit(e.thema_id) is distinct from e.id),
       'cockpit_s3', case when to_regprocedure({sq(ETAPPE[0])}) is not null and md5((select p.prosrc from pg_proc p where p.oid = to_regprocedure({sq(LESEN_F)}))) = {sq(st['lesen_neu'])}
                     then (select jsonb_build_object('fluege', count(distinct f->>'einheit_id'), 'etappen', count(e), 'ohne_stand', count(distinct f->>'einheit_id') filter (where f->'stand' = 'null'::jsonb))
                             from jsonb_array_elements(schule.cockpit_lesen(l.id)->'fluege') f left join lateral jsonb_array_elements(f->'etappen') e on true) end)
     order by l.id), '{{}}') from schule.lernender l where l.aktiv),
  'indizes_versuch', (select coalesce(jsonb_agg(i.indexdef order by i.indexname), '[]') from pg_indexes i where i.schemaname = 'schule' and i.tablename = 'versuch'))::text cockpit_s3;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'cockpit_s3_einspielen.sql': e, AUS / 'cockpit_s3_probe.sql': paket(True), AUS / 'cockpit_s3_lesen.sql': lesen()}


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
    if not pruefen:
        st = stand()
        print('cockpit_lesen alt', st['alt'], 'neu', st['lesen_neu'], 'neu:', st['neu'])
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
