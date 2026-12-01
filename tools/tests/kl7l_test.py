"""Test für KL7-L (drei neue Etappen in die geteilten Themen 44/46): tools/kl7l_sql.py, Pakete tools/tests/aus/kl7l_*.sql,
Migration supabase/migrations/20261215_kl7l_neue_etappen.sql.

Teil 1 (immer): Dateien auf dem Stand, Migration = Einspiel-Paket, kein DROP/DELETE-Befehl, kein BEGIN/COMMIT, alte Aufgaben der Themen-Dateien
  gegen origin/lernen-app unverändert (nur hinten angehängt), keine Schlüssel.
Teil 2 (nur mit lokalem Postgres; NACHBAU, erfundene Daten – NICHT die echte Datenbank): RB-S-Nachbau (tools/tests/regelbezug_nachbau.sql,
  antwort_bewerten, Paket rb_s_einspielen.sql) + Teilung wie nach TL-S (Thema 44 Teil 1, Thema 46 Teil 2 mit eigener Einheit, Pflicht je Gruppe),
  Pflicht-Regel aus TL-S/LZ-S (pflicht_lernziele, lernziele_anlegen, pflicht_abgleichen, stufe_etappen), aufgaben_einfuegen (W150-F + FT-S),
  Reise (reise_land/reise_stadt/reise_abweichung aus RD-S); thema_stufe, schuljahr_fluege_alle, nachbessern, ziel_rechnen als vereinfachte ATTRAPPEN.
  Kind 1 Gymnasium (44 Teil 1 geschafft), Kind 2 RS I (46 Teil 2 geschafft, Ort fertig), Testkind RS II/III (44 Teil 1 begonnen).
  Fälle: Probe (execute und direkt) rollt zurück und weist „wieder offen“ (Kind 2) und die Gym-Zahlen aus; strenges Einspielen bricht ab;
  Variante mit Erlaubnis spielt ein; Inhalt/Pflicht/Stadt/Zuordnung/Fehlbilder geprüft; zweiter Lauf ändert nichts; Teilstand, offene Test-Sitzung,
  belegte Stadt -> Abbruch ohne Änderung.
Aufruf: python3 -I tools/tests/kl7l_test.py   (endet mit OK)
"""
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
sys.path.insert(0, str(WURZEL / 'tools'))
import kl7l_sql as K  # noqa: E402
import regelbezug_sql_test as T  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'


def teil1():
    p = subprocess.run([sys.executable, '-I', 'tools/kl7l_sql.py', '--pruefen'], capture_output=True, text=True, cwd=str(WURZEL))
    assert p.returncode == 0, p.stderr
    probe = (AUS / 'kl7l_probe.sql').read_text(encoding='utf-8')
    einsp = (AUS / 'kl7l_einspielen.sql').read_text(encoding='utf-8')
    assert K.MIGRATION.read_text(encoding='utf-8') == einsp
    assert 'PROBELAUF bestanden' in probe and 'v_probe constant boolean := true' in probe and 'v_probe constant boolean := false' in einsp
    for t in (einsp, probe):
        code = '\n'.join(z for z in t.split('\n') if not z.lstrip().startswith('--'))
        assert not re.search(r'(?im)^\s*(begin|commit|rollback|savepoint)\s*;', code)
        assert not re.search(r'(?i)(^|;)\s*(drop|delete|truncate\s+schule)\b', code, re.M), 'kein DROP/DELETE'
        assert "set_config('lock_timeout', '3s', true)" in code
        assert K.SCHREIBER_COMMIT in t
    # alte Aufgaben der beiden Themen-Dateien unverändert (neue nur hinten)
    for schl in K.SCHLUESSEL.values():
        alt = json.loads(subprocess.run(['git', 'show', f'0f7ac6d7^:inhalte/themen/{schl}.json'], capture_output=True, cwd=str(WURZEL), check=True).stdout)
        neu = json.loads((WURZEL / 'inhalte/themen' / f'{schl}.json').read_text(encoding='utf-8'))
        assert neu['aufgaben'][:len(alt['aufgaben'])] == alt['aufgaben'], schl
        assert {a['l'] for a in neu['aufgaben'][len(alt['aufgaben']):]} <= {'verketten', 'mittelpunkt', 'seite_winkel'}
        assert [e for e in neu['inhalt']['etappen'] if e['lernziel'] not in ('verketten', 'mittelpunkt', 'seite_winkel')] == alt['inhalt']['etappen'], schl
    et, n_auf, n_fb, weg = K.daten()
    assert n_auf == 90 and not weg, (n_auf, weg)
    assert not re.search(r'(?i)(eyJ[a-z0-9]{20}|sk-[a-z0-9]{20}|service_role)', einsp)
    print(f'Teil 1 bestanden: Pakete auf dem Stand (Schreiber {K.SCHREIBER_COMMIT}), {n_auf} Aufgaben, {n_fb} Fehlbilder, alte Aufgaben/Karten unverändert')
    return probe, einsp, et


