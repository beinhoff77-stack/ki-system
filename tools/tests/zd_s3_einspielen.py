"""ZD-S3 „Zieldatum mit festem Grundtempo“: das voraussichtliche Enddatum folgt einem festen Grundtempo je Ziel, nicht dem gemessenen Tempo.

Entscheidung des Nutzers (02.12.): Jedes Ziel hat ein festes Grundtempo in Etappen je Lerntag = offene Etappen am Starttag ÷ verfügbare Lerntage bis
zum Zieldatum. Prognose = offene Etappen jetzt ÷ Grundtempo = noch nötige Lerntage, ab heute über den Lerntage-Kalender (lerntage_woche, Pausen) gezählt.
Das gemessene Tempo bestimmt das Datum nicht mehr (nur Anzeige für Eltern/Lehrer). Keine Anlaufzeit. Neue Etappen schieben das Datum nach hinten.

Erzeugt die Migration supabase/migrations/20261221_zd_s3_grundtempo.sql und die Pakete
  tools/tests/aus/zd_s3_probe.sql       Probelauf: ändert, prüft, endet IMMER mit „ZD-S3 PROBELAUF bestanden – … ALLES zurückgerollt“ (je Kind Grundtempo,
                                        offene Etappen, Prognose alt → neu)
  tools/tests/aus/zd_s3_einspielen.sql  dieselben Änderungen, bleibt bei Erfolg eingespielt (Grundtempo der aktuellen Ziele nachgetragen, alle gepflegt)
  tools/tests/aus/zd_s3_md5_lesen.sql   reine SELECT-Abfrage: md5 der berührten Funktionen und die neuen Spalten live
Jedes Paket ist EINE do-Anweisung (= eine Transaktion), lock_timeout 3 s, kein DROP/DELETE.
Weiche je Funktion (prosrc-md5): alt (ZD-S2) -> ersetzen, neu -> nichts, sonst Abbruch; Spalten: alle vier fehlen -> anlegen, alle da -> nichts, sonst Abbruch.
Aufruf:  python3 -I tools/tests/zd_s3_einspielen.py [--pruefen]
"""
import hashlib
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(WURZEL / 'tools/tests'))
import zd_s1_einspielen as Z1  # noqa: E402
import zd_s2_einspielen as Z2  # noqa: E402

MIG = WURZEL / 'supabase/migrations'
AUS = WURZEL / 'tools/tests/aus'
MIGRATION = MIG / '20261221_zd_s3_grundtempo.sql'

# >>> Von der Werkstatt einzutragen (Gegenprüfung 1361): md5 über bedingungen::text der zwei belegten Ziele, gelesen mit
#     select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in (1, 2) order by id;
#     Solange hier der Platzhalter steht, brechen Paket und Probe sofort mit klarer Meldung ab. Danach Pakete neu erzeugen (python3 -I tools/tests/zd_s3_einspielen.py).
BEDINGUNGEN_MD5_ZIEL_1 = '3c39dc9161dc5029369b8719b670236e'   # Ziel-ID 1 / Kind-ID 1 (live gelesen, Werkstatt 03.12.)
BEDINGUNGEN_MD5_ZIEL_2 = 'a7974eec0bade6b60d996927148fd1e5'   # Ziel-ID 2 / Kind-ID 2 (live gelesen, Werkstatt 03.12.)

ZRA, ZS, ZV, ZL = Z1.ZRA, Z1.ZS, Z1.ZV, Z1.ZL
GEAENDERT = [ZRA, ZS, ZV, ZL]   # ziel_pflegen, ziel_abruf, ziel_eingabe bleiben unverändert
SPALTEN = ['grund_tempo', 'grund_offen', 'grund_lerntage', 'grund_tag']
sq = Z1.sq


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()


rep = Z2.rep

REGEL3 = (" ZD-S3: Das voraussichtliche Enddatum folgt dem festen Grundtempo des Ziels (Etappen je Lerntag) = offene Etappen beim Setzen ÷ Lerntage "
          "vom Setzen bis zum Zieldatum (Tage ohne Pause × n/7); neu bestimmt nur bei neuem Ziel, Neubeginn (neu_zaehlen) oder geändertem Zieldatum, "
          "geänderten Bedingungen oder Lerntagen je Woche. Noch nötige Lerntage = offene Etappen jetzt ÷ Grundtempo; Prognose = der Tag ohne Pause ab heute, "
          "an dem diese Lerntage erreicht sind (je Tag ohne Pause n/7 Lerntag, aufgerundet auf ganze Tage). Gilt ab dem ersten Tag. Das gemessene Tempo "
          "seit dem Start und die Prognosen nach Lerntagen/Wochen stehen nur als Information unter prognosen.")

