"""ZD-S2 „Ab dem Setzen zählen“: das Tempo eines Ziels beginnt am Starttag (Tag des Setzens in der Zone des Kindes); bisheriges Tempo zählt nicht.

Regel des Nutzers (Werkstatt, ZD-S2): Es geht immer an dem Tag los, an dem das Ziel gesetzt wurde. Heute stehen das Zieldatum und wie viele
Etappen je Lerntag nötig sind; erst ab dann wird gezählt.

Erzeugt die Migration supabase/migrations/20261215_zd_s2_start_tag.sql und die Pakete
  tools/tests/aus/zd_s2_probe.sql       Probelauf: ändert, pflegt alle Ziele, prüft und endet IMMER mit „ZD-S2 PROBELAUF bestanden – {…} … ALLES zurückgerollt“
                                        (zeigt je vorhandenem Ziel den Abruf vorher → nachher)
  tools/tests/aus/zd_s2_einspielen.sql  dieselben Änderungen, bleibt bei Erfolg eingespielt (danach alle Ziele gepflegt)
  tools/tests/aus/zd_s2_md5_lesen.sql   reine SELECT-Abfrage: md5 der berührten Funktionen und die zwei neuen Spalten live
Migration = Einspiel-Datei. Jedes Paket ist EINE do-Anweisung (= eine Transaktion), lock_timeout 3 s, kein DROP/DELETE.
Weiche je Funktion (prosrc-md5): alt (ZD-S1 Fassung 7, live) -> ersetzen, neu -> nichts, sonst Abbruch; Spalten: beide fehlen -> anlegen, beide da -> nichts.
Aufruf:  python3 -I tools/tests/zd_s2_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import zd_s1_einspielen as Z1  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261215_zd_s2_start_tag.sql'

ZRA, ZP, ZS, ZV, ZL = Z1.ZRA, Z1.ZP, Z1.ZS, Z1.ZV, Z1.ZL
GEAENDERT = [ZRA, ZP, ZS, ZV, ZL]
MINDEST_SPANNE_WOCHE = 7   # Vorschlag: Tempo je Woche erst ab 7 Tagen ohne Pause seit dem Start


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


sq = Z1.sq


def rep(b, a, n_, anzahl=1):
    assert b.count(a) == anzahl, (a[:90], b.count(a))
    return b.replace(a, n_)


REGEL2 = (" ZD-S2: Das Tempo zählt erst ab dem Starttag (Tag des Setzens bzw. des ausdrücklichen Neubeginns, Zone des Kindes): Lerntage und eigene "
          "Landungen vor dem Starttag zählen nicht. Solange seit dem Start weniger als mindest_lerntage Lerntage liegen (bei Tempo je Woche zusätzlich "
          f"weniger als {MINDEST_SPANNE_WOCHE} Tage ohne Pause), gibt es keine Prognose und die neutrale Lage 'gestartet'. soll_ist: Etappen, die seit dem Start "
          "bei gleichmäßigem Tempo (Tage ohne Pause vom Start bis zum Zieldatum) bis gestern hätten wegfallen sollen, gegen die tatsächlich weggefallenen "
          "offenen Etappen.")


def zra_neu():
    b = Z1.ZRA_BODY
    b = rep(b, "  v_geschafft_am date; v_jemals boolean",
            "  v_geschafft_am date; v_start date; v_seit_lt int; v_seit_land int; v_seit_frei int; v_start_offen int; v_ges_frei int; v_verg_frei int; v_soll int;\n"
            "  v_basis_tag date; v_umfang int; v_umfang_diff int; v_offen_basis int;\n"
            "  v_jemals boolean")
    b = rep(b, "  v_heute := (p_zeit at time zone v_tz)::date;\n",
            "  v_heute := (p_zeit at time zone v_tz)::date;\n"
            "  v_start := coalesce(z.start_tag, v_heute);   -- ZD-S2: Tempo zählt erst ab dem gespeicherten Starttag (nie zurückdatiert; liegt er nach heute, ist die Zeit seit Start leer)\n")
    b = rep(b, "  -- Flüge je Bedingung",
            "  -- ZD-S2: Startphase über die GESAMTE Zeit seit dem Start (nicht über das rollende Fenster); am Starttag selbst immer\n"
            "  select count(*) into v_seit_lt from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum between v_start and v_heute;\n"
            "  v_seit_frei := schule.ziel_freie_tage(v_start, v_heute, v_pm);\n"
            "  -- Flüge je Bedingung")
    b = rep(b, "      v_tl := array(select d.datum from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum <= v_heute\n"
               "                     order by d.datum desc limit z.tempo_lerntage);",
            "      v_tl := array(select d.datum from schule.lerntag d where d.lernender_id = p_l and d.fach = 'Mathematik' and d.datum <= v_heute\n"
            "                       and d.datum >= v_start   -- ZD-S2: nur Lerntage ab dem Starttag\n"
            "                     order by d.datum desc limit z.tempo_lerntage);")
    b = rep(b, "      v_von := v_heute - 7 * z.tempo_wochen + 1;",
            "      v_von := greatest(v_heute - 7 * z.tempo_wochen + 1, v_start);   -- ZD-S2: Fenster beginnt frühestens am Starttag")
    b = rep(b, "    elsif not v_jemals then v_grund := 'noch_kein_lerntag';\n    elsif v_n_tage < z.mindest_lerntage then v_grund := 'zu_wenig_lerntage';",
            "    elsif v_seit_lt < z.mindest_lerntage\n"
            f"       or (v_art = 'woche' and v_seit_frei < {MINDEST_SPANNE_WOCHE}) then v_grund := 'seit_start_zu_wenig';   -- ZD-S2: Startphase (gesamte Zeit seit Start)\n"
            "    elsif v_n_land = 0 and exists (select 1 from schule.karte_stand k where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null\n"
            "                      and (k.landung->>'am')::timestamptz = k.sitzt_am and (k.sitzt_am at time zone v_tz)::date between v_start and v_heute)\n"
            "      then v_grund := 'keine_landung_im_fenster';   -- ZD-S2: seit Start gelandet, im aktuellen Fenster nicht: kein Tempo, keine Prognose")
    b = rep(b, "    elsif v_frei = 0 then v_grund := 'keine_lerntage_mehr';",
            "    elsif v_heute <= v_start then v_grund := 'seit_start_zu_wenig';   -- ZD-S2: am Starttag immer neutral – vor allem anderen (auch wenn bis zum Ziel nur Pausen)\n"
            "    elsif v_frei = 0 then v_grund := 'keine_lerntage_mehr';   -- ab dem Tag nach dem Start: hinterher")
    b = rep(b, "'verbleibende_tage_ohne_pause', v_frei,",
            "'verbleibende_tage_ohne_pause', v_frei, 'keine_lerntage_bis_ziel', v_frei = 0,")
    b = rep(b, "                   when v_grund in ('keine_lerntage_mehr', 'zu_wenig_lerntage', 'keine_landung') then 'hinterher'",
            "                   when v_grund = 'seit_start_zu_wenig' then 'gestartet'                    -- ZD-S2: neutral, keine Prognose\n"
            "                   when v_grund in ('keine_lerntage_mehr', 'keine_landung', 'keine_landung_im_fenster') then 'hinterher'")
    b = rep(b, "                    'ohne_pflicht', bd.e = 0, 'erfuellt', bd.fehlt = 0) order by bd.nr), '[]'::jsonb) from bd)\n    into v_voll, v_teil, v_rest, v_b;",
            "                    'ohne_pflicht', bd.e = 0, 'erfuellt', bd.fehlt = 0) order by bd.nr), '[]'::jsonb) from bd),\n"
            "         -- ZD-S2: Umfang des Ziels (Etappen der Flüge aller 100-%-Bedingungen, ein Flug einmal, + Ziel-Etappen der Teil-Bedingungen) –\n"
            "         -- ändert sich nur durch neue/entfallene Etappen, nicht durch Landungen; hält soll_ist bei Inhaltsänderungen stimmig\n"
            "         (select coalesce((select sum(t.etappen) from (select distinct on (x.thema_id) x.thema_id, x.etappen from x\n"
            "                            where x.thema_id in (select bt.thema_id from bt join b on b.nr = bt.nr where b.soll = 100) order by x.thema_id) t), 0)\n"
            "               + coalesce((select sum(bd.ziel_et) from bd where bd.soll < 100), 0))::int\n"
            "    into v_voll, v_teil, v_rest, v_b, v_umfang;")
    b = rep(b, "  v_k := v_p->z.tempo_art;\n",
            "  v_k := v_p->z.tempo_art;\n"
            "  -- ZD-S2: seit dem Start und Soll-Ist (gleichmäßiges Tempo über die Tage ohne Pause vom Start bis zum Zieldatum)\n"
            "  select count(*) into v_seit_land from schule.karte_stand k\n"
            "   where k.lernender_id = p_l and k.sitzt and k.gesetzt_am is null and k.landung_art is not null\n"
            "     and (k.landung->>'am') is not null and (k.landung->>'am')::timestamptz = k.sitzt_am\n"
            "     and (k.sitzt_am at time zone v_tz)::date between v_start and v_heute;\n"
            "  v_start_offen := coalesce(z.start_offen, v_offen);\n"
            "  v_umfang_diff := case when z.start_offen is null then 0 else v_umfang - coalesce(z.start_umfang, v_umfang) end;   -- neue (+) / entfallene (−) Etappen seit der Basis\n"
            "  v_offen_basis := greatest(0, v_start_offen + v_umfang_diff);   -- Basis, mitgezogen um die Umfangsänderung\n"
            "  v_basis_tag := case when z.start_offen is null then v_heute else coalesce(z.start_offen_am, v_start) end;   -- Soll/Ist ab dem Tag, an dem start_offen festgehalten wurde\n"
            "  v_ges_frei := schule.ziel_freie_tage(v_basis_tag, z.zieldatum, v_pm);\n"
            "  v_verg_frei := schule.ziel_freie_tage(v_basis_tag, least(v_heute - 1, z.zieldatum), v_pm);\n"
            "  v_soll := case when v_ges_frei > 0 then least(v_offen_basis, round(v_offen_basis::numeric * v_verg_frei / v_ges_frei)::int) end;\n")
    b = rep(b, "    'ziel_id', z.id, 'titel', z.titel, 'status', v_status,",
            "    'ziel_id', z.id, 'titel', z.titel, 'status', v_status, 'start_tag', v_start,\n"
            "    'seit_start', jsonb_build_object('lerntage', v_seit_lt, 'landungen', v_seit_land, 'tage_ohne_pause', v_seit_frei),\n"
            "    'soll_ist', jsonb_build_object('basis_tag', v_basis_tag, 'start_offen', v_start_offen, 'umfang_aenderung', v_umfang_diff, 'umfang', v_umfang,\n"
            "                                   'soll_bis_heute', v_soll, 'ist_bis_heute', v_offen_basis - v_offen,\n"
            "                                   'differenz', case when v_soll is not null then (v_offen_basis - v_offen) - v_soll end,\n"
            "                                   'tage_ohne_pause_gesamt', v_ges_frei, 'tage_ohne_pause_vergangen', v_verg_frei),")
    b = rep(b, Z1.sq(Z1.REGEL), Z1.sq(Z1.REGEL + REGEL2))
    return b


def zp_neu():
    b = Z1.ZP_BODY
    return rep(b, "  if z.status = 'aktiv' and r->>'status' = 'erreicht' then",
               "  if z.start_offen is null then   -- ZD-S2: offene Etappen beim Start festhalten (erste Pflege nach Setzen/Neubeginn)\n"
               "    update schule.ziel set start_offen = (r->'soll_ist'->>'start_offen')::int, start_offen_am = (r->>'stand_tag')::date,\n"
               "                           start_umfang = (r->'soll_ist'->>'umfang')::int where id = z.id;\n"
               "  end if;\n"
               "  if z.status = 'aktiv' and r->>'status' = 'erreicht' then")


NEU_ZAEHLEN = """
  if p_daten ? 'neu_zaehlen' and jsonb_typeof(p_daten->'neu_zaehlen') <> 'boolean' then
    raise exception 'neu_zaehlen: true oder false' using errcode = 'P0001'; end if;
  v_neu := v_id is null or coalesce((p_daten->>'neu_zaehlen')::boolean, false);   -- ZD-S2: neues Ziel zählt immer neu; Ändern nur auf Wunsch"""


def zs_neu():
    b = Z1.ZS_BODY
    b = rep(b, "  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_zeit timestamptz; v_heute date;",
            "  v_alt schule.ziel; v_basis schule.ziel; z schule.ziel; v_zeit timestamptz; v_heute date; v_neu boolean;")
    b = rep(b, "  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);\n", "  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);\n" + NEU_ZAEHLEN[1:] + "\n")
    b = rep(b, "      tempo_lerntage = z.tempo_lerntage, tempo_wochen = z.tempo_wochen, mindest_lerntage = z.mindest_lerntage, schwelle_tage = z.schwelle_tage,\n"
               "      geaendert_am = v_zeit, geaendert_von = v_wer",
            "      tempo_lerntage = z.tempo_lerntage, tempo_wochen = z.tempo_wochen, mindest_lerntage = z.mindest_lerntage, schwelle_tage = z.schwelle_tage,\n"
            "      start_tag = case when v_neu then v_heute else start_tag end,   -- ZD-S2\n"
            "      start_offen = case when v_neu or bedingungen is distinct from z.bedingungen then null else start_offen end,       -- Soll/Ist-Basis neu bei Neubeginn oder anderem Umfang\n"
            "      start_offen_am = case when v_neu or bedingungen is distinct from z.bedingungen then null else start_offen_am end,\n"
            "      start_umfang = case when v_neu or bedingungen is distinct from z.bedingungen then null else start_umfang end,\n"
            "      geaendert_am = v_zeit, geaendert_von = v_wer")
    b = rep(b, "mindest_lerntage, schwelle_tage, wer, am)\n    values (v_l, z.titel, z.zieldatum, z.bedingungen, z.lerntage_woche, z.tempo_art, z.tempo_lerntage, z.tempo_wochen, z.mindest_lerntage, z.schwelle_tage, v_wer, v_zeit)",
            "mindest_lerntage, schwelle_tage, wer, am, start_tag)\n    values (v_l, z.titel, z.zieldatum, z.bedingungen, z.lerntage_woche, z.tempo_art, z.tempo_lerntage, z.tempo_wochen, z.mindest_lerntage, z.schwelle_tage, v_wer, v_zeit, v_heute)")
    b = rep(b, "  return jsonb_build_object('ok', true, 'ziel_id', v_id,", "  return jsonb_build_object('ok', true, 'ziel_id', v_id, 'neu_gezaehlt', v_neu,")
    return b


def zv_neu():
    b = Z1.ZV_BODY
    b = rep(b, "v_heute date; v_zone text;\n", "v_heute date; v_zone text; v_neu boolean; zb schule.ziel;\n")
    b = rep(b, "  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);\n  z.id := v_id;\n",
            "  z := schule.ziel_eingabe(v_l, p_daten, v_basis, v_heute);\n" + NEU_ZAEHLEN[1:] + "\n"
            "  if v_neu then z.start_tag := v_heute; end if;   -- wie Setzen: Zählung beginnt heute\n"
            "  if v_neu or z.bedingungen is distinct from v_alt.bedingungen then z.start_offen := null; z.start_offen_am := null; z.start_umfang := null; end if;   -- wie Setzen: Soll/Ist-Basis\n"
            "  z.id := v_id;\n"
            "  zb := z; zb.start_tag := date '1900-01-01';   -- nur Information für den Leiter: bisheriges Tempo ohne Starttag (geht in nichts ein)\n")
    b = rep(b, "  return jsonb_build_object('ok', true, 'vorschau', true, 'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,\n",
            "  return jsonb_build_object('ok', true, 'vorschau', true, 'heute', v_heute, 'spaetestes_zieldatum', (v_heute + interval '5 years')::date,\n"
            "    'neu_gezaehlt', v_neu,\n"
            "    'tempo_bisher', (select jsonb_build_object('lerntag', rb->'prognosen'->'lerntag'->'tempo', 'woche', rb->'prognosen'->'woche'->'tempo')\n"
            "                       from (select schule.ziel_rechnen_aus(v_l, zb, v_p, v_zeit, v_zone) rb) y),\n")
    return b


def zl_neu():
    return rep(Z1.ZL_BODY, "'bedingungen', z.bedingungen, 'erreicht_am', z.erreicht_am,",
               "'bedingungen', z.bedingungen, 'start_tag', z.start_tag, 'start_offen', z.start_offen, 'start_offen_am', z.start_offen_am, 'start_umfang', z.start_umfang, 'erreicht_am', z.erreicht_am,")


ALT = {f: Z1.KOERPER[f] for f in GEAENDERT}
NEU = {ZRA: zra_neu(), ZP: zp_neu(), ZS: zs_neu(), ZV: zv_neu(), ZL: zl_neu()}
KOEPFE = {f: Z1.KOEPFE[f].replace('create function', 'create or replace function', 1) for f in GEAENDERT}
ALT_LIVE = {ZRA: 'd985af23785c57ef9e09aac2806fa9fb', ZP: 'c0903f828b895f3e65dc7ecfbe63dd79', ZS: '75e092086e65513d5f201cfca504b0af',
            ZV: '0bee33fe19f84dda84dccf44aa529295', ZL: 'b16cace1d80bc35456848e71eae70869'}   # ZD-S1 Fassung 7, live seit Änderung 445


def stand():
    for f in GEAENDERT:
        assert md5(ALT[f]) == ALT_LIVE[f], (f, md5(ALT[f]))
        assert '$zd2' not in NEU[f] and '$zdx$' not in NEU[f] and '$function$' not in NEU[f]
    return {f: (md5(ALT[f]), md5(NEU[f])) for f in GEAENDERT}


ZUSAMMENFASSUNG = """(select coalesce(jsonb_object_agg(z.id::text, jsonb_build_object('lage', a->>'lage', 'grund', a->>'grund', 'prognose', a->>'prognose_datum',
                     'offen', a->'offene_etappen', 'noetig', a->'noetig_je_lerntag', 'start', a->>'start_tag', 'seit_start', a->'seit_start')), '{}'::jsonb)
             from schule.ziel z cross join lateral (select schule.ziel_abruf(z.lernender_id) a) x where z.status <> 'abgeloest')"""

SELBST = r"""
  -- ---------- Selbstprüfung (beide Pakete): jedes aktuelle Ziel hat start_tag, ist gepflegt und folgt der neuen Regel ----------
  for r in select z.* , coalesce(l.zeitzone, 'UTC') tz from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.status <> 'abgeloest' loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if r.start_tag is null or v_a is null or v_a->>'start_tag' is null or v_a->'seit_start' is null or v_a->'soll_ist' is null
       or (v_a->>'start_tag')::date <> r.start_tag then
      raise exception 'ZD-S2 ABBRUCH – nichts geändert: Ziel %: Starttag/Felder fehlen', r.id; end if;
    if v_a->>'lage' = 'hinterher' and coalesce(v_a->>'grund', '') not in ('keine_lerntage_mehr', 'keine_landung', 'keine_landung_im_fenster', '')
       or (v_a->>'grund' = 'seit_start_zu_wenig') <> (v_a->>'lage' = 'gestartet') then
      raise exception 'ZD-S2 ABBRUCH – nichts geändert: Ziel %: Lage % / Grund % unstimmig', r.id, v_a->>'lage', v_a->>'grund'; end if;
    if (v_a->'tempo'->>'von')::date < r.start_tag
       or (schule.kind_heute(r.lernender_id) <= r.start_tag and v_a->>'lage' not in ('gestartet', 'geschafft')) then   -- am Starttag ausnahmslos neutral (außer geschafft)
      raise exception 'ZD-S2 ABBRUCH – nichts geändert: Ziel %: Tempo-Fenster vor dem Starttag oder am Starttag nicht neutral', r.id; end if;
    n_z := n_z + 1;
  end loop;
