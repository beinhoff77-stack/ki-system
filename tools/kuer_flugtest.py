#!/usr/bin/env python3
"""KF (Kuer sperrt den ersten Flugtest nicht mehr): Erzeuger der Einspiel-Pakete fuer schule.test_bereit und schule.test_starten_intern.

Entscheidung des Nutzers (18.12.2026): vorbereiten, NICHT einspielen; Einspielen nur nach Gegenpruefung und eigenem Nutzersatz.
Beschreibung und Begruendung: inhalte/plan/kuer-flugtest.md; Test: tools/tests/kuer_flugtest_test.py.

Aenderung (Textersatz an 7 Stellen in zwei Funktionen; Pflicht-Etappen = schule.stufe_etappen, dieselbe Funktion, mit der thema_stufe heute schon "Test dran" bestimmt):
  test_bereit:          vor dem ERSTEN Flugtest (noch kein abgeschlossener blocktest) sperren nur noch nicht geschaffte Pflicht-Etappen (lernziel in stufe_etappen).
                        stufe_etappen leer (Pflichtliste ausdruecklich leer, z. B. 307 fuer gym_by) -> wie bisher alle Etappen. Keine Pflichtliste -> stufe_etappen = alle Etappen -> wie bisher.
                        Nachtragstest (v_block), laufender Test (v_lauf) und Flug ohne Test (v_ohne, Zusatz/kann er) unveraendert (Liste wie bisher).
  test_starten_intern:  im ERSTEN Flugtest (beide Verstehens-Varianten) fehlen die Testaufgaben der Kuer-Etappen (Etappe nicht in stufe_etappen), die das Kind noch nicht
                        geschafft hat (schule.etappe_fertig wie in test_bereit). Laufende Sitzung, Nachtragstest, Korrektur, Nachtest: unveraendert.
Paket: tools/tests/aus/kuer_flugtest_{probe,einspielen,ruecknahme_probe,ruecknahme}.sql (je < 19000 Bytes, ein do-Block, kein begin/commit, kein begin/exception).
Bindung: md5 der Ausgangstexte (pg_get_functiondef, Datenbank 18.12.2026 = tools/tests/h3_t3_live2/*.sql) beider Funktionen und md5 der Funktionen, auf die sich das Verhalten stuetzt (ABH).
Aufruf:  python3 -I tools/kuer_flugtest.py            -> schreibt die vier Dateien (--pruefen: nur vergleichen)
"""
import hashlib
import json
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
AUS = WURZEL / 'tools/tests/aus'
LIVE = WURZEL / 'tools/tests/h3_t3_live2'

FUNK = [('schule.test_bereit(bigint,bigint)', 'test_bereit.sql', '70d15ceea0b61ee7a4d2ef3476ff6698'),
        ('schule.test_starten_intern(bigint,jsonb)', 'test_starten_intern.sql', '61b22bb14e01ae6a076cf78e54ef4db1')]

# Funktionen, auf die sich das neue Verhalten stuetzt (md5 von pg_get_functiondef, SELECT an der Datenbank 18.12.2026); nur beim Einspielen geprueft
ABH = {'schule.stufe_etappen(bigint,bigint)': '6b17b7d5e777c623dbd72580cd8cec8d', 'schule.pflicht_lernziele(bigint,bigint)': 'af63cc4b044336823f66ef3902f100eb',
       'schule.pflicht_schluessel(bigint)': '6da7f5f0cee36df81b30784ab1b5a9eb', 'schule.kind_gruppe(bigint)': '4662d6ffae5dc1f7a8d77731d2d839ff',
       'schule.kind_zweig(text,text)': 'b5cea0cfe0b5469d69f9b7fb35b20698', 'schule.etappe_fertig(schule.karte_stand,text)': '90320fb91eed7417470c83545e3e48a8',
       'schule.lernziele_anlegen(bigint,bigint)': 'cb62768c875edddad4ca50be8176f0ac', 'schule.aufgabe_zaehlt(schule.aufgabe)': 'fbd4cf0ee2ffd7eb93ab0102d6d11eb6',
       'schule.aufgabe_verstehen(schule.aufgabe)': 'a5fcd184dca665a9ce898257f107d2a3', 'schule.verstehen_an(bigint,text)': '37dc4d99df3503a614db4f9a939631bf',
       'schule.flug_ohne_test(bigint,bigint)': '83b3983190930c3a9e1535193b32c97b', 'schule.test_antwort_intern(bigint,jsonb)': '95a68f1b43d65a16ac1ae67b120c57b0',
       'schule.test_abschliessen_intern(bigint,jsonb)': '9eceffa5171517148bd373a3755e0919', 'schule.nachtest_stand(bigint,bigint)': '6ce769412363276dc394d04ab25cce3c',
       'schule.thema_stufe(bigint,bigint)': '8383884033dd220f94c79f7493fd839d', 'api.schule_test_starten(text,jsonb)': '30a6418a3ab603ad839de3691c7dc65a'}

