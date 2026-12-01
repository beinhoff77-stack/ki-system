#!/usr/bin/env python3
"""TYP1 – Denk-Art (Spalte typ) für bisher artlose Aufgaben der Stufe 2 (Vorräte test/korrektur/sicherung) und der Expeditionen setzen
(Zuordnung: /home/claude/arbeit/typen/zuordnung.csv, nur Zeilen mit sicherheit = sicher). Setzt NUR typ – keine Stufe, keine neue Aufgabe, keine Sperre.

Aufruf:  python3 -I tools/typ1_sql.py [--csv DATEI]                  -> Übersicht (Zuordnung CSV -> Register -> Paketzeile, Auslassungen mit Grund)
         python3 -I tools/typ1_sql.py --pakete [--csv DATEI]         -> schreibt tools/tests/aus/typ1_{probe,einspielen}.sql, inhalte/plan/typ1/paketzeilen.json
                                                                       und den Bericht inhalte/plan/typ1/auswahl.md; druckt Größe und md5
         python3 -I tools/typ1_sql.py --pakete --pruefen             -> schreibt nichts; Rückgabe 1, wenn die Dateien nicht dem Stand entsprechen
         python3 -I tools/typ1_sql.py --quellen [--csv DATEI]        -> trägt g in inhalte/themen/*.json und inhalte/expeditionen/*.json nach (nur Paketzeilen)
NICHT AUSFÜHREN ohne Gegenprüfung und den ausdrücklichen Satz des Nutzers. Das Paket ändert keinen App-Code, keine Lernstände.

Zuordnung CSV-Zeile -> Datenbank-Zeile (zweistufig):
  1. Repo: Kennung (T:<thema>#<Index>, X:<Expedition>:<Teil>) -> Register-Zeile. Ausgelassen (mit Grund gezählt): nicht im Register; Berichtigungs-Aufgaben B:
     (ihre Einspiel-Pakete vergleichen beim Zweitlauf auch typ – ein gesetzter typ würde den Zweitlauf abbrechen); Freigabe laut Datei nicht „ja“; Register-Zeile
     hat schon eine Art; Stufe ≠ 2 (außer Expedition); Pool/Lernkarte/Thema ≠ CSV; Fragetext-Anfang ≠ CSV; Art nicht erlaubt; zwei CSV-Zeilen mit gleichem Inhalt
     (gleiche Datenbank-Zeile), aber verschiedener Art (beide aus).
  2. Paket (Inhaltsprobe in der Datenbank): Thema-Gruppe (Einheit -> Thema, Teil-Themen beim Stammthema; Expedition über ihren Schlüssel) + Vorrat + Lernkarte +
     Antworttyp + Inhalts-Hash md5(frage::text ␟ antworten::text ␟ loesung::text ␟ tipp ␟ loesungsweg) (Normalform wie tools/aufgaben_register_abgleich.sql,
     am Live-Abgleich bestätigt). Je Paketzeile genau EINE freigegebene Datenbank-Zeile, sonst ausgelassen und gezählt (keine | mehrere freigegebene;
     gesperrte Doppel werden nie angefasst und nur gezählt). Dann: Stufe 2 (Expedition: Vorrat expedition), typ NULL -> setzen; typ = Soll -> „schon“;
     typ anders -> ausgelassen. Einheit muss freigegeben, geprueft oder entwurf sein.
Entscheidung „auslassen und zählen“ statt Abbruch: Es ist ein Etikett je Zeile; nichts hängt zwischen den Zeilen zusammen (kein Paar, keine Sperre). Jede
Auslassung steht im Bericht (Grund, Kennungen). Abbruch dagegen bei allem, was auf eine Nebenwirkung deutet (Prüfungen im Kopf der SQL-Datei).
"""
import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / 'tools'))
import aufgaben_register as AR  # noqa: E402