def auszug(datei, anfang, ende='$function$;'):
    s = (MIG / datei).read_text(encoding='utf-8')
    i = s.index(anfang)
    j = re.compile(r'\bas \$').search(s, i).end()
    return s[i:s.index(ende, j) + len(ende)]


def nachbau():
    s = (MIG / '20261116_w150_r2_fehlermuster_zweiter_versuch.sql').read_text(encoding='utf-8')
    i = s.index('create or replace function schule.antwort_bewerten')
    ab = s[i:s.index('end $function$;', i) + len('end $function$;')]
    ae = auszug('20261118_w150_f_stufen_typ_bonus.sql', 'create or replace function schule.aufgaben_einfuegen(')
    ae = ae.replace('reihenfolge, pool, typ)', 'reihenfolge, pool, typ, form, zaehlt)').replace("x->>'g' from q", "x->>'g', x->>'form', x->>'zaehlt' from q")   # FT-S
    tl = 'auszug_tl'
    fk = [auszug('20261123_tl_s_teilung.sql', f'create or replace function schule.{n}(') for n in ('kind_zweig', 'kind_gruppe', 'pflicht_schluessel', 'lernziele_anlegen', 'pflicht_abgleichen')]
    lz = [auszug('20261126_lz_s_ladezeit.sql', f'create or replace function schule.{n}(', '$$;') for n in ('pflicht_lernziele', 'stufe_etappen')]
    te = auszug('20261120_lb3_kann_wiederholen.sql', 'create or replace function schule.thema_einheit(')
    rd = (MIG / '20261125_rd_s_reise.sql').read_text(encoding='utf-8')
    ra = rd[rd.index('create or replace view schule.reise_abweichung as'):rd.index('revoke all on schule.reise_abweichung')]
    del tl
    return '\n'.join([(WURZEL / 'tools/tests/regelbezug_nachbau.sql').read_text(encoding='utf-8'), ab, """
alter table schule.lernender add column schulart text, add column zweig text, add column klasse int;
alter table schule.thema add column teil_nr smallint, add column teil_von smallint, add column teil_stamm bigint, add column zusatz text[];
alter table schule.einheit add column block_id bigint, add column version int not null default 1, add column freigegeben_am timestamptz;
create table schule.block (id bigint primary key, stadt text);
create table schule.lernziel_stand (lernender_id bigint, einheit_id bigint, lernziel text, pflicht boolean, status text not null default 'offen', primary key (lernender_id, einheit_id, lernziel));
create table schule.karte_stand (lernender_id bigint, einheit_id bigint, lernziel text, sitzt boolean not null default false, sitzt_am timestamptz, gesetzt_am timestamptz,
  primary key (lernender_id, einheit_id, lernziel));
create table schule.route (id bigserial primary key, lernender_id bigint, block_id bigint, art text not null default 'normal', status text);
create table schule.sterne (id bigserial primary key, lernender_id bigint, menge int, grund text, bezug text);
create table schule.testsitzung (id bigserial primary key, lernender_id bigint, einheit_id bigint, status text, abgeschlossen_am timestamptz);
create table schule.etappe_text (thema_id bigint not null references schule.thema(id), lernziel text not null, kann text, geaendert_am timestamptz not null default now(), primary key (thema_id, lernziel));
create table schule.zuordnung (id bigserial primary key, eintrag_id bigint, thema_id bigint, bezug text default 'haupt', pruefstatus text default 'geprueft', etappen text[], rolle text);
create table schule.reise_land (id bigint primary key, art text not null, thema_id bigint unique, name text);
alter table schule.reise_land add constraint reise_land_id_thema unique (id, thema_id);
create table schule.reise_stadt (id bigint generated always as identity primary key, art text not null, land_id bigint not null references schule.reise_land(id), thema_id bigint,
  einheit_id bigint, lernziel text, name text not null, breite numeric(9,5) not null, laenge numeric(9,5) not null, geonames_id bigint not null, geonames_name text,
  reihenfolge integer not null check (reihenfolge > 0), kuer_vorschlag text[],
  constraint reise_stadt_land_thema foreign key (land_id, thema_id) references schule.reise_land (id, thema_id),
  constraint reise_stadt_einmal unique (geonames_id), constraint reise_stadt_etappe unique (thema_id, lernziel), constraint reise_stadt_folge unique (land_id, art, reihenfolge));
-- Schutz freigegebener Einheiten (vereinfacht wie einheit_schutz): Inhalt nur, wenn die Einheit nicht freigegeben ist
create function schule.einheit_schutz() returns trigger language plpgsql as $f$ begin
  if old.status = 'freigegeben' and new.status = 'freigegeben' and new.inhalt is distinct from old.inhalt then raise exception 'freigegebene Einheit ist unveränderlich'; end if;
  return new; end $f$;
create trigger einheit_schutz before update on schule.einheit for each row execute function schule.einheit_schutz();
""", ae, te] + fk + lz + [ra + ';', """
-- ATTRAPPEN (vereinfacht; der Test prüft nur, dass das Paket sie vorher/nachher richtig gegenüberstellt)
create function schule.thema_stufe(p_l bigint, p_t bigint) returns jsonb language plpgsql stable set search_path to '' as $f$
declare v_e bigint := schule.thema_einheit(p_t); v_et text[]; v_gel int;
begin
  v_et := schule.stufe_etappen(p_l, v_e);
  select count(*) into v_gel from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = v_e and k.sitzt and k.lernziel = any(v_et);
  return jsonb_build_object('stufe', case when cardinality(v_et) > 0 and v_gel = cardinality(v_et) then 'komplett' when v_gel > 0 then 'dran' else 'kommt' end,
                            'etappen', cardinality(v_et), 'gelandet', v_gel);
end $f$;
create function schule.schuljahr_fluege_alle(p_l bigint, p_voll boolean default false)
 returns table (schulart text, klasse int, thema_id bigint, mit_einheit boolean, pflicht boolean, etappen int, gelandet int, etappen_pflicht int, gelandet_pflicht int)
 language sql stable set search_path to '' as $f$
  select sa, 7, t.id, true, true, jsonb_array_length(e.inhalt->'etappen'),
         (select count(*)::int from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = e.id and k.sitzt),
         coalesce(jsonb_array_length(e.inhalt#>array['bewertung', 'pflicht_je_schulart', case sa when 'gym_by' then 'gym_by' else 'rs_I' end]), 0),
         (select count(*)::int from schule.karte_stand k where k.lernender_id = p_l and k.einheit_id = e.id and k.sitzt
             and e.inhalt#>array['bewertung', 'pflicht_je_schulart', case sa when 'gym_by' then 'gym_by' else 'rs_I' end] ? k.lernziel)
    from unnest(array['gym_by', 'rs_by']) sa, schule.thema t join schule.einheit e on e.id = schule.thema_einheit(t.id)
   where sa <> 'gym_by' or coalesce(jsonb_array_length(e.inhalt#>'{bewertung,pflicht_je_schulart,gym_by}'), 1) > 0;   -- Teil ohne Gym-Pflicht = Zusatz (wie live 46 Teil 2)
$f$;
create function schule.nachbessern(p_l bigint) returns jsonb language sql stable set search_path to '' as $f$
  select coalesce(jsonb_agg(k.lernziel order by k.lernziel), '[]') from schule.karte_stand k where k.lernender_id = p_l and not k.sitzt and k.sitzt_am is not null $f$;
create table schule.ziel (id bigserial primary key, lernender_id bigint, status text);
insert into schule.ziel (lernender_id, status) values (3, 'aktiv'), (1, 'abgeloest');
create table public.ziel_log (id bigserial primary key, lernender_id bigint);
create function schule.ziel_pflegen(p_l bigint, p_zeit timestamptz default null) returns jsonb language sql volatile set search_path to '' as $f$
  insert into public.ziel_log (lernender_id) values (p_l) returning jsonb_build_object('kind', p_l, 'verlauf', '[]'::jsonb) $f$;
create function schule.ziel_rechnen(p_l bigint) returns jsonb language sql stable set search_path to '' as $f$
  select jsonb_object_agg(f.schulart, round(100.0 * f.g / nullif(f.e, 0))) from (select schulart, sum(gelandet) g, sum(etappen) e from schule.schuljahr_fluege_alle(p_l) group by 1) f $f$;
"""])


