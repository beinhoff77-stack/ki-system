#!/usr/bin/env python3
"""Einspiel-Paket für die Erklärungs-Ergänzungen EE1 (inhalte/plan/erklaerung-ergaenzungen-vorschlag.json, zweite Fassung).

Wo die Erklärungen liegen: in der Datenbank, schule.einheit.inhalt (jsonb: ziel, merke, etappen[] mit lernziel, titel, einstieg, regel, schritte, fehler,
woerter, …). Die App liest sie über die Lese-Funktionen (schule_einheit_lesen / schule_inhalt_lesen); sie werden NICHT mit der App ausgeliefert. Quelle
im Repo sind die Themen-Dateien inhalte/themen/<thema>.json; schule.einheit_abgleichen(p) ersetzt inhalt vollständig aus der Datei. Darum gehören zwei
Schritte zusammen: (1) dieses Paket an der Datenbank, (2) dieselben Ergänzungen in die Themen-Dateien (--themen), sonst schriebe ein späterer Abgleich
die alte Erklärung zurück. Geteilte Themen (X_teil2, X_teil3) haben eigene Einheiten mit eigenem Etappen-Katalog (TL-S): Das Paket sucht die Etappe in
den Einheiten des Themas und seiner Teile und verlangt genau einen Treffer.

Aufruf:  python3 -I tools/erklaerung_sql.py                 -> Übersicht der Änderungen
         python3 -I tools/erklaerung_sql.py --pakete [--pruefen]   -> schreibt/prüft tools/tests/aus/erklaerung_ee1_{probe,einspielen}.sql
         python3 -I tools/erklaerung_sql.py --themen [--pruefen]   -> schreibt die Ergänzungen in inhalte/themen/*.json (NACH dem Einspielen) bzw. prüft,
                                                                     ob sie schon drinstehen
         python3 -I tools/erklaerung_sql.py --wuerfelnetze       -> Lese-Abfrage Würfelnetze (Kennnummer und Live-Vorrat) nach stdout

Paket (eine Transaktion, alles oder nichts, NICHT ohne den Satz des Nutzers einspielen):
  je Ergänzung: Einheit (genau eine) und Etappe (genau eine) finden; Ist-Wert des Feldes = Wert der Themen-Datei (sonst Abbruch „weicht von der Datei ab“);
  schon ergänzt = fertig (wiederholbar). Wörterbuch: Paare anhängen (kein Wort doppelt); woerter_ersetzen: das Paar mit demselben Wort ersetzen; regel:
  Satz anhängen; schritte: Schritt {"text": …} anhängen. Je Einheit Status kurz 'geprueft' und zurück (einheit_schutz), Einheitszeile außer inhalt
  unverändert; inhalt nachher = inhalt vorher mit genau diesen Feldern geändert; Fingerabdruck von aufgabe, aufgabe_fehlbild, aufgabe_regel, übrigen
  Einheiten unverändert; Schreibprüfung über alle Tabellen von schule (nur einheit, so viele Zeilen wie Einheiten). Probelauf: Abbruch am Ende mit Bericht.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
VOR = WURZEL / 'inhalte/plan/erklaerung-ergaenzungen-vorschlag.json'
AUS = WURZEL / 'tools/tests/aus'
ORDNER = WURZEL / 'inhalte/plan/erklaerung-ergaenzungen'
FELD = {'woerter': 'woerter', 'woerter_ersetzen': 'woerter', 'regel': 'regel', 'schritte': 'schritte'}


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def lesen(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def basis(th):
    return re.sub(r'_teil\d$', '', th)


def datei(th):
    return WURZEL / f'inhalte/themen/{basis(th)}.json'


def etappe(d, lz):
    es = [e for e in d['inhalt']['etappen'] if e.get('lernziel') == lz]
    assert len(es) == 1, (d['thema_schluessel'], lz, len(es))
    return es[0]


def paare_von(neu):
    return [neu] if isinstance(neu[0], str) else list(neu)


def neu_wert(art, alt, neu):
    """Feldwert nach der Ergänzung (aus dem Wert der Datei)."""
    if art == 'woerter': return list(alt or []) + paare_von(neu)
    if art == 'woerter_ersetzen': return [neu if w[0] == neu[0] else w for w in alt]
    if art == 'regel': return alt.rstrip() + ' ' + neu
    if art == 'schritte': return list(alt or []) + [{'text': neu}]
    raise SystemExit(art)


ALT_ERSETZEN = {'Zeichen umdrehen': 'aus < wird >, aus ≤ wird ≥'}      # Wortlaut vor EE1 (für woerter_ersetzen, wenn die Datei schon ergänzt ist)


def ursprung(art, cur, zusatz):
    """Wert der Datei VOR der Ergänzung – auch wenn --themen schon gelaufen ist (dann ist cur der ergänzte Wert)."""
    if art == 'woerter':
        n = paare_von(zusatz)
        return cur[:-len(n)] if cur and len(cur) >= len(n) and cur[-len(n):] == n else cur
    if art == 'woerter_ersetzen':
        return [[w[0], ALT_ERSETZEN[w[0]]] if w == zusatz else w for w in cur]
    if art == 'regel':
        return cur[:-len(' ' + zusatz)] if cur.endswith(' ' + zusatz) else cur
    if art == 'schritte':
        return cur[:-1] if cur and cur[-1] == {'text': zusatz} else cur
    raise SystemExit(art)


def aenderungen():
    v = lesen(VOR)
    out = []
    for n, x in enumerate(sorted(v['ergaenzungen'], key=lambda x: x['rang']), 1):
        th = x['thema']
        d = lesen(datei(th))
        e = etappe(d, x['etappe'])
        art, feld = x['ort'], FELD[x['ort']]
        import ee1_nacharbeit      # steht in der Themen-Datei schon der Wortlaut der EE1-Nacharbeit, gilt der Stand von EE1-29 (Snapshot)
        alt = ursprung(art, ee1_nacharbeit.vorstand(th, x['etappe'], feld, e.get(feld)), x['neuer_wortlaut'])
        out.append({'k': f'EE1-{n:02d}', 'thema': th, 'themen': sorted({basis(th), basis(th) + '_teil2', basis(th) + '_teil3', th}), 'lernziel': x['etappe'],
                    'art': art, 'feld': feld, 'alt': alt, 'neu': neu_wert(art, alt, x['neuer_wortlaut']), 'zusatz': x['neuer_wortlaut'], 'rang': x['rang']})
    assert len({(a['thema'], a['lernziel']) for a in out}) == len(out), 'Etappe doppelt'
    return out


def q(s):
    return "'" + str(s).replace("'", "''") + "'"


def j(x):
    t = json.dumps(x, ensure_ascii=False)
    assert '$ej$' not in t
    return f'$ej${t}$ej$::jsonb'


def paket(ae, probe):
    werte = ',\n'.join(f"    ({q(a['k'])}, array[{', '.join(q(t) for t in a['themen'])}]::text[], {q(a['lernziel'])}, {q(a['art'])}, {q(a['feld'])}, "
                       f"{j(a['alt'])}, {j(a['neu'])})" for a in ae)
    modus = 'PROBELAUF (rollt am Ende ALLES zurück)' if probe else 'Einspielen'
    schluss = ("  raise exception 'PROBELAUF bestanden, ALLES zurückgerollt (nichts eingespielt): %', v_bericht::text;\n" if probe else
               "  raise notice 'EE1 eingespielt: %', v_bericht::text;\n")
    return f"""-- Erklärungs-Ergänzungen EE1 ({modus}): {len(ae)} Etappen in schule.einheit.inhalt (Wörterbuch, Regel, Schritte). Erzeugt von tools/erklaerung_sql.py