"""

PROBE_TEST = r"""
  -- ---------- nur Probelauf: ein Ziel NUR in dieser Transaktion für ein Kind ohne aktuelles Ziel (Testkind bevorzugt): Start heute -> gestartet ----------
  select l.id into v_l from schule.lernender l
   where l.klasse is not null and not exists (select 1 from schule.ziel z where z.lernender_id = l.id and z.status <> 'abgeloest')
   order by l.ist_test desc, l.id limit 1;
  if v_l is not null then
    insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, wer, start_tag)
    select v_l, 'Probe', schule.kind_heute(v_l) + 60, jsonb_build_array(jsonb_build_object('schulart', coalesce(l.schulart, 'gym_by'),
             'klasse', greatest(l.klasse, case when l.schulart = 'ib_myp' then 6 else 5 end), 'prozent', 100)), 'ZD-S2 Probe', schule.kind_heute(v_l)
      from schule.lernender l where l.id = v_l;
    v_a := schule.ziel_pflegen(v_l);
    if (v_a->>'start_tag')::date <> schule.kind_heute(v_l) or v_a->>'lage' not in ('gestartet', 'geschafft')
       or v_a->>'prognose_datum' is not null and v_a->>'lage' = 'gestartet' or (v_a->'soll_ist'->>'ist_bis_heute')::int <> 0
       or (select start_offen from schule.ziel where lernender_id = v_l and status <> 'abgeloest') is distinct from (v_a->>'offene_etappen')::int then
      raise exception 'ZD-S2 PROBELAUF ABBRUCH: Probe-Ziel (Start heute) nicht neutral: %', v_a; end if;
    v_kurz := v_kurz || format(' Probe-Ziel Kind-ID %s: lage %s, nötig %s je Lerntag;', v_l, v_a->>'lage', v_a->>'noetig_je_lerntag');
  end if;