FEST = """  -- ZD-S3: festes Grundtempo (Etappen je Lerntag) – gespeichert beim Setzen; ohne gespeicherten Wert (Vorschau, neues Ziel) aus dem Stand von heute
  if z.grund_tag is not null then
    v_gt := z.grund_tempo; v_g_offen := z.grund_offen; v_g_lt := z.grund_lerntage; v_g_tag := z.grund_tag;
  else
    v_g_tag := v_heute; v_g_offen := v_offen; v_g_lt := round(v_frei * v_n, 2);
    v_gt := case when v_status <> 'erreicht' and v_offen > 0 and v_frei > 0 then v_offen / (v_frei * v_n) end;   -- gleiche Rechnung wie beim Setzen
  end if;
  -- Gegenprüfung 1361: Reihenfolge erreicht -> abgelaufen (unabhängig vom Grundtempo; Ankunftsdatum darf leer sein) -> kein Grundtempo -> Horizont -> Schwelle
  if v_status <> 'erreicht' and v_gt > 0 then
    v_f_lt := v_offen / v_gt;                                            -- noch nötige Lerntage
    v_f_k := ceil(round(v_offen * 7 / (v_gt * z.lerntage_woche), 6))::int;   -- Tage ohne Pause (je Tag n/7 Lerntag), aufgerundet; round(…, 6) gegen Rechenreste
    v_f_prog := schule.ziel_nter_freier_tag(v_heute, v_f_k, v_pm, v_heute + 1500);
    v_f_horizont := v_f_prog is null;                                    -- jenseits von 1500 Tagen: kein Datum
    v_f_abstand := v_f_prog - z.zieldatum;
  end if;
  v_f_grund := case when v_status = 'erreicht' then null
                    when z.zieldatum < v_heute then 'zieldatum_vorbei'
                    when v_gt is null or v_gt <= 0 then 'kein_grundtempo'
                    when v_f_horizont then 'zu_weit' end;
  v_f_lage := case when v_status = 'erreicht' then 'geschafft'
                   when v_f_grund = 'zieldatum_vorbei' then 'hinterher'   -- Zieldatum vorbei, nicht erreicht: immer hinterher (auch innerhalb der Schwelle, auch ohne Datum)
                   when v_f_prog is null then 'keine_prognose'
                   when v_f_abstand < -z.schwelle_tage then 'schneller' when v_f_abstand > z.schwelle_tage then 'hinterher' else 'im_plan' end;
  -- nicht bestimmbar: Grund beim Festlegen (historisch) – getrennt von keine_lerntage_bis_ziel (Zustand heute)
  v_g_weil := case when v_gt is null or v_gt <= 0 then case when coalesce(v_g_lt, 0) = 0 then 'keine_lerntage_bis_ziel' when coalesce(v_g_offen, 0) = 0 then 'nichts_offen' end end;
  v_p := v_p || jsonb_build_object('grundtempo', jsonb_build_object('tempo_art', 'grundtempo', 'prognose_datum', v_f_prog, 'tage_abstand', v_f_abstand, 'lage', v_f_lage,
    'grund', v_f_grund, 'jenseits_horizont', v_f_horizont,
    'grundtempo', jsonb_build_object('etappen_je_lerntag', round(v_gt, 6), 'etappen_je_woche', round(v_gt * z.lerntage_woche, 6)),
    'lerntage_noetig', round(v_f_lt, 1), 'tage_ohne_pause_noetig', v_f_k,
    'tempo_seit_start', case when v_seit_lt > 0 then round(v_seit_land::numeric / v_seit_lt, 1) end));   -- Zahl oder null; nur Information (Lehrer-Feld)
  v_k := v_p->'grundtempo';   -- ZD-S3: Hauptfelder prognose_datum, tage_abstand, lage, grund aus dem Grundtempo; tempo bleibt das gemessene (Gegenprüfung 1359)
"""