-- aus inhalte/plan/erklaerung-ergaenzungen-vorschlag.json (zweite Fassung). NICHT ohne den ausdrücklichen Satz des Nutzers einspielen.
-- Ein Aufruf, eine Transaktion, kein BEGIN/COMMIT. Je Ergänzung: genau eine Einheit des Themas (oder eines Teils) mit genau einer Etappe; Ist-Wert des Feldes
-- = Wert der Themen-Datei, sonst Abbruch; schon ergänzt = fertig (zweiter Lauf schreibt nichts). Danach (Schritt 2): python3 -I tools/erklaerung_sql.py --themen.
-- Prüfungen: Einheitszeile außer inhalt unverändert (Status kurz 'geprueft' und zurück wegen einheit_schutz); inhalt nachher = vorher mit genau diesen Feldern;
-- Fingerabdruck aufgabe, aufgabe_fehlbild, aufgabe_regel und aller übrigen Einheiten gleich; Schreibprüfung über alle Tabellen von schule.
select set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
do $ee1$
declare z record; r record; tab text; cnt bigint; fehler text[] := '{{}}'; xid_ xid := pg_current_xact_id()::xid; v_vor jsonb; v_nach jsonb; soll jsonb;
  fp_vor text[]; fp_nach text[]; n_neu int := 0; n_fertig int := 0; audit jsonb := '{{}}'; v_bericht jsonb;
