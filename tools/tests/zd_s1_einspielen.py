"""ZD-S1 „Zieldatum je Kind“ (Server): Ziel mit Bedingungen (Schulart, Klasse, Mindest-Prozent; alle müssen erfüllt sein), Kalender (Lerntage je Woche,
Pausen aus schule.pause), Prognose aus dem Tempo der letzten Lerntage, Lage (geschafft / schneller / im_plan / hinterher / keine_prognose).
Neues Feld `ziel` im Konto-Abruf (api.schule_konto) und je Kind in api.schule_uebersicht; bestehende Felder unverändert.
Setzt SJ-S3 Fassung 2 voraus (schuljahr_fluege_alle / schuljahr_stand im geprüften Stand, sonst Abbruch).

Erzeugt die Migration supabase/migrations/20261213_zd_s1_zieldatum.sql und die Pakete
  tools/tests/aus/zd_s1_probe.sql       Probelauf: ändert, legt NUR in der Transaktion Ziele für alle Lernenden an, prüft und endet IMMER mit
                                        „ZD-S1 PROBELAUF bestanden … ALLES zurückgerollt“ (oder „ZD-S1 ABBRUCH …“ / „ZD-S1 PROBELAUF ABBRUCH …“)
  tools/tests/aus/zd_s1_einspielen.sql  dieselben Änderungen, bleibt bei Erfolg eingespielt („ZD-S1 eingespielt …“ / „ZD-S1 schon eingespielt, nichts geändert“)
  tools/tests/aus/zd_s1_md5_lesen.sql   reine SELECT-Abfrage: md5 der berührten Funktionen live
Migration = Einspiel-Datei. Jedes Paket ist EINE do-Anweisung (= eine Transaktion), lock_timeout am Anfang, kein DROP/DELETE.

Zustände: neue Funktionen fehlt -> anlegen, md5 neu -> nichts; neue Tabellen fehlen -> anlegen, da -> nichts;
api.schule_konto / api.schule_uebersicht: Anker genau einmal und ohne ZD-S1 -> einsetzen, mit ZD-S1 -> nichts (ihr Live-Körper ist aus dem Repo
nicht vollständig nachrechenbar – darum Anker statt md5; der neue Körper muss md5-gleich „alter Körper mit genau dieser Einfügung“ sein).
Alles andere (Zwischenzustand, fremde Fassung) = Abbruch ohne Änderung.
Aufruf:  python3 -I tools/tests/zd_s1_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import sj_s3_einspielen as SJ  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261213_zd_s1_zieldatum.sql'

ZE = 'schule.ziel_eingabe(bigint, jsonb, schule.ziel, date)'
ZFT = 'schule.ziel_freie_tage(date, date, datemultirange)'
ZNT = 'schule.ziel_nter_freier_tag(date, integer, datemultirange, date)'
ZRA = 'schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'
ZR = 'schule.ziel_rechnen(bigint)'
ZA = 'schule.ziel_abruf(bigint, timestamp with time zone, text)'
ZP = 'schule.ziel_pflegen(bigint, timestamp with time zone)'
ZS = 'api.schule_ziel_setzen(text, jsonb)'
ZV = 'api.schule_ziel_vorschau(text, jsonb)'
ZL = 'api.schule_ziel_lesen(text, jsonb)'
ZB = 'api.schule_ziel_abloesen(text, jsonb)'
ZPA = 'api.schule_ziel_pflegen(text, jsonb)'
KO = 'api.schule_konto(text, jsonb)'
UE = 'api.schule_uebersicht(text, jsonb)'

KIND_OHNE = " - 'prognosen' - 'wieder_offen'"
KO_ANKER = "'schuljahr_stand', schule.schuljahr_stand(v_l), /* SJ-S */"
KO_NEU = KO_ANKER + " 'ziel', schule.ziel_abruf(v_l)" + KIND_OHNE + ", /* ZD-S1 */"
UE_ANKER = "'schuljahr_stand', schule.schuljahr_stand(l.id), /* SJ-S */"
UE_NEU = UE_ANKER + " 'ziel', case when v_leiter then schule.ziel_abruf(l.id) else schule.ziel_abruf(l.id)" + KIND_OHNE + " end, /* ZD-S1 */"


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def sq(s):
    return "'" + s.replace("'", "''") + "'"


TABELLEN = """
create table schule.ziel (
  id bigint generated always as identity primary key,
  lernender_id bigint not null,                    -- ohne Fremdschlüssel (keine Sperre auf schule.lernender beim Anlegen; geprüft in schule_ziel_setzen)
  titel text,
  status text not null default 'aktiv',            -- aktiv | erreicht (mit erreicht_am) | abgeloest (Verlauf, bleibt gespeichert)
  erreicht_am date,
  abgeloest_am timestamptz,
  zieldatum date not null,
  bedingungen jsonb not null,                      -- [{schulart, klasse, prozent}], alle müssen erfüllt sein
  lerntage_woche smallint not null default 5,      -- Lerntage je Woche (1–7) = gleichmäßig n/7 Lerntag je Kalendertag außerhalb der Pausen
  tempo_art text not null default 'woche',         -- woche (Etappen je Kalenderwoche) | lerntag (Etappen je Lerntag); das Kind sieht nur diese
  tempo_lerntage smallint not null default 10,     -- Messfenster lerntag: die letzten n Lerntage
  tempo_wochen smallint not null default 4,        -- Messfenster woche: die letzten n Kalenderwochen (Pausentage ausgenommen)
  mindest_lerntage smallint not null default 3,    -- darunter kein Tempo
  schwelle_tage smallint not null default 5,       -- bis ± so viele Tage = im_plan
  wer text not null,
  am timestamptz not null default now(),
  geaendert_am timestamptz,
  geaendert_von text,
  constraint ziel_status check (status in ('aktiv', 'erreicht', 'abgeloest') and (status <> 'erreicht' or erreicht_am is not null)
                                and (status <> 'abgeloest' or abgeloest_am is not null)),
  constraint ziel_titel check (titel is null or length(titel) between 1 and 80),
  constraint ziel_datum check (zieldatum between date '2026-01-01' and date '2100-01-01'),
  constraint ziel_bedingungen check (jsonb_typeof(bedingungen) = 'array' and jsonb_array_length(bedingungen) between 1 and 36),
  constraint ziel_lerntage check (lerntage_woche between 1 and 7),
  constraint ziel_tempo check (tempo_art in ('lerntag', 'woche') and tempo_lerntage between 3 and 60 and tempo_wochen between 1 and 26
                               and mindest_lerntage between 1 and tempo_lerntage),
  constraint ziel_schwelle check (schwelle_tage between 0 and 60)
);
create unique index ziel_ein_aktuelles on schule.ziel (lernender_id) where status <> 'abgeloest';   -- je Kind höchstens ein aktuelles Ziel
alter table schule.ziel enable row level security;   -- nur über die api-Funktionen (security definer), wie die übrigen schule-Tabellen
revoke all on schule.ziel from public;
comment on table schule.ziel is 'ZD-S1: Ziele je Kind (Verlauf) – höchstens eines aktuell (aktiv oder erreicht); neues Ziel löst das alte ab (abgeloest); Bedingungen (Schulart, Klasse, Mindest-Prozent; UND), Lerntage je Woche, Tempo; Pausen aus schule.pause';
create table schule.ziel_cache (
  lernender_id bigint primary key,
  ziel_id bigint not null,                          -- gilt nur für dieses Ziel (neues Ziel / Ablösen -> nicht mehr gelesen)
  ergebnis jsonb not null,
  gerechnet_am timestamptz not null,
  stand_tag date not null                           -- Ortsdatum des Kindes bei der Rechnung
);
alter table schule.ziel_cache enable row level security;
revoke all on schule.ziel_cache from public;
comment on table schule.ziel_cache is 'ZD-S1: zuletzt gepflegtes Feld ziel je Kind – geschrieben nur von schule.ziel_pflegen; „Stand von gerechnet_am“, kein Gültigkeitsbeweis';
"""
TAB_SPALTEN = {'ziel': ['id', 'lernender_id', 'titel', 'status', 'erreicht_am', 'abgeloest_am', 'zieldatum', 'bedingungen', 'lerntage_woche', 'tempo_art',
                        'tempo_lerntage', 'tempo_wochen', 'mindest_lerntage', 'schwelle_tage', 'wer', 'am', 'geaendert_am', 'geaendert_von'],
               'ziel_cache': ['lernender_id', 'ziel_id', 'ergebnis', 'gerechnet_am', 'stand_tag']}

REGEL = ("Prozent je Bedingung wie schuljahr_stand.schularten (Etappen der Pflicht-Flüge der Klasse im Lehrplan der Schulart). Offene Etappen: "
         "Bedingungen mit 100 % = alle offenen Etappen ihrer Flüge, ein Flug zählt einmal; Bedingungen unter 100 % = fehlende Etappen bis zur Schwelle "
         "(aufgerundet) abzüglich der offenen Etappen ihrer Flüge, die schon in den 100-%-Bedingungen stehen; diese Reste werden addiert, höchstens "
         "bis zu den übrigen offenen Etappen ihrer Flüge. Kalender: jeder Tag außerhalb der Pausen zählt als n/7 Lerntag (n = Lerntage je Woche). "
         "verbleibende_lerntage = Tage ohne Pause von heute bis zum Zieldatum × n/7; noetig_je_lerntag = offene Etappen ÷ verbleibende_lerntage. "
         "Tempo 'lerntag' = eigene Landungen an den letzten Lerntagen (Tage mit Versuch) ÷ Zahl dieser Lerntage; Tempo 'woche' = eigene Landungen der "
         "letzten Kalenderwochen ÷ (Tage ohne Pause ÷ 7). Prognose = der Tag ohne Pause (ab heute), an dem die offenen Etappen bei diesem Tempo "
         "gelandet sind. Keine Tage ohne Pause mehr bis zum Zieldatum: hinterher ohne Prognose. Ohne Tempo bei einem Kind, das schon gelernt hat: "
         "hinterher ohne Prognose. Erreicht: geschafft, keine Prognose.")

# Eingabe prüfen und zu einem (nicht gespeicherten) Ziel-Datensatz machen – eine Stelle für Speichern und Vorschau.
# Zieldatum: JJJJ-MM-TT, nicht vor heute (Ortsdatum des Kindes), höchstens 5 Jahre voraus (Schulzeit Kl. 5–10; schließt infinity und Tippfehler aus).
ZE_BODY = """
declare z schule.ziel := p_alt; v_b jsonb := p_daten->'bedingungen'; v_e jsonb; v_sa text; v_kl int; v_pz int; v_neu jsonb; v_datum date; v_titel text;
  v_neu_ziel boolean := p_alt.id is null; v_heute date := p_heute; v_t text;   -- p_heute: Ortsdatum des fachlichen Zeitpunkts des Vorgangs