def zra_neu():
    b = Z2.NEU[ZRA]
    b = rep(b, "v_start date; v_seit_lt int; v_seit_land int; v_seit_frei int;\n",
            "v_start date; v_seit_lt int; v_seit_land int; v_seit_frei int;\n"
            "  v_gt numeric; v_g_offen int; v_g_lt numeric; v_g_tag date; v_f_lt numeric; v_f_k int; v_f_prog date; v_f_abstand int; v_f_lage text; v_f_grund text; v_f_horizont boolean := false; v_g_weil text;\n")
    b = rep(b, "  v_k := v_p->z.tempo_art;\n", "")
    b = rep(b, "'grund', v_k->'grund', 'tempo', v_k->'tempo',",
            "'grund', v_k->'grund', 'tempo', v_p->z.tempo_art->'tempo',   /* gemessen wie bisher (alte Clients) */")
    b = rep(b, "  return jsonb_build_object(\n    'ziel_id'", FEST + "  return jsonb_build_object(\n    'ziel_id'")
    b = rep(b, "    'geschafft_am', v_geschafft_am,\n",
            "    'geschafft_am', v_geschafft_am, 'prognose_art', 'grundtempo', 'lerntage_noetig', v_k->'lerntage_noetig',\n"
            "    'grundtempo', jsonb_build_object('etappen_je_lerntag', round(v_gt, 6), 'offen_am_start', v_g_offen, 'lerntage', v_g_lt, 'tag', v_g_tag,\n"
            "                                     'gespeichert', z.grund_tag is not null, 'nicht_bestimmbar_weil', v_g_weil),\n")
    b = rep(b, sq(Z1.REGEL + Z2.REGEL2), sq(Z1.REGEL + Z2.REGEL2 + REGEL3))
    return b


GRUND_REGEL = ("v_id is null or v_neu or z.zieldatum is distinct from v_alt.zieldatum or z.bedingungen is distinct from v_alt.bedingungen\n"
               "             or z.lerntage_woche is distinct from v_alt.lerntage_woche")


def zs_neu():
    b = Z2.NEU[ZS]
    b = rep(b, "z schule.ziel; v_zeit timestamptz; v_heute date; v_neu boolean;",
            "z schule.ziel; v_zeit timestamptz; v_heute date; v_neu boolean;\n"
            "  v_zone text; v_grund boolean; zz schule.ziel; r jsonb; v_off int; v_fr int;")
    b = rep(b, "  v_heute := (v_zeit at time zone coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC'))::date;",
            "  v_zone := coalesce((select l.zeitzone from schule.lernender l where l.id = v_l), 'UTC');\n"
            "  v_heute := (v_zeit at time zone v_zone)::date;")
    b = rep(b, "Ändern nur auf Wunsch\n",
            "Ändern nur auf Wunsch\n"
            f"  v_grund := {GRUND_REGEL};   -- ZD-S3: Grundtempo neu bestimmen\n")
    b = rep(b, "  return jsonb_build_object('ok', true, 'ziel_id', v_id, 'neu_gezaehlt', v_neu,",
            "  if v_grund then   -- ZD-S3: Grundtempo aus dem Stand von jetzt, gleiche Rechnung wie in ziel_rechnen_aus, einmal gespeichert\n"
            "    select * into zz from schule.ziel where id = v_id;\n"
            "    zz.grund_tag := null; zz.grund_tempo := null; zz.grund_offen := null; zz.grund_lerntage := null;\n"
            "    r := schule.ziel_rechnen_aus(v_l, zz, null, v_zeit, v_zone);\n"
            "    v_off := (r->>'offene_etappen')::int; v_fr := (r->>'verbleibende_tage_ohne_pause')::int;\n"
            "    update schule.ziel set grund_tag = v_heute, grund_offen = v_off, grund_lerntage = round(v_fr * (zz.lerntage_woche::numeric / 7), 2),\n"
            "      grund_tempo = case when r->>'status' <> 'erreicht' and v_off > 0 and v_fr > 0 then v_off / (v_fr * (zz.lerntage_woche::numeric / 7)) end\n"
            "     where id = v_id;\n"
            "  end if;\n"
            "  return jsonb_build_object('ok', true, 'ziel_id', v_id, 'neu_gezaehlt', v_neu, 'grund_neu', v_grund,")
    return b