CSV_VORGABE = Path('/home/claude/arbeit/typen/zuordnung.csv')
AUS = WURZEL / 'tools/tests/aus'
PLAN = WURZEL / 'inhalte/plan/typ1'
ARTEN = ('direkt', 'erkennen', 'mehrschritt', 'einkleidung', 'umkehr', 'darstellung', 'rueckwaerts', 'verknuepfen', 'begruenden', 'fehler', 'transfer',
         'parameter', 'pruefung', 'knobel')
STUFE2 = ('mehrschritt', 'einkleidung', 'umkehr', 'darstellung')
EXPEDITION = tuple(a for a in ARTEN if a != 'knobel')     # Expeditionsteile haben keine Stufe; knobel nur im Vorrat bonus (aufgabe_bonus_check)
TRIGGER_SOLL = ('einheit:einheit_schutz', 'aufgabe:aufgabe_schutz', 'aufgabe:aufgabe_bedingung_schutz', 'aufgabe_regel:aufgabe_regel_schutz',
                'aufgabe_fehlbild:aufgabe_fehlbild_schutz')


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def csv_lesen(pfad):
    return [r for r in csv.DictReader(open(pfad, encoding='utf-8'), delimiter=';')]


def daten(pfad=CSV_VORGABE):
    """-> (paketzeilen, auslassungen{Grund: [Kennung]}, csv_sicher, quellzeilen[(Register-Zeile, Art)])"""
    roh = csv_lesen(pfad)
    sicher = [r for r in roh if r['sicherheit'] == 'sicher']
    reg = {z['schluessel']: z for z in AR.lade(mit_aufgabe=True)}
    aus = defaultdict(list)
    kand = []
    for r in sicher:
        k, art = r['kennung'], r['art_vorgeschlagen']
        z = reg.get(k)
        if z is None: aus['nicht im Register'].append(k); continue
        if z['quelle'] == 'berichtigung': aus['Berichtigungs-Aufgabe (Zweitlauf des BB-Pakets prüft typ)'].append(k); continue
        if z['quelle'] not in ('thema', 'expedition'): aus[f'Quelle {z["quelle"]}'].append(k); continue
        if z['freigabe'] != 'ja': aus[f'Freigabe laut Datei {z["freigabe"]}'].append(k); continue
        if z['typ'] and z['typ'] != art: aus['hat im Repo schon eine andere Art'].append(k); continue   # gleiche Art: schon nachgetragen (--quellen)
        exp = z['quelle'] == 'expedition'
        if (exp and art not in EXPEDITION) or (not exp and art not in STUFE2): aus['Art passt nicht zur Stufenregel'].append(k); continue
        if not exp and z['stufe'] != 2: aus['Stufe im Repo nicht 2'].append(k); continue
        if z['pool'] != r['pool'] or (z['lernziel'] or '') != r['lernkarte'] or (not exp and z['thema'] != r['thema']):
            aus['Pool/Lernkarte/Thema weicht von der CSV ab'].append(k); continue
        txt = str((z['_a'].get('f') or {}).get('text', ''))
        if r['frage_anfang'] and not txt.startswith(r['frage_anfang'].rstrip()):
            aus['Fragetext-Anfang weicht von der CSV ab'].append(k); continue
        g = AR.gruppe(z)
        g = 'x:' + g.split(':', 1)[1] if g.startswith('expedition:') else g
        kand.append((g, z['hash'], z['pool'], z['lernziel'] or '', z['_a'].get('y'), art, z))
    je = defaultdict(list)
    for x in kand: je[x[:5]].append(x)
    zeilen, quellen = [], []
    for key, xs in sorted(je.items()):
        arten = {x[5] for x in xs}
        if len(arten) > 1:
            aus['gleicher Inhalt mit verschiedener Art (beide aus)'] += [x[6]['schluessel'] for x in xs]; continue
        g, h, pool, l, y = key
        zeilen.append({'g': g, 'h': h, 'p': pool, 'l': l, 'y': y, 'art': xs[0][5], 'k': sorted(x[6]['schluessel'] for x in xs),
                       'x': g[2:] if g.startswith('x:') else None, 'teil': xs[0][6]['kennung'] if g.startswith('x:') else None})
        quellen += [(x[6], x[5]) for x in xs]
    return zeilen, dict(aus), sicher, quellen