begin
  if v_neu_ziel then   -- Standardwerte; Einstellungen des bisherigen Ziels übernimmt der Aufrufer über p_alt
    z.lerntage_woche := coalesce(z.lerntage_woche, 5); z.tempo_art := coalesce(z.tempo_art, 'woche'); z.tempo_lerntage := coalesce(z.tempo_lerntage, 10);
    z.tempo_wochen := coalesce(z.tempo_wochen, 4); z.mindest_lerntage := coalesce(z.mindest_lerntage, 3); z.schwelle_tage := coalesce(z.schwelle_tage, 5);
    z.status := 'aktiv'; z.erreicht_am := null; z.abgeloest_am := null; z.titel := null;
  end if;
  z.lernender_id := p_l;
  if p_daten ? 'zieldatum' or v_neu_ziel then
    v_t := p_daten->>'zieldatum';
    if v_t is null then raise exception 'zieldatum fehlt' using errcode = 'P0001'; end if;
    if v_t !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' then raise exception 'zieldatum ist kein Datum (JJJJ-MM-TT)' using errcode = 'P0001'; end if;
    begin v_datum := v_t::date;
    exception when others then raise exception 'zieldatum ist kein Datum (JJJJ-MM-TT)' using errcode = 'P0001'; end;
    if v_datum < v_heute or v_datum > (v_heute + interval '5 years')::date then
      raise exception 'zieldatum muss zwischen heute und 5 Jahren voraus liegen' using errcode = 'P0001'; end if;
    z.zieldatum := v_datum;
  end if;
  if p_daten ? 'bedingungen' or v_neu_ziel then
    if jsonb_typeof(v_b) is distinct from 'array' or jsonb_array_length(v_b) not between 1 and 36 then
      raise exception 'bedingungen: Liste mit 1 bis 36 Einträgen {schulart, klasse, prozent}' using errcode = 'P0001'; end if;
    v_neu := '[]'::jsonb;
    for v_e in select * from jsonb_array_elements(v_b) loop
      v_sa := v_e->>'schulart';
      if v_sa is null or v_sa not in ('gym_by', 'rs_by', 'ib_myp') then raise exception 'Unbekannte Schulart %', coalesce(v_sa, '–') using errcode = 'P0001'; end if;
      if coalesce(v_e->>'klasse', '') !~ '^[0-9]{1,2}$' or coalesce(v_e->>'prozent', '') !~ '^[0-9]{1,3}$' then
        raise exception 'klasse und prozent müssen ganze Zahlen sein' using errcode = 'P0001'; end if;
      v_kl := (v_e->>'klasse')::int; v_pz := (v_e->>'prozent')::int;
      if v_kl not between 5 + (v_sa = 'ib_myp')::int and 10 then
        raise exception 'Klasse % gibt es in % nicht (IB: Klasse 6–10 = MYP-Jahr 1–5)', v_kl, v_sa using errcode = 'P0001'; end if;
      if v_pz not between 1 and 100 then raise exception 'prozent muss zwischen 1 und 100 liegen' using errcode = 'P0001'; end if;
      if exists (select 1 from jsonb_array_elements(v_neu) x where x->>'schulart' = v_sa and (x->>'klasse')::int = v_kl) then
        raise exception 'Bedingung % Klasse % doppelt', v_sa, v_kl using errcode = 'P0001'; end if;
      v_neu := v_neu || jsonb_build_object('schulart', v_sa, 'klasse', v_kl, 'prozent', v_pz);
    end loop;
    z.bedingungen := v_neu;
  end if;
  if p_daten ? 'titel' then
    v_titel := nullif(trim(coalesce(p_daten->>'titel', '')), '');
    if length(v_titel) > 80 then raise exception 'titel: höchstens 80 Zeichen' using errcode = 'P0001'; end if;
    z.titel := v_titel;
  end if;
  if coalesce(p_daten->>'lerntage_woche', '0') !~ '^[0-9]{1,2}$' or coalesce(p_daten->>'tempo_lerntage', '0') !~ '^[0-9]{1,2}$'
     or coalesce(p_daten->>'tempo_wochen', '0') !~ '^[0-9]{1,2}$' or coalesce(p_daten->>'mindest_lerntage', '0') !~ '^[0-9]{1,2}$'
     or coalesce(p_daten->>'schwelle_tage', '0') !~ '^[0-9]{1,2}$' then
    raise exception 'lerntage_woche, tempo_lerntage, tempo_wochen, mindest_lerntage, schwelle_tage: ganze Zahlen' using errcode = 'P0001'; end if;
  z.lerntage_woche := coalesce((p_daten->>'lerntage_woche')::int, z.lerntage_woche);
  z.tempo_lerntage := coalesce((p_daten->>'tempo_lerntage')::int, z.tempo_lerntage);
  z.tempo_wochen := coalesce((p_daten->>'tempo_wochen')::int, z.tempo_wochen);
  z.mindest_lerntage := coalesce((p_daten->>'mindest_lerntage')::int, z.mindest_lerntage);
  z.schwelle_tage := coalesce((p_daten->>'schwelle_tage')::int, z.schwelle_tage);
  z.tempo_art := coalesce(nullif(p_daten->>'tempo_art', ''), z.tempo_art);
  if z.tempo_art not in ('lerntag', 'woche') then raise exception 'tempo_art: lerntag oder woche' using errcode = 'P0001'; end if;
  if z.lerntage_woche not between 1 and 7 then raise exception 'lerntage_woche: 1 bis 7' using errcode = 'P0001'; end if;
  if z.tempo_lerntage not between 3 and 60 or z.tempo_wochen not between 1 and 26 or z.mindest_lerntage not between 1 and z.tempo_lerntage
     or z.schwelle_tage not between 0 and 60 then
    raise exception 'tempo_lerntage 3–60, tempo_wochen 1–26, mindest_lerntage 1–tempo_lerntage, schwelle_tage 0–60' using errcode = 'P0001'; end if;
  return z;
end
"""

# Tage ohne Pause in [von, bis] – Rechnung über die Pausen-Bereiche, keine Tagesreihe
ZFT_BODY = """
  select case when p_bis < p_von then 0
              else (p_bis - p_von + 1) - coalesce((select sum(upper(r) - lower(r)) from unnest(p_pausen * datemultirange(daterange(p_von, p_bis, '[]'))) r), 0)::int end;
"""

# n-ter Tag ohne Pause ab p_ab (p_ab mitgezählt); null, wenn er nach p_max läge. Schleife nur über die Pausen-Bereiche.
ZNT_BODY = """
declare d date := p_ab; v_rest int := p_n; r daterange;
begin
  if p_n is null or p_n < 1 then return null; end if;
  for r in select x from unnest(p_pausen) x where upper(x) > p_ab order by lower(x) loop
    if lower(r) > d then
      if lower(r) - d >= v_rest then d := d + v_rest - 1; return case when d > p_max then null else d end; end if;
      v_rest := v_rest - (lower(r) - d);
    end if;
    d := greatest(d, upper(r));
    if d > p_max then return null; end if;
  end loop;
  if p_max - d < v_rest - 1 then return null; end if;
  return d + v_rest - 1;
