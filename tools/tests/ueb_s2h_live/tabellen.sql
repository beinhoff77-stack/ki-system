-- Nachbau-Tabellen für tools/tests/ueb_s2h_test.py: Spalten, Typen, NOT NULL und einfache Vorgaben der LIVE-Tabellen (aus dem Katalog gelesen am 8.12.2026), ohne Schlüssel/Fremdschlüssel/Trigger, ohne Daten.

create table schule.abgelegt (
  lernender_id bigint not null,
  bezug text not null,
  art text not null,
  einheit_id bigint,
  lernziel text,
  thema_id bigint,
  block_id bigint,
  sterne integer not null default 0,
  am timestamp with time zone not null default now()
);

create table schule.aufgabe (
  id bigint not null,
  einheit_id bigint not null,
  thema_id bigint not null,
  teilfaehigkeit text,
  art text not null,
  stufe smallint,
  variante_gruppe text,
  antworttyp text not null,
  frage jsonb not null,
  antworten jsonb,
  loesung jsonb not null,
  tipp text,
  loesungsweg text,
  punkte_max numeric not null default 1,
  reihenfolge integer not null default 0,
  pool text not null,
  freigegeben boolean not null default true,
  typ text,
  expedition_id bigint,
  teil text,
  form text,
  zaehlt text
);

create table schule.block (
  id bigint not null,
  fach text not null default 'Mathematik'::text,
  schluessel text not null,
  titel text not null,
  etappe text,
  ziel_klasse smallint,
  ziel_begruendung text,
  module text[] not null default '{}'::text[],
  reihenfolge integer not null,
  kontinent_id bigint,
  stadt text,
  land text,
  lat numeric(7,3),
  lon numeric(7,3)
);

create table schule.block_thema (
  block_id bigint not null,
  thema_id bigint not null,
  reihenfolge integer not null
);

create table schule.einheit (
  id bigint not null,
  thema_id bigint not null,
  block_id bigint,
  version integer not null default 1,
  status text not null default 'entwurf'::text,
  schema_version smallint not null default 1,
  inhalt jsonb not null default '{}'::jsonb,
  erstellt_von text,
  geprueft_von text,
  geprueft_am timestamp with time zone,
  freigegeben_von text,
  freigegeben_am timestamp with time zone,
  angelegt_am timestamp with time zone not null default now()
);

create table schule.eintrag (
  id bigint not null,
  quelle_id bigint not null,
  parent_id bigint,
  pfad text not null,
  art text not null,
  code text,
  text text not null,
  stunden numeric,
  reihenfolge integer not null,
  bearbeitung text not null,
  pruefstatus text not null default 'ungeprueft'::text,
  archiviert boolean not null default false
);

create table schule.expedition (
  id bigint not null,
  schluessel text not null,
  klasse jsonb not null default '{}'::jsonb,
  titel text not null,
  einleitung text not null default ''::text,
  grafik jsonb,
  voraussetzungen jsonb not null default '[]'::jsonb,
  autor text,
  status text not null default 'entwurf'::text,
  version integer not null default 1,
  angelegt_am timestamp with time zone not null default now(),
  geaendert_am timestamp with time zone not null default now()
);

create table schule.flug_erstabschluss (
  lernender_id bigint not null,
  einheit_id bigint not null,
  sitzung_id bigint,
  am timestamp with time zone not null default now()
);

create table schule.karte_stand (
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  serie smallint not null default 0,
  richtig integer not null default 0,
  falsch integer not null default 0,
  sitzt boolean not null default false,
  sitzt_am timestamp with time zone,
  wdh_stufe smallint not null default 0,
  faellig_am timestamp with time zone,
  zuletzt timestamp with time zone,
  wdh_fehler smallint not null default 0,
  wdh_ab timestamp with time zone,
  wdh_lerntage smallint,
  schwer_ok boolean not null default false,
  eigene_loesungen integer not null default 0,
  typen text[] not null default '{}'::text[],
  folge integer not null default 0,
  fehler_folge integer not null default 0,
  stufe_senkung smallint not null default 0,
  misch_ok_am timestamp with time zone,
  angewandt_am timestamp with time zone,
  geoeffnet_am timestamp with time zone,
  gezaehlt jsonb not null default '{}'::jsonb,
  gesetzt_am timestamp with time zone,
  gesetzt_von text,
  landung_art text,
  landung jsonb,
  wdh_gesetzt_am timestamp with time zone,
  wdh_erlass jsonb,
  wdh_sprung smallint not null default 0,
  wdh_fragen jsonb not null default '{}'::jsonb
);

