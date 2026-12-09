-- Nachbau (nur Test): Tabellen mit den benötigten Spalten + Stubs für tiefe Abhängigkeiten. Die Funktionen aus np_runde_live/ sind die Live-Texte (md5(prosrc) gegen Live geprüft).
drop schema if exists schule cascade; create schema schule;
create table schule.lernender (id bigint primary key, aktiv boolean default true, ist_test boolean default false, klasse int, zeitzone text default 'UTC');
create table schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text default 'UTC', primary key (lernender_id, fach, datum));
create table schule.regel (schluessel text primary key, wert jsonb, hinweis text);
create table schule.block (id bigint primary key, stadt text, kontinent_id bigint);
create table schule.einheit (id bigint primary key, status text, inhalt jsonb, block_id bigint);
create table schule.aufgabe (id bigint primary key, einheit_id bigint, variante_gruppe text, pool text, stufe int, typ text, freigegeben boolean default true);
create table schule.testsitzung (id bigint primary key, status text, abgeschlossen_am timestamptz);
create table schule.versuch (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, testsitzung_id bigint, client_id text, antwort jsonb, richtig boolean, hilfe smallint default 0,
  versuch_nr int, am timestamptz default now(), anlauf smallint, misch boolean default false, wertung_fest text);
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, serie int default 0, richtig int default 0, falsch int default 0, sitzt boolean default false, sitzt_am timestamptz,
  wdh_stufe int, faellig_am timestamptz, zuletzt timestamptz, wdh_fehler int default 0, wdh_ab timestamptz, wdh_lerntage int, schwer_ok boolean, eigene_loesungen int default 0, typen text[] default '{}',
  folge int default 0, fehler_folge int default 0, stufe_senkung int default 0, misch_ok_am timestamptz, gezaehlt jsonb default '{}', gesetzt_am timestamptz, gesetzt_von text, landung_art text, landung jsonb,
  wdh_gesetzt_am timestamptz, wdh_erlass jsonb, wdh_sprung int default 0, wdh_fragen jsonb, geoeffnet_am timestamptz, primary key (lernender_id, einheit_id, lernziel));
create table schule.wdh_runde (lernender_id bigint, tag date, ziel int, faellig int, angelegt_am timestamptz default now(), fertig_am timestamptz, primary key (lernender_id, tag));
create table schule.wdh_runde_etappe (lernender_id bigint, tag date, nr int, einheit_id bigint, lernziel text, bearbeitet_am timestamptz, primary key (lernender_id, tag, einheit_id, lernziel),
  foreign key (lernender_id, tag) references schule.wdh_runde (lernender_id, tag));
create table schule.cockpit_besprechung_etappe (id bigserial primary key, besprechung_id bigint, lernender_id bigint, einheit_id bigint, lernziel text, hinzugefuegt_am timestamptz, hinzugefuegt_von text,
  entfernt_am timestamptz, stufe smallint, neue_aufgabe_id bigint, neue_gesehen_am timestamptz, fehler_aufgaben bigint[], besprochen_am timestamptz, besprochen_von text, zurueck_am timestamptz);
create table schule.cockpit_np_erstwert (versuch_id bigint primary key, lernender_id bigint, aufgabe_id bigint, richtig boolean, hilfe smallint, anlauf smallint, am timestamptz, zeile_am timestamptz, testsitzung_id bigint, leer boolean);
create table schule.cockpit_np_ausgabe (id bigserial primary key, lernender_id bigint, einheit_id bigint, lernziel text, aufgabe_id bigint, misch_ausgabe_id bigint, tag date, am timestamptz default now());
create table schule.misch_ausgabe (id bigserial primary key, lernender_id bigint, aufgabe_id bigint, ausgegeben_am timestamptz default now(), eingeloest_am timestamptz, einheit_id bigint, lernziel text, verfallen_am timestamptz);
create table schule.sterne (lernender_id bigint, menge int, grund text, bezug text, unique (lernender_id, bezug));
create table schule.abgelegt (lernender_id bigint, bezug text);
-- Stubs (nicht Gegenstand des Pakets)
create function schule.aufgabe_zaehlt(a schule.aufgabe) returns boolean language sql immutable as $$ select true $$;
create function schule.fehlerkarte_faellig(l bigint, a bigint, z timestamptz) returns boolean language sql as $$ select false $$;
create function schule.aufgabe_anzeige(a schule.aufgabe, b boolean) returns jsonb language sql as $$ select jsonb_build_object('id', a.id, 'stufe', a.stufe) $$;
create function schule.wdh_fehler(k schule.karte_stand) returns boolean language sql stable as $$ select coalesce(k.wdh_fehler, 0) > 0 $$;
create function schule.cockpit_bearbeitungen(p_l bigint, p_d date) returns table(einheit_id bigint, lernziel text, falsch boolean, am timestamptz) language sql stable
  as $$ select a.einheit_id, a.variante_gruppe, not v.richtig, v.am from schule.versuch v join schule.aufgabe a on a.id = v.aufgabe_id where v.lernender_id = p_l $$;
create function schule.karte_ziel(e bigint, z text) returns int language sql as $$ select 3 $$;
create function schule.karte_landet(k schule.karte_stand) returns boolean language sql as $$ select false $$;
create function schule.landung_speichern(l bigint, e bigint, z text) returns void language sql as $$ select $$;
create function schule.wdh_ablegen(l bigint, e bigint, z text) returns jsonb language sql as $$ select '{}'::jsonb $$;
create function schule.aufgabe_schwer_zaehlt(a schule.aufgabe) returns boolean language sql as $$ select true $$;
create function schule.nachbessern_folge_noetig(e bigint, z text) returns int language sql as $$ select 3 $$;