end
"""

# Rechnung aus einem Ziel-Datensatz (gespeichert oder Vorschau); schreibt nichts. p_pausen null = gespeicherte Pausen des Kindes, sonst [{von, bis}].
# p_zeit, p_zone: Rechenzeitpunkt und Zeitzone des Kindes, beide vom Aufrufer EINMAL je Vorgang festgehalten; heute/stand_tag, Kalender und
# Landungsdaten folgen daraus (Ortsdatum des Kindes zu p_zeit). Die fachliche Rechnung läuft in einem Snapshot (STABLE).
# status im Ergebnis: erreicht, wenn gespeichert erreicht ODER jetzt alle Bedingungen erfüllt (erreicht_gesichert sagt, ob schon festgehalten).
ZRA_BODY = """
declare v_heute date; v_tz text; v_b jsonb; v_voll int := 0; v_teil int := 0; v_rest int := 0; v_offen int;
  v_erreicht int; v_gesamt int; v_ohne int; v_frei int; v_verbl numeric; v_noetig_lt numeric; v_art text; v_p jsonb := '{}'::jsonb; v_tl date[];
  v_n_tage int; v_n_land int; v_von date; v_tage_ohne_pause int; v_je_lt numeric; v_je_wo numeric; v_schritte int; v_prog date; v_abstand int;
  v_lage text; v_grund text; v_k jsonb; v_pm datemultirange; v_n numeric := z.lerntage_woche::numeric / 7; v_status text; v_gesichert boolean;
  v_geschafft_am date; v_jemals boolean := exists (select 1 from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik');
begin
  if z.zieldatum is null or z.bedingungen is null then return null; end if;
  v_tz := coalesce(p_zone, 'UTC');   -- Zeitzone des Kindes vom Aufrufer (einmal je Vorgang gelesen), nicht erneut aus der Tabelle
  v_heute := (p_zeit at time zone v_tz)::date;
  v_pm := case when p_pausen is null
               then (select coalesce(range_agg(daterange(p.von, p.bis, '[]')), '{}'::datemultirange) from schule.pause p where p.lernender_id = p_l and p.geloescht_am is null)
               else (select coalesce(range_agg(daterange((x->>'von')::date, (x->>'bis')::date, '[]')), '{}'::datemultirange) from jsonb_array_elements(p_pausen) x) end;
  -- Flüge je Bedingung (Pflicht-Flüge mit Inhalt der Schulart und Klasse, SJ-S3) und offene Etappen
  with x as (select f.schulart, f.klasse, f.thema_id, f.etappen, f.gelandet from schule.schuljahr_fluege_alle(p_l, false) f where f.mit_einheit and f.pflicht),
  b as (select t.o::int nr, t.e->>'schulart' sa, (t.e->>'klasse')::int kl, (t.e->>'prozent')::int soll
          from jsonb_array_elements(z.bedingungen) with ordinality t(e, o)),
  bt as (select b.nr, x.thema_id from b join x on x.schulart = b.sa and x.klasse = b.kl),
  th as (select distinct on (x.thema_id) x.thema_id, greatest(0, x.etappen - x.gelandet) offen from x order by x.thema_id),
  bs as (select b.nr, b.sa, b.kl, b.soll, coalesce(sum(x.etappen), 0)::int e, coalesce(sum(x.gelandet), 0)::int g, count(x.thema_id)::int n
           from b left join x on x.schulart = b.sa and x.klasse = b.kl group by b.nr, b.sa, b.kl, b.soll),
  bd as (select bs.*, (bs.soll * bs.e + 99) / 100 ziel_et, greatest(0, (bs.soll * bs.e + 99) / 100 - bs.g) fehlt from bs),
  u as (select distinct bt.thema_id from bt join bd on bd.nr = bt.nr where bd.soll = 100 and bd.fehlt > 0),
  tl as (select bd.nr, greatest(0, bd.fehlt - coalesce((select sum(th.offen) from th where th.thema_id in (select bt.thema_id from bt where bt.nr = bd.nr)
                                                                                 and th.thema_id in (select u.thema_id from u)), 0))::int r
           from bd where bd.soll < 100 and bd.fehlt > 0)
  select (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select u.thema_id from u)),
         (select coalesce(sum(tl.r), 0)::int from tl),
         (select coalesce(sum(th.offen), 0)::int from th where th.thema_id in (select bt.thema_id from bt join tl on tl.nr = bt.nr)
                                                           and th.thema_id not in (select u.thema_id from u)),
         (select coalesce(jsonb_agg(jsonb_build_object('schulart', bd.sa, 'klasse', bd.kl, 'myp_jahr', case when bd.sa = 'ib_myp' then bd.kl - 5 end,
                    'soll_prozent', bd.soll, 'ist_prozent', case when bd.e > 0 then round(100.0 * bd.g / bd.e)::int end,
                    'fluege', bd.n, 'etappen_gesamt', bd.e, 'etappen_gelandet', bd.g, 'etappen_ziel', bd.ziel_et, 'etappen_fehlen', bd.fehlt,
                    'ohne_pflicht', bd.e = 0, 'erfuellt', bd.fehlt = 0) order by bd.nr), '[]'::jsonb) from bd)
    into v_voll, v_teil, v_rest, v_b;
  v_offen := v_voll + least(v_teil, v_rest);
  v_gesamt := jsonb_array_length(v_b);
  select count(*) filter (where (j->>'erfuellt')::boolean), count(*) filter (where (j->>'ohne_pflicht')::boolean) into v_erreicht, v_ohne
    from jsonb_array_elements(v_b) j;
  -- Status: gespeichert erreicht bleibt erreicht; aktiv und jetzt alles erfüllt = erreicht (noch nicht festgehalten)
  if z.status = 'erreicht' then v_status := 'erreicht'; v_gesichert := true; v_geschafft_am := z.erreicht_am;
  elsif v_offen = 0 then v_status := 'erreicht'; v_gesichert := false; v_geschafft_am := v_heute;
  else v_status := coalesce(z.status, 'aktiv'); v_gesichert := false; end if;
  -- verbleibende Lerntage: Tage ohne Pause von heute bis zum Zieldatum × n/7
  v_frei := schule.ziel_freie_tage(v_heute, z.zieldatum, v_pm);
  v_verbl := round(v_frei * v_n, 1);
  v_noetig_lt := case when v_status <> 'erreicht' and v_offen > 0 and v_frei > 0 then round(v_offen / (v_frei * v_n), 1) end;
  -- beide Tempo-Arten (Kind-Feld: nur die eingestellte, Lehrer-Feld: beide)
  foreach v_art in array array['lerntag', 'woche'] loop
    v_prog := null; v_abstand := null; v_grund := null; v_je_lt := null; v_je_wo := null; v_schritte := null; v_n_land := 0; v_tage_ohne_pause := null;
    if v_art = 'lerntag' then   -- die letzten n Lerntage (Tage mit Versuch, schule.lerntag)
      v_tl := array(select d.datum from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum <= v_heute
                     order by d.datum desc limit z.tempo_lerntage);
      v_von := (select min(x) from unnest(v_tl) x);
    else                        -- die letzten n Kalenderwochen bis heute, Pausentage ausgenommen
      v_von := v_heute - 7 * z.tempo_wochen + 1;
      v_tage_ohne_pause := schule.ziel_freie_tage(v_von, v_heute, v_pm);
      v_tl := array(select d.datum from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum between v_von and v_heute
                       and not (d.datum <@ v_pm));
    end if;
    v_n_tage := coalesce(cardinality(v_tl), 0);
    select count(*) into v_n_land from schule.karte_stand k
     where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null
       and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am
       and (k.sitzt_am at time zone v_tz)::date = any(v_tl);
    if v_art = 'lerntag' then
      if v_n_tage > 0 then v_je_lt := v_n_land::numeric / v_n_tage; v_je_wo := v_je_lt * z.lerntage_woche; end if;
    elsif v_tage_ohne_pause > 0 then
      v_je_wo := v_n_land::numeric / (v_tage_ohne_pause / 7.0); v_je_lt := v_je_wo / z.lerntage_woche;
    end if;
    if v_status = 'erreicht' then null;                                   -- geschafft: keine Prognose
    elsif v_frei = 0 then v_grund := 'keine_lerntage_mehr';               -- Zieldatum vorbei oder nur noch Pausen: keine Prognose
    elsif not v_jemals then v_grund := 'noch_kein_lerntag';
    elsif v_n_tage < z.mindest_lerntage then v_grund := 'zu_wenig_lerntage';
    elsif v_n_land = 0 then v_grund := 'keine_landung';
    else   -- k-ter Tag ohne Pause ab heute; je Tag schafft das Kind je_woche ÷ 7
      v_schritte := ceil(v_offen / (v_je_wo / 7))::int;
      v_prog := schule.ziel_nter_freier_tag(v_heute, v_schritte, v_pm, v_heute + 1500);
      if v_prog is null then v_grund := 'zu_weit'; else v_abstand := v_prog - z.zieldatum; end if;
    end if;
    v_lage := case when v_status = 'erreicht' then 'geschafft'
                   when v_grund in ('keine_lerntage_mehr', 'zu_wenig_lerntage', 'keine_landung') then 'hinterher'
                   when v_prog is null then 'keine_prognose'
                   when v_abstand < -z.schwelle_tage then 'schneller' when v_abstand > z.schwelle_tage then 'hinterher' else 'im_plan' end;
    v_p := v_p || jsonb_build_object(v_art, jsonb_build_object('tempo_art', v_art, 'prognose_datum', v_prog, 'tage_abstand', v_abstand, 'lage', v_lage, 'grund', v_grund,
      'tempo', jsonb_build_object('etappen_je_lerntag', round(v_je_lt, 1), 'etappen_je_woche', round(v_je_wo, 1), 'landungen', v_n_land, 'lerntage', v_n_tage,
                                  'von', v_von, 'bis', v_heute, 'fenster', case when v_art = 'lerntag' then z.tempo_lerntage else z.tempo_wochen end,
                                  'fenster_einheit', case when v_art = 'lerntag' then 'lerntage' else 'wochen' end, 'tage_ohne_pause', v_tage_ohne_pause),
      'tage_ohne_pause_noetig', v_schritte));
  end loop;
  v_k := v_p->z.tempo_art;
  return jsonb_build_object(
    'ziel_id', z.id, 'titel', z.titel, 'status', v_status, 'erreicht_gesichert', v_gesichert, 'zieldatum', z.zieldatum, 'tempo_art', z.tempo_art,
    'prognose_datum', v_k->'prognose_datum', 'tage_abstand', v_k->'tage_abstand', 'lage', v_k->'lage', 'grund', v_k->'grund', 'tempo', v_k->'tempo',
    'geschafft_am', v_geschafft_am,
    'offene_etappen', v_offen, 'wieder_offen', case when v_status = 'erreicht' then v_offen else 0 end,
    'offene_etappen_teile', jsonb_build_object('voll', v_voll, 'teilweise', least(v_teil, v_rest)),
    'verbleibende_tage_ohne_pause', v_frei, 'verbleibende_lerntage', v_verbl, 'noetig_je_lerntag', v_noetig_lt,
    'kalender', jsonb_build_object('lerntage_woche', z.lerntage_woche, 'schwelle_tage', z.schwelle_tage, 'mindest_lerntage', z.mindest_lerntage,
                                   'pausen', (select coalesce(jsonb_agg(jsonb_build_object('von', lower(r), 'bis', upper(r) - 1) order by lower(r)), '[]'::jsonb)
                                                from unnest(v_pm) r where upper(r) - 1 >= v_heute)),
    'bedingungen', v_b, 'bedingungen_erfuellt', v_erreicht, 'bedingungen_gesamt', v_gesamt, 'bedingungen_ohne_pflicht', v_ohne,
    'alle_erfuellt', v_offen = 0, 'heute', v_heute, 'gerechnet_am', p_zeit, 'stand_tag', v_heute,
    'prognosen', v_p,
    'regel', REGELTEXT);
end
""".replace('REGELTEXT', sq(REGEL))

ZR_BODY = """
  select schule.ziel_rechnen_aus(p_l, z, null, clock_timestamp(), coalesce(l.zeitzone, 'UTC'))
    from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.lernender_id = p_l and z.status <> 'abgeloest';