begin
  create temp table ee1_p on commit drop as select x.*, null::bigint e_id, null::int idx, null::text zustand from (values
{werte}
  ) x(k, themen, lz, art, feld, alt, neu);
  for z in select * from ee1_p order by k loop
    select count(*) into cnt from (select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id
       where t.schluessel = any(z.themen) and e.status <> 'ersetzt'
         and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where x->>'lernziel' = z.lz)) e;
    if cnt <> 1 then fehler := fehler || format('%s: %s Einheiten mit der Etappe %s (Themen %s), erwartet 1', z.k, cnt, z.lz, array_to_string(z.themen, ', ')); continue; end if;
    update ee1_p p set e_id = (select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id where t.schluessel = any(z.themen) and e.status <> 'ersetzt'
         and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where x->>'lernziel' = z.lz)) where p.k = z.k;
    select p.* into z from ee1_p p where p.k = z.k;
    select count(*) into cnt from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') x where e.id = z.e_id and x->>'lernziel' = z.lz;
    if cnt <> 1 then fehler := fehler || format('%s: Etappe %s %s-mal in Einheit %s', z.k, z.lz, cnt, z.e_id); continue; end if;
    update ee1_p p set idx = (select o::int - 1 from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality x(et, o)
                              where e.id = z.e_id and x.et->>'lernziel' = z.lz) where p.k = z.k;
    select p.* into z from ee1_p p where p.k = z.k;
    select e.inhalt->'etappen'->z.idx->z.feld into v_vor from schule.einheit e where e.id = z.e_id;
    if v_vor is not distinct from z.neu then update ee1_p set zustand = 'fertig' where k = z.k; continue; end if;
    if v_vor is distinct from z.alt then
      fehler := fehler || format('%s: Einheit %s, Etappe %s, Feld %s weicht von der Themen-Datei ab (Datenbank: %s)', z.k, z.e_id, z.lz, z.feld, left(coalesce(v_vor::text, 'null'), 300));
      continue; end if;
    update ee1_p set zustand = 'neu' where k = z.k;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'EE1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  select count(*) into n_fertig from ee1_p where zustand = 'fertig';
  if exists (select 1 from ee1_p group by e_id, idx, feld having count(*) > 1) then raise exception 'EE1 ABBRUCH: zwei Ergänzungen für dasselbe Feld'; end if;
  perform 1 from schule.einheit where id in (select e_id from ee1_p where zustand = 'neu') order by id for no key update;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select e_id from ee1_p where zustand = 'neu'))];
  for r in select distinct e_id from ee1_p where zustand = 'neu' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    soll := v_vor->'inhalt';
    for z in select * from ee1_p where e_id = r.e_id and zustand = 'neu' order by k loop
      soll := jsonb_set(soll, array['etappen', z.idx::text, z.feld], z.neu, true);
      n_neu := n_neu + 1;
    end loop;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'geprueft' where id = r.e_id; end if;
    update schule.einheit set inhalt = soll where id = r.e_id;
    if (v_vor->>'status') = 'freigegeben' then update schule.einheit set status = 'freigegeben' where id = r.e_id; end if;
    select to_jsonb(e) into v_nach from schule.einheit e where e.id = r.e_id;
    if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then fehler := fehler || format('Einheit %s: Zeile außer inhalt verändert', r.e_id); end if;
    if (v_nach->'inhalt') is distinct from soll then fehler := fehler || format('Einheit %s: inhalt nicht wie erwartet', r.e_id); end if;
  end loop;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select e_id from ee1_p where zustand = 'neu'))];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck (aufgabe, aufgabe_fehlbild, aufgabe_regel, übrige Einheiten) verändert'::text; end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 then audit := audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if audit is distinct from (case when n_neu = 0 then '{{}}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from ee1_p where zustand = 'neu')) end) then
    fehler := fehler || format('Schreibprüfung: %s (erwartet nur einheit)', audit); end if;
  if array_length(fehler, 1) > 0 then raise exception 'EE1 ABBRUCH, alles zurückgerollt (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  v_bericht := jsonb_build_object('ergaenzungen', (select count(*) from ee1_p), 'neu', n_neu, 'schon_ergaenzt', n_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from ee1_p where zustand = 'neu'), 'schreibzeilen_je_tabelle', audit,
    'einheiten', (select jsonb_object_agg(k, e_id order by k) from ee1_p), 'fehler', 0);
{schluss}end $ee1$;
"""


def pakete(ae):
    return [('erklaerung_ee1_probe.sql', paket(ae, True)), ('erklaerung_ee1_einspielen.sql', paket(ae, False))]


def themen(ae, pruefen):
    """Die Ergänzungen in die Themen-Dateien (nach dem Einspielen). Mit pruefen: nur melden, ob sie schon drinstehen."""
    offen, geschrieben = [], set()
    for a in ae:
        p = datei(a['thema'])
        d = lesen(p)
        e = etappe(d, a['lernziel'])
        if e.get(a['feld']) == a['neu']: continue
        assert e.get(a['feld']) == a['alt'], (a['k'], 'Themen-Datei weder alt noch neu')
        offen.append(a['k'])
        if not pruefen:
            e[a['feld']] = a['neu']
            ende = '\n' if p.read_text(encoding='utf-8').endswith('\n') else ''          # Speicherformat der Datei: indent 1, mit oder ohne Schlusszeile
            p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + ende, encoding='utf-8')
            geschrieben.add(p.name)
    return offen, geschrieben


WUERFEL = [47, 49, 51, 52, 55, 58, 70, 74]


def wuerfelnetze():
    """Nur lesend: Kennnummer, Freigabe, Live-Vorrat je Pool der Etappe netz für die acht Würfelnetz-Aufgaben (Entscheidung: sperren)."""
    A = lesen(WURZEL / 'inhalte/themen/messen.koerper_darstellung.json')['aufgaben']
    z = []
    for i in WUERFEL:
        a = A[i]
        lo = str(a['o']['index']) if 'index' in a['o'] else json.dumps(a['o'].get('wert'))
        z.append(f"('#{i}', {q(a['p'])}, {q(a['l'])}, {q(a['y'])}, '{md5(a['f']['text'])}', "
                 f"{q(md5(json.dumps(a['a'], ensure_ascii=False))) if a.get('a') is not None else 'null'}, {q(lo)})")
    return f"""-- EE1 / Würfelnetze (Entscheidung Nutzer: sperren, eigene Etappe später): Kennnummer, Freigabe und Live-Vorrat je Pool der Etappe netz. Nur SELECT.