create table schule.kontinent (
  id bigint not null,
  fach text not null default 'Mathematik'::text,
  schluessel text not null,
  titel text not null,
  zusatz boolean not null default false,
  reihenfolge integer not null,
  erdteil text
);

create table schule.lern_login (
  id bigint not null,
  name text not null,
  rolle text not null,
  lernender_id bigint,
  code_hash text not null,
  aktiv boolean not null default true,
  angelegt_am timestamp with time zone not null default now(),
  angelegt_von text,
  zuletzt timestamp with time zone
);

create table schule.lern_sitzung (
  token_hash text not null,
  login_id bigint not null,
  erstellt_am timestamp with time zone not null default now(),
  laeuft_ab timestamp with time zone not null,
  zuletzt timestamp with time zone not null default now()
);

create table schule.lernender (
  id bigint not null,
  anzeigename text not null,
  stil text not null default 'entdecker'::text,
  welt text,
  stammdaten_ref text,
  aktiv boolean not null default true,
  angelegt_am timestamp with time zone not null default now(),
  klasse smallint,
  ist_test boolean not null default false,
  zeitzone text not null default 'Europe/Berlin'::text,
  schulart text not null default 'gym_by'::text,
  stufen jsonb not null default '{}'::jsonb,
  zweig text
);

create table schule.lerntag (
  lernender_id bigint not null,
  fach text not null,
  datum date not null,
  zeitzone text not null
);

create table schule.lernziel_stand (
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  pflicht boolean not null,
  status text not null default 'offen'::text,
  fehler_anzahl smallint not null default 0,
  sicherungen smallint not null default 0,
  letzte_sitzung_id bigint,
  aktualisiert_am timestamp with time zone not null default now()
);

create table schule.misch_ausgabe (
  id bigint not null,
  lernender_id bigint not null,
  aufgabe_id bigint not null,
  ausgegeben_am timestamp with time zone not null default now(),
  eingeloest_am timestamp with time zone,
  einheit_id bigint,
  lernziel text,
  verfallen_am timestamp with time zone
);

create table schule.quelle (
  id bigint not null,
  familie text not null,
  version text not null,
  schulart text not null,
  fach text not null,
  jahr_von smallint not null,
  jahr_bis smallint not null,
  zweig text not null default 'allgemein'::text,
  quellentyp text not null,
  rolle text not null,
  verbindlichkeit text not null,
  abdeckung text not null,
  pruefstatus text not null default 'ungeprueft'::text,
  aktiv boolean not null default true,
  titel text not null,
  url text,
  ausgabe_isbn text,
  abgerufen_am date not null,
  hinweis text,
  angelegt_am timestamp with time zone not null default now()
);

create table schule.regel (
  schluessel text not null,
  wert jsonb not null,
  hinweis text
);

create table schule.regel_protokoll (
  id bigint not null,
  am timestamp with time zone not null default now(),
  wer_tn bigint,
  wer text not null,
  anfrage_id text,
  gruppe_nr bigint,
  schluessel text not null,
  art text not null,
  alt jsonb,
  neu jsonb,
  revision_vorher integer,
  revision_nachher integer,
  wirkt_ab text,
  bestaetigt boolean not null default false,
  im_katalog boolean not null,
  db_nutzer text not null
);

create table schule.reise_kontinent (
  kontinent_id bigint not null,
  reise text not null,
  reihenfolge integer not null
);