def zv_neu():
    b = Z2.NEU[ZV]
    b = rep(b, "v_neu boolean; zb schule.ziel;\n", "v_neu boolean; zb schule.ziel; v_grund boolean;\n")
    b = rep(b, "  if v_neu then z.start_tag := v_heute; end if;   -- wie Setzen: Zählung beginnt heute\n",
            "  if v_neu then z.start_tag := v_heute; end if;   -- wie Setzen: Zählung beginnt heute\n"
            f"  v_grund := {GRUND_REGEL};   -- ZD-S3: wie Setzen\n"
            "  if v_grund then z.grund_tag := null; z.grund_tempo := null; z.grund_offen := null; z.grund_lerntage := null; end if;   -- aus dem Stand von heute\n")
    b = rep(b, "    'neu_gezaehlt', v_neu,\n", "    'neu_gezaehlt', v_neu, 'grund_neu', v_grund,\n")
    return b


def zl_neu():
    return rep(Z2.NEU[ZL], "'start_tag', z.start_tag, 'erreicht_am', z.erreicht_am,",
               "'start_tag', z.start_tag, 'grund_tempo', round(z.grund_tempo, 2), 'grund_offen', z.grund_offen, 'grund_lerntage', z.grund_lerntage,\n"
               "                  'grund_tag', z.grund_tag, 'erreicht_am', z.erreicht_am,")


ALT = {f: Z2.NEU[f] for f in GEAENDERT}
NEU = {ZRA: zra_neu(), ZS: zs_neu(), ZV: zv_neu(), ZL: zl_neu()}
KOEPFE = Z2.KOEPFE
ALT_ERWARTET = {ZRA: '3b8c275fba7d7ab598ec3d699505879b', ZS: 'fe12ccf1de593abd64e3a3caaf905c89',
                ZV: 'ba2aa129dff2da250ac44e701fcbeed7', ZL: 'aa58c0ec52169d20aeff0315f816b6ee'}   # ZD-S2 (20261215_zd_s2_start_tag.sql)


def stand():
    for f in GEAENDERT:
        assert md5(ALT[f]) == ALT_ERWARTET[f], (f, md5(ALT[f]))
        assert '$zd3' not in NEU[f] and '$zdx$' not in NEU[f] and '$function$' not in NEU[f]
    return {f: (md5(ALT[f]), md5(NEU[f])) for f in GEAENDERT}


ZUSAMMENFASSUNG = """(select coalesce(jsonb_object_agg(z.lernender_id::text, jsonb_build_object('lage', a->>'lage', 'prognose', a->>'prognose_datum',
                     'offen', a->'offene_etappen', 'noetig', a->'noetig_je_lerntag', 'grundtempo', a->'grundtempo'->'etappen_je_lerntag')), '{}'::jsonb)
             from schule.ziel z cross join lateral (select schule.ziel_abruf(z.lernender_id) a) x where z.status <> 'abgeloest')"""

# Gegenprüfung 1359/1361: belegte Anfangsdaten der zwei bestehenden Ziele (Werkstatt): Bestimmungstag 02.12.2026, 89 Tage ohne Pause × 5/7,
# gebunden an die konkreten Paare Ziel-ID/Kind-ID und an den Fingerabdruck der Bedingungen (md5 über bedingungen::text, von der Werkstatt geliefert).
# Übernommen nur, wenn die aktuellen Ziele genau diese zwei sind und jedes passt (aktiv, Start 02.12., Zieldatum, Lerntage je Woche, Bedingungen) – sonst Abbruch.
ANFANG = {'tag': '2026-12-02', 'zieldatum': '2027-02-28', 'lerntage_woche': 5, 'tage_ohne_pause': 89,
          'ziele': [  # (ziel_id, lernender_id, offen am Start, Name der md5-Konstante)
              (1, 1, 142, 'BEDINGUNGEN_MD5_ZIEL_1'),
              (2, 2, 166, 'BEDINGUNGEN_MD5_ZIEL_2')]}
PLATZHALTER = 'BITTE_EINTRAGEN'

