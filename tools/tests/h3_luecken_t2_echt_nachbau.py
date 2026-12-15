#!/usr/bin/env python3
"""Gemeinsamer Nachbau für den Echt-Test der Tranche 2 (h3_luecken_t2_echt_test.py): EIN lokaler PostgreSQL-16-Nachbau, in dem zusammen laufen
  - der Nachbau der Tranche 2 (h3_luecken_t2_nachbau.py: 34 Tabellen, echte Auslöser, Einheiten 67 und 19 im Vorzustand) – darauf laufen die ECHTEN Pakete AUF_A/B/C, RF, ETAPPE,
  - die Funktionen der App im Stand der echten Datenbank, soweit der Text im Repo liegt (Herkunft je Funktion unten in HERKUNFT, md5 gegen live, wo das Repo einen live-Wert kennt).
NICHT die echte Datenbank, keine Lerndaten. Echt (md5/Länge gegen die Datenbank geprüft, Texte in tools/tests/h3_t2_live): test_antwort_intern, test_abschliessen_intern, lerntage_seit, sterne_regel, uebung_pruefen_intern.
Weiterhin nachgestellt (HERKUNFT): nachtest_einstufung (nur art = nachtest) und flug_abschluss (reiner Anzeige-Zusatz)."""
import hashlib
import re
import sys
from pathlib import Path

W = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(W / 'tools/tests')); sys.path.insert(0, str(W / 'tools')); sys.path.insert(0, str(W / 'tools/h3_nachweis'))
import h3_luecken_t2_nachbau as N2  # noqa: E402
import h3_luecken_t1_nachbau as N1  # noqa: E402
import vtest_s_einspielen as VS  # noqa: E402

MIG = W / 'supabase/migrations'
LIVE = W / 'tools/tests/np_runde_live'
AUS = W / 'tools/tests/aus'
HERKUNFT = {}      # Funktionsname -> Quelle (für den Bericht)
LIVE5 = W / 'tools/tests/h3_t2_live'
# Echt-Texte der Datenbank (pg_get_functiondef, reine Leseabfrage am 15.12.2026): Dateiname -> (md5 des Textes, Länge in Zeichen); beim Laden geprüft
ECHT = {'test_antwort_intern': ('95a68f1b43d65a16ac1ae67b120c57b0', 1756), 'test_abschliessen_intern': ('9eceffa5171517148bd373a3755e0919', 8148),
        'lerntage_seit': ('e1a43fd30e6ebc58a8fa0f4d7878f7e1', 359), 'sterne_regel': ('b557bc980f872e4b8438ef90b35d7f1e', 426),
        'uebung_pruefen_intern': ('50cd286313bee9902a2a8437bee97dce', 10145)}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def prosrc(sql):
    m = re.search(r'\bas\s+(\$[a-z0-9_]*\$)', sql, re.I)
    return sql[m.end():sql.rindex(m.group(1))]


def fn(datei, name, nr=-1):
    """Text einer Funktion aus einer Migration (letzte Fassung in der Datei, wenn nr = -1)."""
    t = (MIG / datei).read_text(encoding='utf-8')
    res = []
    for m in re.finditer(r'create (?:or replace )?function schule\.%s\(' % re.escape(name), t):
        m2 = re.compile(r'\bas\s+(\$[a-z0-9_]*\$)').search(t, m.start())
        j = t.index(m2.group(1), m2.end())
        e = j + len(m2.group(1))
        if re.match(r'\s*\$[a-z0-9_]+\$', t[e:e + 30]):      # Funktionstext steckt in einem execute-Block mit eigener Kennung: Kennung nicht mitnehmen
            res.append(t[m.start():e] + ';')
        else:
            res.append(t[m.start():t.index(';', e) + 1])
    assert res, (datei, name)
    return res[nr]


def rep(b, a, n, anzahl=1):
    assert b.count(a) == anzahl, (a[:80], b.count(a))
    return b.replace(a, n)


