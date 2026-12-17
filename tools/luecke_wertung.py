#!/usr/bin/env python3
"""Luecke Wertung: schule.uebung_pruefen_intern nimmt Antworten auf versteckte Aufgaben und auf nicht angebotene Expeditionen an. Erzeuger der Einspiel-Pakete.

Aenderung (zwei Stellen, ein Textersatz im Funktionstext, siehe NEU unten; Beschreibung: inhalte/plan/luecke-wertung.md):
  1. Pool expedition (nur echte Kinder): nur wenn expedition_zustand(Kind, Expedition) nicht null ist UND eine Angebotszeile besteht ODER das Kind frueher selbst (nicht in einer Testsitzung) auf einen Teil
     der Expedition geantwortet hat (Bestandsschutz begonnen/geschafft). Testkonto wie bisher.
  2. Versteckte Aufgabe (freigegeben = false, nur echte Kinder): KEINE neue Buchung, nie (auch nicht bei frueherem Versuch, offener Misch-/Wiederholungs-Ausgabe, fehlender Etappe).
     Einzige Ausnahme: genau derselbe schon gespeicherte Nicht-Test-Versuch (Kind + Aufgabe + gleiche client_id) -> der bestehende Zweig gibt seine gespeicherte Antwort wieder, ohne Schreibvorgang.
     Ein zweiter Anlauf nach offenem ersten Fehlversuch wird NICHT zugelassen (abgelehnt, Seite neu laden). Testkonto wie bisher.

Paket: tools/tests/aus/luecke_wertung_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql (je < 19000 Bytes, ein do-Block, kein begin/commit, kein begin/exception).
Bindung: md5 des heutigen Funktionstexts (pg_get_functiondef) steht in tools/tests/luecke_wertung_echt.sql (echte Kopie aus der Datenbank, 17.12.2026).
Aufruf:  python3 -I tools/luecke_wertung.py            -> schreibt die vier Dateien (--pruefen: nur vergleichen)
"""
import hashlib
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
AUS = WURZEL / 'tools/tests/aus'
ECHT = WURZEL / 'tools/tests/luecke_wertung_echt.sql'
NAME = 'LW'
SIG = 'schule.uebung_pruefen_intern(bigint, jsonb)'

ALT = """  if not a.freigegeben and not exists (select 1 from schule.einheit e where e.id = a.einheit_id and e.status in ('geprueft', 'freigegeben'))
     and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test) then -- gesperrt nach dem Laden: in geprüften/freigegebenen Flügen trotzdem werten (18.11.)
    raise exception 'Diese Aufgabe ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
"""

NEU = """  if a.pool = 'expedition' and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test)
     and not (exists (select 1 from schule.expedition x where x.id = a.expedition_id and schule.expedition_zustand(p_lernender, x) is not null)
              and (exists (select 1 from schule.expedition_angebot g where g.lernender_id = p_lernender and g.expedition_id = a.expedition_id)
                   or exists (select 1 from schule.versuch v join schule.aufgabe t on t.id = v.aufgabe_id where v.lernender_id = p_lernender and t.expedition_id = a.expedition_id and v.testsitzung_id is null))) then
    -- LW: nur Expeditionen, die das Kind regulär sieht: Angebotszeile (angeboten) oder echter früherer Versuch (begonnen/geschafft = Bestandsschutz; eine Testsitzung zählt nicht); Testkonto wie bisher
    raise exception 'Diese Expedition ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
  if not a.freigegeben and not exists (select 1 from schule.lernender l where l.id = p_lernender and l.ist_test)
     and not (p_daten ? 'client_id' and exists (select 1 from schule.versuch v where v.lernender_id = p_lernender and v.aufgabe_id = a.id and v.client_id = v_cid and v.testsitzung_id is null)) then
    -- LW: versteckte Aufgabe = für echte Kinder keine neue Buchung, nie; nur genau derselbe gespeicherte Versuch (Kind + Aufgabe + gleiche client_id, nicht Testsitzung) gibt unten seine gespeicherte Antwort wieder
    raise exception 'Diese Aufgabe ist noch nicht freigegeben' using errcode = 'P0001';
  end if;
"""


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def echt(sig=SIG.replace(', ', ',')):
    s = ECHT.read_text(encoding='utf-8')
    teile = re.split(r'^-- @@ (.*)$\n', s, flags=re.M)
    for i in range(1, len(teile), 2):
        if teile[i] == sig:
            t = teile[i + 1]
            return t[:t.rindex('$function$') + len('$function$')] + '\n'
    raise SystemExit('Funktionstext nicht in der Fixture')


