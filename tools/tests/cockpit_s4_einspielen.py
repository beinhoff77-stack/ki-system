"""COCKPIT-S4 – Besprechung: Etappen sicher wieder herausnehmen (Gegenprüfung 1437), Sammelaufruf, „angelegt von“.

Grundlage: Live-Stand der zehn Besprechungs-Funktionen = Quelltexte in tools/tests/cockpit_s2_einspielen.py und cockpit_s3_einspielen.py (am 5.12. an der
Datenbank bestätigt, md5 siehe ALT). Rückwärtsverträglich: Die App 0.99.8 schickt nichts Neues und bekommt nur zusätzliche Felder.
Inhalt
  1. api.schule_cockpit_besprechung_etappe: optional besprechung_id (erwartete offene Besprechung; sonst geaendert:false, grund 'andere_besprechung'),
     optional etappen [{einheit_id, lernziel}] (1–60, eine Transaktion, je Etappe ein Ergebnis), Wiederholung derselben anfrage_id liefert die ursprüngliche
     Antwort mit ihrem geaendert und wiederholt:true.
  2. Entfernen der letzten Etappe: die leere Besprechung wird geschlossen und als „leer aufgelöst“ gekennzeichnet (neue Spalte cockpit_besprechung.aufgeloest_am);
     sie zählt nicht als „frühere“ und nicht als „zuletzt angelegte“ Besprechung.
  3. Antwort von Entfernen/Aufnehmen zusätzlich: rest, abgelegt, aufgeloest, besprechung_offen.
  4. schule.cockpit_lesen: besprechung.offen.von; fruehere ohne leer aufgelöste.
Erzeugt
  supabase/migrations/20261227_cockpit_s4.sql = tools/tests/aus/cockpit_s4_einspielen.sql   Einspielen (mit Selbsttest am Testkind, zurückgerollt)
  tools/tests/aus/cockpit_s4_probe.sql        Probelauf (rollt ALLES zurück, Meldung < 600 Zeichen)
  tools/tests/aus/cockpit_s4_ruecknahme.sql   Rücknahme: die fünf geänderten Funktionen zurück auf den Stand vorher (neue Spalte/Funktion bleiben, ungenutzt)
Aufruf:  python3 -I tools/tests/cockpit_s4_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import cockpit_s2_einspielen as S2  # noqa: E402
import cockpit_s3_einspielen as S3  # noqa: E402

AUS = WURZEL / 'tools/tests/aus'
MIGRATION = WURZEL / 'supabase/migrations/20261227_cockpit_s4.sql'
sq = S2.sq
ETAPPEN_MAX = 60


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


def rep(b, a, n_, anzahl=1):
    assert b.count(a) == anzahl, (a[:100], b.count(a))
    return b.replace(a, n_)


NEU2 = {f: (k, t) for f, k, t, _ in S2.NEU_FUNKTIONEN}   # Köpfe mit jit off wie live
F_SETZEN = 'schule.cockpit_besprechung_etappe_setzen(bigint, bigint, text, boolean, text)'
F_BLESEN = 'schule.cockpit_besprechung_lesen(bigint, bigint)'
F_BESPR = 'schule.cockpit_besprochen_setzen(bigint, bigint, bigint, text, boolean, text)'
F_API = 'api.schule_cockpit_besprechung_etappe(text, jsonb)'
F_LESEN = S3.LESEN_F
ALT = {F_SETZEN: NEU2[F_SETZEN], F_BLESEN: NEU2[F_BLESEN], F_BESPR: NEU2[F_BESPR], F_API: NEU2[F_API],
       F_LESEN: (S2.GEAENDERT[F_LESEN][0], S3.LESEN_NEU)}
ALT_MD5_LIVE = {F_SETZEN: 'de68c83a9c09e423f66072b4e0ec16b5', F_BLESEN: '22ad96ae26222728547c8bac835abd00', F_BESPR: '9ce6a0fb61968dbf4f2a935ac6d9f98f',
                F_API: 'c9de98bea32c5ef36de6819a342b6663', F_LESEN: '3d6dd3d3c2512b4c7b963f6cfad08eb4'}   # an der Datenbank gelesen 5.12.
for _f, (_k, _t) in ALT.items():
    assert md5(_t) == ALT_MD5_LIVE[_f], _f
UNVERAENDERT = {'schule.cockpit_besprechung_ablegen(bigint)': 'c00e996aff65349f68bc1e4549ac4a6d', 'schule.cockpit_besprochen_stand(bigint)': '0f71a11c532d715db3cc90cf53569150',
                'schule.mischkarten(bigint, bigint, integer)': '80b789692ad6c1dc2ae53adab1280cb9', 'api.schule_cockpit_besprechung_lesen(text, jsonb)': 'f6b95cfe9e90ca4fddf6fd766c7af4b3',
                'api.schule_cockpit_besprochen(text, jsonb)': '9e596fdd18ad0774b63efd98d989e240'}

SPALTE = ('cockpit_besprechung', 'aufgeloest_am')
OFFEN_LEER = "abgelegt_am is null"   # offene Besprechung (unverändert)


# ---------- 1. Etappe setzen: Antwort mit rest/abgelegt/aufgeloest/besprechung_offen; leere Besprechung auflösen ----------
def setzen_neu():
    b = ALT[F_SETZEN][1]
    b = rep(b, "declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_fa bigint[]; v_neu record;",
            "declare v_b schule.cockpit_besprechung; v_x schule.cockpit_besprechung_etappe; v_nach timestamptz; v_stufe smallint; v_fa bigint[]; v_neu record;\n"
            "  v_rest int; v_abg boolean := false; v_aufg boolean := false;   -- COCKPIT-S4")
    b = rep(b, "    if v_b.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'keine offene Besprechung'); end if;",
            "    if v_b.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'keine offene Besprechung', 'besprechung_offen', false,\n"
            "                                                     'rest', 0, 'abgelegt', false, 'aufgeloest', false); end if;")
    b = rep(b, "    if v_x.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht in der Besprechung', 'besprechung_id', v_b.id); end if;",
            "    if v_x.id is null then return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'nicht in der Besprechung', 'besprechung_id', v_b.id,\n"
            "      'besprechung_offen', true, 'abgelegt', false, 'aufgeloest', false,\n"
            "      'rest', (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null)); end if;")
    b = rep(b, """    update schule.cockpit_besprechung_etappe set entfernt_am = clock_timestamp() where id = v_x.id;
    perform schule.cockpit_besprechung_ablegen(v_b.id);
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id);""",
            """    update schule.cockpit_besprechung_etappe set entfernt_am = clock_timestamp() where id = v_x.id;
    -- COCKPIT-S4: letzte Etappe heraus -> die leere Besprechung wird geschlossen und als „leer aufgelöst“ gekennzeichnet (keine frühere, keine Grundlage);
    -- sonst wie bisher ablegen, wenn alle übrigen besprochen sind
    v_rest := (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null);
    if v_rest = 0 then
      update schule.cockpit_besprechung set abgelegt_am = clock_timestamp(), aufgeloest_am = clock_timestamp() where id = v_b.id and abgelegt_am is null;
      v_aufg := true;
    else
      v_abg := coalesce(schule.cockpit_besprechung_ablegen(v_b.id), false);
    end if;
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'rest', v_rest, 'abgelegt', v_abg, 'aufgeloest', v_aufg,
                              'besprechung_offen', not (v_abg or v_aufg));""")
    b = rep(b, "    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon in der Besprechung', 'besprechung_id', v_b.id);",
            "    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'schon in der Besprechung', 'besprechung_id', v_b.id, 'besprechung_offen', true,\n"
            "      'abgelegt', false, 'aufgeloest', false,\n"
            "      'rest', (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null));")
    b = rep(b, "  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'etappe_id', v_x.id);",
            "  return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', true, 'besprechung_id', v_b.id, 'etappe_id', v_x.id, 'besprechung_offen', true,\n"
            "    'abgelegt', false, 'aufgeloest', false,\n"
            "    'rest', (select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = v_b.id and y.entfernt_am is null));")
    return b


# ---------- neue Funktion: Aufruf mit erwarteter Besprechung und Sammelliste ----------
AUFRUF = ('schule.cockpit_besprechung_aufruf(bigint, jsonb, text)',
          "create or replace function schule.cockpit_besprechung_aufruf(p_l bigint, p_daten jsonb, p_von text)\n"
          " returns jsonb language plpgsql set search_path to '' set jit to 'off'\n", f"""