"""


def paket(probe):
    st = stand()
    titel = 'Probelauf – rollt am Ende ALLES zurück' if probe else 'Einspielen'
    dekl = '\n'.join(f"  m_alt_{i} constant text := '{st[f][0]}'; m_neu_{i} constant text := '{st[f][1]}';" for i, f in enumerate(GEAENDERT))
    zust = '\n'.join(f"""  select md5(p.prosrc) into d from pg_proc p where p.oid = to_regprocedure({sq(f)});
  z_f := z_f || case when d = m_alt_{i} then 'alt' when d = m_neu_{i} then 'neu' else 'sonst' end;
  if d is null or (d <> m_alt_{i} and d <> m_neu_{i}) then fehler := fehler || format('%s hat nicht den geprüften Stand (md5 %s, erwartet %s oder %s)', {sq(f)}, d, m_alt_{i}, m_neu_{i}); end if;"""
                     for i, f in enumerate(GEAENDERT))
    ersetzen = '\n'.join(f"""    execute $zdx${KOEPFE[f]}{NEU[f]}$function$
$zdx$;""" for f in GEAENDERT)
    nachher = '\n     or '.join(f"(select md5(prosrc) from pg_proc where oid = to_regprocedure({sq(f)})) is distinct from m_neu_{i}" for i, f in enumerate(GEAENDERT))
    s = f"""-- ZD-S2 „Ab dem Setzen zählen“: Tempo eines Ziels erst ab dem Starttag, neutrale Lage 'gestartet', seit_start und soll_ist ({titel}).