def q(s):
    return 'null' if s is None else "'" + str(s).replace("'", "''") + "'"


def paket(zeilen, probe=False):
    werte = ',\n'.join(f"    ({i + 1}, {q(z['g'])}, {q(z['h'])}, {q(z['p'])}, {q(z['l'])}, {q(z['y'])}, {q(z['art'])}, {q(z['x'])}, {q(z['teil'])}, {q(z['k'][0])})"
                       for i, z in enumerate(zeilen))
    n = len(zeilen)
    je = Counter(z['art'] for z in zeilen)
    modus = 'PROBELAUF (rollt am Ende ALLES zurück)' if probe else 'Einspielen'
    ende = ("  raise exception 'TYP1 PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt): %', v_bericht::text;\n" if probe
            else "  raise notice 'TYP1 eingespielt: %', v_bericht::text;\n  perform set_config('typ1.bericht', v_bericht::text, true);\n")
    trg = ', '.join(f"'{t}'" for t in TRIGGER_SOLL)
    return f"""-- TYP1 ({modus}): Denk-Art (Spalte typ) für {n} Datenbank-Zeilen ohne Art setzen ({', '.join(f'{a} {c}' for a, c in sorted(je.items()))}).
-- Quelle: Zuordnung „sicher“ (inhalte/plan/typ1/auswahl.md), erzeugt von tools/typ1_sql.py. NUR typ – keine Stufe, keine neue Aufgabe, keine Sperre.
-- Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Wiederholbar: zweiter Lauf meldet „schon eingetragen, nichts geändert“ (Zeilen mit typ = Soll).
-- Erkennen je Paketzeile: Thema-Gruppe (Einheit -> Thema, Teil-Themen beim Stammthema; Expedition über Schlüssel und Teil) + Vorrat + Lernkarte + Antworttyp +
-- md5(frage::text ␟ antworten::text ␟ loesung::text ␟ tipp ␟ loesungsweg). Genau eine FREIGEGEBENE Zeile, sonst ausgelassen und gezählt; gesperrte Doppel bleiben
-- unberührt (nur gezählt). Gesetzt wird nur bei Stufe 2 (Expedition: Vorrat expedition), typ NULL, Einheit freigegeben/geprueft/entwurf.
-- Schutz (wie die Bestands-Berichtigungen): aufgabe_schutz verbietet Änderungen an Aufgaben freigegebener Einheiten (außer Vorrat expedition): je Einheit kurz
-- 'geprueft', typ setzen, zurück 'freigegeben'; Einheitszeile danach Spalte für Spalte gleich. Prüfungen (jede Abweichung = Abbruch, alles zurück):
--  (1) Trigger-Satz auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild = feste Soll-Liste, samt Funktionstext vorher = nachher;
--  (2) an jeder geänderten Aufgabe hat sich NUR typ geändert (to_jsonb(x) - 'typ' vorher = nachher, Spalte für Spalte), typ = Soll;
--  (3) Fingerabdruck aller übrigen Zeilen von aufgabe und einheit, und von aufgabe_regel, aufgabe_fehlbild vorher = nachher;
--  (4) Schreibprüfung per xmin über alle Tabellen des Schemas schule: nur aufgabe (= gesetzte Zeilen) und einheit (= umgeschaltete Einheiten);
--  (5) karte_ziel / karte_typen_noetig / karte_schwer_noetig / karte_anwenden_noetig je berührter Lernkarte vorher = nachher (lesen nur den Vorrat uebung);
--  (6) Zahl freigegebener Aufgaben je Einheit/Vorrat/Lernkarte gleich.
-- Offene Sitzungen und Mischkarten: unkritisch – keine Aufgabe wird ersetzt oder gesperrt, ids und Inhalte bleiben; Mischkarten und Übung ziehen nur Vorrat uebung.
-- WIRKUNG (inhalte/plan/typ1/auswahl.md „Was sich für ein Kind ändern kann“): typ wird außerhalb des Übungs-Vorrats nur von schule.aufgabe_verstehen gelesen
-- (Verstehens-Modus, Schalter verstehen_test_an): darstellung und umkehr zählen dort als Verstehen. Das Paket meldet im Bericht die Zahl der Aufgaben, deren
-- aufgabe_verstehen sich ändert, den Schalterwert und die offenen Korrekturen, deren Art (verstehen_korrektur_art) wechselt.
-- GRENZEN: xmin sieht keine Löschungen, Sequenzänderungen, externe Effekte, fremde Schemas; kein Fingerabdruck für versuch/karte_stand (laufende Kinder-Aktivität).
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
do $typ1$
declare z record; ue record; v_vor jsonb; v_nach jsonb; cnt bigint; fehler text[] := '{{}}'; xid_ xid := pg_current_xact_id()::xid; tab text;
  trg_vor text; trg_nach text; fp_vor text[]; fp_nach text[]; fn text; wert text; kk record; audit jsonb := '{{}}'; erw jsonb; v_bericht jsonb;
  n_gesetzt int := 0; n_schon int := 0; n_einh int := 0; v_vt jsonb; n_kv_vor int; n_kv_nach int; v_ka boolean;
begin
  if (select count(*) from pg_attribute where attrelid = 'schule.aufgabe'::regclass and attname in ('typ', 'freigegeben', 'expedition_id', 'teil') and not attisdropped) <> 4 then
    raise exception 'TYP1 ABBRUCH: Spalten typ/freigegeben/expedition_id/teil fehlen'; end if;
  foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
    if to_regprocedure('schule.' || fn || '(bigint, text)') is null then raise exception 'TYP1 ABBRUCH: schule.%(bigint, text) fehlt', fn; end if;
  end loop;
  create temp table typ1_p on commit drop as select x.*, null::bigint id, null::bigint e, null::text zustand, 0 n_frei, 0 n_gesp from (values
{werte}
  ) x(nr, g, h, pool, l, y, art, ex, teil, k);
  if exists (select 1 from typ1_p where art not in ({', '.join(q(a) for a in ARTEN)}) or (ex is null and art not in ({', '.join(q(a) for a in STUFE2)}))
                                                              or (ex is not null and art = 'knobel')) then
    raise exception 'TYP1 ABBRUCH: Art außerhalb der Liste oder der Stufenregel'; end if;
  -- 1. Kandidaten: alle Zeilen der betroffenen Thema-Gruppen mit Inhalts-Hash
  create temp table typ1_d on commit drop as
    select coalesce('x:' || x.schluessel, st.schluessel, th.schluessel, 'id:' || a.thema_id) g, a.id, a.einheit_id e, a.pool, coalesce(a.variante_gruppe, '') l,
           a.antworttyp y, a.stufe, a.typ, a.freigegeben fr, a.expedition_id, a.teil, es.status es,
           md5(coalesce(a.frage::text, '') || chr(31) || coalesce(a.antworten::text, '') || chr(31) || coalesce(a.loesung::text, '') || chr(31)
               || coalesce(a.tipp, '') || chr(31) || coalesce(a.loesungsweg, '')) h
      from schule.aufgabe a left join schule.einheit es on es.id = a.einheit_id
      left join schule.thema th on th.id = coalesce(es.thema_id, a.thema_id) left join schule.thema st on st.id = th.teil_stamm
      left join schule.expedition x on x.id = a.expedition_id
     where a.expedition_id is not null or es.status is distinct from 'ersetzt';
  create index on typ1_d (g, h);
  update typ1_p p set n_frei = (select count(*) from typ1_d d where d.g = p.g and d.h = p.h and d.pool = p.pool and d.l = p.l and d.y is not distinct from p.y
                                  and d.fr and (p.teil is null or d.teil = p.teil)),
                      n_gesp = (select count(*) from typ1_d d where d.g = p.g and d.h = p.h and d.pool = p.pool and d.l = p.l and d.y is not distinct from p.y
                                  and not d.fr and (p.teil is null or d.teil = p.teil));
  update typ1_p p set id = d.id, e = d.e from typ1_d d where p.n_frei = 1 and d.g = p.g and d.h = p.h and d.pool = p.pool and d.l = p.l
     and d.y is not distinct from p.y and d.fr and (p.teil is null or d.teil = p.teil);
  update typ1_p set zustand = case when n_frei = 0 then 'aus: keine freigegebene Zeile' else 'aus: mehrere freigegebene Zeilen' end where n_frei <> 1;
  update typ1_p p set zustand = case
      when d.es is not null and d.es not in ('freigegeben', 'geprueft', 'entwurf') then 'aus: Einheit ' || d.es
      when p.ex is null and d.stufe is distinct from 2 then 'aus: Stufe live nicht 2'
      when p.ex is not null and (d.pool <> 'expedition' or d.expedition_id is null) then 'aus: keine Expeditionszeile'
      when d.typ is not distinct from p.art then 'schon'
      when d.typ is not null then 'aus: live andere Art'
      else 'setzen' end
    from typ1_d d where d.id = p.id and p.zustand is null;
  if exists (select id from typ1_p where id is not null group by id having count(*) > 1) then
    update typ1_p set zustand = 'aus: zwei Paketzeilen treffen dieselbe Zeile' where id in (select id from typ1_p where id is not null group by id having count(*) > 1); end if;
  select count(*) into n_schon from typ1_p where zustand = 'schon';
  -- 2. Vorher-Stand
  perform 1 from schule.einheit where id in (select distinct e from typ1_p where zustand = 'setzen' and e is not null and pool <> 'expedition') order by id for no key update;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_vor
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  if exists (select 1 from (select cl.relname || ':' || g.tgname as n from pg_trigger g join pg_class cl on cl.oid = g.tgrelid
                             where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild')) ist
              full join (select unnest(array[{trg}]) as n) soll on ist.n = soll.n where ist.n is null or soll.n is null) then
    raise exception 'TYP1 ABBRUCH: Trigger auf einheit/aufgabe/aufgabe_regel/aufgabe_fehlbild weichen von der Soll-Liste ab'; end if;
  create temp table typ1_a on commit drop as select x.id, to_jsonb(x) - 'typ' vor, null::jsonb nach from schule.aufgabe x where x.id in (select id from typ1_p where zustand = 'setzen');
  create temp table typ1_e on commit drop as select x.id, x.status, to_jsonb(x) vor from schule.einheit x where x.id in (select distinct e from typ1_p where zustand = 'setzen' and pool <> 'expedition');
  create temp table typ1_k on commit drop as select distinct a.einheit_id e, a.variante_gruppe l, null::text vor, null::text nach,
    null::bigint frei_vor, null::bigint frei_nach from schule.aufgabe a where a.id in (select id from typ1_p where zustand = 'setzen') and a.einheit_id is not null;
  for kk in select * from typ1_k loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into tab using kk.e, kk.l; wert := wert || fn || '=' || tab || ';';
    end loop;
    update typ1_k set vor = wert, frei_vor = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l;
  end loop;
  -- Verstehens-Modus (nur Bericht): Schalter, Zahl der Aufgaben mit wechselndem aufgabe_verstehen, offene Korrekturen mit wechselnder Art
  if to_regclass('schule.regel') is not null then select to_jsonb(array_agg(r.schluessel || '=' || r.wert::text)) into v_vt from schule.regel r where r.schluessel like 'verstehen_%'; end if;
  v_ka := to_regprocedure('schule.verstehen_korrektur_art(bigint, bigint, text)') is not null and to_regclass('schule.lernziel_stand') is not null;
  if v_ka then
    create temp table typ1_ka on commit drop as select s.lernender_id l, s.einheit_id e, s.lernziel lz, schule.verstehen_korrektur_art(s.lernender_id, s.einheit_id, s.lernziel) vor, null::boolean nach
      from schule.lernziel_stand s where s.status = 'fehler' and s.einheit_id in (select id from typ1_e);
  end if;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select id from typ1_a)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from typ1_e)),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x)];
  -- 3. Setzen: Expeditionsteile direkt (aufgabe_schutz erlaubt den Vorrat expedition); sonst je Einheit kurz 'geprueft'
  update schule.aufgabe a set typ = p.art from typ1_p p where p.zustand = 'setzen' and a.id = p.id and a.pool = 'expedition' and a.typ is null;
  get diagnostics cnt = row_count; n_gesetzt := n_gesetzt + cnt;
  for ue in select * from typ1_e order by id loop
    if ue.status = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = ue.id; n_einh := n_einh + 1; end if;
    update schule.aufgabe a set typ = p.art from typ1_p p where p.zustand = 'setzen' and a.id = p.id and p.e = ue.id and a.pool <> 'expedition' and a.typ is null;
    get diagnostics cnt = row_count; n_gesetzt := n_gesetzt + cnt;
    if ue.status = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = ue.id; end if;
    select to_jsonb(x) into v_nach from schule.einheit x where x.id = ue.id;
    if v_nach is distinct from ue.vor then fehler := fehler || format('Einheit %s hat sich durch den Statuswechsel verändert', ue.id); end if;
  end loop;
  if n_gesetzt <> (select count(*) from typ1_p where zustand = 'setzen') then
    fehler := fehler || format('%s statt %s Zeilen gesetzt', n_gesetzt, (select count(*) from typ1_p where zustand = 'setzen')); end if;
  -- 4. Nachprüfungen
  update typ1_a set nach = (select to_jsonb(x) - 'typ' from schule.aufgabe x where x.id = typ1_a.id);
  if exists (select 1 from typ1_a where nach is distinct from vor) then fehler := fehler || 'an einer geänderten Aufgabe hat sich mehr als typ geändert'::text; end if;
  if exists (select 1 from typ1_p p join schule.aufgabe x on x.id = p.id where p.zustand = 'setzen' and x.typ is distinct from p.art) then
    fehler := fehler || 'typ einer Aufgabe ist nicht das Soll'::text; end if;
  for kk in select * from typ1_k loop
    wert := '';
    foreach fn in array array['karte_ziel', 'karte_typen_noetig', 'karte_schwer_noetig', 'karte_anwenden_noetig'] loop
      execute format('select coalesce(schule.%I($1, $2)::text, ''-'')', fn) into tab using kk.e, kk.l; wert := wert || fn || '=' || tab || ';';
    end loop;
    update typ1_k set nach = wert, frei_nach = (select count(*) from schule.aufgabe x where x.einheit_id = kk.e and x.variante_gruppe = kk.l and x.freigegeben)
     where e = kk.e and l = kk.l;
  end loop;
  if exists (select 1 from typ1_k where vor is distinct from nach or frei_vor <> frei_nach) then
    fehler := fehler || ('Lernkarten-Regeln ändern sich: ' || (select string_agg(format('%s/%s: %s -> %s', e, l, vor, nach), ' | ') from typ1_k where vor is distinct from nach or frei_vor <> frei_nach)); end if;
  select coalesce(string_agg(cl.relname || ':' || g.tgname || ':' || md5(pg_get_triggerdef(g.oid)) || ':' || md5(p.prosrc), ',' order by cl.relname, g.tgname), '') into trg_nach
    from pg_trigger g join pg_class cl on cl.oid = g.tgrelid join pg_proc p on p.oid = g.tgfoid
   where not g.tgisinternal and cl.relnamespace = 'schule'::regnamespace and cl.relname in ('einheit', 'aufgabe', 'aufgabe_regel', 'aufgabe_fehlbild');
  if trg_vor <> trg_nach then fehler := fehler || 'der Trigger-Satz hat sich verändert'::text; end if;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x where x.id not in (select id from typ1_a)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select id from typ1_e)),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x)];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck der unberührten Zeilen hat sich geändert'::text; end if;
  erw := jsonb_build_object('aufgabe', n_gesetzt, 'einheit', n_einh);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 or erw ? tab then audit := audit || jsonb_build_object(tab, cnt); end if;
    if cnt <> coalesce((erw->>tab)::int, 0) then fehler := fehler || format('Tabelle schule.%s: %s geschriebene Zeilen, erwartet %s', tab, cnt, coalesce((erw->>tab)::int, 0)); end if;
  end loop;
  if v_ka then update typ1_ka set nach = schule.verstehen_korrektur_art(l, e, lz); end if;
  if array_length(fehler, 1) > 0 then raise exception 'TYP1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler[1:40], ' | '); end if;
  if to_regprocedure('schule.aufgabe_verstehen(schule.aufgabe)') is not null then
    select count(*) into n_kv_nach from schule.aufgabe x where x.id in (select id from typ1_a) and schule.aufgabe_verstehen(x);
  end if;
  v_bericht := jsonb_build_object(
    'zustand', case when n_gesetzt > 0 then 'gesetzt' else 'schon eingetragen, nichts geändert' end,
    'paketzeilen', (select count(*) from typ1_p), 'gesetzt', n_gesetzt, 'schon', n_schon,
    'gesetzt_je_art', (select jsonb_object_agg(art, n) from (select art, count(*) n from typ1_p where zustand = 'setzen' group by art) s),
    'gesetzt_je_vorrat', (select jsonb_object_agg(pool, n) from (select pool, count(*) n from typ1_p where zustand = 'setzen' group by pool) s),
    'ausgelassen', (select jsonb_object_agg(zustand, n) from (select zustand, count(*) n from typ1_p where zustand like 'aus:%' group by zustand) s),
    'ausgelassen_kennungen', (select jsonb_object_agg(zustand, ks) from (select zustand, jsonb_agg(k order by nr) ks from typ1_p where zustand like 'aus:%' group by zustand) s),
    'gesperrte_doppel_unberuehrt', (select coalesce(sum(n_gesp), 0) from typ1_p),
    'einheiten_beruehrt', (select count(*) from typ1_e), 'einheiten_umgeschaltet', n_einh,
    'verstehen_schalter', v_vt, 'aufgabe_verstehen_neu_wahr', n_kv_nach,
    'offene_korrekturen_art_gewechselt', case when v_ka then (select count(*) from typ1_ka where vor is distinct from nach) end,
    'schreibzeilen_je_tabelle', audit, 'trigger', trg_nach, 'lernkarten_regeln_gleich', true, 'fingerabdruck_gleich', true, 'fehler', 0);
{ende}end $typ1$;
"""