create table schule.reise_land (
  id bigint not null,
  art text not null,
  kontinent_id bigint not null,
  thema_id bigint,
  flug_schluessel text,
  name text not null,
  iso text not null,
  region text,
  region_schluessel text generated always as (COALESCE(region, ''::text)) stored,
  mitte_breite numeric(9,5) not null,
  mitte_laenge numeric(9,5) not null,
  mitte_quelle text,
  hauptstadt_name text not null,
  hauptstadt_breite numeric(9,5) not null,
  hauptstadt_laenge numeric(9,5) not null,
  hauptstadt_geonames_id bigint,
  hauptort jsonb,
  kurzflug boolean not null default false,
  insel_ausnahme boolean not null default false,
  nachbarteil boolean not null default false,
  nachbarschaft text,
  reihenfolge integer not null
);

create table schule.reise_quelle (
  schluessel text not null,
  was text not null,
  quelle text not null,
  lizenz text not null,
  link text
);

create table schule.reise_stadt (
  id bigint not null,
  art text not null,
  land_id bigint not null,
  thema_id bigint,
  einheit_id bigint,
  lernziel text,
  name text not null,
  breite numeric(9,5) not null,
  laenge numeric(9,5) not null,
  geonames_id bigint not null,
  geonames_name text,
  reihenfolge integer not null,
  kuer_vorschlag text[]
);

create table schule.reise_station (
  id bigint not null,
  name text not null,
  betreiber text,
  breite numeric(9,5) not null,
  laenge numeric(9,5) not null
);

create table schule.reise_station_expedition (
  expedition_id bigint not null,
  station_id bigint not null
);

create table schule.route (
  id bigint not null,
  lernender_id bigint not null,
  block_id bigint not null,
  position integer not null,
  art text not null default 'normal'::text,
  status text not null default 'offen'::text,
  kann_schon boolean not null default false,
  ausloeser_sitzung_id bigint,
  ziel_themen bigint[],
  revision integer not null default 1,
  geaendert_von text,
  geaendert_am timestamp with time zone not null default now(),
  ausgelassen bigint[] not null default '{}'::bigint[],
  status_vor_entfernen text,
  kann_schon_themen bigint[] not null default '{}'::bigint[],
  kann_wdh_themen bigint[] not null default '{}'::bigint[]
);

create table schule.sterne (
  id bigint not null,
  lernender_id bigint not null,
  menge integer not null,
  grund text not null,
  bezug text,
  am timestamp with time zone not null default now()
);

create table schule.testsitzung (
  id bigint not null,
  lernender_id bigint not null,
  art text not null,
  block_id bigint,
  thema_id bigint,
  einheit_id bigint,
  nachtest_runde smallint,
  aufgaben bigint[] not null default '{}'::bigint[],
  status text not null default 'laeuft'::text,
  punkte numeric,
  punkte_max numeric,
  quote numeric,
  regel_version integer not null default 1,
  gestartet_am timestamp with time zone not null default now(),
  abgeschlossen_am timestamp with time zone,
  ergebnis text,
  ort_geschafft boolean,
  flug_geschafft boolean
);

create table schule.thema (
  id bigint not null,
  fach text not null,
  schluessel text not null,
  block text not null,
  unterthema text,
  beschreibung text,
  reihenfolge integer not null default 0,
  pruefstatus text not null default 'ungeprueft'::text,
  klasse_fest jsonb,
  lehrplan_reihenfolge jsonb not null default '{}'::jsonb,
  lernbereich jsonb,
  lehrplan jsonb,
  kurz text,
  eigenstaendig text,
  untertitel text,
  teil_nr smallint,
  teil_von smallint,
  teil_stamm bigint,
  zusatz text[]
);