-- Erzeugt von tools/tests/zd_s2_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s2_test.py. Schnittstelle: inhalte/plan/zd-s1-schnittstelle.md (Abschnitt ZD-S2).
-- Voraussetzung: ZD-S1 Fassung 7 (live). WAS:
--   schule.ziel: neue Spalten start_tag (date, Tag des Setzens bzw. des ausdrücklichen Neubeginns, Zone des Kindes) und start_offen (offene Etappen
--   beim Start, von der ersten Pflege festgehalten). Vorhandene Ziele: start_tag = Tag von „am“ (Setzen) in der Zone des Kindes; start_offen beim
--   Pflegen am Ende dieses Pakets.
--   {ZRA}: Tempo nur aus Lerntagen/Landungen ab dem Starttag; zu wenig Grundlage seit dem Start (< mindest_lerntage Lerntage, bei „woche“
--     zusätzlich < {MINDEST_SPANNE_WOCHE} Tage ohne Pause) -> keine Prognose, Lage 'gestartet' (Grund 'seit_start_zu_wenig'); neue Felder start_tag, seit_start, soll_ist.
--   {ZP}: hält start_offen bei der ersten Pflege fest.
--   {ZS}: neues Ziel -> start_tag = heute; Ändern zählt nur mit neu_zaehlen = true neu (Standard: nicht).
--   {ZV}: Vorschau nach derselben Regel; tempo_bisher (letzte Wochen/Lerntage ohne Starttag) nur als Information für den Leiter.
--   {ZL}: Verlauf mit start_tag, start_offen.
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
""" + '\n'.join(f"--   {f}  {st[f][0]} -> {st[f][1]}" for f in GEAENDERT) + f"""
-- Startphase (Gegenprüfung 1337): am Starttag immer neutral; sonst über die GESAMTE Zeit seit dem Start geprüft (nicht im rollenden Fenster);
--   der gespeicherte Starttag wird nie zurückdatiert. Soll/Ist ab start_offen_am (Tag des Festhaltens; neu bei Neubeginn oder anderen Bedingungen).
-- Gegenprüfung 1339: Am Starttag ist ein offenes Ziel ausnahmslos neutral ('gestartet'), auch wenn bis zum Zieldatum nur Pausen liegen
--   (dann noetig_je_lerntag null und keine_lerntage_bis_ziel = true); ab dem Tag danach 'hinterher' (keine_lerntage_mehr); erreicht bleibt 'geschafft'.
--   Neue Spalte start_umfang (Umfang in Etappen beim Festhalten): neue/entfallene Etappen der Inhalte verschieben die Soll/Ist-Basis, nicht das Ist.
-- Kein DROP, kein DELETE. Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s. Beim Einspielen: alle aktuellen Ziele gepflegt
-- (beim Zweitlauf nicht).
do $zd2$
declare
{dekl}
  fehler text[] := '{{}}'; z_f text[] := '{{}}'; z_sp text; d text; r record; n_neu int; n_alt int; n_z int := 0; v_a jsonb; v_l bigint; v_kurz text := '';
  v_vorher jsonb; v_nachher jsonb;