def daten(et):
    kon = json.loads((WURZEL / 'inhalte/themen/abbildungen.kongruenz.json').read_text(encoding='utf-8'))['inhalt']
    kst = json.loads((WURZEL / 'inhalte/themen/geometrie.konstruktion.json').read_text(encoding='utf-8'))['inhalt']
    neu = {'verketten', 'mittelpunkt', 'seite_winkel'}

    def inhalt(voll, behalten, pj):
        i = json.loads(json.dumps(voll))
        i['etappen'] = [x for x in i['etappen'] if x['lernziel'] in behalten]
        i['teilfaehigkeiten'] = [x for x in i['teilfaehigkeiten'] if x['k'] not in neu]
        for ab in i['abschnitte']: ab['lernziele'] = [x for x in ab['lernziele'] if x not in neu]
        b = i['bewertung']
        b['lernziele_pflicht'] = [x for x in b['lernziele_pflicht'] if x in behalten]
        b['lernziele_vertiefung'] = [x for x in b['lernziele_vertiefung'] if x in behalten]
        b['pflicht_je_schulart'] = pj
        return json.dumps(i, ensure_ascii=False).replace("'", "''")
    t1 = ['gleichschenklig', 'kongruenzsatz', 'konstruierbar', 'planfigur', 'satz_kehrsatz']
    t2 = ['verschiebung', 'gegenvektor', 'vektor_koordinaten']
    pj44 = {g: t1 for g in ('gym_by', 'rs_I', 'rs_II_III', 'myp_standard', 'myp_extended')}
    pj46 = {'gym_by': [], 'rs_I': t2, 'rs_II_III': t2, 'myp_standard': t2, 'myp_extended': t2}
    s = f"""
insert into schule.lernender (id, ist_test, schulart, zweig, klasse) values (1, false, 'gym_by', null, 7), (2, false, 'rs_by', 'rs_I', 7), (3, true, 'rs_by', 'rs_II_III', 7)
  on conflict (id) do update set ist_test = excluded.ist_test, schulart = excluded.schulart, zweig = excluded.zweig, klasse = excluded.klasse;
insert into schule.thema (id, schluessel, unterthema, teil_nr, teil_von, teil_stamm) values
  (44, 'geometrie.konstruktion', 'Teil 1', 1, 2, 44), (46, 'abbildungen.kongruenz', 'Teil 1', 1, 3, 46), (146, 'abbildungen.kongruenz_teil2', 'Teil 2', 2, 3, 46), (10, 'anderes', 'anderes', null, null, null);
insert into schule.block values (5, 'Ort 44'), (6, 'Ort 46-2'), (7, 'Ort 46'), (8, 'Ort 10');
insert into schule.einheit (id, thema_id, status, inhalt, block_id) values
  (57, 44, 'freigegeben', '{inhalt(kst, t1, pj44)}', 5), (154, 146, 'freigegeben', '{inhalt(kon, t2, pj46)}', 6),
  (54, 46, 'freigegeben', '{{"etappen": [{{"lernziel": "achsenspiegelung"}}], "bewertung": {{"lernziele_pflicht": ["achsenspiegelung"]}}}}', 7),
  (10, 10, 'freigegeben', '{{"etappen": [{{"lernziel": "x"}}], "bewertung": {{"lernziele_pflicht": ["x"]}}}}', 8);
insert into schule.aufgabe (id, einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, reihenfolge, pool) values
  (11, 57, 'konstruierbar', 'zahl', '{{"text": "alt 1"}}', null, '{{"wert": 3}}', 5, 'uebung'),
  (12, 154, 'vektor_koordinaten', 'auswahl', '{{"text": "alt 2"}}', '["a", "b"]', '{{"index": 1}}', 9, 'uebung'),
  (13, 10, 'x', 'zahl', '{{"text": "alt 3"}}', null, '{{"wert": 1}}', 1, 'test');
select setval(pg_get_serial_sequence('schule.aufgabe', 'id'), 100);
insert into schule.aufgabe_regel values (11, 'id.geometrie.deckungsgleich');
insert into schule.aufgabe_fehlbild (aufgabe_id, nr, art, luecke, wert, beschreibung) values (11, 1, 'zahl', null, '4', 'eins zu viel');
insert into schule.etappe_text values (44, 'konstruierbar', 'alt', '2026-11-20'), (146, 'vektor_koordinaten', 'alt', '2026-11-20');
-- wie live gemeldet: 871 nur am Stamm-Thema 46 ohne Liste; 909 am Teil mit Liste; 876 mit Liste; 953 am Teil ohne Liste (unbekannt)
insert into schule.zuordnung (eintrag_id, thema_id, etappen) values (871, 46, null), (909, 146, '{{verschiebung,vektor_koordinaten}}'),
  (120, 146, '{{verschiebung}}'), (876, 44, '{{konstruierbar}}'), (953, 44, null), (145, 44, '{{kongruenzsatz,konstruierbar}}');
insert into schule.reise_land values (1, 'flug', 44, 'Ruanda'), (2, 'flug', 146, 'Algerien'), (3, 'flug', 46, 'Marokko'), (4, 'flug', 10, 'Anders');
insert into schule.reise_stadt (art, land_id, thema_id, einheit_id, lernziel, name, breite, laenge, geonames_id, reihenfolge) values
""" + ',\n'.join(f"  ('etappe', 1, 44, 57, '{lz}', 'S44-{i}', 0, 0, {9000 + i}, {i})" for i, lz in enumerate(t1, 1)) + ',\n' \
        + ',\n'.join(f"  ('etappe', 2, 146, 154, '{lz}', 'S46-{i}', 0, 0, {9100 + i}, {i})" for i, lz in enumerate(t2, 1)) + ",\n  ('etappe', 3, 46, 54, 'achsenspiegelung', 'S46', 0, 0, 9200, 1), ('etappe', 4, 10, 10, 'x', 'S10', 0, 0, 9300, 1);\n"
    # Kind 1 (Gym): 44 Teil 1 geschafft; Kind 2 (RS I): 46 Teil 2 geschafft, Ort fertig; Testkind (RS II/III): 44 Teil 1 begonnen
    s += ''.join(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (1, 57, '{lz}', true, now() - interval '5 days');\n" for lz in t1)
    s += ''.join(f"insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (2, 154, '{lz}', true, now() - interval '5 days');\n" for lz in t2)
    s += "insert into schule.karte_stand (lernender_id, einheit_id, lernziel, sitzt, sitzt_am) values (3, 57, 'gleichschenklig', true, now() - interval '2 days');\n"
    s += "insert into schule.route (lernender_id, block_id, status) values (1, 5, 'fertig'), (2, 6, 'fertig'), (3, 5, 'offen');\n"
    s += "insert into schule.sterne (lernender_id, menge, grund, bezug) values (2, 100, 'ort', 'block:6');\n"
    s += "insert into schule.testsitzung (lernender_id, einheit_id, status, abgeschlossen_am) values (2, 154, 'abgeschlossen', now() - interval '4 days');\n"
    s += "select schule.lernziele_anlegen(l, e) from (values (1, 57), (2, 154), (3, 57)) v(l, e);\nupdate schule.lernziel_stand set status = 'fehler' where lernender_id = 3 and lernziel = 'kongruenzsatz';\n"
    return s


def w(pg, sql):
    return pg.sql('\\pset tuples_only on\n\\pset format unaligned\n' + sql).strip()


ZAEHLEN = ("select (select count(*) from schule.aufgabe) || '/' || (select count(*) from schule.aufgabe_fehlbild) || '/' || (select count(*) from schule.aufgabe_regel) || '/' "
           "|| (select count(*) from schule.etappe_text) || '/' || (select count(*) from schule.reise_stadt) || '/' || (select count(*) from schule.lernziel_stand) || '/' "
           "|| (select md5(string_agg(inhalt::text, '|' order by id)) from schule.einheit) || '/' || (select md5(string_agg(z::text, '|' order by id)) from schule.zuordnung z);")


def fehler(out):
    z = [x for x in out.splitlines() if 'ERROR:' in x]
    assert z, out[-600:]
    return z[0]


def teil2(probe, einsp, et):
    bindir = T.pg_bin()
    if not bindir:
        print('Teil 2 übersprungen: kein lokales PostgreSQL'); return
    pg = T.PG(bindir)
    try:
        pg.sql(nachbau())
        pg.sql("""insert into schule.thema (id, schluessel) values (4, 'bestand'); insert into schule.einheit (id, thema_id, status) values (4, 4, 'freigegeben');
insert into schule.aufgabe (einheit_id, variante_gruppe, antworttyp, frage, antworten, loesung, tipp, loesungsweg, reihenfolge) values
  (4, 'teiler', 'zahl', '{"text": "Bestand zahl"}', null, '{"wert": 12}', 't', 'w', 1),
  (4, 'teiler', 'auswahl', '{"text": "Bestand auswahl"}', '["a", "b", "c"]', '{"index": 1}', 't', 'w', 2),
  (4, 'teiler', 'luecken', '{"text": "Bestand luecken"}', null, '{"werte": [3, 4, 5]}', 't', 'w', 3);""")   # wie regelbezug_sql_test (RB-S-Paket prüft daran)
        pg.paket((AUS / 'rb_s_einspielen.sql').read_text(encoding='utf-8'))
        pg.sql(daten(et))
        z0 = w(pg, ZAEHLEN)
        # Probelauf (wie der Projektleiter und direkt): bestanden, nichts geändert, Befunde ausgewiesen
        out = pg.paket(probe, 'KL7-L PROBELAUF NICHT bestanden (Einspielen würde abbrechen: ein geschaffter Flug würde wieder offen')
        pg.sql(probe, 'KL7-L PROBELAUF NICHT bestanden')
        assert w(pg, ZAEHLEN) == z0
        m = fehler(out)
        assert '"zustand": "eingespielt"' in m and '"aufgaben": 90' in m and '"wieder_offen": 1' in m, m[:1500]
        assert '"gym_klasse7_geaendert": 3' in m, m[:1500]
        assert '"was": "keine Zuordnung zu diesem Teil – nichts geändert"' in m and '"Etappenliste leer (unbekannt) – nichts zu tun"' in m \
            and '"Etappe wird hinter vektor_koordinaten ergänzt"' in m and '"vorpruefung": []' in m, m[:3000]
        wo = json.loads(m[m.rindex(' – wieder offen: ') + len(' – wieder offen: '):m.rindex(' – Gym Klasse 7:')])
        assert len(wo) == 1 and wo[0]['kind'] == 2 and wo[0]['teil'] == 146 and wo[0]['vorher']['stufe'] == 'komplett' and wo[0]['nachher']['pflicht_offen'] == 2, wo
        print('Probelauf: rollt zurück; weist Kind 2 (RS, 46 Teil 2 geschafft) als „wieder offen“ (2 neue Pflicht-Etappen) und die Gym-Zahl Klasse 7 aller Kinder aus')
        # streng: Abbruch, nichts geändert
        out = pg.paket(einsp, 'KL7-L ABBRUCH – nichts geändert: ein geschaffter Flug würde wieder offen')
        assert w(pg, ZAEHLEN) == z0
        # Negativfälle (jeweils in einer Transaktion, die abbricht)
        for vor, meldung in (
                ("insert into schule.testsitzung (lernender_id, einheit_id, status) values (3, 57, 'laeuft');", 'offene Test-Sitzung'),
                ("insert into schule.reise_stadt (art, land_id, name, breite, laenge, geonames_id, reihenfolge) values ('reserve', 1, 'x', 0, 0, 202217, 99);", 'schon vergeben'),
                ("update schule.einheit set status = 'geprueft' where id = 154; update schule.einheit set inhalt = jsonb_set(inhalt, '{etappen}', (inhalt->'etappen') || '[{\"lernziel\": \"verketten\"}]') where id = 154; update schule.einheit set status = 'freigegeben' where id = 154;", 'Teilstand'),
                ("update schule.einheit set inhalt = inhalt #- '{bewertung,pflicht_je_schulart}', status = 'geprueft' where id = 57;", 'keine Pflicht je Gruppe')):
            o = pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', 'KL7-L ABBRUCH – nichts geändert')
            assert meldung in fehler(o), (meldung, fehler(o)[:400])
        assert w(pg, ZAEHLEN) == z0
        # alle Befunde in EINEM Lauf: Probe besteht und nennt beide, Einspielen bricht mit beiden ab
        vor = ("insert into schule.testsitzung (lernender_id, einheit_id, status) values (3, 57, 'laeuft');"
               "insert into schule.reise_stadt (art, land_id, name, breite, laenge, geonames_id, reihenfolge) values ('reserve', 1, 'x', 0, 0, 202217, 99);")
        o = fehler(pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${probe}$rbpaketinhalt$; end $rbpaket$;', 'KL7-L PROBELAUF NICHT bestanden'))
        assert 'offene Test-Sitzung' in o and 'Muhanga (Gitarama)' in o and '"wieder_offen": 1' in o, o[:2500]
        o = fehler(pg.sql(vor + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', 'KL7-L ABBRUCH'))
        assert 'offene Test-Sitzung' in o and 'Muhanga (Gitarama)' in o, o[:1500]
        assert w(pg, ZAEHLEN) == z0
        # Kind 2 hat 46 Teil 2 nicht ganz geschafft (wie live: wieder offen 0) -> Probe besteht, Gym +1 erlaubt
        pg.sql("update schule.karte_stand set sitzt = false where lernender_id = 2 and lernziel = 'vektor_koordinaten'; update schule.route set status = 'offen' where lernender_id = 2;")
        z0 = w(pg, ZAEHLEN)
        m = fehler(pg.paket(probe, 'KL7-L PROBELAUF bestanden'))
        assert '"wieder_offen": 0' in m and '"gym_klasse7_geaendert": 3' in m and '"gym_ausserhalb_erlaubnis": 0' in m, m[:1500]
        # Gym-Änderung größer als erlaubt (Attrappe zählt Gym doppelt) -> Probe NICHT bestanden, Einspielen bricht ab
        # Gym-Zählung nicht GENAU +1 / 0 / 0 / 0 (Attrappe verfälscht) -> Probe NICHT bestanden, Einspielen bricht ab
        x44 = "(select count(*)::int from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') q where e.id = 57 and q->>'lernziel' = 'seite_winkel')"
        for name, et_ausdruck, gel_ausdruck in (('zu viel', "case when schulart = 'gym_by' then etappen * 2 else etappen end", 'gelandet'),
                                                ('ausbleibendes +1', f"case when schulart = 'gym_by' and thema_id = 44 then etappen - {x44} else etappen end", 'gelandet'),
                                                ('zusätzliche Landung', 'etappen', f"case when schulart = 'gym_by' and thema_id = 44 then gelandet + {x44} else gelandet end")):
            falsch = ("alter function schule.schuljahr_fluege_alle(bigint, boolean) rename to schuljahr_fluege_alle_1;"
                      "create function schule.schuljahr_fluege_alle(p_l bigint, p_voll boolean default false) returns table (schulart text, klasse int, thema_id bigint, mit_einheit boolean, "
                      "pflicht boolean, etappen int, gelandet int, etappen_pflicht int, gelandet_pflicht int) language sql stable set search_path to '' as $f$ "
                      f"select schulart, klasse, thema_id, mit_einheit, pflicht, {et_ausdruck}, {gel_ausdruck}, etappen_pflicht, gelandet_pflicht "
                      "from schule.schuljahr_fluege_alle_1(p_l, p_voll) $f$;").replace('schule.einheit', 'schule.einheit')
            pg.sql(falsch + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${probe}$rbpaketinhalt$; end $rbpaket$;', 'Gym Klasse 7 nicht genau wie erlaubt')
            pg.sql(falsch + f'\ndo $rbpaket$ begin execute $rbpaketinhalt${einsp}$rbpaketinhalt$; end $rbpaket$;', 'KL7-L ABBRUCH – nichts geändert: Gym Klasse 7 nicht genau wie erlaubt')
        assert w(pg, ZAEHLEN) == z0
        print('Wieder offen -> Probe NICHT bestanden und Einspielen Abbruch; Gym genau +1 erlaubt (Probe bestanden), zu viel / ausbleibendes +1 / zusätzliche Landung -> Abbruch; Abbruch bei offener Test-Sitzung, belegter Stadt, Teilstand, fehlender Pflicht je Gruppe – nichts geändert')
        # nach Entscheidung (Variante mit Erlaubnis): eingespielt
        alt_fb = w(pg, "select md5(string_agg(x::text, '|' order by aufgabe_id, nr)) from schule.aufgabe_fehlbild x;")
        out = pg.paket(einsp)
        assert 'KL7-L eingespielt' in out, out[-800:]
        n_fb = sum(len(a['fb']) for e in et for a in e['aufgaben'])
        assert w(pg, "select count(*) from schule.aufgabe where id > 100;") == '90'
        assert w(pg, "select count(*) from schule.aufgabe_fehlbild where aufgabe_id > 100;") == str(n_fb)
        assert w(pg, "select count(*) from schule.aufgabe_regel where aufgabe_id > 100;") == '60'
        assert w(pg, "select count(*) from schule.aufgabe_regel g join schule.aufgabe a on a.id = g.aufgabe_id where a.variante_gruppe = 'seite_winkel';") == '0'
        assert w(pg, "select string_agg(lernender_id::text, ',' order by id) from public.ziel_log;") == '3', 'ziel_pflegen einmal für das Kind mit Ziel'
        assert w(pg, "select md5(string_agg(x::text, '|' order by aufgabe_id, nr)) from schule.aufgabe_fehlbild x where aufgabe_id <= 100;") == alt_fb
        assert w(pg, "select string_agg(x->>'lernziel', ',' order by o) from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o) where e.id = 154;") \
            == 'verschiebung,gegenvektor,vektor_koordinaten,verketten,mittelpunkt'
        assert w(pg, "select string_agg(x->>'lernziel', ',' order by o) from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality q(x, o) where e.id = 57;") \
            == 'gleichschenklig,kongruenzsatz,konstruierbar,seite_winkel,planfigur,satz_kehrsatz'
        pj = json.loads(w(pg, "select inhalt#>'{bewertung,pflicht_je_schulart}' from schule.einheit where id = 154;"))
        assert pj['gym_by'] == [] and pj['rs_I'][-2:] == ['verketten', 'mittelpunkt'] and pj['myp_standard'][-2:] == ['verketten', 'mittelpunkt'], pj
        pj = json.loads(w(pg, "select inhalt#>'{bewertung,pflicht_je_schulart}' from schule.einheit where id = 57;"))
        assert 'seite_winkel' not in pj['gym_by'] and pj['rs_I'][2:4] == ['konstruierbar', 'seite_winkel'], pj
        assert w(pg, "select string_agg(lernziel || ':' || reihenfolge || ':' || coalesce(array_to_string(kuer_vorschlag, '+'), '-'), ',' order by reihenfolge) from schule.reise_stadt where land_id = 1;") \
            == 'gleichschenklig:1:-,kongruenzsatz:2:-,konstruierbar:3:-,seite_winkel:4:gym_by,planfigur:5:-,satz_kehrsatz:6:-'
        assert w(pg, "select count(*) from schule.reise_abweichung where thema_id in (44, 146);") == "0"
        assert w(pg, "select string_agg(eintrag_id || ':' || coalesce(array_to_string(etappen, '+'), ''), ',' order by eintrag_id) from schule.zuordnung;") == \
            '120:verschiebung,145:kongruenzsatz+konstruierbar,871:,876:konstruierbar+seite_winkel,909:verschiebung+vektor_koordinaten+verketten+mittelpunkt,953:'
        assert w(pg, "select string_agg(lernender_id || ':' || lernziel || ':' || pflicht, ',' order by lernender_id, lernziel) from schule.lernziel_stand where lernziel in ('verketten', 'mittelpunkt', 'seite_winkel');") \
            == '1:seite_winkel:false,2:mittelpunkt:true,2:verketten:true,3:seite_winkel:true'
        assert w(pg, "select status from schule.lernziel_stand where lernender_id = 3 and lernziel = 'kongruenzsatz';") == 'fehler'
        assert w(pg, "select count(*) from schule.einheit where status = 'freigegeben';") == '5'
        print(f'Einspielen (nach Entscheidung): 90 Aufgaben, {n_fb} Fehlbilder, 60 Regeln (seite_winkel ohne), Ziel gepflegt, Etappen an der Stelle, Pflicht je Gruppe (Gym nie), Städte nachgerückt, '
              'Lehrplan-Einträge, neue Pflicht-Zeilen je Kind, bestehende Zeilen gleich')
        z1 = w(pg, ZAEHLEN)
        out = pg.paket(einsp)
        assert 'KL7-L schon eingespielt, nichts geändert' in out and w(pg, ZAEHLEN) == z1
        pg.paket(probe, '"zustand": "schon eingespielt, nichts geändert"')
        print('Zweiter Lauf (beide Fassungen) und Probe danach: „schon eingespielt, nichts geändert“, Zählungen und Prüfsummen gleich')
    finally:
        pg.ende()


def main():
    probe, einsp, et = teil1()
    teil2(probe, einsp, et)
    print('OK')


if __name__ == '__main__':
    main()