NACHTRAGEN = f"""
    -- Gegenprüfung 1359/1361: Grundtempo der bestehenden Ziele aus den belegten Anfangsdaten, gebunden an Ziel-ID/Kind-ID und Bedingungen
    for r in select z.*, coalesce(l.zeitzone, 'UTC') tz, a.kind, a.offen, a.bed_md5
               from schule.ziel z join schule.lernender l on l.id = z.lernender_id
               left join (values {', '.join(f"({zid}, {kid}, {off}, c_{name.lower()})" for zid, kid, off, name in ANFANG['ziele'])}) a(ziel, kind, offen, bed_md5) on a.ziel = z.id
              where z.status <> 'abgeloest' order by z.id loop
      if r.kind is null or r.kind <> r.lernender_id or r.status <> 'aktiv' or r.start_tag <> date '{ANFANG['tag']}'
         or r.zieldatum <> date '{ANFANG['zieldatum']}' or r.lerntage_woche <> {ANFANG['lerntage_woche']} or md5(r.bedingungen::text) <> r.bed_md5 then
        raise exception 'ZD-S3 ABBRUCH – nichts geändert: aktuelles Ziel % (Kind-ID %) ist nicht eines der belegten Ziele {', '.join(f'{zid}/{kid}' for zid, kid, _, _ in ANFANG['ziele'])} (Ziel/Kind) oder weicht ab (Status %, Start %, Zieldatum %, Lerntage je Woche %, Bedingungen md5 %) – Grundtempo wird nicht still neu gerechnet',
          r.id, r.lernender_id, r.status, r.start_tag, r.zieldatum, r.lerntage_woche, md5(r.bedingungen::text);
      end if;
      update schule.ziel set grund_tag = date '{ANFANG['tag']}', grund_offen = r.offen, grund_lerntage = round({ANFANG['tage_ohne_pause']} * {ANFANG['lerntage_woche']} / 7.0, 2),
        grund_tempo = r.offen::numeric * 7 / ({ANFANG['tage_ohne_pause']} * {ANFANG['lerntage_woche']})
       where id = r.id;
      n_nach := n_nach + 1;
    end loop;
    if n_nach <> {len(ANFANG['ziele'])} then
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: erwartet die {len(ANFANG['ziele'])} belegten Ziele {', '.join(f'{zid}/{kid}' for zid, kid, _, _ in ANFANG['ziele'])} (Ziel/Kind), gefunden % aktuelle Ziele (ersetzt oder abgelöst?)', n_nach; end if;
"""

SELBST = r"""
  -- ---------- Selbstprüfung (beide Pakete): jedes aktuelle Ziel hat ein Grundtempo-Feld, ist gepflegt und folgt der neuen Regel ----------
  for r in select z.*, coalesce(l.zeitzone, 'UTC') tz from schule.ziel z join schule.lernender l on l.id = z.lernender_id where z.status <> 'abgeloest' order by z.lernender_id loop
    v_a := schule.ziel_abruf(r.lernender_id);
    if r.grund_tag is null or v_a is null or v_a->>'prognose_art' is distinct from 'grundtempo' or v_a->'grundtempo' is null
       or v_a->>'lage' not in ('geschafft', 'schneller', 'im_plan', 'hinterher', 'keine_prognose')
       or v_a->>'lage' is distinct from v_a->'prognosen'->'grundtempo'->>'lage' or v_a->'prognosen'->'grundtempo'->'tempo_seit_start' is null
       or v_a->'tempo' is distinct from v_a->'prognosen'->(r.tempo_art)->'tempo' then
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: Ziel %: Felder/Lage unstimmig (%)', r.id, left(v_a::text, 300); end if;
    if v_a->>'status' <> 'erreicht' and r.grund_tempo > 0 and v_a->>'prognose_datum' is null
       and not coalesce((v_a->'prognosen'->'grundtempo'->>'jenseits_horizont')::boolean, false) then   -- ohne Datum nur jenseits des Horizonts
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: Ziel %: Grundtempo ohne Prognose', r.id; end if;
    -- am Tag der Bestimmung liegt die Prognose bei unverändertem Stand genau am letzten Tag ohne Pause bis zum Zieldatum (nie danach)
    if v_a->>'status' <> 'erreicht' and r.grund_tempo is not null and r.grund_tag = (v_a->>'heute')::date and (v_a->>'offene_etappen')::int = r.grund_offen
       and (v_a->>'prognose_datum')::date > r.zieldatum then
      raise exception 'ZD-S3 ABBRUCH – nichts geändert: Ziel %: Prognose am Bestimmungstag nach dem Zieldatum', r.id; end if;
    n_z := n_z + 1;
    -- Grundtempo ungerundet (6 Stellen) und wie die App es zeigt (1 Nachkommastelle, wie noetig_je_lerntag); vorher angezeigt: noetig_je_lerntag vor dem Einspielen
    v_kurz := v_kurz || format(' Kind-ID %s: Grundtempo %s (App %s; vorher nötig %s) = offen %s ÷ Lerntage %s, jetzt offen %s, Prognose alt %s/%s → neu %s/%s;', r.lernender_id,
      coalesce(replace(round(r.grund_tempo, 6)::text, '.', ','), '–'), coalesce(replace(round(r.grund_tempo, 1)::text, '.', ','), '–'),
      coalesce(replace(v_vorher->r.lernender_id::text->>'noetig', '.', ','), '–'), r.grund_offen, replace(r.grund_lerntage::text, '.', ','), v_a->>'offene_etappen',
      coalesce(v_vorher->r.lernender_id::text->>'prognose', '–'), coalesce(v_vorher->r.lernender_id::text->>'lage', '–'),
      coalesce(v_a->>'prognose_datum', '–'), v_a->>'lage');
  end loop;
"""

