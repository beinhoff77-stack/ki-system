-- FB-ROLLEN Fachbegriffe-Rollen (Einspielen): 21 Einträge (20 Wörter + 1 Schritt) in 7 Etappen = 8 Felder in schule.einheit.inhalt. Erzeugt von tools/mp_pakete_sql.py – nicht von Hand ändern.
-- Quelle inhalte/mathe-profi/fachbegriffe-rollen/ergaenzungen.json (Stand origin/mathe-profi 993caffb). EIGENSTÄNDIG: die EE1-Einträge (inhalte/plan/erklaerung-ergaenzungen-vorschlag.json,
--   vom Nutzer nicht freigegeben) sind NICHT enthalten; die EE1-Datei wird nicht geändert. Prüfungen und Bindung wie tools/erklaerung_sql.py:
--   je Änderung genau eine Einheit mit genau einer Etappe; Ist-Wert des Feldes = Wert der Themen-Datei (sonst Abbruch „weicht von der Themen-Datei ab“ – nichts geändert);
--   schon ergänzt = fertig (zweiter Lauf schreibt nichts); Einheit kurz 'geprueft' und zurück (einheit_schutz), Einheitszeile außer inhalt unverändert; inhalt nachher = vorher mit genau diesen Feldern;
--   Fingerabdruck von aufgabe, aufgabe_fehlbild, aufgabe_regel und aller übrigen Einheiten gleich; Schreibprüfung über alle Tabellen von schule (nur einheit).
-- Danach (Schritt 2, nur nach dem Einspielen): python3 -I tools/mp_pakete_sql.py --themen-fbr – sonst schriebe ein späterer Abgleich (einheit_abgleichen) die alten Texte zurück.
-- AUFRUF: der gesamte Dateiinhalt in EINEM execute (kein psql-Meta, kein eigenes BEGIN/COMMIT). Nicht ohne den ausdrücklichen Satz des Nutzers.
do $fbr$
declare z record; r record; tab text; cnt bigint; fehler text[] := '{}'; xid_ xid := pg_current_xact_id()::xid; v_vor jsonb; v_nach jsonb; soll jsonb;
  fp_vor text[]; fp_nach text[]; n_neu int := 0; n_fertig int := 0; audit jsonb := '{}'; v_bericht jsonb;