begin
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.ziel') is null or to_regclass('schule.ziel_cache') is null then fehler := fehler || text 'ZD-S1 fehlt (schule.ziel / ziel_cache)'; end if;
{zust}
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ('start_tag', 'start_offen', 'start_offen_am', 'start_umfang'))
            when 0 then 'alt' when 4 then 'neu' else 'sonst' end;
  if z_sp = 'sonst' then fehler := fehler || text 'nur ein Teil der Spalten schule.ziel.start_tag / start_offen / start_offen_am / start_umfang vorhanden'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_sp) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_sp) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Spalten %s', array_to_string(z_f, ','), z_sp); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S2 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_vorher := {ZUSAMMENFASSUNG};
  if n_alt = 0 then
    v_kurz := 'schon eingespielt, nichts geändert';
  else
    execute 'alter table schule.ziel add column start_tag date, add column start_offen integer, add column start_offen_am date, add column start_umfang integer';
    execute $zdx$update schule.ziel z set start_tag = (z.am at time zone coalesce(l.zeitzone, 'UTC'))::date
                   from schule.lernender l where l.id = z.lernender_id$zdx$;
    execute 'alter table schule.ziel alter column start_tag set not null';
    execute $zdx$comment on column schule.ziel.start_tag is 'ZD-S2: Tag des Setzens bzw. des ausdrücklichen Neubeginns (Zone des Kindes) – das Tempo zählt erst ab hier'$zdx$;
    execute $zdx$comment on column schule.ziel.start_offen is 'ZD-S2: offene Etappen beim Festhalten (erste Pflege nach Setzen, Neubeginn oder geänderten Bedingungen) – Grundlage für soll_ist'$zdx$;
    execute $zdx$comment on column schule.ziel.start_offen_am is 'ZD-S2: Tag, an dem start_offen festgehalten wurde – ab hier läuft das Soll von soll_ist'$zdx$;
    execute $zdx$comment on column schule.ziel.start_umfang is 'ZD-S2: Umfang des Ziels in Etappen beim Festhalten von start_offen – neue/entfallene Etappen danach verschieben die Soll/Ist-Basis, nicht das Ist'$zdx$;
{ersetzen}
    v_kurz := 'eingespielt';
  end if;
  if {nachher} then
    raise exception 'ZD-S2 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  -- nur beim Einspielen: alle aktuellen Ziele pflegen (der gepflegte Stand folgt sofort der neuen Regel); beim Zweitlauf nichts schreiben
  if n_alt > 0 then
    for r in select z.lernender_id from schule.ziel z where z.status <> 'abgeloest' order by z.lernender_id loop
      perform schule.ziel_pflegen(r.lernender_id);
    end loop;
  end if;
  v_nachher := {ZUSAMMENFASSUNG};
{SELBST}"""
    if probe:
        s += PROBE_TEST
        s += ("  raise exception 'ZD-S2 PROBELAUF bestanden – {Änderung: %, Ziele geprüft: %, vorher: %, nachher: %}%  ALLES zurückgerollt (nichts eingespielt)', "
              "case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_z, v_vorher, v_nachher, v_kurz;\n")
    else:
        s += ("  if n_alt = 0 then raise notice 'ZD-S2 schon eingespielt, nichts geändert (Funktionen und Spalten unverändert, keine Ziele neu gepflegt; % Ziele geprüft)', n_z;\n"
              "  else raise notice 'ZD-S2 eingespielt – % Ziele gepflegt; vorher: %; nachher: %', n_z, v_vorher, v_nachher; end if;\n")
    s += 'end $zd2$;\n'
    return s


MD5_LESEN = """-- ZD-S2: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/zd_s2_einspielen.py.
-- Vor dem Einspielen erwartet (ZD-S1 Fassung 7): siehe Kopf von zd_s2_einspielen.sql („alt“); start_tag/start_offen/start_offen_am/start_umfang: keine Zeile.
select 'funktion' as art, p.oid::regprocedure::text as name, md5(p.prosrc) as md5
  from pg_proc p
 where p.oid in (""" + ', '.join(f"to_regprocedure({sq(f)})" for f in GEAENDERT) + """)
union all
select 'spalte', c.column_name, c.data_type from information_schema.columns c
 where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ('start_tag', 'start_offen', 'start_offen_am', 'start_umfang')
 order by 1, 2;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'zd_s2_einspielen.sql': e, AUS / 'zd_s2_probe.sql': paket(True), AUS / 'zd_s2_md5_lesen.sql': MD5_LESEN}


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
    return 1 if falsch else 0


if __name__ == '__main__':
    sys.exit(main())