PROBE_TEST = r"""
  -- ---------- nur Probelauf (Untertransaktion): ein Ziel NUR hier für ein Kind ohne aktuelles Ziel (Testkind bevorzugt): ab dem ersten Tag eine Prognose ----------
  select l.id into v_l from schule.lernender l
   where l.klasse is not null and not exists (select 1 from schule.ziel z where z.lernender_id = l.id and z.status <> 'abgeloest')
   order by l.ist_test desc, l.id limit 1;
  if v_l is not null then
    begin
      insert into schule.ziel (lernender_id, titel, zieldatum, bedingungen, wer, start_tag)
      select v_l, 'Probe', schule.kind_heute(v_l) + 60, jsonb_build_array(jsonb_build_object('schulart', coalesce(l.schulart, 'gym_by'),
               'klasse', greatest(l.klasse, case when l.schulart = 'ib_myp' then 6 else 5 end), 'prozent', 100)), 'ZD-S3 Probe', schule.kind_heute(v_l)
        from schule.lernender l where l.id = v_l;
      v_a := schule.ziel_pflegen(v_l);
      if v_a->>'lage' not in ('im_plan', 'geschafft') or (v_a->>'lage' = 'im_plan' and ((v_a->>'prognose_datum')::date > (v_a->>'zieldatum')::date
         or v_a->'grundtempo'->>'etappen_je_lerntag' is null)) then
        raise exception 'ZD-S3 PROBELAUF ABBRUCH: Probe-Ziel (Start heute) nicht im Plan: %', left(v_a::text, 300); end if;
      v_kurz := v_kurz || format(' Probe-Ziel Kind-ID %s: %s, Grundtempo %s;', v_l, v_a->>'lage', replace(v_a->'grundtempo'->>'etappen_je_lerntag', '.', ','));
      raise exception using errcode = 'ZD3PR', message = 'Probe-Ziel zurück';
    exception when sqlstate 'ZD3PR' then null;   -- nur das Probe-Ziel zurückrollen
    end;
  end if;
"""