def bericht_md(zeilen, aus, sicher, quellen):
    je = Counter(z['art'] for z in zeilen)
    jp = Counter(z['p'] for z in zeilen)
    L = ['# TYP1 – Auswahl (erzeugt von tools/typ1_sql.py, nicht von Hand ändern)', '',
         f'CSV „sicher“: {len(sicher)} Zeilen. Paketzeilen (je Datenbank-Zeile eine): {len(zeilen)} aus {len(quellen)} CSV-Zeilen '
         f'(gleicher Inhalt mehrfach im Repo = eine Datenbank-Zeile). Ausgelassen vor dem Paket: {sum(len(v) for v in aus.values())}.', '',
         '| Art | Paketzeilen |', '|---|---|'] + [f'| {a} | {n} |' for a, n in sorted(je.items())] + ['', '| Vorrat | Paketzeilen |', '|---|---|'] + \
        [f'| {a} | {n} |' for a, n in sorted(jp.items())] + ['', '## Ausgelassen (Grund: Zahl, Kennungen)', '']
    for g, ks in sorted(aus.items()):
        L.append(f'- {g}: {len(ks)} – ' + ', '.join(ks))
    return '\n'.join(L) + '\n'


def quellen_schreiben(quellen):
    """Trägt g (Themen) bzw. g im Teil (Expedition) nach. Format der Datei bleibt (Einrückung wie vorgefunden)."""
    je = defaultdict(list)
    for z, art in quellen: je[z['datei']].append((z, art))
    n = 0
    for datei, xs in sorted(je.items()):
        p = WURZEL / datei; t = p.read_text(encoding='utf-8'); d = json.loads(t)
        form = next(((ind, nl) for ind in (1, 2) for nl in ('', '\n') if json.dumps(d, ensure_ascii=False, indent=ind) + nl == t), None)
        if form is None: raise SystemExit(f'{datei}: Format nicht erkannt – nicht geschrieben')
        liste = d['teile'] if 'teile' in d else d['aufgaben']
        for z, art in xs:
            a = liste[z['index']]
            if a.get('g') not in (None, art): raise SystemExit(f'{z["schluessel"]}: hat schon g {a["g"]}')
            if a.get('g') is None:
                # g nach „s“ einfügen (Reihenfolge wie die übrigen Aufgaben: l, t, p, s, g, y …); Expeditionsteile: nach „y“-Vorgänger „k“
                neu = {}
                for k, v in a.items():
                    neu[k] = v
                    if k == ('s' if 's' in a else 'k'): neu['g'] = art
                if 'g' not in neu: neu['g'] = art
                liste[z['index']] = neu; n += 1
        p.write_text(json.dumps(d, ensure_ascii=False, indent=form[0]) + form[1], encoding='utf-8')
    return n