def s3x(name):
    t = (MIG / '20261223_stufe3_regel.sql').read_text(encoding='utf-8')
    for b in re.findall(r'execute \$s3x\$(.*?)\$s3x\$;', t, re.S):
        if b.lstrip().startswith(f'create or replace function schule.{name}('):
            return b + ';'
    raise KeyError(name)


def live(name):
    return (LIVE / f'{name}.sql').read_text(encoding='utf-8').rstrip().rstrip(';') + ';'


def echt(name):
    """Echt-Text einer der fünf Funktionen aus tools/tests/h3_t2_live; md5 (UTF-8) und Zeichenzahl werden gegen die vom Projektleiter gemessenen Werte geprüft"""
    s = (LIVE5 / f'{name}.sql').read_text(encoding='utf-8')
    h, n = ECHT[name]
    assert md5(s) == h and len(s) == n, (name, md5(s), len(s))
    HERKUNFT[name] = f'ECHT (pg_get_functiondef der Datenbank, md5 {h[:8]}, {n} Zeichen, geprüft)'
    return s.rstrip() + ';'


def sp(name, text, quelle):
    HERKUNFT[name] = quelle
    return text if text.rstrip().endswith(';') else text + ';'


COLS = r"""
-- Spalten der echten Tabellen (Union aus tempo_nachbau/vtest_s_nachbau und np_runde_nachbau; Typen wie dort)
alter table schule.karte_stand
  add column if not exists sitzt_am timestamptz, add column if not exists wdh_stufe smallint not null default 0, add column if not exists faellig_am timestamptz, add column if not exists zuletzt timestamptz,
  add column if not exists schwer_ok boolean not null default false, add column if not exists wdh_fehler smallint not null default 0, add column if not exists wdh_ab timestamptz, add column if not exists wdh_lerntage smallint,
  add column if not exists eigene_loesungen int not null default 0, add column if not exists typen text[] not null default '{}', add column if not exists folge int not null default 0,
  add column if not exists fehler_folge int not null default 0, add column if not exists stufe_senkung smallint not null default 0, add column if not exists gezaehlt jsonb not null default '{}',
  add column if not exists geoeffnet_am timestamptz, add column if not exists misch_ok_am timestamptz, add column if not exists gesetzt_am timestamptz, add column if not exists gesetzt_von text,
  add column if not exists landung_art text, add column if not exists landung jsonb, add column if not exists wdh_gesetzt_am timestamptz, add column if not exists wdh_erlass jsonb,
  add column if not exists wdh_sprung int default 0, add column if not exists wdh_fragen jsonb;
alter table schule.lernender add column if not exists aktiv boolean not null default true, add column if not exists zeitzone text default 'Europe/Berlin', add column if not exists zweig text;
create table if not exists schule.lerntag (lernender_id bigint, fach text, datum date, zeitzone text, primary key (lernender_id, fach, datum));
create table if not exists schule.wdh_test_sprung (testsitzung_id bigint, einheit_id bigint, lernziel text, versuch_id bigint);
alter table schule.misch_ausgabe add column if not exists einheit_id bigint, add column if not exists lernziel text, add column if not exists ausgegeben_am timestamptz default now(), add column if not exists eingeloest_am timestamptz, add column if not exists verfallen_am timestamptz;
alter table schule.route add column if not exists geaendert_von text, add column if not exists kann_schon boolean default false, add column if not exists ausgelassen bigint[] default '{}', add column if not exists kann_wdh_themen bigint[] default '{}';
alter table schule.thema add column if not exists zusatz text[] not null default '{}', add column if not exists teil_nr int, add column if not exists teil_von int, add column if not exists teil_stamm bigint;
alter table schule.block add column if not exists stadt text, add column if not exists kontinent_id bigint;
alter table schule.sterne add column if not exists bezug text, add column if not exists am timestamptz default now();
alter table schule.versuch add column if not exists testsitzung_id bigint, add column if not exists client_id text, add column if not exists antwort jsonb, add column if not exists punkte numeric default 0, add column if not exists punkte_max numeric default 1,
  add column if not exists hilfe smallint default 0, add column if not exists versuch_nr smallint default 1, add column if not exists anlauf smallint, add column if not exists misch boolean default false, add column if not exists wertung_offen boolean,
  add column if not exists wertung_fest text, add column if not exists fehlbild_nr smallint, add column if not exists fehlbild text, add column if not exists dauer_ms integer, add column if not exists dauer_unterbrochen boolean;
create unique index if not exists versuch_sitzung_aufgabe on schule.versuch (testsitzung_id, aufgabe_id) where testsitzung_id is not null;
alter table schule.testsitzung drop column aufgaben;
alter table schule.testsitzung add column aufgaben bigint[] not null default '{}', add column if not exists abgeschlossen_am timestamptz, add column if not exists gestartet_am timestamptz default now(), add column if not exists block_id bigint, add column if not exists thema_id bigint,
  add column if not exists nachtest_runde smallint, add column if not exists punkte_max int, add column if not exists regel_version int, add column if not exists punkte int, add column if not exists ergebnis text;
alter table schule.regel add column if not exists hinweis text;
alter table schule.cockpit_np_erstwert add column if not exists hilfe smallint, add column if not exists anlauf smallint, add column if not exists am timestamptz, add column if not exists zeile_am timestamptz, add column if not exists testsitzung_id bigint, add column if not exists leer boolean;
-- Regeln an schule.einheit und Status-Vorgabe wie live (Gegenprüfung 1351; wie fta_test.py)
alter table schule.lernziel_stand alter column status set default 'offen';
alter table schule.lernziel_stand add column if not exists aktualisiert_am timestamptz default now();
alter table schule.versuch alter column am set default now();
alter table schule.karte_stand alter column serie set default 0, alter column richtig set default 0, alter column falsch set default 0, alter column sitzt set default false;
-- Füll-Aufgaben der alten Etappen (erfundene Struktur): Typen so, dass eine Etappe mit drei richtigen Antworten landen kann (2 Typen, 1 schwere Übung Stufe 3)
alter table schule.aufgabe disable trigger aufgabe_schutz;
update schule.aufgabe set typ = case stufe when 1 then 'direkt' when 2 then 'erkennen' else 'transfer' end where einheit_id in (67, 19) and pool = 'uebung' and reihenfolge >= 800;
alter table schule.aufgabe enable trigger aufgabe_schutz;
-- je alter Etappe eine Test- und eine Korrektur-Aufgabe (erfundene Struktur, wie im Wirkungstest)
insert into schule.aufgabe (einheit_id, thema_id, teilfaehigkeit, art, stufe, variante_gruppe, antworttyp, frage, loesung, loesungsweg, reihenfolge, pool, typ)
  select e.id, e.thema_id, x->>'lernziel', 'blocktest', 2, x->>'lernziel', 'zahl', '{"text": "synthetisch test"}', '{"wert": 1}', 'syn', 900 + o * 10 + case p.pool when 'test' then 0 else 1 end, p.pool, 'direkt'
    from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o), (values ('test'), ('korrektur')) p(pool) where e.id in (67, 19);
-- Schlüssel und Vorgaben wie np_runde_nachbau (für die Auslöser der Antwort-Buchung)
alter table schule.cockpit_np_erstwert add primary key (versuch_id);
alter table schule.sterne add constraint sterne_eindeutig unique (lernender_id, grund, bezug);
alter table schule.abgelegt add column if not exists sterne int;
alter table schule.abgelegt add constraint abgelegt_eindeutig unique (lernender_id, bezug);
alter table schule.wdh_runde add primary key (lernender_id, tag);
alter table schule.wdh_runde_etappe add primary key (lernender_id, tag, einheit_id, lernziel);
alter table schule.wdh_runde_etappe add foreign key (lernender_id, tag) references schule.wdh_runde (lernender_id, tag);
alter table schule.wdh_runde alter column angelegt_am set default now();
alter table schule.cockpit_np_ausgabe add column if not exists am2 int; alter table schule.cockpit_np_ausgabe drop column am2;
create sequence schule.cnpa_seq owned by schule.cockpit_np_ausgabe.id; alter table schule.cockpit_np_ausgabe alter column id set default nextval('schule.cnpa_seq'); alter table schule.cockpit_np_ausgabe add primary key (id);
alter table schule.cockpit_np_ausgabe alter column am set default now();
create sequence schule.cbe_seq owned by schule.cockpit_besprechung_etappe.id; alter table schule.cockpit_besprechung_etappe alter column id set default nextval('schule.cbe_seq'); alter table schule.cockpit_besprechung_etappe add primary key (id);
insert into schule.regel (schluessel, wert) values ('anwenden_pflicht', '0') on conflict (schluessel) do nothing;
-- Abschluss-Funktionen (echtes test_abschliessen_intern): Spalten/Tabellen, die der Text braucht (Struktur wie in den Migrationen)
alter table schule.testsitzung add column if not exists quote numeric, add column if not exists flug_geschafft boolean, add column if not exists ort_geschafft boolean;
alter table schule.route add column if not exists revision int not null default 0, add column if not exists ausloeser_sitzung_id bigint, add column if not exists ziel_themen bigint[], add column if not exists geaendert_am timestamptz,
  add column if not exists kann_schon_themen bigint[] not null default '{}';
alter table schule.lernziel_stand add column if not exists sicherungen int not null default 0, add column if not exists fehler_anzahl int not null default 0, add column if not exists letzte_sitzung_id bigint;
create table if not exists schule.route_aenderung (id bigint generated by default as identity primary key, lernender_id bigint, route_id bigint, akteur text, anlass text, alt_position int, neu_position int, ereignis jsonb, am timestamptz default now());
alter table schule.flug_erstabschluss alter column am set default now();
alter table schule.flug_erstabschluss add primary key (lernender_id, einheit_id);
"""