# (Funktion 0/1, ALT, NEU)
ERSATZ = [
    (0, "v_ohne_uebung jsonb; v_n int;\nbegin\n",
        "v_ohne_uebung jsonb; v_n int; v_st text[]; /* KF */\nbegin\n"),
    (0, "  v_pf := coalesce(schule.pflicht_lernziele(p_l, p_e), '{}');\n",
        "  v_pf := coalesce(schule.pflicht_lernziele(p_l, p_e), '{}');\n"
        "  -- KF (18.12.): vor dem ERSTEN Flugtest sperren nur Pflicht-Etappen der Schulart (stufe_etappen, wie thema_stufe); Kür sperrt nicht.\n"
        "  --     stufe_etappen leer (Pflichtliste ausdrücklich leer) -> wie bisher alle Etappen; ohne Pflichtliste liefert stufe_etappen alle Etappen (wie bisher).\n"
        "  v_st := coalesce(schule.stufe_etappen(p_l, p_e), '{}');\n"),
    (0, "                    filter (where w.uebbar and not w.fertig), '[]'::jsonb),\n",
        "                    filter (where w.uebbar and not w.fertig and (v_block or v_lauf or v_ohne or cardinality(v_st) = 0 or w.lz = any(v_st))), '[]'::jsonb),   -- KF (laufender Test, ohne Test: Liste wie bisher)\n"),
    (1, "v_fta jsonb; /* FT-A */\nbegin\n",
        "v_fta jsonb; /* FT-A */ v_st text[]; v_ku text[] := '{}'; /* KF */\nbegin\n"),
    (1, "        if v_vt then -- VTEST-S (a): Verstehens-Etappe -> nur ihre erste ersetzende Test-Aufgabe; sonst alle bisherigen Test-Aufgaben der Etappe\n",
        "        -- KF (18.12.): erster Flugtest ohne die Testaufgaben der Kür-Etappen (nicht in stufe_etappen), die das Kind noch nicht geschafft hat (etappe_fertig wie test_bereit);\n"
        "        --     stufe_etappen leer -> wie bisher alle Testaufgaben. Gilt für beide Verstehens-Varianten.\n"
        "        v_st := coalesce(schule.stufe_etappen(p_lernender, v_einheit), '{}');\n"
        "        if cardinality(v_st) > 0 then\n"
        "          v_ku := array(select distinct et.lz from (select o.x->>'lernziel' lz from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) o(x)) et\n"
        "                          left join schule.lernziel_stand s on s.lernender_id = p_lernender and s.einheit_id = v_einheit and s.lernziel = et.lz\n"
        "                          left join schule.karte_stand k on k.lernender_id = p_lernender and k.einheit_id = v_einheit and k.lernziel = et.lz\n"
        "                         where coalesce(et.lz, '') <> '' and not (et.lz = any(v_st)) and not coalesce(schule.etappe_fertig(k, s.status), false));\n"
        "        end if;\n"
        "        if v_vt then -- VTEST-S (a): Verstehens-Etappe -> nur ihre erste ersetzende Test-Aufgabe; sonst alle bisherigen Test-Aufgaben der Etappe\n"),
    (1, "             where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben) q\n",
        "             where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not coalesce(a.variante_gruppe = any(v_ku), false) /* KF */) q\n"),
    (1, "into v_ids from schule.aufgabe a where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not exists",
        "into v_ids from schule.aufgabe a where a.einheit_id = v_einheit and a.pool = 'test' and a.freigegeben and not coalesce(a.variante_gruppe = any(v_ku), false) /* KF */ and not exists"),
]


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def texte():
    """[(sig, alt, neu, md5_alt, md5_neu)]"""
    o = []
    for i, (sig, datei, m) in enumerate(FUNK):
        alt = (LIVE / datei).read_text(encoding='utf-8')
        assert md5(alt) == m, (datei, md5(alt))
        neu = alt
        for f, a, n in ERSATZ:
            if f != i: continue
            assert alt.count(a) == 1 and neu.count(a) == 1, ('Ersatzstelle nicht genau einmal', sig, a[:60])
            assert n.count(a) <= 1
            neu = neu.replace(a, n)
        for f, a, n in ERSATZ:
            if f == i: assert neu.count(n) == 1, ('neue Stelle nicht genau einmal', sig, n[:60])
        r = neu
        for f, a, n in ERSATZ:
            if f == i: r = r.replace(n, a)
        assert r == alt, 'Ruecknahme nicht byte-gleich'
        o.append((sig, alt, neu, md5(alt), md5(neu)))
    return o


