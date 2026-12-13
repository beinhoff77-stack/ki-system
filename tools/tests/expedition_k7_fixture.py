"""ECHTE Zeilen und Spalten der Datenbank für den lokalen Nachbau (nur gelesen mit SELECT am 13.12.; keine Namen, keine Lerndaten von Kindern).
Spalten und Typen: information_schema.columns. Zeilen: schule.expedition (21), schule.aufgabe pool 'expedition' (Ids, Zuordnung, Teil, freigegeben),
schule.thema und schule.einheit (nur die sieben Themen und ihre Einheiten, ohne Inhalt und ohne Personenangaben), schule.regel (Sterne), Sequenzstände.
Funktionen: aus den Migrationen im Repo gezogen; ihr md5 (pg_get_functiondef) wird gegen die echte Datenbank verglichen (REAL_FUNKTION_MD5)."""

SPALTEN = {   # name -> Spaltenliste (Postgres-Typen wie live)
    'lernender': "id int8 not null primary key, anzeigename text not null, stil text not null default 'entdecker', welt text, stammdaten_ref text, aktiv bool not null default true, "
                 "angelegt_am timestamptz not null default now(), klasse int2, ist_test bool not null default false, zeitzone text not null default 'Europe/Berlin', "
                 "schulart text not null default 'gym_by', stufen jsonb not null default '{}', zweig text",
    'thema': "id int8 not null primary key, fach text not null, schluessel text not null unique, block text not null, unterthema text, beschreibung text, reihenfolge int4 not null default 0, "
             "pruefstatus text not null default 'ungeprueft', klasse_fest jsonb, lehrplan_reihenfolge jsonb not null default '{}', lernbereich jsonb, lehrplan jsonb, kurz text, eigenstaendig text, "
             "untertitel text, teil_nr int2, teil_von int2, teil_stamm int8, zusatz text[]",
    'einheit': "id int8 not null primary key, thema_id int8 not null references schule.thema(id), block_id int8, version int4 not null default 1, status text not null default 'entwurf', "
               "schema_version int2 not null default 1, inhalt jsonb not null default '{}', erstellt_von text, geprueft_von text, geprueft_am timestamptz, freigegeben_von text, "
               "freigegeben_am timestamptz, angelegt_am timestamptz not null default now()",
    'expedition': "id int8 generated always as identity primary key, schluessel text not null unique, klasse jsonb not null default '{}', titel text not null, einleitung text not null default '', "
                  "grafik jsonb, voraussetzungen jsonb not null default '[]', autor text, status text not null default 'entwurf' check (status in ('entwurf','geprueft','freigegeben')), "
                  "version int4 not null default 1, angelegt_am timestamptz not null default now(), geaendert_am timestamptz not null default now()",
    'aufgabe': "id int8 generated always as identity primary key, einheit_id int8 not null references schule.einheit(id), thema_id int8 not null, teilfaehigkeit text, art text not null, stufe int2, "
               "variante_gruppe text, antworttyp text not null, frage jsonb not null, antworten jsonb, loesung jsonb not null, tipp text, loesungsweg text, punkte_max numeric not null default 1, "
               "reihenfolge int4 not null default 0, pool text not null, freigegeben bool not null default true, typ text, expedition_id int8 references schule.expedition(id), teil text, form text, zaehlt text",
    'versuch': "id int8 generated always as identity primary key, lernender_id int8 not null references schule.lernender(id), aufgabe_id int8 not null references schule.aufgabe(id), testsitzung_id int8, "
               "client_id text not null, antwort jsonb, richtig bool not null, punkte numeric not null default 0, punkte_max numeric not null default 1, hilfe int2 not null default 0, "
               "versuch_nr int2 not null default 1, am timestamptz not null default now(), anlauf int2, misch bool not null default false, wertung_offen bool, wertung_fest text, fehlbild_nr int2, "
               "fehlbild text, dauer_ms int4, dauer_unterbrochen bool, unique (lernender_id, client_id)",
    'karte_stand': "lernender_id int8 not null references schule.lernender(id), einheit_id int8 not null references schule.einheit(id), lernziel text not null, serie int2 not null default 0, "
                   "richtig int4 not null default 0, falsch int4 not null default 0, sitzt bool not null default false, sitzt_am timestamptz, wdh_stufe int2 not null default 0, faellig_am timestamptz, "
                   "zuletzt timestamptz, wdh_fehler int2 not null default 0, wdh_ab timestamptz, wdh_lerntage int2, schwer_ok bool not null default false, eigene_loesungen int4 not null default 0, "
                   "typen text[] not null default '{}', folge int4 not null default 0, fehler_folge int4 not null default 0, stufe_senkung int2 not null default 0, misch_ok_am timestamptz, "
                   "angewandt_am timestamptz, geoeffnet_am timestamptz, gezaehlt jsonb not null default '{}', gesetzt_am timestamptz, gesetzt_von text, landung_art text, landung jsonb, "
                   "wdh_gesetzt_am timestamptz, wdh_erlass jsonb, wdh_sprung int2 not null default 0, wdh_fragen jsonb not null default '{}', primary key (lernender_id, einheit_id, lernziel)",
    'sterne': "id int8 generated always as identity primary key, lernender_id int8 not null, menge int4 not null, grund text not null, bezug text, am timestamptz not null default now(), "
              "unique (lernender_id, grund, bezug)",
    'expedition_angebot': "lernender_id int8 not null references schule.lernender(id), expedition_id int8 not null references schule.expedition(id), angeboten_am timestamptz not null, "
                          "spaeter_am timestamptz, spaeter_bis date, primary key (lernender_id, expedition_id)",
    'regel': "schluessel text not null primary key, wert jsonb not null, hinweis text",
    'reise_station_expedition': "expedition_id int8 not null references schule.expedition(id), station_id int8 not null",
    'wiederholung': "id int8 generated always as identity primary key, lernender_id int8 not null, aufgabe_id int8 not null references schule.aufgabe(id), ausloeser_versuch_id int8, "
                    "faellig_ab_lerntag int4 not null default 0, erledigt_am timestamptz, nachweis_versuch_id int8",
    'misch_ausgabe': "id int8 generated always as identity primary key, lernender_id int8 not null, aufgabe_id int8 not null references schule.aufgabe(id), ausgegeben_am timestamptz not null default now(), "
                     "eingeloest_am timestamptz, einheit_id int8, lernziel text, verfallen_am timestamptz",
    'rueckmeldung': "id int8 generated always as identity primary key, von text not null, art text not null, text text not null, block_id int8, einheit_id int8, lernziel text, "
                    "aufgabe_id int8 references schule.aufgabe(id), lernender_id int8, status text not null default 'offen', antwort text, am timestamptz not null default now(), bearbeitet_am timestamptz, bezug text",
    'aufgabe_nicht_schwer': "aufgabe_id int8 not null references schule.aufgabe(id), schluessel text not null, grund text, quelle text not null, am timestamptz not null default now()",
    'aufgabe_vtest': "aufgabe_id int8 not null references schule.aufgabe(id), kennung text not null, ersetzt_test int8 references schule.aufgabe(id), schema bool not null default false, am timestamptz not null default now()",
    'aufgabe_regel': "aufgabe_id int8 not null references schule.aufgabe(id) on delete cascade, regel text not null, am timestamptz not null default now()",
    'aufgabe_fehlbild': "aufgabe_id int8 not null references schule.aufgabe(id) on delete cascade, nr int2 not null, art text not null, luecke int2, wert text not null, beschreibung text not null, "
                        "fehlbild text, regel text, am timestamptz not null default now()",
}