# Rest-Gerüst ohne Textquelle im Repo: Rechte, Rollen
ROLLEN = """do $r$ begin if not exists (select 1 from pg_roles where rolname = 'anon') then create role anon nologin; end if;
 if not exists (select 1 from pg_roles where rolname = 'authenticated') then create role authenticated nologin; end if; end $r$;"""


def funktionen():
    """Alle Funktionstexte in Ladereihenfolge (check_function_bodies = off)."""
    o = []
    # 1. Live-Stand der Buchungs-, Landungs-, Wiederholungs-Funktionen (np_runde_live, md5(prosrc) dort gegen die Datenbank geprüft); karte_buchen: Stand EINST-WDH2 (md5 090da56f, wie stufe3_einschalten_v2_test)
    for p in sorted(LIVE.glob('*.sql')):
        if p.stem in ('karte_buchen', 'karte_buchen_wdh2', 'uebung_pruefen_intern'):
            continue
        o.append(sp(p.stem, live(p.stem), 'np_runde_live (Live-Text)'))
    o.append(sp('karte_buchen', live('karte_buchen_wdh2'), 'np_runde_live/karte_buchen_wdh2 (Live-Text, md5 090da56f)'))
    # 2. Teilung (TL-S): kind_zweig, lernziele_anlegen
    o.append(sp('kind_zweig', fn('20261123_tl_s_teilung.sql', 'kind_zweig'), 'Migration 20261123_tl_s_teilung (letzte Vollfassung)'))
    o.append(sp('lernziele_anlegen', fn('20261123_tl_s_teilung.sql', 'lernziele_anlegen'), 'Migration 20261123_tl_s_teilung (einzige Vollfassung)'))
    # 3. VTEST-S-Stand (live): etappen_stand, nachtest_*, test_starten_intern; je md5 = VS-Konstante
    assert md5(VS.tsi_neu()) == 'fd87f0545441a31dd83d309d8dc73867'          # = live (FT-A bindet daran)
    o.append("create or replace function schule.test_starten_intern(p_lernender bigint, p_daten jsonb)\n returns jsonb language plpgsql set search_path to ''\nas $function$" + VS.tsi_neu() + "$function$;")
    HERKUNFT['test_starten_intern'] = 'VTEST-S neu (Repo-Text, md5 fd87f054 = live; danach FT-A-Paket aus tools/tests/aus/fta_einspielen.sql)'
    o.append("create or replace function schule.etappen_stand(p_lernender bigint, p_einheit bigint)\n returns jsonb language sql stable set search_path to ''\nas $function$" + VS.es_neu() + "$function$;")
    HERKUNFT['etappen_stand'] = 'VTEST-S neu (Repo-Text aus TEMPO-S1 + VTEST-S-Patch)'
    o.append("create or replace function schule.nachtest_auswahl(p_l bigint, p_e bigint, p_lz text, p_anzahl int)\n returns bigint[] language sql stable set search_path to ''\nas $function$" + VS.na_neu() + "$function$;")
    o.append("create or replace function schule.nachtest_stand(p_lernender bigint, p_einheit bigint)\n returns jsonb language plpgsql stable set search_path to ''\nas $function$" + VS.ns_neu() + "$function$;")
    HERKUNFT['nachtest_auswahl'] = HERKUNFT['nachtest_stand'] = 'VTEST-S neu (Repo-Text)'
    o.append(sp('nachtest_je_etappe', fn('20261124_nt_s_nachtest_menge.sql', 'nachtest_je_etappe'), 'Migration 20261124_nt_s_nachtest_menge'))
    # 4. Lese-Pfad: einheit_lesen_intern (Live-Text 12.12.2026, md5 dbd307dd) und seine Helfer
    el = (W / 'tools/tests/stufe3_v2_live/einheit_lesen_intern.sql').read_text(encoding='utf-8').rstrip().rstrip(';') + ';'
    assert md5(prosrc(el)) == 'dbd307ddf4c1b6701103edffc6307f01'
    o.append(sp('einheit_lesen_intern', el, 'tools/tests/stufe3_v2_live (Live-Text 12.12.2026, md5 dbd307dd)'))
    ad = fn('20261118_w150_f_stufen_typ_bonus.sql', 'aufgabe_anzeige')
    ad = rep(ad, "'typ', a.typ, 'bonus'", "'typ', a.typ, 'form', a.form, 'zaehlt', a.zaehlt, 'bonus'")      # FT-S (Migration 20261203_ft_s_form_takt, Textstelle wörtlich)
    o.append(sp('aufgabe_anzeige', ad, 'Migration 20261118_w150_f + Stelle aus 20261203_ft_s_form_takt'))
    o.append(sp('stufe3_uebungen_markieren', s3x('stufe3_uebungen_markieren'), 'Migration 20261223_stufe3_regel (execute-Block)'))
    for datei, name in (('20261119_w176_h_sollte.sql', 'heute_selbst'), ('20261120_lb3_nachbesserung.sql', 'heute_bis'), ('20261126_zp_s_zusatz_plan.sql', 'flug_ohne_test'),
                        ('20261120_lb3_kann_wiederholen.sql', 'thema_kann_wdh'), ('20261126_zp_s_zusatz_plan.sql', 'zusatz_eingeplant'), ('20261120_lb3_kann_wiederholen.sql', 'flug_nachtest'),
                        ('20261119_w176_h_muss.sql', 'etappe_fertig'), ('20261120_lb3_nachbesserung.sql', 'karte_sicher'), ('20261203_ft_s_form_takt.sql', 'karte_bearbeitungen'),
                        ('20261122_wd_s3_frische_aufgaben.sql', 'wdh_fehler'), ('20261204_rb_s_regelbezug.sql', 'regelbezug_antwort'), ('20261202_bd_s2_bedingung_ausgabe.sql', 'loesung_sicht'),
                        ('20261118_w176_t4_expeditionen.sql', 'expedition_sichtbar'), ('20261125_ex_f_expedition_familie.sql', 'expedition_voraussetzungen_ok'),
                        ('20261118_w176_t4_expeditionen.sql', 'expedition_teil_erledigt'), ('20261125_ex_s_expedition.sql', 'expedition_buchen'), ('20261210_fb_s_fehlerkarten.sql', 'fehlerkarte_faellig'),
                        ('20261125_ex_f_expedition_familie.sql', 'expedition_etappe'), ('20261125_ex_s_expedition.sql', 'expedition_fehlerfrei'), ('20261125_ex_f_expedition_familie.sql', 'thema_familie'),
                        ('20261210_fb_s_fehlerkarten.sql', 'fehlerkarte_ab'), ('20261210_fb_s_fehlerkarten.sql', 'fehlerkarte_an'), ('20261210_fb_s_fehlerkarten.sql', 'fehlerkarte_regel'),
                        ('20261210_fb_s_fehlerkarten.sql', 'fehlerkarte_serie'), ('20261217_wd6_wiederholung_gezielt.sql', 'misch_takt'), ('20261217_wd6_wiederholung_gezielt.sql', 'mischkarten_waehlen'),
                        ('20261212_vtest_s.sql', 'verstehen_korrektur_art'), ('20261222_cockpit_s2.sql', 'mischkarten')):
        o.append(sp(name, fn(datei, name), f'Migration {datei[:-4]} (letzte Vollfassung im Repo)'))
    t = (MIG / '20261114_w150_jahrgang_plan_inhalte.sql').read_text(encoding='utf-8')
    i = t.index('create or replace function schule.ist_plan(')
    o.append(sp('ist_plan', t[i:t.index('$$;', t.index('$$', i) + 2) + 3], 'Migration 20261114_w150_jahrgang_plan_inhalte (einzige Fassung)'))
    for n in ('lerntage_seit', 'sterne_regel', 'uebung_pruefen_intern', 'test_antwort_intern', 'test_abschliessen_intern'):
        o.append(echt(n))
    o.append(sp('ort_stand', fn('20261120_lb3_kann_wiederholen.sql', 'ort_stand'), 'Migration 20261120_lb3_kann_wiederholen (letzte Vollfassung im Repo; Datenbankstand nicht abgefragt)'))
    # NACHGESTELLT, nicht im Repo / nicht freigegebene Abfrage: Einstufung nur für art = nachtest (in den Fällen a-g nie aufgerufen); flug_abschluss nur Anzeigezusatz (stable, schreibt nicht)
    o.append(sp('nachtest_einstufung', "create or replace function schule.nachtest_einstufung(p_richtig int, p_gesamt int) returns text language sql immutable set search_path to '' as $$ select case when p_richtig::numeric / greatest(p_gesamt, 1) >= 0.8 then 'bestanden' else 'rueckreise' end $$;",
                'NACHGESTELLT (Text nicht im Repo; wird nur bei art = nachtest aufgerufen, in den Fällen a-g nie)'))
    o.append(sp('flug_abschluss', "create or replace function schule.flug_abschluss(p_l bigint, p_sitzung bigint) returns jsonb language sql stable set search_path to '' as $$ select '{}'::jsonb $$;",
                'NACHGESTELLT (Anzeige-Zusatz zum Ergebnis, stable = schreibt nichts; nur aufgerufen, wenn flug_geschafft/ort_geschafft gesetzt)'))
    return o


def sql_funktionen():
    return 'set check_function_bodies = off;\n' + '\n'.join(funktionen()) + '\nreset check_function_bodies;\n'


def sql_trigger():
    return (W / 'tools/tests/np_runde_tr.sql').read_text(encoding='utf-8')


def aufbau(pg):
    """Nachbau Tranche 2 + Spalten + Funktionen + Auslöser. Rückgabe: pg (am Ende pg.ende())."""
    pg.sql(N1.DDL + N1.AW + N1.FB_FUNKTIONEN + N2.daten_sql())
    pg.sql(COLS)
    pg.sql(ROLLEN)
    pg.sql(sql_funktionen())
    pg.sql(sql_trigger())
    return pg


if __name__ == '__main__':
    print(sql_funktionen())