def texte():
    alt = echt()
    assert alt.count(ALT) == 1, 'Ersatzstelle nicht genau einmal im Funktionstext'
    neu = alt.replace(ALT, NEU)
    return alt, neu, md5(alt), md5(neu)


KOPF = """-- Luecke Wertung ({modus}): schule.uebung_pruefen_intern wertet nur noch Aufgaben, die das Kind regulaer bekommen kann (Ersatz einer Stelle im Funktionstext).
-- Erzeugt von tools/luecke_wertung.py; Beschreibung: inhalte/plan/luecke-wertung.md. NICHT ohne den ausdruecklichen Satz des Projektleiters einspielen.
-- Aufruf: eine frische Transaktion, ohne eigene Schreibvorgaenge davor; Pakettext in einem execute innerhalb eines do-Blocks.
-- {kopf2}
-- Bindung: md5 des Funktionstexts (pg_get_functiondef) vor dem Lauf = {m_von}; danach = {m_nach}; alles andere = Abbruch ohne Aenderung.
-- Schutz gegen Parallellauf: pg_advisory_xact_lock(hashtext('luecke_wertung_paket')) (normale Rolle genuegt, kein Superuser, keine Zeilensperre auf Systemkatalogen); Bindung an den Funktionstext (md5) vor und nach dem Ersetzen in derselben Transaktion.
do $lw$
declare
  v_probe boolean := {probe};
  v_oid oid; v_def text; v_neu text; v_xid xid; v_f text[] := '{{}}'; v_md5 text; v_arbeit boolean := false; v_n int;
  v_fun_vor text; v_fun_nach text; v_eig_vor text; v_eig_nach text; v_tab_vor jsonb := '{{}}'; v_tab_nach jsonb := '{{}}'; v_audit jsonb := '{{}}';
  tab text; t text; cnt bigint; v_bericht jsonb;
  c_von constant text := $lwa${von}$lwa$;
  c_nach constant text := $lwb${nach}$lwb$;
begin
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'LW ABBRUCH, nichts geaendert: Die Transaktion hat schon eine Transaktions-ID (frueher geschrieben oder verkettete Pakete). Paket allein in frischer Transaktion ausfuehren.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  perform pg_advisory_xact_lock(hashtext('luecke_wertung_paket'));   -- zwei Laeufe dieses Pakets nie gleichzeitig (wartet hoechstens lock_timeout); braucht keine Rechte auf Systemkataloge, vergibt keine Transaktions-ID
  v_xid := pg_current_xact_id()::xid;
  v_oid := to_regprocedure('{sig}');
  if v_oid is null then raise exception 'LW ABBRUCH, nichts geaendert: Funktion nicht gefunden'; end if;
  v_def := pg_get_functiondef(v_oid); v_md5 := md5(v_def);
  if v_md5 = '{m_nach}' then null;   -- schon im Zielzustand: nichts schreiben
  elsif v_md5 = '{m_von}' then
    v_n := (length(v_def) - length(replace(v_def, c_von, ''))) / length(c_von);
    if v_n <> 1 then raise exception 'LW ABBRUCH, nichts geaendert: Ersatzstelle kommt % mal vor, erwartet 1', v_n; end if;
    v_neu := replace(v_def, c_von, c_nach);
    if md5(v_neu) <> '{m_nach}' then raise exception 'LW ABBRUCH, nichts geaendert: neuer Funktionstext hat nicht den erwarteten md5 (%)', md5(v_neu); end if;
    v_arbeit := true;
  else raise exception 'LW ABBRUCH, nichts geaendert: Funktionstext weicht ab (md5 %, erwartet % oder %)', v_md5, '{m_von}', '{m_nach}'; end if;
  -- Fingerabdruck vorher: alle uebrigen Funktionen (schule, api, council), Eigenschaften dieser Funktion, alle Tabellen des Schemas schule (Zeilenzahl + Summe der Zeilen-Hashes)
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_vor
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> v_oid;
  select md5(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text)
    into v_eig_vor from pg_proc where oid = v_oid;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_vor := v_tab_vor || jsonb_build_object(tab, t);
  end loop;
  if v_arbeit then execute v_neu; end if;
  v_def := pg_get_functiondef(v_oid);
  if v_def is distinct from (case when v_arbeit then v_neu else v_def end) or md5(v_def) <> '{m_nach}' then v_f := v_f || format('Endzustand: md5 des Funktionstexts %s, erwartet {m_nach}', md5(v_def)); end if;
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_nach
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> v_oid;
  select md5(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text)
    into v_eig_nach from pg_proc where oid = v_oid;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_nach := v_tab_nach || jsonb_build_object(tab, t);
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_fun_vor is distinct from v_fun_nach then v_f := v_f || 'Fingerabdruck der uebrigen Funktionen veraendert'; end if;
  if v_eig_vor is distinct from v_eig_nach then v_f := v_f || 'Eigenschaften der Funktion (Besitzer, Rechte, Einstellungen) veraendert'; end if;
  if v_tab_vor is distinct from v_tab_nach then v_f := v_f || format('Tabellen veraendert: %s', (select string_agg(k, ', ') from jsonb_object_keys(v_tab_vor) k where v_tab_vor->k is distinct from v_tab_nach->k)); end if;
  if v_audit <> '{{}}'::jsonb then v_f := v_f || format('Schreibpruefung: Zeilen in schule-Tabellen mit dieser Transaktions-ID: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'LW ABBRUCH, alles zurueckgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('geaendert', v_arbeit, 'schon_im_zielzustand', not v_arbeit, 'md5_vorher', v_md5, 'md5_nachher', md5(v_def), 'tabellen', jsonb_object_keys_count(v_tab_nach), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (LW {kurz}): alles zurueckgerollt, nichts geaendert. Bericht: %', v_bericht::text; end if;
  raise notice 'LW {kurz} fertig: %', v_bericht::text;
end $lw$;
"""