# schule.expedition (echt): id, schluessel, klasse-Klasse, version, status, autor
EXPEDITIONEN = [
    (4, '5-aquarium', 5, 2, 'Claude (Expeditionen Klasse 5)'), (5, '5-flug_toronto', 5, 2, 'Claude (Expeditionen Klasse 5)'), (6, '5-kettennachricht', 5, 2, 'Claude (Expeditionen Klasse 5)'),
    (7, '5-oase', 5, 2, 'Claude (Expeditionen Klasse 5)'), (8, '5-pyramide', 5, 2, 'Claude (Expeditionen Klasse 5)'), (9, '5-roemerstrasse', 5, 2, 'Claude (Expeditionen Klasse 5)'),
    (10, '5-schatzsuche', 5, 2, 'Claude (Expeditionen Klasse 5)'), (11, '5-uhrturm', 5, 2, 'Claude (Expeditionen Klasse 5)'), (12, '5-wetterstation', 5, 2, 'Claude (Expeditionen Klasse 5)'),
    (13, '5-zeltplatz', 5, 2, 'Claude (Expeditionen Klasse 5)'), (14, '8-garten', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (15, '8-handytarif', 8, 2, 'Claude (Bau-Auftrag G, Beispiel)'),
    (16, '8-kerzen', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (17, '8-klassenfahrt', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (18, '8-pool', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'),
    (19, '8-radtour', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (20, '8-roller', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (21, '8-saftbar', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'),
    (22, '8-schuelerzeitung', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (23, '8-schulfest', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'), (24, '8-zelt', 8, 2, 'Claude (Auftrag Expeditionen Klasse 8)'),
]
# Teile je Expedition (echt): Ids 37254 ... 37343 fortlaufend, Teile a, b, c ...; Anzahl je Expedition
TEILE_JE = {4: 4, 5: 5, 6: 5, 7: 5, 8: 5, 9: 4, 10: 5, 11: 4, 12: 4, 13: 5, 14: 4, 15: 4, 16: 4, 17: 4, 18: 4, 19: 4, 20: 4, 21: 4, 22: 4, 23: 4, 24: 4}
AUFGABE_ERSTE_ID = 37254
# schule.thema (echt): id, schluessel, teil_stamm (die übrigen Spalten nicht nötig); lehrplan_reihenfolge.gym_by wie live
THEMEN = [(24, 'bruch.prozent', None, 8), (29, 'terme.umformen', 29, 3), (71, 'finanzen.zinsen', None, 9), (94, 'bruch.prozent_grundwert', None, 7),
          (98, 'geometrie.winkelsaetze', None, 5), (99, 'messen.flaechen_vielecke', None, 4), (277, 'terme.umformen_teil2', 29, 3)]
# schule.einheit (echt, ohne Inhalt): id, thema_id, status, version
EINHEITEN = [(2, 71, 'freigegeben', 1), (3, 29, 'freigegeben', 1), (11, 24, 'freigegeben', 1), (55, 94, 'freigegeben', 1), (92, 98, 'freigegeben', 1), (93, 99, 'freigegeben', 1), (305, 277, 'freigegeben', 1)]
REGELN = [('sterne_expedition_fehlerfrei', 300), ('sterne_expedition_geschafft', 200)]
SEQ = {'expedition': 94, 'aufgabe': 56274}   # last_value (is_called) live am 13.12.

# md5(pg_get_functiondef) der echten Datenbank (SELECT am 13.12.)
REAL_FUNKTION_MD5 = {
    'expedition_angebot_ausloesen': 'ef175bcba2cd2386b8c822cdc0357b8a', 'expedition_angebot_json': '93041e19dc0ec4fe5d752ef1455f6bb1',
    'expedition_angebot_pruefen': '86719b8ee5a1a61b68f612ee5f37def6', 'expedition_buchen': '6390cfdf02ae4c9b5dd2af7840c00733', 'expedition_etappe': 'deb5a146911d7f5ada4ca04b45b0da82',
    'expedition_fehlerfrei': '8adc4b2e710131abee1881a947c29ad3', 'expedition_importieren': 'b0f7bee5497d43a77b6755a2ba2f5a78', 'expedition_sichtbar': '0b18870ac9f50d3fe2e512c5c2ed02db',
    'expedition_spaeter': '6252e52630efff207f1659ceab3de701', 'expedition_stand': '0b708e74ed710d47163a652d6cc2dea7', 'expedition_teil_erledigt': '9d57f698a749c3e0a76ee83ffd408cdb',
    'expedition_voraussetzungen_ok': 'fa925b82cd798e1121d98bde982a39a4', 'expedition_zustand': '9411b5b3b625d1e475fd192a78d9f5b9', 'expeditionen_alle': '1f17bdabb59b887498605322497c4a16',
    'expeditionen_kind': '312e2565e41fb0c4e62075f00fe5b05c', 'thema_familie': '36c9b01d8df72761a8b5f422ed11b409'}