def sq(s):
    return "'" + s.replace("'", "''") + "'"


KOPF = """-- KF Kuer-Flugtest ({modus}): Kuer-/Vertiefungs-Etappen sperren den ERSTEN Flugtest nicht mehr; ihre Testfrage nur, wenn die Etappe geschafft ist.
-- Funktionen: schule.test_bereit, schule.test_starten_intern (Ersatz von {n_ers} Stellen). Erzeugt von tools/kuer_flugtest.py; Beschreibung: inhalte/plan/kuer-flugtest.md.
-- NICHT ohne Gegenpruefung und den ausdruecklichen Satz des Nutzers einspielen.
-- Aufruf: eine frische Transaktion, ohne eigene Schreibvorgaenge davor; Pakettext in einem execute innerhalb eines do-Blocks.
-- {kopf2}
-- Bindung: md5 (pg_get_functiondef) vorher test_bereit = {m0v}, test_starten_intern = {m1v}; danach {m0n} bzw. {m1n}; alles andere = Abbruch ohne Aenderung.
-- {abh_kopf}
-- Schutz gegen Parallellauf: pg_advisory_xact_lock(hashtext('kuer_flugtest_paket')) (normale Rolle genuegt, kein Superuser).
do $kf$
declare
  v_probe boolean := {probe};
  v_sig text[] := array[{sig0}, {sig1}];
  v_mvon text[] := array['{m0v}', '{m1v}'];
  v_mnach text[] := array['{m0n}', '{m1n}'];
  v_abh jsonb := {abh};
  v_e_fn int[] := array[{e_fn}];
  v_e_von text[]; v_e_nach text[];
  v_oid oid; v_oids oid[] := '{{}}'; v_def text; v_neu text[] := '{{}}'; v_md5 text[] := '{{}}'; v_ziel int := 0; v_start int := 0; v_n int; v_x text;
  v_xid xid; v_f text[] := '{{}}'; v_arbeit boolean := false; i int; j int; k text;
  v_fun_vor text; v_fun_nach text; v_eig_vor text; v_eig_nach text; v_tab_vor jsonb := '{{}}'; v_tab_nach jsonb := '{{}}'; v_audit jsonb := '{{}}';
  tab text; t text; cnt bigint; v_bericht jsonb;
begin
{konst}
  if pg_current_xact_id_if_assigned() is not null then
    raise exception 'KF ABBRUCH, nichts geaendert: Die Transaktion hat schon eine Transaktions-ID (frueher geschrieben oder verkettete Pakete). Paket allein in frischer Transaktion ausfuehren.'; end if;
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  perform pg_advisory_xact_lock(hashtext('kuer_flugtest_paket'));
  v_xid := pg_current_xact_id()::xid;
  -- Funktionen, auf die sich das Verhalten stuetzt: md5 wie gebunden
  for k in select jsonb_object_keys(v_abh) loop
    v_oid := to_regprocedure(k);
    if v_oid is null then raise exception 'KF ABBRUCH, nichts geaendert: abhaengige Funktion % fehlt', k; end if;
    if md5(pg_get_functiondef(v_oid)) is distinct from v_abh->>k then
      raise exception 'KF ABBRUCH, nichts geaendert: abhaengige Funktion % weicht ab (md5 %, erwartet %)', k, md5(pg_get_functiondef(v_oid)), v_abh->>k; end if;
  end loop;
  -- Zustand der beiden Funktionen: beide im Ausgangszustand (arbeiten) oder beide im Zielzustand (nichts schreiben); sonst Abbruch
  for i in 1 .. 2 loop
    v_oid := to_regprocedure(v_sig[i]);
    if v_oid is null then raise exception 'KF ABBRUCH, nichts geaendert: Funktion % nicht gefunden', v_sig[i]; end if;
    v_oids := v_oids || v_oid; v_def := pg_get_functiondef(v_oid); v_md5 := v_md5 || md5(v_def);
    if md5(v_def) = v_mnach[i] then v_ziel := v_ziel + 1;
    elsif md5(v_def) = v_mvon[i] then v_start := v_start + 1;
    else raise exception 'KF ABBRUCH, nichts geaendert: % weicht ab (md5 %, erwartet % oder %)', v_sig[i], md5(v_def), v_mvon[i], v_mnach[i]; end if;
    v_x := v_def;
    if md5(v_def) = v_mvon[i] then
      for j in 1 .. cardinality(v_e_fn) loop
        continue when v_e_fn[j] <> i;
        v_n := (length(v_x) - length(replace(v_x, v_e_von[j], ''))) / length(v_e_von[j]);
        if v_n <> 1 then raise exception 'KF ABBRUCH, nichts geaendert: Ersatzstelle % in % kommt % mal vor, erwartet 1', j, v_sig[i], v_n; end if;
        v_x := replace(v_x, v_e_von[j], v_e_nach[j]);
      end loop;
      if md5(v_x) <> v_mnach[i] then raise exception 'KF ABBRUCH, nichts geaendert: neuer Text von % hat nicht den erwarteten md5 (%)', v_sig[i], md5(v_x); end if;
    end if;
    v_neu := v_neu || v_x;
  end loop;
  if v_ziel = 2 then null;
  elsif v_start = 2 then v_arbeit := true;
  else raise exception 'KF ABBRUCH, nichts geaendert: gemischter Zustand (eine Funktion alt, eine neu): md5 %', v_md5; end if;
  -- Fingerabdruck vorher: alle uebrigen Funktionen (schule, api, council), Eigenschaften der beiden Funktionen, alle Tabellen des Schemas schule
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_vor
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> all(v_oids);
  select md5(string_agg(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text, '|' order by oid))
    into v_eig_vor from pg_proc where oid = any(v_oids);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_vor := v_tab_vor || jsonb_build_object(tab, t);
  end loop;
  if v_arbeit then
    for i in 1 .. 2 loop execute v_neu[i]; end loop;
  end if;
  for i in 1 .. 2 loop
    v_def := pg_get_functiondef(v_oids[i]);
    if v_def is distinct from v_neu[i] or md5(v_def) <> v_mnach[i] then v_f := v_f || format('Endzustand %s: md5 %s, erwartet %s', v_sig[i], md5(v_def), v_mnach[i]); end if;
  end loop;
  select md5(coalesce(string_agg(p.oid::regprocedure::text || ':' || md5(pg_get_functiondef(p.oid)), '|' order by p.oid::regprocedure::text), '')) into v_fun_nach
    from pg_proc p where p.pronamespace in (select oid from pg_namespace where nspname in ('schule', 'api', 'council')) and p.prokind = 'f' and p.oid <> all(v_oids);
  select md5(string_agg(row(proowner, proacl::text, proconfig::text, prosecdef, provolatile, proparallel, prolang, prorettype::text, proargtypes::text, proisstrict, proleakproof, proretset, procost, prorows)::text, '|' order by oid))
    into v_eig_nach from pg_proc where oid = any(v_oids);
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind in ('r', 'p') order by 1 loop
    execute format('select count(*) || ''/'' || coalesce(sum(hashtextextended(x::text, 0)::numeric), 0) from schule.%I x', tab) into t;
    v_tab_nach := v_tab_nach || jsonb_build_object(tab, t);
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using v_xid;
    if cnt > 0 then v_audit := v_audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if v_fun_vor is distinct from v_fun_nach then v_f := v_f || 'Fingerabdruck der uebrigen Funktionen veraendert'; end if;
  if v_eig_vor is distinct from v_eig_nach then v_f := v_f || 'Eigenschaften der Funktionen (Besitzer, Rechte, Einstellungen) veraendert'; end if;
  if v_tab_vor is distinct from v_tab_nach then v_f := v_f || format('Tabellen veraendert: %s', (select string_agg(x, ', ') from jsonb_object_keys(v_tab_vor) x where v_tab_vor->x is distinct from v_tab_nach->x)); end if;
  if v_audit <> '{{}}'::jsonb then v_f := v_f || format('Schreibpruefung: Zeilen in schule-Tabellen mit dieser Transaktions-ID: %s', v_audit); end if;
  if array_length(v_f, 1) > 0 then raise exception 'KF ABBRUCH, alles zurueckgerollt (% Befunde): %', array_length(v_f, 1), array_to_string(v_f, ' | '); end if;
  v_bericht := jsonb_build_object('geaendert', v_arbeit, 'schon_im_zielzustand', not v_arbeit, 'md5_vorher', to_jsonb(v_md5),
    'md5_nachher', to_jsonb(array[md5(pg_get_functiondef(v_oids[1])), md5(pg_get_functiondef(v_oids[2]))]), 'abhaengige_geprueft', (select count(*) from jsonb_object_keys(v_abh)),
    'tabellen', (select count(*) from jsonb_object_keys(v_tab_nach)), 'fehler', 0);
  if v_probe then raise exception 'PROBELAUF bestanden (KF {kurz}): alles zurueckgerollt, nichts geaendert. Bericht: %', v_bericht::text; end if;
  raise notice 'KF {kurz} fertig: %', v_bericht::text;
end $kf$;
"""