-- Je Aufgabe: treffer (Fassungen mit diesem Inhalt), treffer_frei (erwartet 1; 0 = schon gesperrt), kennnummer, einheit, vorrat, vorrat_frei (freigegeben in
-- Einheit/Lernkarte/Vorrat), in_aufgabe_vtest. Unten je Vorrat: freigegeben vorher und nach dem Sperren (Mindestzahl Übung 6, Sicherung 5, Korrektur 2, Test 1).
with p(nr, pool, l, y, mt, ma, lo) as (values
{',\n'.join(z)}
), t as (
  select p.nr, x.id, x.einheit_id, x.pool, x.freigegeben, exists (select 1 from schule.aufgabe_vtest k where k.aufgabe_id = x.id or k.ersetzt_test = x.id) vt
    from p join schule.aufgabe x on x.pool = p.pool and x.variante_gruppe = p.l and x.antworttyp = p.y and md5(x.frage->>'text') = p.mt
     and (case when p.ma is null then x.antworten is null else md5(x.antworten::text) = p.ma end) and coalesce(x.loesung->>'index', x.loesung->>'wert') = p.lo
), je as (
  select p.nr, min(p.pool) pool, count(t.id) treffer, count(t.id) filter (where t.freigegeben) treffer_frei,
         coalesce(min(t.id) filter (where t.freigegeben), min(t.id)) kennnummer, min(t.einheit_id) einheit, bool_or(t.vt) in_aufgabe_vtest
    from p left join t on t.nr = p.nr group by p.nr
)
select je.*, (select count(*) from schule.aufgabe a where a.einheit_id = je.einheit and a.variante_gruppe = 'netz' and a.pool = je.pool and a.freigegeben) vorrat_frei,
       (select count(*) filter (where x.treffer_frei = 1) from je x where x.pool = je.pool) zu_sperren_im_vorrat
  from je order by je.nr;