"""

# Reine Lesefunktion (für schule_konto und schule_uebersicht, beide STABLE): liefert das zuletzt GEPFLEGTE Ergebnis des aktuellen Ziels mit
# gerechnet_am, stand_tag und stand_heute (stand_tag = heute). Rechnet nicht und schreibt nie; behauptet keine Aktualität.
# Ohne abgelegtes Ergebnis (Sonderfall, z. B. direkt in der Datenbank angelegt): Grunddaten des Ziels mit lage 'wird_berechnet'.
ZA_BODY = """
  select case when c.ziel_id is not null
              then c.ergebnis || jsonb_build_object('gerechnet_am', c.gerechnet_am, 'stand_tag', c.stand_tag,
                                                    'stand_heute', c.stand_tag = (coalesce(p_zeit, clock_timestamp()) at time zone coalesce(p_zone, l.zeitzone, 'UTC'))::date)
              else jsonb_build_object('ziel_id', z.id, 'titel', z.titel, 'status', z.status, 'erreicht_gesichert', z.status = 'erreicht', 'zieldatum', z.zieldatum,
                                      'tempo_art', z.tempo_art, 'lage', 'wird_berechnet', 'geschafft_am', z.erreicht_am, 'bedingungen_gesamt', jsonb_array_length(z.bedingungen),
                                      'gerechnet_am', null, 'stand_tag', null, 'stand_heute', false) end
    from schule.ziel z join schule.lernender l on l.id = z.lernender_id
    left join schule.ziel_cache c on c.lernender_id = z.lernender_id and c.ziel_id = z.id
   where z.lernender_id = p_l and z.status <> 'abgeloest';
"""

# Einzige Stelle, die rechnet und ablegt: sperrt den Lernenden (wie setzen/ablösen), liest das Ziel NACH der Sperre und rechnet in EINER Anweisung
# (ziel_rechnen_aus und alles darunter sind STABLE und sehen damit einen einzigen Snapshot). Hält „erreicht“ fest und legt das Ergebnis mit
# gerechnet_am/stand_tag ab. Aufgerufen von schule_ziel_setzen und api.schule_ziel_pflegen (Kind nach einer Landung / beim Öffnen der Karte, Lehrer).
ZP_BODY = """
declare z schule.ziel; r jsonb; v_zeit timestamptz; v_tz text;
begin
  select coalesce(l.zeitzone, 'UTC') into v_tz from schule.lernender l where l.id = p_l for update;
  v_zeit := coalesce(p_zeit, clock_timestamp());   -- fachlicher Zeitpunkt NACH Erwerb der Sperre (oder der des aufrufenden Vorgangs, z. B. Setzen)
  select * into z from schule.ziel where lernender_id = p_l and status <> 'abgeloest';
  if not found then return null; end if;
  r := schule.ziel_rechnen_aus(p_l, z, null, v_zeit, v_tz);   -- Zone unter der Sperre gelesen
  if z.status = 'aktiv' and r->>'status' = 'erreicht' then
    update schule.ziel set status = 'erreicht', erreicht_am = (r->>'geschafft_am')::date where id = z.id and status = 'aktiv';
    r := r || jsonb_build_object('erreicht_gesichert', true);
  end if;
  insert into schule.ziel_cache (lernender_id, ziel_id, ergebnis, gerechnet_am, stand_tag)
  values (p_l, z.id, r - 'gerechnet_am' - 'stand_tag', (r->>'gerechnet_am')::timestamptz, (r->>'stand_tag')::date)
    on conflict (lernender_id) do update set ziel_id = excluded.ziel_id, ergebnis = excluded.ergebnis, gerechnet_am = excluded.gerechnet_am, stand_tag = excluded.stand_tag;
  -- stand_heute: Regel wie im Abruf – stand_tag = Ortsdatum beim Ausliefern (Kalendertag, nicht Aktualität)
  return r || jsonb_build_object('stand_heute', (r->>'stand_tag')::date = (clock_timestamp() at time zone coalesce(v_tz, 'UTC'))::date);
end
"""

LEITER = """
  perform schule.wer_tn(p_schluessel);
  if not schule.ist_leiter(p_schluessel) then raise exception 'Nur Eltern oder Lehrer' using errcode = 'P0001'; end if;
  if v_l is null or not exists (select 1 from schule.lernender l where l.id = v_l) then raise exception 'Kind nicht gefunden' using errcode = 'P0001'; end if;
  v_wer := 'tn:' || schule.zugriff(p_schluessel, v_l);"""

BASIS = """
  if v_id is not null and v_alt.id is distinct from v_id then
    raise exception 'Ziel % ist nicht das aktuelle Ziel dieses Kindes', v_id using errcode = 'P0001'; end if;
  if v_id is not null and v_alt.status = 'erreicht' then
    raise exception 'Das Ziel ist schon erreicht – bitte ein neues Ziel anlegen' using errcode = 'P0001'; end if;
  if v_id is null then   -- neues Ziel: Einstellungen (nicht Datum/Bedingungen/Titel) vom bisherigen übernehmen, sonst Standard
    v_basis.lerntage_woche := v_alt.lerntage_woche; v_basis.tempo_art := v_alt.tempo_art; v_basis.tempo_lerntage := v_alt.tempo_lerntage;
    v_basis.tempo_wochen := v_alt.tempo_wochen; v_basis.mindest_lerntage := v_alt.mindest_lerntage; v_basis.schwelle_tage := v_alt.schwelle_tage;
  else
    v_basis := v_alt;
  end if;
  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);"""

ZS_BODY = """
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint := nullif(p_daten->>'ziel_id', '')::bigint; v_wer text;
  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_zeit timestamptz; v_heute date;