EIN = ('Einspielen; mit v_probe = true Probelauf, der ALLES zurueckrollt', 'Einspielen',
       'Probe und Einspielen sind byte-gleich bis auf die Zeile v_probe. Zweiter Lauf: schon im Zielzustand (md5) = nichts schreiben.')
RUE = ('Ruecknahme; mit v_probe = true Probelauf, der ALLES zurueckrollt', 'Ruecknahme',
       'Ruecknahme und Ruecknahme-Probe sind byte-gleich bis auf die Zeile v_probe. Stellt beide alten Funktionstexte byte-gleich wieder her; schon im alten Zustand = nichts zu tun.')
MODI = {'probe': (*EIN, 'true', False), 'einspielen': (*EIN, 'false', False),
        'ruecknahme_probe': (*RUE, 'true', True), 'ruecknahme': (*RUE, 'false', True)}


def paket(art):
    tx = texte()
    modus, kurz, kopf2, probe, rueck = MODI[art]
    paare = [(f, n, a) if rueck else (f, a, n) for f, a, n in ERSATZ]
    (s0, _, _, a0, n0), (s1, _, _, a1, n1) = tx
    m0v, m0n, m1v, m1n = (n0, a0, n1, a1) if rueck else (a0, n0, a1, n1)
    konst = []
    for j, (f, v, n) in enumerate(paare, 1):
        for s in (v, n): assert '$kf' not in s and '$function$' not in s
        konst.append(f"  v_e_von[{j}] := $kfv{j}${v}$kfv{j}$;\n  v_e_nach[{j}] := $kfn{j}${n}$kfn{j}$;")
    abh = '{}' if rueck else json.dumps(ABH, separators=(', ', ': '))
    abh_kopf = ('Ruecknahme prueft die abhaengigen Funktionen nicht (die alten Texte sollen immer wiederherstellbar sein).' if rueck else
                f'Abhaengige Funktionen (md5 muss stimmen, sonst Abbruch): {len(ABH)} Stueck, Liste in v_abh.')
    t = KOPF.format(modus=modus, kopf2=kopf2, probe=probe, kurz=kurz, n_ers=len(ERSATZ), sig0=sq(s0), sig1=sq(s1), m0v=m0v, m0n=m0n, m1v=m1v, m1n=m1n,
                    abh=sq(abh) + '::jsonb', abh_kopf=abh_kopf, e_fn=', '.join(str(f + 1) for f, _, _ in paare), konst='\n'.join(konst))
    return t


def pakete():
    return [(f'kuer_flugtest_{a}.sql', paket(a)) for a in MODI]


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
    for sig, alt, neu, ma, mn in texte():
        print(f'{sig}: md5 alt {ma}  neu {mn}  ({len(alt.encode())} -> {len(neu.encode())} Bytes)')
    for n, t in ps: print(n, len(t.encode('utf-8')), md5(t))


if __name__ == '__main__':
    main()