-- COCKPIT-S4: Aufnehmen/Entfernen über die Aktion schule_cockpit_besprechung_etappe (Eingaben prüft die api-Funktion; Sperre je Kind hält sie).
-- besprechung_id gesetzt und nicht die offene Besprechung -> nichts geändert, grund andere_besprechung. etappen [..] -> alle in DIESER Transaktion, je Etappe
-- in einer Untertransaktion (ein Fehler einer Etappe, z. B. „schon besprochen“, wird ihr Ergebnis und hält die übrigen nicht auf).
declare v_offen bigint; v_entf boolean := coalesce((p_daten->>'entfernen')::boolean, false); v_e jsonb; v_r jsonb; v_erg jsonb := '[]'::jsonb;
  n_g int := 0; n_u int := 0; n_f int := 0; v_letzte bigint; v_abg boolean := false; v_aufg boolean := false;
begin
  select b.id into v_offen from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  if p_daten ? 'besprechung_id' and v_offen is distinct from (p_daten->>'besprechung_id')::bigint then
    return jsonb_build_object('ok', true, 'stand', 2, 'geaendert', false, 'grund', 'andere_besprechung', 'besprechung_id', v_offen, 'besprechung_offen', v_offen is not null);
  end if;
  if not (p_daten ? 'etappen') then
    return schule.cockpit_besprechung_etappe_setzen(p_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', v_entf, p_von);
  end if;
  for v_e in select q.e from jsonb_array_elements(p_daten->'etappen') with ordinality q(e, i) order by q.i loop
    begin
      v_r := schule.cockpit_besprechung_etappe_setzen(p_l, (v_e->>'einheit_id')::bigint, v_e->>'lernziel', v_entf, p_von);
    exception when sqlstate 'P0001' then
      v_r := jsonb_build_object('ok', false, 'geaendert', false, 'fehler', sqlerrm);
    end;
    if not (v_r->>'ok')::boolean then n_f := n_f + 1; elsif (v_r->>'geaendert')::boolean then n_g := n_g + 1; else n_u := n_u + 1; end if;
    v_letzte := coalesce((v_r->>'besprechung_id')::bigint, v_letzte);
    v_abg := v_abg or coalesce((v_r->>'abgelegt')::boolean, false); v_aufg := v_aufg or coalesce((v_r->>'aufgeloest')::boolean, false);
    v_erg := v_erg || jsonb_build_array(jsonb_build_object('einheit_id', (v_e->>'einheit_id')::bigint, 'lernziel', v_e->>'lernziel')
                                        || (v_r - 'stand' - 'rest' - 'besprechung_offen' - 'abgelegt' - 'aufgeloest'));
  end loop;
  select b.id into v_offen from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is null;
  return jsonb_build_object('ok', true, 'stand', 2, 'sammel', true, 'geaendert', n_g > 0, 'ergebnisse', v_erg,
    'anzahl', jsonb_array_length(p_daten->'etappen'), 'geaendert_anzahl', n_g, 'unveraendert_anzahl', n_u, 'fehler_anzahl', n_f,
    'besprechung_id', coalesce(v_offen, v_letzte), 'besprechung_offen', v_offen is not null, 'abgelegt', v_abg and v_offen is null, 'aufgeloest', v_aufg and v_offen is null,
    'rest', coalesce((select count(*)::int from schule.cockpit_besprechung_etappe y where y.besprechung_id = coalesce(v_offen, v_letzte) and y.entfernt_am is null), 0));
end """, 'COCKPIT-S4: Aufnehmen/Entfernen mit erwarteter Besprechung und Sammelliste (über api.schule_cockpit_besprechung_etappe)')


# ---------- api: Eingaben, Wiederholung mit ursprünglichem geaendert ----------
def api_neu():
    b = ALT[F_API][1]
    b = rep(b, """  if coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{1,18}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;""",
            f"""  -- COCKPIT-S4: entweder einheit_id + lernziel (wie bisher) oder etappen [{{einheit_id, lernziel}}] (1–{ETAPPEN_MAX}); besprechung_id optional
  if p_daten ? 'etappen' then
    if p_daten ? 'einheit_id' or p_daten ? 'lernziel' then raise exception 'entweder einheit_id/lernziel oder etappen' using errcode = 'P0001'; end if;
    if jsonb_typeof(p_daten->'etappen') is distinct from 'array' or jsonb_array_length(p_daten->'etappen') not between 1 and {ETAPPEN_MAX} then
      raise exception 'etappen: Liste mit 1–{ETAPPEN_MAX} Einträgen' using errcode = 'P0001'; end if;
    if exists (select 1 from jsonb_array_elements(p_daten->'etappen') e where jsonb_typeof(e) <> 'object' or coalesce(e->>'einheit_id', '') !~ '^[0-9]{{1,18}}$'
                 or jsonb_typeof(e->'lernziel') is distinct from 'string' or e->>'lernziel' = ''
                 or exists (select 1 from jsonb_object_keys(e) k where k not in ('einheit_id', 'lernziel'))) then
      raise exception 'etappen: jeder Eintrag {{einheit_id (Zahl), lernziel (Text)}}' using errcode = 'P0001'; end if;
  elsif coalesce(p_daten->>'einheit_id', '') !~ '^[0-9]{{1,18}}$' then raise exception 'einheit_id: Zahl' using errcode = 'P0001'; end if;
  if p_daten ? 'besprechung_id' and coalesce(p_daten->>'besprechung_id', '') !~ '^[0-9]{{1,18}}$' then raise exception 'besprechung_id: Zahl' using errcode = 'P0001'; end if;""")
    b = rep(b, "    return v_a.antwort || jsonb_build_object('geaendert', false, 'wiederholt', true);",
            "    return v_a.antwort || jsonb_build_object('wiederholt', true);   -- COCKPIT-S4: ursprüngliches geaendert bleibt (schon erledigt ≠ nichts geändert)")
    b = rep(b, "  v_ant := schule.cockpit_besprechung_etappe_setzen(v_l, (p_daten->>'einheit_id')::bigint, p_daten->>'lernziel', coalesce((p_daten->>'entfernen')::boolean, false), schule.ww_von(p_schluessel));",
            "  v_ant := schule.cockpit_besprechung_aufruf(v_l, p_daten, schule.ww_von(p_schluessel));")
    return b


# ---------- Leser: leer aufgelöste Besprechungen ----------
def blesen_neu():
    b = ALT[F_BLESEN][1]
    b = rep(b, "      'zuletzt_angelegt', v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l),",
            "      'zuletzt_angelegt', v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l and b.aufgeloest_am is null),\n"
            "      'leer_aufgeloest', case when v_b.aufgeloest_am is not null then true end,   -- COCKPIT-S4")
    b = rep(b, "          'zuruecknehmbar', x.besprochen_am is not null and v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l)",
            "          'zuruecknehmbar', x.besprochen_am is not null and v_b.id = (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l and b.aufgeloest_am is null)")
    b = rep(b, "                   from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is not null));",
            "                   from schule.cockpit_besprechung b where b.lernender_id = p_l and b.abgelegt_am is not null and b.aufgeloest_am is null));")
    return b


def bespr_neu():
    b = ALT[F_BESPR][1]
    return rep(b, "    if v_b.id <> (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l) then",
               "    if v_b.id <> (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = p_l and b.aufgeloest_am is null) then   -- COCKPIT-S4")


def lesen_neu():
    b = ALT[F_LESEN][1]
    b = rep(b, "'besprechung', jsonb_build_object('offen', (select jsonb_build_object('id', y.id, 'angelegt_am', y.angelegt_am,",
            "'besprechung', jsonb_build_object('offen', (select jsonb_build_object('id', y.id, 'angelegt_am', y.angelegt_am, 'von', y.von,")
    b = rep(b, "                   'fruehere', (select count(*) from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is not null)),",
            "                   'fruehere', (select count(*) from schule.cockpit_besprechung y where y.lernender_id = p_l and y.abgelegt_am is not null and y.aufgeloest_am is null)),")
    return b


NEU = {F_SETZEN: setzen_neu(), F_BLESEN: blesen_neu(), F_BESPR: bespr_neu(), F_API: api_neu(), F_LESEN: lesen_neu()}
KOMMENTAR = {F_SETZEN: 'COCKPIT-S4: Etappe in die offene Besprechung aufnehmen bzw. entfernen (letzte heraus: leer aufgelöst); Antwort mit rest/abgelegt',
             F_BLESEN: 'COCKPIT-S4: Besprechung lesen (leer aufgelöste nicht unter „frühere“) – nur lesen',
             F_BESPR: 'COCKPIT-S4: „Besprochen“ vermerken / zurücknehmen (zuletzt angelegte = ohne leer aufgelöste)',
             F_API: 'COCKPIT-S4: Etappe(n) aufnehmen/entfernen; besprechung_id, etappen [..], anfrage_id; nur Eltern/Lehrer',
             F_LESEN: 'COCKPIT-S4: Cockpit „Was wackelt“ eines Kindes (besprechung.offen.von) – nur lesen'}


def stand():
    for f, t in list(NEU.items()) + [(AUFRUF[0], AUFRUF[2])]:
        assert '$c4x$' not in t and '$function$' not in t, f
    return {'neu': {f: md5(t) for f, t in NEU.items()}, 'aufruf': md5(AUFRUF[2]), 'alt': {f: md5(t) for f, (_, t) in ALT.items()}}


def zahl(ausdruck, text):
    return f"((length({ausdruck}) - length(replace({ausdruck}, {sq(text)}, ''))) / {len(text)})"


def ohne_von(x):
    return f"(case when {x}->'besprechung'->'offen' is not null and jsonb_typeof({x}->'besprechung'->'offen') = 'object' then jsonb_set({x}, '{{besprechung,offen}}', ({x}->'besprechung'->'offen') - 'von') else {x} end)"


SELBSTTEST = f"""
  -- Selbsttest am Testkind (ist_test, aktiv) in einer Untertransaktion – am Ende zurückgerollt (nichts bleibt). Eine offene Besprechung des Testkinds wird dafür
  -- vorübergehend abgelegt (ebenfalls zurückgerollt). Zwei Etappen einer freigegebenen Einheit mit mindestens zwei Etappen.
  select l.id into v_l from schule.lernender l where l.ist_test and l.aktiv order by l.id limit 1;
  select e.id, (select array_agg(q->>'lernziel' order by o) from jsonb_array_elements(e.inhalt->'etappen') with ordinality t(q, o) where o <= 2) into v_e, v_lz
    from schule.einheit e where jsonb_array_length(coalesce(e.inhalt->'etappen', '[]'::jsonb)) >= 2 and e.status in ('geprueft', 'freigegeben') order by e.id limit 1;
  if v_l is null or v_e is null then v_nicht := v_nicht || text 'Selbsttest (kein Testkind oder keine Einheit)';
  else
    begin
      update schule.cockpit_besprechung set abgelegt_am = clock_timestamp() where lernender_id = v_l and abgelegt_am is null;
      -- Vergleichsstand NACH dem vorübergehenden Ablegen: eine offene Besprechung des Testkinds zählt danach zu Recht als „frühere“ (Probe 5.12.)
      v_fr := schule.cockpit_besprechung_lesen(v_l, null)->'fruehere';
      -- erwartete Besprechung passt nicht
      v_x := schule.cockpit_besprechung_aufruf(v_l, jsonb_build_object('besprechung_id', -1, 'einheit_id', v_e, 'lernziel', v_lz[1]), 'probe:S4');
      if v_x->>'grund' is distinct from 'andere_besprechung' or (v_x->>'geaendert')::boolean or v_x->'besprechung_id' <> 'null'::jsonb then
        raise exception 'S4_FALSCH|andere_besprechung %', v_x; end if;
      -- Sammel: zwei aufnehmen (legt Besprechung an), eine doppelt
      v_x := schule.cockpit_besprechung_aufruf(v_l, jsonb_build_object('etappen', jsonb_build_array(jsonb_build_object('einheit_id', v_e, 'lernziel', v_lz[1]),
               jsonb_build_object('einheit_id', v_e, 'lernziel', v_lz[2]), jsonb_build_object('einheit_id', v_e, 'lernziel', v_lz[1]))), 'probe:S4');
      if (v_x->>'geaendert_anzahl')::int <> 2 or (v_x->>'unveraendert_anzahl')::int <> 1 or (v_x->>'rest')::int <> 2 or not (v_x->>'besprechung_offen')::boolean then
        raise exception 'S4_FALSCH|Sammel aufnehmen %', left(v_x::text, 200); end if;
      v_b := (v_x->>'besprechung_id')::bigint;
      if (schule.cockpit_lesen(v_l)->'besprechung'->'offen'->>'von') is distinct from 'probe:S4' then raise exception 'S4_FALSCH|von im Cockpit'; end if;
      -- passende erwartete Besprechung: eine entfernen -> rest 1, offen
      v_x := schule.cockpit_besprechung_aufruf(v_l, jsonb_build_object('besprechung_id', v_b, 'einheit_id', v_e, 'lernziel', v_lz[1], 'entfernen', true), 'probe:S4');
      if not (v_x->>'geaendert')::boolean or (v_x->>'rest')::int <> 1 or not (v_x->>'besprechung_offen')::boolean or (v_x->>'aufgeloest')::boolean then
        raise exception 'S4_FALSCH|entfernen eins %', v_x; end if;
      -- letzte entfernen (Sammel) -> leer aufgelöst, nicht unter „frühere“, keine offene Besprechung
      v_x := schule.cockpit_besprechung_aufruf(v_l, jsonb_build_object('entfernen', true, 'etappen', jsonb_build_array(jsonb_build_object('einheit_id', v_e, 'lernziel', v_lz[2]))), 'probe:S4');
      if not (v_x->>'aufgeloest')::boolean or (v_x->>'besprechung_offen')::boolean or (v_x->>'rest')::int <> 0
         or (select aufgeloest_am is null or abgelegt_am is null from schule.cockpit_besprechung where id = v_b) then raise exception 'S4_FALSCH|leer aufgelöst %', v_x; end if;
      if schule.cockpit_besprechung_lesen(v_l, null)->'fruehere' is distinct from v_fr then raise exception 'S4_FALSCH|frühere enthält die leer aufgelöste'; end if;
      if (schule.cockpit_besprechung_lesen(v_l, v_b)->'besprechung'->>'leer_aufgeloest') is distinct from 'true' then raise exception 'S4_FALSCH|Kennzeichen'; end if;
      raise exception 'S4_OK';
    exception when others then
      if sqlerrm like 'S4_FALSCH|%' then raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: Selbsttest %', sqlerrm;
      elsif sqlerrm <> 'S4_OK' then v_nicht := v_nicht || ('Selbsttest: ' || left(sqlerrm, 120)); end if;
    end;
  end if;
"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    alle = list(NEU)
    zust = ''.join(f"""  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  z := z || case when d = {sq(st['alt'][f])} then 'alt' when d = {sq(st['neu'][f])} then 'neu' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s nicht im geprüften Stand (md5 %s, erwartet {st['alt'][f]} oder {st['neu'][f]})', {sq(f)}, coalesce(d, 'fehlt')); end if;
""" for f in alle)
    unv = ''.join(f"""  if (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(m)} then
    fehler := fehler || text {sq(f + ' nicht im geprüften Stand (bleibt unverändert, muss ' + m + ' sein)')}; end if;
""" for f, m in UNVERAENDERT.items())
    ersetzen = ''.join(f"""    execute $c4x${ALT[f][0].replace('create function', 'create or replace function', 1)}as $function${NEU[f]}$function$
$c4x$;
    execute $c4x$comment on function {f} is {sq(KOMMENTAR[f])}$c4x$;
""" for f in alle)
    nachher = '\n     or '.join([f"(select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st['neu'][f])}" for f in alle]
                                + [f"(select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(AUFRUF[0])})) is distinct from {sq(st['aufruf'])}"])
    s = f"""-- COCKPIT-S4 – Besprechung: Etappen sicher herausnehmen, leere Besprechung auflösen, Sammelaufruf, „angelegt von“ (Gegenprüfung 1437) ({titel}).
-- Erzeugt von tools/tests/cockpit_s4_einspielen.py – nicht von Hand ändern. Test: tools/tests/cockpit_s4_test.py. Schnittstelle: inhalte/plan/cockpit-s4-schnittstelle.md.
-- Neu: Spalte schule.cockpit_besprechung.aufgeloest_am (leer aufgelöst; mit Prüfung „nur bei abgelegt“), Funktion {AUFRUF[0]} (md5 {st['aufruf']}).
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
""" + ''.join(f"--   {f}  {st['alt'][f]} -> {st['neu'][f]}\n" for f in alle) + f"""-- Unverändert und geprüft: {', '.join(UNVERAENDERT)}.
-- Rückwärtsverträglich: ohne die neuen Eingaben verhält sich alles wie bisher; Antworten haben nur zusätzliche Felder; Wiederholung liefert jetzt das
-- ursprüngliche geaendert. Selbsttest am Testkind (zurückgerollt) und Vergleich der Cockpit-Ausgabe aller aktiven Kinder (ohne „von“) vorher/nachher.
-- Kein DROP, kein DELETE, kein Trigger. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s.
do $ck4$
declare
  fehler text[] := '{{}}'; z text[] := '{{}}'; d text; n_alt int; n_neu int; v_kurz text; r record; v_x jsonb; v_vor jsonb := '{{}}'::jsonb; v_blv jsonb := '{{}}'::jsonb;
  v_nicht text[] := '{{}}'; v_l bigint; v_e bigint; v_lz text[]; v_b bigint; v_fr jsonb; n_k int := 0; v_auf bigint[];
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.cockpit_besprechung') is null or to_regclass('schule.cockpit_besprechung_etappe') is null or to_regclass('schule.cockpit_anfrage') is null then
    raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: Tabellen von COCKPIT-S2 fehlen'; end if;
{zust}{unv}  -- Spalte und neue Funktion entscheiden die Weiche nicht (nach einer Rücknahme bleiben sie stehen): fehlen -> anlegen; vorhanden -> nur im geprüften Stand
  if exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'cockpit_besprechung' and c.column_name = 'aufgeloest_am'
              and c.data_type <> 'timestamp with time zone') then fehler := fehler || text 'cockpit_besprechung.aufgeloest_am vorhanden, aber anders gebaut'; end if;
  if to_regprocedure({sq(AUFRUF[0])}) is not null and (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(AUFRUF[0])})) <> {sq(st['aufruf'])} then
    fehler := fehler || text {sq(AUFRUF[0] + ' vorhanden, aber nicht im geprüften Stand')}; end if;
  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  -- vorher: Cockpit und Besprechung jedes aktiven Kindes
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    -- schon vorhandene leer aufgelöste (nur nach einer Rücknahme möglich) zählen künftig nicht mehr als „frühere“: im Vorher herausrechnen
    v_auf := (select coalesce(array_agg(b.id), '{{}}') from schule.cockpit_besprechung b where b.lernender_id = r.id and (to_jsonb(b)->>'aufgeloest_am') is not null);
    v_x := {ohne_von('schule.cockpit_lesen(r.id)')};
    if cardinality(v_auf) > 0 then v_x := jsonb_set(v_x, '{{besprechung,fruehere}}', to_jsonb((v_x->'besprechung'->>'fruehere')::int - cardinality(v_auf))); end if;
    v_vor := v_vor || jsonb_build_object(r.id::text, v_x);
    v_x := schule.cockpit_besprechung_lesen(r.id, null);
    if cardinality(v_auf) > 0 then
      v_x := jsonb_set(v_x, '{{fruehere}}', coalesce((select jsonb_agg(f order by i) from jsonb_array_elements(v_x->'fruehere') with ordinality q(f, i)
                                                     where not ((f->>'id')::bigint = any(v_auf))), '[]'::jsonb));
      if v_x->'besprechung' <> 'null'::jsonb then
        v_x := jsonb_set(v_x, '{{besprechung,zuletzt_angelegt}}', to_jsonb((v_x->'besprechung'->>'id')::bigint =
                 (select max(b.id) from schule.cockpit_besprechung b where b.lernender_id = r.id and not (b.id = any(v_auf))))); end if;
    end if;
    v_blv := v_blv || jsonb_build_object(r.id::text, v_x);
  end loop;
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute 'alter table schule.cockpit_besprechung add column if not exists aufgeloest_am timestamptz';
    if not exists (select 1 from pg_constraint x where x.conrelid = 'schule.cockpit_besprechung'::regclass and x.conname = 'cockpit_besprechung_aufgeloest_abgelegt') then
      execute 'alter table schule.cockpit_besprechung add constraint cockpit_besprechung_aufgeloest_abgelegt check (aufgeloest_am is null or abgelegt_am is not null)';
    end if;
    execute $c4x$comment on column schule.cockpit_besprechung.aufgeloest_am is 'COCKPIT-S4: leer aufgelöst (letzte Etappe herausgenommen) – zählt nicht als frühere oder zuletzt angelegte Besprechung'$c4x$;
    execute $c4x${AUFRUF[1]}as $function${AUFRUF[2]}$function$
$c4x$;
    execute $c4x$revoke all on function {AUFRUF[0]} from public$c4x$;
    if exists (select 1 from pg_roles where rolname = 'anon') then execute $c4x$revoke all on function {AUFRUF[0]} from anon$c4x$; end if;
    if exists (select 1 from pg_roles where rolname = 'authenticated') then execute $c4x$revoke all on function {AUFRUF[0]} from authenticated$c4x$; end if;
    execute $c4x$comment on function {AUFRUF[0]} is {sq(AUFRUF[3])}$c4x$;
{ersetzen}    v_kurz := 'eingespielt';
  end if;
  -- Selbstprüfung
  if {nachher} then
    raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if exists (select 1 from pg_proc p where p.oid in (to_regprocedure({sq(F_API)})) and (not p.prosecdef or not p.proconfig @> array['search_path=""', 'jit=off']))
     or exists (select 1 from pg_proc p where p.oid in (to_regprocedure({sq(F_SETZEN)}), to_regprocedure({sq(F_BLESEN)}), to_regprocedure({sq(F_BESPR)}), to_regprocedure({sq(F_LESEN)}),
                                                       to_regprocedure({sq(AUFRUF[0])})) and (p.prosecdef or not p.proconfig @> array['search_path=""', 'jit=off']))
     or not has_function_privilege('council_mcp', {sq(F_API)}, 'EXECUTE') and exists (select 1 from pg_roles where rolname = 'council_mcp') then
    raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: Einstellungen oder Rechte der Funktionen nicht wie vorher'; end if;
  for r in select l.id from schule.lernender l where l.aktiv order by l.id loop
    v_x := schule.cockpit_lesen(r.id);
    if {ohne_von('v_x')} is distinct from v_vor->(r.id::text) then raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: Cockpit für Kind-ID % verändert', r.id; end if;
    if v_x->'besprechung'->'offen' <> 'null'::jsonb and not (v_x->'besprechung'->'offen' ? 'von') then raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: von fehlt (Kind-ID %)', r.id; end if;
    if schule.cockpit_besprechung_lesen(r.id, null) is distinct from v_blv->(r.id::text) then
      raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: Besprechung für Kind-ID % verändert', r.id; end if;
    n_k := n_k + 1;
  end loop;
{SELBSTTEST}  if cardinality(v_nicht) > 0 then raise exception 'COCKPIT-S4 ABBRUCH – nichts geändert: %', array_to_string(v_nicht, '; '); end if;
  v_kurz := format('%s; %s Kinder gleich (Cockpit ohne von, Besprechung); Selbsttest Testkind bestanden; offene Besprechungen ohne Etappe: %s', v_kurz, n_k,
                   (select count(*) from schule.cockpit_besprechung b where b.abgelegt_am is null
                     and not exists (select 1 from schule.cockpit_besprechung_etappe x where x.besprechung_id = b.id and x.entfernt_am is null)));
"""
    if probe:
        s += "  raise exception '%', left(format('COCKPIT-S4 PROBELAUF bestanden – %s – ALLES zurückgerollt', v_kurz), 595);\n"
    else:
        s += "  raise notice 'COCKPIT-S4 %', v_kurz;\n"
    return s + 'end $ck4$;\n'


def ruecknahme():
    st = stand()
    alle = list(NEU)
    zust = ''.join(f"""  d := (select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)}));
  z := z || case when d = {sq(st['neu'][f])} then 'neu' when d = {sq(st['alt'][f])} then 'alt' else 'sonst' end;
  if z[cardinality(z)] = 'sonst' then fehler := fehler || format('%s weder im COCKPIT-S4-Stand noch im Stand davor (md5 %s)', {sq(f)}, coalesce(d, 'fehlt')); end if;
""" for f in alle)
    zurueck = ''.join(f"""    execute $c4x${ALT[f][0].replace('create function', 'create or replace function', 1)}as $function${ALT[f][1]}$function$
$c4x$;
""" for f in alle)
    return f"""-- COCKPIT-S4 RÜCKNAHME – die fünf geänderten Funktionen zurück auf den Stand vor COCKPIT-S4 (md5 {', '.join(st['alt'][f][:8] for f in alle)}).
-- Erzeugt von tools/tests/cockpit_s4_einspielen.py. Zuerst die App auf einen Stand ohne die neuen Eingaben bringen (0.99.8 nutzt sie nicht).
-- Bleibt (kein DROP): Spalte cockpit_besprechung.aufgeloest_am und Funktion schule.cockpit_besprechung_aufruf – danach ungenutzt. Folge: leer aufgelöste
-- Besprechungen (Zahl in der Meldung) zählen dann wieder als „frühere“ und als „zuletzt angelegte“.
-- Weiche: alle neu -> zurück; alle alt -> nichts; sonst Abbruch. Eine do-Anweisung, lock_timeout 3 s. Kein DROP, kein DELETE.
do $ck4r$
declare fehler text[] := '{{}}'; z text[] := '{{}}'; d text; n_alt int; n_neu int; v_kurz text;
begin
  perform set_config('lock_timeout', '3s', true);
{zust}  n_alt := (select count(*) from unnest(z) x where x = 'alt'); n_neu := (select count(*) from unnest(z) x where x = 'neu');
  if cardinality(fehler) = 0 and n_alt > 0 and n_neu > 0 then fehler := fehler || format('Zwischenzustand: %s', array_to_string(z, ',')); end if;
  if cardinality(fehler) > 0 then raise exception 'COCKPIT-S4 RÜCKNAHME ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;
  if n_neu = 0 then v_kurz := 'war schon zurückgenommen, nichts geändert';
  else
{zurueck}    v_kurz := 'zurückgenommen';
  end if;
  if """ + '\n     or '.join(f"(select md5(p.prosrc) from pg_proc p where p.oid = to_regprocedure({sq(f)})) is distinct from {sq(st['alt'][f])}" for f in alle) + f""" then
    raise exception 'COCKPIT-S4 RÜCKNAHME ABBRUCH – nichts geändert: nicht vollständig'; end if;
  v_kurz := format('%s; leer aufgelöste Besprechungen: %s', v_kurz,
                   (select count(*) from schule.cockpit_besprechung b where (to_jsonb(b)->>'aufgeloest_am') is not null));
  raise notice 'COCKPIT-S4 RÜCKNAHME %', v_kurz;
end $ck4r$;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'cockpit_s4_einspielen.sql': e, AUS / 'cockpit_s4_probe.sql': paket(True), AUS / 'cockpit_s4_ruecknahme.sql': ruecknahme()}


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
    if not pruefen:
        st = stand()
        for f in NEU:
            print(f, st['alt'][f], '->', st['neu'][f])
        print(AUFRUF[0], 'neu', st['aufruf'])
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