"""


def schreiben(dateien, pruefen):
    alt = [str(p.relative_to(WURZEL)) for p, t in dateien if not p.exists() or p.read_text(encoding='utf-8') != t]
    if pruefen:
        if alt: print('nicht auf dem Stand:', ', '.join(alt), file=sys.stderr); sys.exit(1)
        print('OK'); return
    print('| Datei | Bytes | md5 |\n|---|---|---|')
    for p, t in dateien:
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t, encoding='utf-8')
        print(f'| `{p.relative_to(WURZEL)}` | {len(t.encode("utf-8"))} | `{md5(t)}` |')


def main():
    if '--themen' in sys.argv or '--pakete' in sys.argv:       # 33er-Schreibwege gesperrt: EE1 gilt nur noch als EE1-29 (Nr. 26, 29, 32, 33 zurückgestellt)
        raise SystemExit('GESPERRT: Dieser Generator schreibt die alte 33er-Fassung von EE1 nicht mehr. Verwende python3 -I tools/erklaerung_ee1_29.py '
                         '(--pakete bzw. --themen, je mit --pruefen möglich); Beschreibung: inhalte/plan/ee1-29-paket.md.')
    ae = aenderungen()
    if '--themen' in sys.argv:
        offen, geschrieben = themen(ae, '--pruefen' in sys.argv)
        if '--pruefen' in sys.argv:
            print(f'{len(ae) - len(offen)} von {len(ae)} Ergänzungen stehen in den Themen-Dateien' + (f'; offen: {", ".join(offen)}' if offen else ''))
            sys.exit(0 if not offen else 1)
        print(f'{len(offen)} Ergänzungen geschrieben in {", ".join(sorted(geschrieben)) or "keine Datei"}'); return
    if '--wuerfelnetze' in sys.argv:
        print(wuerfelnetze(), end=''); return
    if '--pakete' in sys.argv:
        schreiben([(AUS / n, t) for n, t in pakete(ae)] + [(ORDNER / 'wuerfelnetze_lesen.sql', wuerfelnetze())], '--pruefen' in sys.argv); return
    for a in ae:
        print(f"{a['k']}  {a['thema']}/{a['lernziel']}  {a['art']}: {json.dumps(a['zusatz'], ensure_ascii=False)[:150]}")


if __name__ == '__main__':
    main()