begin""" + LEITER + """
  perform 1 from schule.lernender where id = v_l for update;   -- Setzen, Ablösen und Pflegen für dasselbe Kind nacheinander
  v_zeit := clock_timestamp();                                 -- EIN fachlicher Zeitpunkt nach der Sperre: Prüfung, Ablage, erste Rechnung
  v_heute := (v_zeit at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC'))::date;
  select * into v_alt from schule.ziel where lernender_id = v_l and status <> 'abgeloest';""" + BASIS + """
  if v_id is not null then   -- aktives Ziel ändern (wirkt sofort auf die Rechnung)
    update schule.ziel set zieldatum = z.zieldatum, bedingungen = z.bedingungen, titel = z.titel, lerntage_woche = z.lerntage_woche, tempo_art = z.tempo_art,
      tempo_lerntage = z.tempo_lerntage, tempo_wochen = z.tempo_wochen, mindest_lerntage = z.mindest_lerntage, schwelle_tage = z.schwelle_tage,
      geaendert_am = v_zeit, geaendert_von = v_wer
     where id = v_id;
  else                       -- neues Ziel: das bisherige (aktiv oder erreicht) wird abgelöst, nicht gelöscht
    update schule.ziel set status = 'abgeloest', abgeloest_am = v_zeit, geaendert_von = v_wer where id = v_alt.id;
    insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, lerntage_woche, tempo_art, tempo_lerntage, tempo_wochen, mindest_lerntage, schwelle_tage, wer, am)
    values (v_l, z.titel, z.zieldatum, z.bedingungen, z.lerntage_woche, z.tempo_art, z.tempo_lerntage, z.tempo_wochen, z.mindest_lerntage, z.schwelle_tage, v_wer, v_zeit)
    returning id into v_id;
  end if;
  return jsonb_build_object('ok', true, 'ziel_id', v_id, 'abgeloest', case when p_daten->>'ziel_id' is null then v_alt.id end,
    'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date, 'ziel', schule.ziel_pflegen(v_l, v_zeit));
end
"""

# Vorschau: dieselbe Prüfung (auch: erreichtes Ziel nicht änderbar) und dieselbe Rechnung wie das gespeicherte Ziel, schreibt nichts.
ZV_BODY = """
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint := nullif(p_daten->>'ziel_id', '')::bigint; v_wer text;
  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_p jsonb := p_daten->'pausen'; v_x jsonb; v_zeit timestamptz := clock_timestamp(); v_heute date; v_zone text;
begin""" + LEITER + """
  v_zone := coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC');   -- Zeitzone EINMAL je Vorgang
  v_heute := (v_zeit at time zone v_zone)::date;                                            -- EIN fachlicher Zeitpunkt
  select * into v_alt from schule.ziel where lernender_id = v_l and status <> 'abgeloest';
  if v_p is not null then
    if jsonb_typeof(v_p) <> 'array' or jsonb_array_length(v_p) > 50 then raise exception 'pausen: Liste [{von, bis}]' using errcode = 'P0001'; end if;
    for v_x in select * from jsonb_array_elements(v_p) loop
      if coalesce(v_x->>'von', '') !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' or coalesce(v_x->>'bis', '') !~ '^[0-9]{4}-[0-9]{2}-[0-9]{2}$' then
        raise exception 'pausen: von/bis als JJJJ-MM-TT' using errcode = 'P0001'; end if;
      if (v_x->>'bis')::date < (v_x->>'von')::date or (v_x->>'bis')::date - (v_x->>'von')::date > 366 then
        raise exception 'pausen: bis nicht vor von, höchstens 366 Tage' using errcode = 'P0001'; end if;
    end loop;
  end if;""" + BASIS + """
  z.id := v_id;
  return jsonb_build_object('ok', true, 'vorschau', true, 'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,
    'ziel', (select r || jsonb_build_object('stand_heute', (r->>'stand_tag')::date = (clock_timestamp() at time zone v_zone)::date)
               from (select schule.ziel_rechnen_aus(v_l, z, v_p, v_zeit, v_zone) r) x));   -- stand_heute: Regel wie in der Pflege
end
"""

ZB_BODY = """
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_id bigint; v_wer text;
begin""" + LEITER + """
  perform 1 from schule.lernender where id = v_l for update;
  update schule.ziel set status = 'abgeloest', abgeloest_am = clock_timestamp(), geaendert_von = v_wer
   where lernender_id = v_l and status <> 'abgeloest' returning id into v_id;
  return jsonb_build_object('ok', true, 'abgeloest', v_id);
end
"""

ZL_BODY = """
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; v_wer text; v_zeit timestamptz := clock_timestamp(); v_heute date; v_zone text;
begin""" + LEITER + """
  v_zone := coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC');   -- Zeitzone EINMAL je Vorgang
  v_heute := (v_zeit at time zone v_zone)::date;                                            -- EIN Zeitpunkt für Grenzen und stand_heute
  -- die Antwort ist EINE Anweisung (ein Snapshot): Ziel, Verlauf und Pausen passen zueinander
  return jsonb_build_object('ok', true,
    'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,   -- Grenzen für das Zieldatum (Setzen prüft mit seinem eigenen Zeitpunkt)
    'ziel', schule.ziel_abruf(v_l, v_zeit, v_zone),
    'verlauf', (select coalesce(jsonb_agg(jsonb_build_object('ziel_id', z.id, 'titel', z.titel, 'status', z.status, 'zieldatum', z.zieldatum,
                  'bedingungen', z.bedingungen, 'erreicht_am', z.erreicht_am, 'abgeloest_am', z.abgeloest_am, 'lerntage_woche', z.lerntage_woche,
                  'tempo_art', z.tempo_art, 'tempo_lerntage', z.tempo_lerntage, 'tempo_wochen', z.tempo_wochen, 'mindest_lerntage', z.mindest_lerntage,
                  'schwelle_tage', z.schwelle_tage, 'am', z.am, 'geaendert_am', z.geaendert_am) order by z.id desc), '[]'::jsonb)
                  from schule.ziel z where z.lernender_id = v_l),
    'standard', jsonb_build_object('lerntage_woche', 5, 'tempo_art', 'woche', 'tempo_lerntage', 10, 'tempo_wochen', 4, 'mindest_lerntage', 3, 'schwelle_tage', 5),
    'pausen', (select coalesce(jsonb_agg(jsonb_build_object('id', p.id, 'von', p.von, 'bis', p.bis, 'grund', p.grund) order by p.von), '[]'::jsonb)
                 from schule.pause p where p.lernender_id = v_l and p.geloescht_am is null));
end
"""

# Schreibfähiger Zeitpunkt für Kinder: die App ruft das nach einer Landung (Antwort mit karte.sitzt) und beim Öffnen der Reisekarte auf.
# Das Kind darf nur für sich selbst pflegen (schule.zugriff); es ändert dabei nichts am Ziel außer dem Übergang aktiv -> erreicht.
ZPA_BODY = """
declare v_l bigint := nullif(p_daten->>'lernender_id', '')::bigint; r jsonb;
begin
  perform schule.zugriff(p_schluessel, v_l);
  r := schule.ziel_pflegen(v_l);
  return jsonb_build_object('ok', true, 'ziel', case when schule.ist_leiter(p_schluessel) then r else r""" + KIND_OHNE + """ end);
end
"""

API = " returns jsonb language plpgsql security definer set search_path to ''\nas $function$"
KOEPFE = {
    ZE: "create function schule.ziel_eingabe(p_l bigint, p_daten jsonb, p_alt schule.ziel, p_heute date)\n returns schule.ziel language plpgsql stable set search_path to ''\nas $function$",
    ZFT: "create function schule.ziel_freie_tage(p_von date, p_bis date, p_pausen datemultirange)\n returns integer language sql immutable set search_path to ''\nas $function$",
    ZNT: "create function schule.ziel_nter_freier_tag(p_ab date, p_n integer, p_pausen datemultirange, p_max date)\n returns date language plpgsql immutable set search_path to ''\nas $function$",
    ZRA: "create function schule.ziel_rechnen_aus(p_l bigint, z schule.ziel, p_pausen jsonb, p_zeit timestamp with time zone, p_zone text)\n returns jsonb language plpgsql stable set search_path to ''\nas $function$",
    ZR: "create function schule.ziel_rechnen(p_l bigint)\n returns jsonb language sql stable set search_path to ''\nas $function$",
    ZA: "create function schule.ziel_abruf(p_l bigint, p_zeit timestamp with time zone default null, p_zone text default null)\n returns jsonb language sql stable set search_path to ''\nas $function$",
    ZP: "create function schule.ziel_pflegen(p_l bigint, p_zeit timestamp with time zone default null)\n returns jsonb language plpgsql volatile set search_path to ''\nas $function$",
    ZS: "create function api.schule_ziel_setzen(p_schluessel text, p_daten jsonb)\n" + API,
    ZV: "create function api.schule_ziel_vorschau(p_schluessel text, p_daten jsonb)\n" + API,
    ZL: "create function api.schule_ziel_lesen(p_schluessel text, p_daten jsonb)\n" + API,
    ZB: "create function api.schule_ziel_abloesen(p_schluessel text, p_daten jsonb)\n" + API,
    ZPA: "create function api.schule_ziel_pflegen(p_schluessel text, p_daten jsonb)\n" + API,
}
KOERPER = {ZE: ZE_BODY, ZFT: ZFT_BODY, ZNT: ZNT_BODY, ZRA: ZRA_BODY, ZR: ZR_BODY, ZA: ZA_BODY, ZP: ZP_BODY,
           ZS: ZS_BODY, ZV: ZV_BODY, ZL: ZL_BODY, ZB: ZB_BODY, ZPA: ZPA_BODY}   # Reihenfolge = Anlegen
KOMMENTARE = {
    ZE: 'ZD-S1: Eingabe eines Ziels prüfen und als (nicht gespeicherten) Datensatz liefern – eine Stelle für Speichern und Vorschau',
    ZFT: 'ZD-S1: Tage ohne Pause in [von, bis] (Rechnung über die Pausen-Bereiche)',
    ZNT: 'ZD-S1: n-ter Tag ohne Pause ab einem Tag (Schleife über die Pausen-Bereiche), null nach p_max',
    ZRA: 'ZD-S1: Feld ziel aus einem Ziel-Datensatz rechnen – nur lesen; für Abruf, Pflege und Vorschau',
    ZR: 'ZD-S1: Feld ziel des aktuellen Ziels eines Kindes rechnen (ohne Cache) – nur lesen',
    ZA: 'ZD-S1: Feld ziel lesen (schule_konto, schule_uebersicht) – zuletzt gepflegtes Ergebnis mit gerechnet_am/stand_tag; rechnet und schreibt nie',
    ZP: 'ZD-S1: Feld ziel pflegen – einzige rechnende und ablegende Stelle: unter der Sperre des Lernenden in einem Snapshot rechnen, „erreicht“ festhalten, ablegen',
    ZS: 'ZD-S1: Ziel je Kind anlegen (löst das bisherige ab) oder das aktive Ziel ändern (ziel_id) – nur Eltern/Lehrer mit Zugriff auf das Kind',
    ZV: 'ZD-S1: Vorschau eines Ziels vor dem Speichern – gleiche Prüfung und Rechnung wie schule_ziel_setzen, schreibt nichts (nur Eltern/Lehrer)',
    ZL: 'ZD-S1: aktuelles Feld ziel, Verlauf aller Ziele, Standardwerte und Pausen eines Kindes lesen (nur Eltern/Lehrer)',
    ZB: 'ZD-S1: aktuelles Ziel eines Kindes ablösen ohne neues (nur Eltern/Lehrer); bleibt im Verlauf',
    ZPA: 'ZD-S1: Feld ziel pflegen (Kind für sich selbst nach einer Landung, Eltern/Lehrer) – hält „erreicht“ fest und legt den Cache ab',
}


def stand():
    sj = SJ.stand()
    for t in KOERPER.values():
        assert '$zd1' not in t and '$zdx$' not in t and '$function$' not in t
    return {'sj_ss': sj['ss'][1], 'sj_fa': sj['fa'], **{f: md5(b) for f, b in KOERPER.items()}}


PFLICHT = r"""
  -- ---------- für ALLE Lernenden: ziel ohne aktives Ziel null; Cache und Rechnung gleich ----------
  for r in select l.id from schule.lernender l order by l.id loop
    if not exists (select 1 from schule.ziel z where z.lernender_id = r.id and z.status <> 'abgeloest') and schule.ziel_abruf(r.id) is not null then
      raise exception 'ZD-S1 ABBRUCH – nichts geändert: Lernender % ohne Ziel liefert ein Feld ziel', r.id; end if;
    n_l := n_l + 1;
  end loop;
"""

VERGLEICH = r"""
  -- ---------- Konto und Übersicht: bisherige Felder für ALLE Lernenden gleich (Kopien ohne Anmeldung, nur in dieser Transaktion) ----------
  v_ko_alt := replace(v_ko_alt, 'FUNCTION api.schule_konto(', 'FUNCTION pg_temp.zd_konto_alt(');
  v_ko_neu := replace(pg_get_functiondef(to_regprocedure('api.schule_konto(text, jsonb)')), 'FUNCTION api.schule_konto(', 'FUNCTION pg_temp.zd_konto_neu(');
  v_ue_alt := replace(v_ue_alt, 'FUNCTION api.schule_uebersicht(', 'FUNCTION pg_temp.zd_ueb_alt(');
  v_ue_neu := replace(pg_get_functiondef(to_regprocedure('api.schule_uebersicht(text, jsonb)')), 'FUNCTION api.schule_uebersicht(', 'FUNCTION pg_temp.zd_ueb_neu(');
  v_ko_alt := replace(v_ko_alt, 'perform schule.zugriff(p_schluessel, v_l);', ''); v_ko_neu := replace(v_ko_neu, 'perform schule.zugriff(p_schluessel, v_l);', '');
  v_ue_kind := replace(replace(replace(v_ue_neu, 'v_tn := schule.wer_tn(p_schluessel);', 'v_tn := null;'), 'v_leiter := schule.ist_leiter(p_schluessel);', 'v_leiter := false;'),
                       'schule.sieht(p_schluessel, l.id)', 'true');
  v_ue_kind := replace(v_ue_kind, 'FUNCTION pg_temp.zd_ueb_neu(', 'FUNCTION pg_temp.zd_ueb_kind(');
  v_ue_alt := replace(replace(replace(v_ue_alt, 'v_tn := schule.wer_tn(p_schluessel);', 'v_tn := null;'), 'v_leiter := schule.ist_leiter(p_schluessel);', 'v_leiter := true;'),
                      'schule.sieht(p_schluessel, l.id)', 'true');
  v_ue_neu := replace(replace(replace(v_ue_neu, 'v_tn := schule.wer_tn(p_schluessel);', 'v_tn := null;'), 'v_leiter := schule.ist_leiter(p_schluessel);', 'v_leiter := true;'),
                      'schule.sieht(p_schluessel, l.id)', 'true');
  v_vergl := '';
  if n_z = 0 then raise exception 'ZD-S1 PROBELAUF ABBRUCH: kein Lernender mit Klasse – Vergleich mit aktivem Ziel nicht möglich'; end if;
  if position('p_schluessel' in replace(substr(v_ko_alt, position('$function$' in v_ko_alt)), 'p_schluessel text', '')) = 0 then
    execute v_ko_alt; execute v_ko_neu;
    for r in select l.id from schule.lernender l order by l.id loop
      v_a := pg_temp.zd_konto_neu('-', jsonb_build_object('lernender_id', r.id));      -- erster Aufruf (einmalige Nebenwirkungen des Kontos)
      for i in 1 .. 5 loop   -- je Kind 5 Paare vorher/nachher, Probe-Ziele aktiv
        t := clock_timestamp(); v_a := pg_temp.zd_konto_alt('-', jsonb_build_object('lernender_id', r.id));
        v_ms_alt := v_ms_alt || extract(epoch from clock_timestamp() - t) * 1000;
        t := clock_timestamp(); v_n := pg_temp.zd_konto_neu('-', jsonb_build_object('lernender_id', r.id));
        v_ms_neu := v_ms_neu || extract(epoch from clock_timestamp() - t) * 1000;
      end loop;
      -- mit Probe-Ziel: gefülltes Kind-Feld mit der Ziel-ID, ohne Lehrer-Felder
      if exists (select 1 from schule.ziel z where z.lernender_id = r.id and z.status <> 'abgeloest') then
        if v_n->'ziel' is null or v_n->'ziel' = 'null'::jsonb
           or (v_n->'ziel'->>'ziel_id')::bigint is distinct from (select z.id from schule.ziel z where z.lernender_id = r.id and z.status <> 'abgeloest')
           or (v_n->'ziel') ? 'prognosen' or (v_n->'ziel') ? 'wieder_offen' then
          raise exception 'ZD-S1 PROBELAUF ABBRUCH: Lernender %: Konto ohne gefülltes Kind-Feld ziel', r.id; end if;
        n_gefuellt := n_gefuellt + 1;
      end if;
      if (v_n - 'ziel')::text is distinct from v_a::text or (v_n->'ziel')::text is distinct from coalesce(schule.ziel_abruf(r.id) - 'prognosen' - 'wieder_offen', 'null'::jsonb)::text then
        raise exception 'ZD-S1 ABBRUCH – nichts geändert: Lernender %: Konto-Abruf vorher ≠ nachher (ohne ziel)', r.id; end if;
    end loop;
    v_vergl := 'Konto für alle Lernenden verglichen';
  else
    v_vergl := 'Konto: Anmeldeprüfung nicht ersetzbar, nur Textvergleich';
  end if;
  if position('p_schluessel' in replace(substr(v_ue_alt, position('$function$' in v_ue_alt)), 'p_schluessel text', '')) = 0 then
    execute v_ue_alt; execute v_ue_neu;
    v_a := pg_temp.zd_ueb_neu('-', '{}'::jsonb);
    v_a := pg_temp.zd_ueb_alt('-', '{}'::jsonb); v_n := pg_temp.zd_ueb_neu('-', '{}'::jsonb);
    -- Leiter-Sicht: bei jedem Kind mit Probe-Ziel ein gefülltes Feld mit prognosen und wieder_offen
    if exists (select 1 from jsonb_array_elements(v_n->'lernende') b
                where exists (select 1 from schule.ziel z where z.lernender_id = (b->>'id')::bigint and z.status <> 'abgeloest')
                  and (b->'ziel' = 'null'::jsonb or not ((b->'ziel') ? 'prognosen') or not ((b->'ziel') ? 'wieder_offen') or not ((b->'ziel') ? 'ziel_id'))) then
      raise exception 'ZD-S1 ABBRUCH – nichts geändert: Übersicht (Leiter) ohne volles Feld ziel'; end if;
    if jsonb_array_length(coalesce(v_a->'lernende', '[]')) <> jsonb_array_length(coalesce(v_n->'lernende', '[]'))
       or (v_n - 'lernende')::text is distinct from (v_a - 'lernende')::text
       or exists (select 1 from jsonb_array_elements(v_a->'lernende') with ordinality a(j, o) join jsonb_array_elements(v_n->'lernende') with ordinality b(j, o) using (o)
                   where (b.j - 'ziel')::text is distinct from a.j::text or (b.j->'ziel')::text is distinct from coalesce(schule.ziel_abruf((a.j->>'id')::bigint), 'null'::jsonb)::text) then
      raise exception 'ZD-S1 ABBRUCH – nichts geändert: Übersicht vorher ≠ nachher (ohne ziel)'; end if;
    -- Kind-Sicht (v_leiter false): ziel wie im Konto, ohne prognosen und wieder_offen
    execute v_ue_kind;
    v_n := pg_temp.zd_ueb_kind('-', '{}'::jsonb);
    if exists (select 1 from jsonb_array_elements(v_n->'lernende') b
                where exists (select 1 from schule.ziel z where z.lernender_id = (b->>'id')::bigint and z.status <> 'abgeloest')
                  and (b->'ziel' = 'null'::jsonb or not ((b->'ziel') ? 'ziel_id'))) then
      raise exception 'ZD-S1 ABBRUCH – nichts geändert: Übersicht (Kind) ohne gefülltes Feld ziel'; end if;
    if exists (select 1 from jsonb_array_elements(v_n->'lernende') b
                where (b->'ziel')::text is distinct from coalesce(schule.ziel_abruf((b->>'id')::bigint) - 'prognosen' - 'wieder_offen', 'null'::jsonb)::text
                   or (b->'ziel') ? 'prognosen' or (b->'ziel') ? 'wieder_offen') then
      raise exception 'ZD-S1 ABBRUCH – nichts geändert: Übersicht in der Kind-Sicht mit Lehrer-Feldern'; end if;
    v_vergl := v_vergl || '; Übersicht verglichen (Leiter- und Kind-Sicht)';
  else
    v_vergl := v_vergl || '; Übersicht: nur Textvergleich';
  end if;
"""

SELBSTTEST = r"""
  -- ---------- Selbsttests (nur im Probelauf): Ziele NUR in dieser Transaktion für alle Lernenden mit Klasse ----------
  for r in select l.id, coalesce(l.schulart, 'gym_by') sa, l.klasse kl from schule.lernender l where l.klasse is not null order by l.id loop
    insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, wer)
    select r.id, 'Probe', schule.kind_heute(r.id) + 60,
           (select jsonb_agg(jsonb_build_object('schulart', s, 'klasse', greatest(r.kl, case when s = 'ib_myp' then 6 else 5 end), 'prozent', 100))
              from unnest(array['gym_by', 'rs_by', 'ib_myp']) s)
           || jsonb_build_array(jsonb_build_object('schulart', r.sa, 'klasse', least(r.kl + 1, 10), 'prozent', 50)), 'ZD-S1 Probe'
     where not exists (select 1 from schule.ziel z where z.lernender_id = r.id and z.status <> 'abgeloest');
    if not found then continue; end if;
    v_z := schule.ziel_pflegen(r.id);
    v_s := schule.schuljahr_stand(r.id);
    -- (1) Ist-Prozent je Bedingung = schuljahr_stand.schularten
    if exists (select 1 from jsonb_array_elements(v_z->'bedingungen') b
                where (b->'ist_prozent')::text is distinct from
                      (select (k->'prozent')::text from jsonb_array_elements(v_s->'schularten'->(b->>'schulart')->'klassen') k
                        where (k->>'klasse')::int = (b->>'klasse')::int)) then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (1): Lernender %: Ist-Prozent ≠ schuljahr_stand', r.id; end if;
    -- (2) offene Etappen: mindestens die größte Lücke, höchstens die Summe der Lücken; 0 genau wenn alle erfüllt
    if (v_z->>'offene_etappen')::int < (select coalesce(max((b->>'etappen_fehlen')::int), 0) from jsonb_array_elements(v_z->'bedingungen') b)
       or (v_z->>'offene_etappen')::int > (select coalesce(sum((b->>'etappen_fehlen')::int), 0) from jsonb_array_elements(v_z->'bedingungen') b)
       or ((v_z->>'offene_etappen')::int = 0) <> (v_z->>'bedingungen_erfuellt' = v_z->>'bedingungen_gesamt') then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (2): Lernender %: offene Etappen % außerhalb der Grenzen', r.id, v_z->>'offene_etappen'; end if;
    -- (3) der reine Abruf liefert genau das Gepflegte, mit gerechnet_am/stand_tag und stand_heute
    if schule.ziel_abruf(r.id)::text is distinct from v_z::text or not (v_z->>'stand_heute')::boolean or v_z->>'gerechnet_am' is null
       or not exists (select 1 from schule.ziel_cache c join schule.ziel z on z.id = c.ziel_id where c.lernender_id = r.id and z.status <> 'abgeloest') then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (3): Lernender %: Abruf ≠ Gepflegtes', r.id; end if;
    -- (4) Rechnung = Gepflegtes; Lage passt zum Abstand
    if (schule.ziel_rechnen(r.id) - 'gerechnet_am' - 'stand_tag')::text is distinct from (v_z - 'gerechnet_am' - 'stand_tag' - 'stand_heute')::text then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (4): Lernender %: Cache ≠ Rechnung', r.id; end if;
    if v_z->>'lage' not in ('geschafft', 'schneller', 'im_plan', 'hinterher', 'keine_prognose')
       or (v_z->>'lage' = 'keine_prognose' and v_z->'prognose_datum' <> 'null'::jsonb)
       or (v_z->>'lage' in ('schneller', 'im_plan') and v_z->'prognose_datum' = 'null'::jsonb)
       or (v_z->>'lage' = 'geschafft' and (v_z->'prognose_datum' <> 'null'::jsonb or v_z->>'status' <> 'erreicht' or not (v_z->>'erreicht_gesichert')::boolean))
       or (v_z->'prognosen'->(v_z->>'tempo_art')->>'lage') is distinct from v_z->>'lage' then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (4): Lernender %: Lage % unstimmig', r.id, v_z->>'lage'; end if;
    -- (5) Abruf rechnet nicht (Stand bleibt), Pflege nimmt die Änderung auf
    update schule.ziel set zieldatum = zieldatum + 1, geaendert_am = clock_timestamp() where lernender_id = r.id and status <> 'abgeloest';
    if (schule.ziel_abruf(r.id)->>'zieldatum')::date <> (v_z->>'zieldatum')::date then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (5): Lernender %: Abruf hat gerechnet', r.id; end if;
    v_s := schule.ziel_pflegen(r.id);   -- eigene Anweisung: der folgende Abruf sieht das Abgelegte
    if (v_s->>'zieldatum')::date <> (v_z->>'zieldatum')::date + 1 or (schule.ziel_abruf(r.id)->>'zieldatum')::date <> (v_z->>'zieldatum')::date + 1 then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (5): Lernender %: Pflege nimmt die Zieländerung nicht auf', r.id; end if;
    -- Pflegezeit getrennt messen (5 Mal)
    for i in 1 .. 5 loop
      t := clock_timestamp(); v_s := schule.ziel_pflegen(r.id); v_ms_pflege := v_ms_pflege || extract(epoch from clock_timestamp() - t) * 1000;
    end loop;
    n_z := n_z + 1;
  end loop;