EIN = ('Einspielen; mit v_probe = true Probelauf, der ALLES zurueckrollt', 'Einspielen',
       'Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben.')
RUE = ('Ruecknahme; mit v_probe = true Probelauf, der ALLES zurueckrollt', 'Ruecknahme',
       'Ruecknahme und Ruecknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Stellt den alten Funktionstext md5-gleich wieder her; schon im alten Zustand = nichts zu tun.')
MODI = {'probe': (*EIN, 'true', False), 'einspielen': (*EIN, 'false', False),
        'ruecknahme_probe': (*RUE, 'true', True), 'ruecknahme': (*RUE, 'false', True)}


def paket(art):
    alt, neu, m_alt, m_neu = texte()
    modus, kurz, kopf2, probe, rueck = MODI[art]
    von, nach, mv, mn = (NEU, ALT, m_neu, m_alt) if rueck else (ALT, NEU, m_alt, m_neu)
    for s in (von, nach): assert '$lw' not in s and '$function$' not in s
    t = KOPF.format(modus=modus, kopf2=kopf2, probe=probe, kurz=kurz, von=von, nach=nach, m_von=mv, m_nach=mn, sig=SIG)
    return t.replace('jsonb_object_keys_count(v_tab_nach)', '(select count(*) from jsonb_object_keys(v_tab_nach))')


def pakete():
    return [(f'luecke_wertung_{a}.sql', paket(a)) for a in MODI]


def main():
    a = sys.argv[1:]
    ps = pakete()
    for n, t in ps:
        assert len(t.encode('utf-8')) < 19000, (n, len(t.encode('utf-8')))
        p = AUS / n
        if '--pruefen' in a:
            assert p.exists() and p.read_text(encoding='utf-8') == t, f'{n} veraltet'
        else:
            p.write_text(t, encoding='utf-8')
    alt, neu, m_alt, m_neu = texte()
    print(f'md5 alt {m_alt}  neu {m_neu}  ({len(alt.encode())} -> {len(neu.encode())} Bytes)')
    for n, t in ps: print(n, len(t.encode('utf-8')), md5(t))


if __name__ == '__main__':
    main()