create table schule.versuch (
  id bigint not null,
  lernender_id bigint not null,
  aufgabe_id bigint not null,
  testsitzung_id bigint,
  client_id text not null,
  antwort jsonb,
  richtig boolean not null,
  punkte numeric not null default 0,
  punkte_max numeric not null default 1,
  hilfe smallint not null default 0,
  versuch_nr smallint not null default 1,
  am timestamp with time zone not null default now(),
  anlauf smallint,
  misch boolean not null default false,
  wertung_offen boolean,
  wertung_fest text,
  fehlbild_nr smallint,
  fehlbild text,
  dauer_ms integer,
  dauer_unterbrochen boolean
);

create table schule.visum_uebergang (
  lernender_id bigint not null,
  block_id bigint not null,
  von_block_id bigint,
  grund text not null,
  angelegt_am timestamp with time zone not null default now()
);

create table schule.voraussetzung (
  thema_id bigint not null,
  braucht_id bigint not null,
  begruendung text,
  art text not null default 'hart'::text
);

create table schule.voraussetzung_schulart (
  thema_id bigint not null,
  braucht_id bigint not null,
  gruppe text not null,
  art text not null,
  begruendung text
);

create table schule.wdh_rueckwirkung_sicherung (
  lauf text not null,
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  teil text not null,
  art text,
  vorher jsonb not null,
  nachher jsonb not null,
  sterne_bezug text,
  sterne_menge integer not null default 0,
  am timestamp with time zone not null default now(),
  zurueck_am timestamp with time zone,
  zurueck_sterne integer
);

create table schule.wdh_runde (
  lernender_id bigint not null,
  tag date not null,
  ziel integer not null default 0,
  faellig integer not null default 0,
  angelegt_am timestamp with time zone not null default now(),
  fertig_am timestamp with time zone
);

create table schule.wdh_runde_etappe (
  lernender_id bigint not null,
  tag date not null,
  nr integer not null,
  einheit_id bigint not null,
  lernziel text not null,
  bearbeitet_am timestamp with time zone
);

create table schule.wdh_test_sprung (
  testsitzung_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  versuch_id bigint,
  am timestamp with time zone not null default now()
);

create table schule.wdh_zurueckgabe_sicherung (
  lauf text not null,
  lernender_id bigint not null,
  einheit_id bigint not null,
  lernziel text not null,
  protokoll_id bigint not null,
  verloren integer not null,
  vorher jsonb not null,
  nachher jsonb not null,
  am timestamp with time zone not null default now(),
  zurueck_am timestamp with time zone
);

create table schule.zugang (
  id bigint not null,
  lernender_id bigint not null,
  nutzer_ref text not null,
  rolle text not null,
  darf_inhalte_freigeben boolean not null default false,
  angelegt_am timestamp with time zone not null default now()
);

create table schule.zuordnung (
  id bigint not null,
  eintrag_id bigint not null,
  thema_id bigint not null,
  bezug text not null,
  begruendung text,
  pruefstatus text not null default 'ungeprueft'::text,
  rolle text,
  etappen text[]
);

create table schule.zusatz_geschafft (
  lernender_id bigint not null,
  thema_id bigint not null,
  einheit_id bigint not null,
  block_id bigint not null,
  sterne integer not null,
  am timestamp with time zone not null default now()
);

create view schule.v_ort_visum as
SELECT DISTINCT bt.block_id AS ort_id,
    bt2.block_id AS braucht_ort_id,
    s.gruppe
   FROM ((((schule.voraussetzung v
     CROSS JOIN ( VALUES ('gym_by'::text), ('rs_I'::text), ('rs_II_III'::text), ('myp_standard'::text), ('myp_extended'::text)) s(gruppe))
     JOIN schule.block_thema bt ON ((bt.thema_id = v.thema_id)))
     JOIN schule.block_thema bt2 ON ((bt2.thema_id = v.braucht_id)))
     LEFT JOIN schule.voraussetzung_schulart o ON (((o.thema_id = v.thema_id) AND (o.braucht_id = v.braucht_id) AND (o.gruppe = s.gruppe))))
  WHERE ((COALESCE(o.art, v.art) = 'hart'::text) AND (bt.block_id <> bt2.block_id));