def paket(probe, fingerabdruecke=None):
    """fingerabdruecke: None = die eingetragenen Konstanten (ausgelieferte Dateien); sonst (md5 Ziel 1, md5 Ziel 2) – nur für Test-Varianten."""
    fa = dict(zip((n for *_, n in ANFANG['ziele']), fingerabdruecke)) if fingerabdruecke else {n: globals()[n] for *_, n in ANFANG['ziele']}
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
    spalten = ', '.join(sq(s) for s in SPALTEN)
    konst = '\n'.join(f"  c_{name.lower()} constant text := {sq(fa[name])};   -- Ziel-ID {zid} / Kind-ID {kid}: md5(bedingungen::text)"
                      for zid, kid, _, name in ANFANG['ziele'])
    pruef = '\n'.join(f"""  if c_{name.lower()} !~ '^[0-9a-f]{{32}}$' then
    raise exception 'ZD-S3 ABBRUCH – nichts geändert: Fingerabdruck der Bedingungen für Ziel {zid} / Kind {kid} fehlt (Konstante c_{name.lower()} = %). Bitte eintragen: select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in ({', '.join(str(z) for z, *_ in ANFANG['ziele'])}) order by id;', c_{name.lower()}; end if;"""
                      for zid, kid, _, name in ANFANG['ziele'])
    s = f"""-- ZD-S3 „Zieldatum mit festem Grundtempo“ ({titel}).
-- >>> ZUERST: die zwei Konstanten c_bedingungen_md5_ziel_1/_2 (erste Zeilen nach „declare“) müssen die Fingerabdrücke der belegten Ziele tragen
--     (select id, lernender_id, md5(bedingungen::text) from schule.ziel where id in (1, 2) order by id;). Mit Platzhalter bricht das Paket sofort ab.
-- >>> REIHENFOLGE: App 0.99.3 zuerst live, dann ZD-S3. Die ausgelieferte 0.99.2 zeigt nach ZD-S3 das Grundtempo-Prognosedatum und liest daneben das
--     gemessene Tempo als „zurzeit“; erst 0.99.3 unterscheidet über prognose_art = 'grundtempo'.
-- Erzeugt von tools/tests/zd_s3_einspielen.py – nicht von Hand ändern. Test: tools/tests/zd_s3_test.py. Schnittstelle: inhalte/plan/zd-s3-schnittstelle.md.
-- Voraussetzung: ZD-S2 (20261215_zd_s2_start_tag.sql) eingespielt. WAS:
--   schule.ziel: neue Spalten grund_tempo (numeric, Etappen je Lerntag), grund_offen (int), grund_lerntage (numeric), grund_tag (date) – einmal bestimmt beim Setzen
--     (neues Ziel, neu_zaehlen, anderes Zieldatum, andere Bedingungen, andere Lerntage je Woche). Vorhandene Ziele: belegte Anfangsdaten, gebunden an
--     Ziel-ID/Kind-ID 1/1 und 2/2 und an den Fingerabdruck ihrer Bedingungen; sonst Abbruch.
--   {ZRA}: Hauptfelder (prognose_datum, tage_abstand, lage, grund, tempo) aus dem Grundtempo: noch nötige Lerntage = offen ÷ Grundtempo,
--     Prognose = der entsprechende Tag ohne Pause ab heute; keine Anlaufzeit. Neu: prognose_art 'grundtempo', grundtempo, lerntage_noetig, prognosen.grundtempo (mit tempo_seit_start);
--     tempo bleibt das gemessene Tempo (wie bisher). Zieldatum vorbei und nicht erreicht: immer hinterher (zieldatum_vorbei), auch ohne Grundtempo/Datum.
--   {ZS}: Grundtempo bestimmen und speichern (Antwort: grund_neu).  {ZV}: dieselbe Regel, schreibt nichts.  {ZL}: Verlauf mit Grundtempo.
-- Geändert (prosrc-md5 alt -> neu; neu -> nichts; sonst Abbruch):
""" + '\n'.join(f"--   {f}  {st[f][0]} -> {st[f][1]}" for f in GEAENDERT) + f"""
-- Kein DROP, kein DELETE, keine Änderung an tempo_art (Prüfregel bleibt). Eine do-Anweisung = eine Transaktion; lock_timeout 3 s, statement_timeout 120 s.
do $zd3$
declare
{konst}
{dekl}
  fehler text[] := '{{}}'; z_f text[] := '{{}}'; z_sp text; d text; r record; n_neu int; n_alt int; n_z int := 0; n_nach int := 0; v_a jsonb; v_l bigint; v_kurz text := '';
  v_vorher jsonb; v_nachher jsonb; v_zeit timestamptz; v_off int; v_fr int;
begin
{pruef}
  perform set_config('lock_timeout', '3s', true), set_config('statement_timeout', '120s', true);
  if to_regclass('schule.ziel') is null or to_regclass('schule.ziel_cache') is null then fehler := fehler || text 'ZD-S1 fehlt (schule.ziel / ziel_cache)'; end if;
  if not exists (select 1 from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name = 'start_tag') then
    fehler := fehler || text 'ZD-S2 fehlt (schule.ziel.start_tag)'; end if;
{zust}
  z_sp := case (select count(*) from information_schema.columns c where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in ({spalten}))
            when 0 then 'alt' when {len(SPALTEN)} then 'neu' else 'sonst' end;
  if z_sp = 'sonst' then fehler := fehler || text 'Spalten grund_* nur teilweise vorhanden'; end if;
  if cardinality(fehler) = 0 then
    n_neu := (select count(*) from unnest(z_f || z_sp) x where x = 'neu');
    n_alt := (select count(*) from unnest(z_f || z_sp) x where x = 'alt');
    if n_neu > 0 and n_alt > 0 then fehler := fehler || format('Zwischenzustand: Funktionen %s, Spalten %s', array_to_string(z_f, ','), z_sp); end if;
  end if;
  if cardinality(fehler) > 0 then raise exception 'ZD-S3 ABBRUCH – nichts geändert: %', array_to_string(fehler, '; '); end if;

  v_vorher := {ZUSAMMENFASSUNG};
  if n_alt > 0 then
    execute 'alter table schule.ziel add column grund_tempo numeric, add column grund_offen integer, add column grund_lerntage numeric, add column grund_tag date';
    execute $zdx$comment on column schule.ziel.grund_tempo is 'ZD-S3: festes Grundtempo (Etappen je Lerntag) = grund_offen ÷ grund_lerntage; null = nicht bestimmbar'$zdx$;
    execute $zdx$comment on column schule.ziel.grund_offen is 'ZD-S3: offene Etappen am Tag der Bestimmung (grund_tag)'$zdx$;
    execute $zdx$comment on column schule.ziel.grund_lerntage is 'ZD-S3: Lerntage von grund_tag bis zum Zieldatum (Tage ohne Pause × n/7) am Tag der Bestimmung'$zdx$;
    execute $zdx$comment on column schule.ziel.grund_tag is 'ZD-S3: Tag, an dem das Grundtempo bestimmt wurde (Zone des Kindes); null = noch nicht bestimmt'$zdx$;
{ersetzen}
  end if;
  if {nachher} then
    raise exception 'ZD-S3 ABBRUCH – nichts geändert: Änderung nicht vollständig angekommen'; end if;
  if n_alt > 0 then
{NACHTRAGEN}
    for r in select z.lernender_id from schule.ziel z where z.status <> 'abgeloest' order by z.lernender_id loop
      perform schule.ziel_pflegen(r.lernender_id);
    end loop;
  end if;
  v_nachher := {ZUSAMMENFASSUNG};
{SELBST}"""
    if probe:
        s += PROBE_TEST
        s += ("  raise exception 'ZD-S3 PROBELAUF bestanden – Änderung %, % Ziele geprüft;%  ALLES zurückgerollt (nichts eingespielt)', "
              "case when n_alt = 0 then 'war schon eingespielt' else 'angewandt' end, n_z, left(v_kurz, 520);\n")
    else:
        s += ("  if n_alt = 0 then raise notice 'ZD-S3 schon eingespielt, nichts geändert (% Ziele geprüft)', n_z;\n"
              "  else raise notice 'ZD-S3 eingespielt – Grundtempo bei % Zielen nachgetragen, % Ziele geprüft;%', n_nach, n_z, v_kurz; end if;\n")
    s += 'end $zd3$;\n'
    return s