"""

ABLOESEN = r"""
  -- ---------- (6) erst nach den Vergleichen: Probe-Ziele ablösen – Feld sofort null in Abruf und Konto ----------
  for r in select z.lernender_id id from schule.ziel z where z.status <> 'abgeloest' and z.wer = 'ZD-S1 Probe' loop
    update schule.ziel set status = 'abgeloest', abgeloest_am = now() where lernender_id = r.id and status <> 'abgeloest';
    if schule.ziel_abruf(r.id) is not null then raise exception 'ZD-S1 PROBELAUF ABBRUCH (6): Lernender %: nach Ablösen noch ein Feld ziel', r.id; end if;
    if position('p_schluessel' in replace(substr(v_ko_alt, position('$function$' in v_ko_alt)), 'p_schluessel text', '')) = 0
       and pg_temp.zd_konto_neu('-', jsonb_build_object('lernender_id', r.id))->'ziel' <> 'null'::jsonb then
      raise exception 'ZD-S1 PROBELAUF ABBRUCH (6): Lernender %: Konto nach Ablösen nicht null', r.id; end if;
  end loop;
"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    fn_zeilen = '\n'.join(f'--   neu {f}  md5 {st[f]}' for f in KOERPER)
    deklar = '\n'.join(f"  m_{i} constant text := '{st[f]}';" for i, f in enumerate(KOERPER))
    zust = '\n'.join(f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z_f := z_f || case when d is null then 'alt' when d = m_{i} then 'neu' else 'sonst' end;
  if d is not null and d <> m_{i} then fehler := fehler || format('%s ist vorhanden, aber nicht im neuen Stand (md5 %s)', {sq(f)}, d); end if;"""
                     for i, f in enumerate(KOERPER))
    anlegen = '\n'.join(f"""    execute $zdx${KOEPFE[f]}{KOERPER[f]}$function$
$zdx$;
    execute $zdx$revoke all on function {f} from public$zdx$;
    execute $zdx$comment on function {f} is {sq(KOMMENTARE[f])}$zdx$;""" for f in KOERPER)
    nachher = '\n     or '.join(f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from m_{i}" for i, f in enumerate(KOERPER))
    s = f"""-- ZD-S1 „Zieldatum je Kind“: Ziel mit Bedingungen, Prognose und Lage; Feld ziel in schule_konto und schule_uebersicht ({titel}).
-- Erzeugt von tools/tests/zd_s1_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s1_test.py. Schnittstelle: inhalte/plan/zd-s1-schnittstelle.md.
--
-- WAS:
--   Tabellen schule.ziel (Ziele je Kind, Verlauf) und schule.ziel_cache (gepflegtes Feld) – RLS an, keine Rechte für public; kein Fremdschlüssel.
--   KEIN Trigger, keine Änderung an bestehenden Tabellen: Inhalts-/Berichtigungspakete (Schreibprüfung über alle schule-Tabellen per xmin,
--   feste Trigger-Liste auf einheit) laufen unverändert weiter.
--   Pausen: die bestehende Tabelle schule.pause (I-10, eingetragen über schule_notiz_setzen) – keine zweite Pausenliste.
--   schule.ziel_rechnen   Bedingungen (Ist-/Soll-Prozent wie schuljahr_stand.schularten, SJ-S3), offene Etappen, Tempo, Prognose, Lage
--   schule.ziel_abruf     reine Lesefunktion (STABLE) für schule_konto/schule_uebersicht: das zuletzt gepflegte Ergebnis des aktuellen Ziels mit
--                         gerechnet_am, stand_tag, stand_heute; rechnet und schreibt nie (ohne abgelegtes Ergebnis: lage 'wird_berechnet').
--   schule.ziel_pflegen   einzige Stelle, die rechnet und ablegt: unter der Sperre des Lernenden, Rechnung in einer Anweisung (ein Snapshot),
--                         „erreicht“ festhalten. Aufgerufen von schule_ziel_setzen und api.schule_ziel_pflegen (Kind für sich, Eltern/Lehrer).
--                         Kein Fingerabdruck: das Ergebnis ist „Stand von gerechnet_am“, frisch durch die Pflege-Aufrufe der App.
--   api.schule_ziel_setzen (anlegen / aktives ändern), api.schule_ziel_vorschau (vor dem Speichern, gleiche Prüfung und Rechnung, schreibt nichts),
--   api.schule_ziel_abloesen, api.schule_ziel_lesen (mit Verlauf) – nur Eltern/Lehrer; api.schule_ziel_pflegen – Kind für sich selbst oder Eltern/Lehrer
--   mit Zugriff auf das Kind; Kinder können nicht schreiben. execute nur für council_mcp.
--   api.schule_konto: nach {KO_ANKER} kommt 'ziel', schule.ziel_abruf(v_l) - 'prognosen' - 'wieder_offen', /* ZD-S1 */ (Kind: nur die eingestellte Tempo-Art)
--   api.schule_uebersicht: nach {UE_ANKER} kommt das Feld ziel – Eltern/Lehrer (v_leiter) voll, sonst wie im Konto (ohne prognosen, wieder_offen)
--   Bestehende Felder unverändert (geprüft für ALLE Lernenden über Kopien ohne Anmeldung, sonst Abbruch).
-- Regel: {REGEL}
-- Voraussetzung SJ-S3 Fassung 2: schuljahr_stand md5 {st['sj_ss']}, schuljahr_fluege_alle md5 {st['sj_fa']} (sonst Abbruch).
{fn_zeilen}
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s. Zweiter Lauf: „ZD-S1 schon eingespielt, nichts geändert“.
do $zd1$
declare
{deklar}
  m_sj_ss constant text := '{st['sj_ss']}'; m_sj_fa constant text := '{st['sj_fa']}';
  ko_anker constant text := {sq(KO_ANKER)}; ko_neu constant text := {sq(KO_NEU)};
  ue_anker constant text := {sq(UE_ANKER)}; ue_neu constant text := {sq(UE_NEU)};
  fehler text[] := '{{}}'; z_f text[] := '{{}}'; z_tab text; z_ko text; z_ue text; d text; r record; n_neu int; n_alt int; n_l int := 0; n_z int := 0;
  v_ko_alt text; v_ue_alt text; v_ko_neu text; v_ue_neu text; v_ue_kind text; v_ko_src text; v_ue_src text; v_a jsonb; v_n jsonb; v_z jsonb; v_s jsonb; v_vergl text := '';
  t timestamptz; v_ms_alt float8[] := '{{}}'; v_ms_neu float8[] := '{{}}'; v_ms_pflege float8[] := '{{}}'; v_kurz text; i int; n_gefuellt int := 0;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  -- Vorbedingungen
  if (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.schuljahr_stand(bigint)')) is distinct from m_sj_ss
     or (select md5(prosrc) from pg_proc where oid = to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)')) is distinct from m_sj_fa then
    fehler := fehler || text 'SJ-S3 (Fassung 2) ist nicht eingespielt'; end if;
  for r in select * from (values ('schule.kind_heute(bigint)'), ('schule.wer_tn(text)'), ('schule.ist_leiter(text)'), ('schule.zugriff(text, bigint)'),
                                 ({sq(KO)}), ({sq(UE)})) x(f) loop
    if to_regprocedure(r.f) is null then fehler := fehler || format('Bezugsfunktion fehlt: %s', r.f); end if;
  end loop;
  if to_regprocedure('range_agg(anyrange)') is null then fehler := fehler || text 'range_agg fehlt (PostgreSQL 14 oder neuer nötig)'; end if;
  if position('v_leiter := schule.ist_leiter(p_schluessel);' in coalesce((select prosrc from pg_proc where oid = to_regprocedure({sq(UE)})), '')) = 0 then
    fehler := fehler || text 'schule_uebersicht ohne v_leiter := schule.ist_leiter(p_schluessel) (Leiter-/Kind-Sicht nicht unterscheidbar)'; end if;
  for r in select * from (values ('pause', 'von'), ('pause', 'bis'), ('pause', 'geloescht_am'), ('lerntag', 'datum'), ('lerntag', 'fach'),
                                 ('karte_stand', 'landung_art'), ('karte_stand', 'landung'), ('karte_stand', 'gesetzt_am'), ('lernender', 'zeitzone'),
                                 ('testsitzung', 'id'), ('lernziel_stand', 'status'), ('misch_ausgabe', 'aufgabe_id'), ('versuch', 'misch'), ('block_thema', 'thema_id'),
                                 ('eintrag', 'quelle_id'), ('zusatz_geschafft', 'lernender_id'), ('quelle', 'jahr_von'),
                                 ('eintrag', 'archiviert'), ('thema', 'klasse_fest')) x(t, s) loop
    if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = r.t and c.column_name = r.s) then
      fehler := fehler || format('Spalte fehlt: schule.%s.%s', r.t, r.s); end if;
  end loop;
  -- Zustände
{zust}
  z_tab := case when to_regclass('schule.ziel') is null and to_regclass('schule.ziel_cache') is null then 'alt'
                when to_regclass('schule.ziel') is not null and to_regclass('schule.ziel_cache') is not null then 'neu' else 'sonst' end;
  if z_tab = 'sonst' then fehler := fehler || text 'nur eine der Tabellen schule.ziel / schule.ziel_cache vorhanden'; end if;
  if z_tab = 'neu' and exists (select 1 from (values {', '.join(f"('{t}', '{c}')" for t, cs in TAB_SPALTEN.items() for c in cs)}) x(t, s)
                                where not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = x.t and c.column_name = x.s)) then
    fehler := fehler || text 'schule.ziel / schule.ziel_cache vorhanden, aber mit anderen Spalten'; end if;
  select p.prosrc into v_ko_src from pg_proc p where p.oid = to_regprocedure({sq(KO)});
  select p.prosrc into v_ue_src from pg_proc p where p.oid = to_regprocedure({sq(UE)});
  z_ko := case when position('ZD-S1' in coalesce(v_ko_src, '')) > 0 then case when (length(v_ko_src) - length(replace(v_ko_src, ko_neu, ''))) / length(ko_neu) = 1 then 'neu' else 'sonst' end
               when (length(v_ko_src) - length(replace(v_ko_src, ko_anker, ''))) / length(ko_anker) = 1 then 'alt' else 'sonst' end;
  z_ue := case when position('ZD-S1' in coalesce(v_ue_src, '')) > 0 then case when (length(v_ue_src) - length(replace(v_ue_src, ue_neu, ''))) / length(ue_neu) = 1 then 'neu' else 'sonst' end
               when (length(v_ue_src) - length(replace(v_ue_src, ue_anker, ''))) / length(ue_anker) = 1 then 'alt' else 'sonst' end;
  if z_ko = 'sonst' then fehler := fehler || text 'schule_konto: Anker (SJ-S) nicht genau einmal bzw. fremde ZD-S1-Fassung'; end if;
  if z_ue = 'sonst' then fehler := fehler || text 'schule_uebersicht: Anker (SJ-S) nicht genau einmal bzw. fremde ZD-S1-Fassung'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || array[z_tab, z_ko, z_ue]) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || array[z_tab, z_ko, z_ue]) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then
      fehler := fehler || format('Zwischenzustand: Funktionen %s, Tabellen %s, schule_konto %s, schule_uebersicht %s', array_to_string(z_f, ','), z_tab, z_ko, z_ue); end if;
  end if;
  if cardinality(fehler) > 0 then
    raise exception 'ZD-S1 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_ko_alt := pg_get_functiondef(to_regprocedure({sq(KO)})); v_ue_alt := pg_get_functiondef(to_regprocedure({sq(UE)}));
  if z_ko = 'neu' then v_ko_alt := replace(v_ko_alt, ko_neu, ko_anker); v_ko_src := replace(v_ko_src, ko_neu, ko_anker); end if;   -- Vergleichsstand ohne Einfügung
  if z_ue = 'neu' then v_ue_alt := replace(v_ue_alt, ue_neu, ue_anker); v_ue_src := replace(v_ue_src, ue_neu, ue_anker); end if;
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute $zdx${TABELLEN}$zdx$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute 'revoke all on schule.ziel, schule.ziel_cache from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute 'revoke all on schule.ziel, schule.ziel_cache from authenticated'; end if;
{anlegen}
    if exists (select 1 from pg_roles where rolname = 'anon') then
      execute 'revoke all on function {', '.join(KOERPER)} from anon'; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then
      execute 'revoke all on function {', '.join(KOERPER)} from authenticated'; end if;
    if exists (select 1 from pg_roles where rolname = 'council_mcp') then
      execute 'grant execute on function {ZS}, {ZV}, {ZL}, {ZB}, {ZPA} to council_mcp'; end if;
    execute replace(v_ko_alt, ko_anker, ko_neu);
    execute replace(v_ue_alt, ue_anker, ue_neu);
    if (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(KO)})) is distinct from md5(replace(v_ko_src, ko_anker, ko_neu))
       or (select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(UE)})) is distinct from md5(replace(v_ue_src, ue_anker, ue_neu)) then
      raise exception 'ZD-S1 ABBRUCH – nichts geändert: schule_konto/schule_uebersicht nicht genau um die Einfügung geändert'; end if;
    v_kurz := 'eingespielt';
  end if;
  -- Nachher: alles im neuen Stand
  if {nachher}
     or to_regclass('schule.ziel') is null or to_regclass('schule.ziel_cache') is null
     or position(ko_neu in (select prosrc from pg_proc where oid = to_regprocedure({sq(KO)}))) = 0
     or position(ue_neu in (select prosrc from pg_proc where oid = to_regprocedure({sq(UE)}))) = 0 then
    raise exception 'ZD-S1 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
{PFLICHT}"""
    if probe:
        s += SELBSTTEST
        s += VERGLEICH.replace("  foreach d in array array['v_ue_alt', 'v_ue_neu'] loop null; end loop;\n", '')
        s += ABLOESEN
        s += ("  raise exception 'ZD-S1 PROBELAUF bestanden – Änderung % – % Lernende geprüft, % Probe-Ziele (Ist-Prozent = schuljahr_stand, offene Etappen in den Grenzen, "
              "gepflegt = abgerufen) – % – % Konten mit gefülltem Kind-Feld – Konto je Abruf mit aktivem Probe-Ziel (je Kind 5 Paare) vorher Mittel % ms (höchstens % ms), "
              "nachher Mittel % ms (höchstens % ms); Pflege getrennt Mittel % ms (höchstens % ms) – md5 schule_konto % → %, schule_uebersicht % → % – "
              "ALLES zurückgerollt (nichts eingespielt)', case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_l, n_z, v_vergl, n_gefuellt, "
              "round((select avg(x) from unnest(v_ms_alt) x)::numeric, 1), round((select max(x) from unnest(v_ms_alt) x)::numeric, 1), "
              "round((select avg(x) from unnest(v_ms_neu) x)::numeric, 1), round((select max(x) from unnest(v_ms_neu) x)::numeric, 1), "
              "round((select avg(x) from unnest(v_ms_pflege) x)::numeric, 1), round((select max(x) from unnest(v_ms_pflege) x)::numeric, 1), "
              "md5(v_ko_src), (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_konto(text, jsonb)')), "
              "md5(v_ue_src), (select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_uebersicht(text, jsonb)'));\n")
    else:
        s += ("  if n_alt = 0 then raise notice 'ZD-S1 schon eingespielt, nichts geändert';\n"
              "  else raise notice 'ZD-S1 eingespielt – % Lernende geprüft; md5 schule_konto % → %, schule_uebersicht % → %', n_l, md5(v_ko_src), "
              "(select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_konto(text, jsonb)')), md5(v_ue_src), "
              "(select md5(prosrc) from pg_proc where oid = to_regprocedure('api.schule_uebersicht(text, jsonb)')); end if;\n")
    s += 'end $zd1$;\n'
    return s


MD5_LESEN = """-- ZD-S1: md5 der berührten Funktionen live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/zd_s1_einspielen.py.
-- Vor dem Einspielen: schuljahr_stand / schuljahr_fluege_alle = SJ-S3 Fassung 2; neue ziel-Funktionen keine Zeile; schule_konto / schule_uebersicht:
-- anker_sj_s = 1, zd_s1 = false. Nach dem Einspielen: zd_s1 = true, md5 wie in der Schlussmeldung des Pakets.
select p.oid::regprocedure as funktion, md5(p.prosrc) as md5, length(p.prosrc) as laenge,
       (length(p.prosrc) - length(replace(p.prosrc, 'schule.schuljahr_stand(', ''))) / length('schule.schuljahr_stand(') as anker_sj_s,
       position('ZD-S1' in p.prosrc) > 0 as zd_s1
  from pg_proc p
 where p.oid in (to_regprocedure('schule.schuljahr_stand(bigint)'), to_regprocedure('schule.schuljahr_fluege_alle(bigint, boolean)'),
                 to_regprocedure('api.schule_konto(text, jsonb)'), to_regprocedure('api.schule_uebersicht(text, jsonb)'),
                 to_regprocedure('schule.ziel_rechnen(bigint)'), to_regprocedure('schule.ziel_abruf(bigint, timestamp with time zone, text)'),
                 to_regprocedure('api.schule_ziel_setzen(text, jsonb)'), to_regprocedure('api.schule_ziel_lesen(text, jsonb)'),
                 to_regprocedure('api.schule_ziel_abloesen(text, jsonb)'), to_regprocedure('api.schule_ziel_vorschau(text, jsonb)'),
                 to_regprocedure('schule.ziel_eingabe(bigint, jsonb, schule.ziel, date)'), to_regprocedure('schule.ziel_rechnen_aus(bigint, schule.ziel, jsonb, timestamp with time zone, text)'),
                 to_regprocedure('schule.ziel_pflegen(bigint, timestamp with time zone)'), to_regprocedure('api.schule_ziel_pflegen(text, jsonb)'),
                 to_regprocedure('schule.ziel_freie_tage(date, date, datemultirange)'), to_regprocedure('schule.ziel_nter_freier_tag(date, integer, datemultirange, date)'))
 order by 1;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'zd_s1_einspielen.sql': e, AUS / 'zd_s1_probe.sql': paket(True), AUS / 'zd_s1_md5_lesen.sql': MD5_LESEN}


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