begin
  perform set_config('lock_timeout', '3s', true); perform set_config('statement_timeout', '120s', true);
  create temp table fbr_p on commit drop as select x.*, null::bigint e_id, null::int idx, null::text zustand from (values
    ('FBR-01', array['zahlen.rechengesetze', 'zahlen.rechengesetze_teil2', 'zahlen.rechengesetze_teil3']::text[], 'termaufbau', 'schritte', 'schritte', $ej$[{"text": "Bei 3 + 4 · 5 rechnest du zuerst 4 · 5 = 20.", "bild": {"typ": "baum", "aeste": [{"text": "+", "aeste": [{"text": "3"}, {"text": "· zuerst", "aeste": [{"text": "4"}, {"text": "5"}]}]}]}}, {"text": "Zuletzt kommt 3 + 20. Die letzte Rechnung ist ein Plus.", "bild": {"typ": "baum", "aeste": [{"text": "+ zuletzt", "aeste": [{"text": "3"}, {"text": "· zuerst", "aeste": [{"text": "4"}, {"text": "5"}]}]}]}}, {"text": "Darum ist der Term eine ⟦Summe⟧: aus 3 und dem Produkt 4 · 5."}]$ej$::jsonb, $ej$[{"text": "Bei 3 + 4 · 5 rechnest du zuerst 4 · 5 = 20.", "bild": {"typ": "baum", "aeste": [{"text": "+", "aeste": [{"text": "3"}, {"text": "· zuerst", "aeste": [{"text": "4"}, {"text": "5"}]}]}]}}, {"text": "Zuletzt kommt 3 + 20. Die letzte Rechnung ist ein Plus.", "bild": {"typ": "baum", "aeste": [{"text": "+ zuletzt", "aeste": [{"text": "3"}, {"text": "· zuerst", "aeste": [{"text": "4"}, {"text": "5"}]}]}]}}, {"text": "Darum ist der Term eine ⟦Summe⟧: aus 3 und dem Produkt 4 · 5."}, {"text": "Jede Rechnung hat Namen für ihre Teile. 3 + 4 = 7: 3 und 4 sind Summanden, 7 ist die Summe. 9 − 4 = 5: 9 ist der Minuend, 4 der Subtrahend, 5 die Differenz. 6 · 7 = 42: 6 und 7 sind Faktoren, 42 ist das Produkt. 12 : 4 = 3: 12 ist der Dividend, 4 der Divisor, 3 der Quotient."}]$ej$::jsonb),
    ('FBR-02', array['zahlen.rechengesetze', 'zahlen.rechengesetze_teil2', 'zahlen.rechengesetze_teil3']::text[], 'termaufbau', 'woerter', 'woerter', $ej$[["Term", "eine Rechnung aus Zahlen und Rechenzeichen, zum Beispiel 3 + 4 · 5"], ["Summe", "ein Term, bei dem zuletzt plus gerechnet wird"], ["Produkt", "ein Term, bei dem zuletzt mal gerechnet wird"]]$ej$::jsonb, $ej$[["Term", "eine Rechnung aus Zahlen und Rechenzeichen, zum Beispiel 3 + 4 · 5"], ["Summe", "ein Term, bei dem zuletzt plus gerechnet wird"], ["Produkt", "ein Term, bei dem zuletzt mal gerechnet wird"], ["Differenz", "das Ergebnis von minus; auch ein Term, bei dem zuletzt minus gerechnet wird"], ["Quotient", "das Ergebnis von geteilt; auch ein Term, bei dem zuletzt geteilt wird"], ["Summand", "eine Zahl, die bei plus dazukommt: in 3 + 4 sind 3 und 4 Summanden"], ["Minuend", "die Zahl, von der abgezogen wird: in 9 − 4 ist 9 der Minuend"], ["Subtrahend", "die Zahl, die abgezogen wird: in 9 − 4 ist 4 der Subtrahend"], ["Faktor", "eine Zahl, die malgenommen wird: in 6 · 7 sind 6 und 7 Faktoren"], ["Dividend", "die Zahl, die geteilt wird: in 12 : 4 ist 12 der Dividend"], ["Divisor", "die Zahl, durch die geteilt wird: in 12 : 4 ist 4 der Divisor"]]$ej$::jsonb),
    ('FBR-03', array['terme.aufstellen', 'terme.aufstellen_teil2', 'terme.aufstellen_teil3']::text[], 'struktur', 'woerter', 'woerter', $ej$[["Term", "eine Rechnung aus Zahlen, Buchstaben und Rechenzeichen"], ["Termart", "Summe, Differenz, Produkt oder Quotient – je nach letzter Rechnung"], ["Produkt", "zuletzt wird malgenommen"]]$ej$::jsonb, $ej$[["Term", "eine Rechnung aus Zahlen, Buchstaben und Rechenzeichen"], ["Termart", "Summe, Differenz, Produkt oder Quotient – je nach letzter Rechnung"], ["Produkt", "zuletzt wird malgenommen"], ["Summe", "ein Term, bei dem zuletzt plus gerechnet wird"], ["Differenz", "ein Term, bei dem zuletzt minus gerechnet wird"], ["Quotient", "ein Term, bei dem zuletzt geteilt wird"], ["Subtrahend", "der Teil, der abgezogen wird: in 12 − 3 · (x + 1) ist 3 · (x + 1) der Subtrahend"], ["Dividend", "der Teil, der geteilt wird: in (x + 3) : 2 ist x + 3 der Dividend"], ["Divisor", "der Teil, durch den geteilt wird: in (x + 3) : 2 ist 2 der Divisor"]]$ej$::jsonb),
    ('FBR-04', array['zahlen.ganz', 'zahlen.ganz_teil2', 'zahlen.ganz_teil3']::text[], 'zahlengerade', 'woerter', 'woerter', $ej$[["Zahlengerade", "eine Linie mit allen Zahlen der Reihe nach – wie ein liegendes Thermometer"], ["Abschnitt", "das Stück zwischen zwei Strichen; alle sind gleich lang"]]$ej$::jsonb, $ej$[["Zahlengerade", "eine Linie mit allen Zahlen der Reihe nach – wie ein liegendes Thermometer"], ["Abschnitt", "das Stück zwischen zwei Strichen; alle sind gleich lang"], ["Gegenzahl", "die Zahl auf der anderen Seite der Null, gleich weit weg: die Gegenzahl von 7 ist −7"]]$ej$::jsonb),
    ('FBR-05', array['zahlen.potenzen_basis', 'zahlen.potenzen_basis_teil2', 'zahlen.potenzen_basis_teil3']::text[], 'schreibweise', 'woerter', 'woerter', $ej$[["Potenz", "Kurzschrift für dieselbe Zahl mehrmals malgenommen, zum Beispiel 2³"], ["Basis", "die Zahl, die malgenommen wird"], ["Exponent", "die kleine Zahl oben: wie oft die Basis dasteht"]]$ej$::jsonb, $ej$[["Potenz", "Kurzschrift für dieselbe Zahl mehrmals malgenommen, zum Beispiel 2³"], ["Basis", "die Zahl, die malgenommen wird"], ["Exponent", "die kleine Zahl oben: wie oft die Basis dasteht"], ["Potenzwert", "das Ergebnis der Potenz: bei 2³ = 8 ist 8 der Potenzwert"]]$ej$::jsonb),
    ('FBR-06', array['terme.potenzgesetze', 'terme.potenzgesetze_teil2', 'terme.potenzgesetze_teil3']::text[], 'potenz_begriff', 'woerter', 'woerter', $ej$[["Potenz", "ein Produkt aus lauter gleichen Faktoren, kurz geschrieben: 2⁴"], ["Basis", "die Zahl unten, die malgenommen wird"], ["Exponent", "die kleine Zahl oben: wie oft die Basis vorkommt"]]$ej$::jsonb, $ej$[["Potenz", "ein Produkt aus lauter gleichen Faktoren, kurz geschrieben: 2⁴"], ["Basis", "die Zahl unten, die malgenommen wird"], ["Exponent", "die kleine Zahl oben: wie oft die Basis vorkommt"], ["Potenzwert", "das Ergebnis der Potenz: bei 2⁴ = 16 ist 16 der Potenzwert"]]$ej$::jsonb),
    ('FBR-07', array['zahlen.reell', 'zahlen.reell_teil2', 'zahlen.reell_teil3']::text[], 'teilweise', 'woerter', 'woerter', $ej$[["Radikand", "die Zahl unter dem Wurzelzeichen"], ["6√2", "kurz für 6 · √2; der Malpunkt wird weggelassen"], ["teilweise die Wurzel ziehen", "nur aus einem Teil des Radikanden die Wurzel ziehen"]]$ej$::jsonb, $ej$[["Radikand", "die Zahl unter dem Wurzelzeichen"], ["6√2", "kurz für 6 · √2; der Malpunkt wird weggelassen"], ["teilweise die Wurzel ziehen", "nur aus einem Teil des Radikanden die Wurzel ziehen"], ["Wurzelwert", "das Ergebnis der Wurzel: bei √49 = 7 ist 7 der Wurzelwert"]]$ej$::jsonb),
    ('FBR-08', array['zahlen.rationale_exponenten', 'zahlen.rationale_exponenten_teil2', 'zahlen.rationale_exponenten_teil3']::text[], 'nte_wurzel', 'woerter', 'woerter', $ej$[["vierte Wurzel", "die Zahl, die viermal mit sich selbst malgenommen die Zahl ergibt; Zeichen ⁴√"], ["Wurzelexponent", "die kleine Zahl am Wurzelzeichen, hier 4"], ["5⁴", "5 · 5 · 5 · 5"]]$ej$::jsonb, $ej$[["vierte Wurzel", "die Zahl, die viermal mit sich selbst malgenommen die Zahl ergibt; Zeichen ⁴√"], ["Wurzelexponent", "die kleine Zahl am Wurzelzeichen, hier 4"], ["5⁴", "5 · 5 · 5 · 5"], ["Radikand", "die Zahl unter dem Wurzelzeichen: bei ³√8 ist 8 der Radikand"], ["Wurzelwert", "das Ergebnis der Wurzel: bei ³√8 = 2 ist 2 der Wurzelwert"]]$ej$::jsonb)
  ) x(k, themen, lz, art, feld, alt, neu);
  for z in select * from fbr_p order by k loop
    select count(*) into cnt from (select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id
       where t.schluessel = any(z.themen) and e.status = 'freigegeben'
         and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where x->>'lernziel' = z.lz)) e;
    if cnt <> 1 then fehler := fehler || format('%s: %s Einheiten mit der Etappe %s (Themen %s), erwartet 1 (die Einheit muss genau den Status freigegeben haben)', z.k, cnt, z.lz, array_to_string(z.themen, ', ')); continue; end if;
    update fbr_p p set e_id = (select e.id from schule.einheit e join schule.thema t on t.id = e.thema_id where t.schluessel = any(z.themen) and e.status = 'freigegeben'
         and exists (select 1 from jsonb_array_elements(coalesce(e.inhalt->'etappen', '[]'::jsonb)) x where x->>'lernziel' = z.lz)) where p.k = z.k;
    select p.* into z from fbr_p p where p.k = z.k;
    select count(*) into cnt from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') x where e.id = z.e_id and x->>'lernziel' = z.lz;
    if cnt <> 1 then fehler := fehler || format('%s: Etappe %s %s-mal in Einheit %s', z.k, z.lz, cnt, z.e_id); continue; end if;
    update fbr_p p set idx = (select o::int - 1 from schule.einheit e, jsonb_array_elements(e.inhalt->'etappen') with ordinality x(et, o)
                              where e.id = z.e_id and x.et->>'lernziel' = z.lz) where p.k = z.k;
    select p.* into z from fbr_p p where p.k = z.k;
    select e.inhalt->'etappen'->z.idx->z.feld into v_vor from schule.einheit e where e.id = z.e_id;
    if v_vor is not distinct from z.neu then update fbr_p set zustand = 'fertig' where k = z.k; continue; end if;
    if v_vor is distinct from z.alt then
      fehler := fehler || format('%s: Einheit %s, Etappe %s, Feld %s weicht von der Themen-Datei ab (Datenbank: %s)', z.k, z.e_id, z.lz, z.feld, left(coalesce(v_vor::text, 'null'), 300));
      continue; end if;
    update fbr_p set zustand = 'neu' where k = z.k;
  end loop;
  if array_length(fehler, 1) > 0 then raise exception 'FBR ABBRUCH – nichts geändert (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  select count(*) into n_fertig from fbr_p where zustand = 'fertig';
  if exists (select 1 from fbr_p group by e_id, idx, feld having count(*) > 1) then raise exception 'FBR ABBRUCH – nichts geändert: zwei Ergänzungen für dasselbe Feld'; end if;
  perform 1 from schule.einheit where id in (select e_id from fbr_p where zustand = 'neu') order by id for no key update;
  fp_vor := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                  (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select e_id from fbr_p where zustand = 'neu'))];
  for r in select distinct e_id from fbr_p where zustand = 'neu' order by e_id loop
    select to_jsonb(e) into v_vor from schule.einheit e where e.id = r.e_id;
    soll := v_vor->'inhalt';
    for z in select * from fbr_p where e_id = r.e_id and zustand = 'neu' order by k loop
      soll := jsonb_set(soll, array['etappen', z.idx::text, z.feld], z.neu, true);
      n_neu := n_neu + 1;
    end loop;
    if (v_vor->>'status') is distinct from 'freigegeben' then raise exception 'FBR ABBRUCH – nichts geändert: Einheit % ist nicht freigegeben (Status: %)', r.e_id, v_vor->>'status'; end if;
    update schule.einheit set status = 'geprueft' where id = r.e_id;
    update schule.einheit set inhalt = soll where id = r.e_id;
    update schule.einheit set status = 'freigegeben' where id = r.e_id;
    select to_jsonb(e) into v_nach from schule.einheit e where e.id = r.e_id;
    if (v_nach - 'inhalt') is distinct from (v_vor - 'inhalt') then fehler := fehler || format('Einheit %s: Zeile außer inhalt verändert', r.e_id); end if;
    if (v_nach->'inhalt') is distinct from soll then fehler := fehler || format('Einheit %s: inhalt nicht wie erwartet', r.e_id); end if;
  end loop;
  fp_nach := array[(select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.aufgabe x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id, x.nr), '')) from schule.aufgabe_fehlbild x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.aufgabe_id), '')) from schule.aufgabe_regel x),
                   (select md5(coalesce(string_agg(x::text, '|' order by x.id), '')) from schule.einheit x where x.id not in (select e_id from fbr_p where zustand = 'neu'))];
  if fp_vor is distinct from fp_nach then fehler := fehler || 'Fingerabdruck (aufgabe, aufgabe_fehlbild, aufgabe_regel, übrige Einheiten) verändert'::text; end if;
  for tab in select cl.relname from pg_class cl where cl.relnamespace = 'schule'::regnamespace and cl.relkind = 'r' order by 1 loop
    execute format('select count(*) from schule.%I where xmin = $1', tab) into cnt using xid_;
    if cnt > 0 then audit := audit || jsonb_build_object(tab, cnt); end if;
  end loop;
  if audit is distinct from (case when n_neu = 0 then '{}'::jsonb else jsonb_build_object('einheit', (select count(distinct e_id) from fbr_p where zustand = 'neu')) end) then
    fehler := fehler || format('Schreibprüfung: %s (erwartet nur einheit)', audit); end if;
  if array_length(fehler, 1) > 0 then raise exception 'FBR ABBRUCH – nichts geändert (% Befunde): %', array_length(fehler, 1), array_to_string(fehler, ' | '); end if;
  v_bericht := jsonb_build_object('ergaenzungen', (select count(*) from fbr_p), 'neu', n_neu, 'schon_ergaenzt', n_fertig,
    'einheiten_geaendert', (select count(distinct e_id) from fbr_p where zustand = 'neu'), 'schreibzeilen_je_tabelle', audit,
    'einheiten', (select jsonb_object_agg(k, e_id order by k) from fbr_p), 'fehler', 0);
  raise notice '%', case when n_neu = 0 then 'FBR schon eingespielt, nichts geändert: ' else 'FBR eingespielt: ' end || v_bericht::text;
end $fbr$;