def main(argv):
    pfad = Path(argv[argv.index('--csv') + 1]) if '--csv' in argv else CSV_VORGABE
    zeilen, aus, sicher, quellen = daten(pfad)
    if '--quellen' in argv:
        print(f'g nachgetragen: {quellen_schreiben(quellen)} Aufgaben'); return 0
    if '--pakete' in argv:
        dateien = {AUS / 'typ1_probe.sql': paket(zeilen, probe=True), AUS / 'typ1_einspielen.sql': paket(zeilen),
                   PLAN / 'paketzeilen.json': json.dumps(zeilen, ensure_ascii=False, indent=1) + '\n', PLAN / 'auswahl.md': bericht_md(zeilen, aus, sicher, quellen)}
        if '--pruefen' in argv:
            alt = [p for p, t in dateien.items() if not p.exists() or p.read_text(encoding='utf-8') != t]
            print('aktuell' if not alt else 'VERALTET: ' + ', '.join(AR._rel(p) for p in alt)); return 1 if alt else 0
        PLAN.mkdir(parents=True, exist_ok=True)
        for p, t in dateien.items():
            p.write_text(t, encoding='utf-8'); print(f'{AR._rel(p)}: {len(t.encode())} Bytes, md5 {md5(t)}')
        return 0
    print(f'CSV sicher {len(sicher)}; Paketzeilen {len(zeilen)} aus {len(quellen)} CSV-Zeilen; je Art {dict(Counter(z["art"] for z in zeilen))}')
    for g, ks in sorted(aus.items()): print(f'  ausgelassen – {g}: {len(ks)}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