MD5_LESEN = """-- ZD-S3: Stand live gegenlesen (reine SELECT-Abfrage, ändert nichts). Erzeugt von tools/tests/zd_s3_einspielen.py.
-- Vor dem Einspielen erwartet (ZD-S2): siehe Kopf von zd_s3_einspielen.sql („alt“); grund_*: keine Zeile.
select 'funktion' as art, p.oid::regprocedure::text as name, md5(p.prosrc) as md5
  from pg_proc p
 where p.oid in (""" + ', '.join(f"to_regprocedure({sq(f)})" for f in GEAENDERT) + """)
union all
select 'spalte', c.column_name, c.data_type from information_schema.columns c
 where c.table_schema = 'schule' and c.table_name = 'ziel' and c.column_name in (""" + ', '.join(sq(s) for s in SPALTEN) + """)
union all
select 'ziel', z.lernender_id::text, concat_ws(' ', z.start_tag, z.zieldatum, z.lerntage_woche, z.tempo_art) from schule.ziel z where z.status <> 'abgeloest'
 order by 1, 2;
"""


def dateien():
    e = paket(False)
    return {MIGRATION: e, AUS / 'zd_s3_einspielen.sql': e, AUS / 'zd_s3_probe.sql': paket(True), AUS / 'zd_s3_md5_lesen.sql': MD5_LESEN}


def main():
    if '--variante' in sys.argv:   # nur für Tests: Einspiel- und Probedatei mit anderen Fingerabdrücken in ein (temporäres) Verzeichnis, nie nach aus/ oder migrations/
        i = sys.argv.index('--variante')
        m1, m2, ziel = sys.argv[i + 1], sys.argv[i + 2], Path(sys.argv[i + 3]).resolve()
        assert ziel not in (AUS.resolve(), MIG.resolve()), 'Varianten nicht in die ausgelieferten Verzeichnisse schreiben'
        ziel.mkdir(parents=True, exist_ok=True)
        (ziel / 'zd_s3_einspielen.sql').write_text(paket(False, (m1, m2)), encoding='utf-8')
        (ziel / 'zd_s3_probe.sql').write_text(paket(True, (m1, m2)), encoding='utf-8')
        print(f'Variante in {ziel}')
        return 0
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
