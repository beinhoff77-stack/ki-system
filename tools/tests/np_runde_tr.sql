-- Nachbau: Trigger genau wie live (pg_trigger der Live-Datenbank, 9.12.2026), ohne die Attrappen-Trigger (versuch_dauer, versuch_fehlbild, karte_expedition_angebot, karte_zusatz_abschluss).
create trigger versuch_hilfe_merken before insert on schule.versuch for each row execute function schule.versuch_hilfe_merken();
create trigger cockpit_versuch_erstwert after insert on schule.versuch for each row execute function schule.cockpit_versuch_erstwert();
create trigger versuch_karte after insert on schule.versuch for each row execute function schule.versuch_karte();
create trigger versuch_lerntag after insert on schule.versuch for each row execute function schule.lerntag_aus_versuch();
create trigger versuch_misch_verfall after insert on schule.versuch for each row execute function schule.versuch_misch_verfall();
create trigger versuch_sterne after insert on schule.versuch for each row execute function schule.sterne_aus_versuch();
create trigger sterne_aufruf_zaehlen after insert on schule.sterne for each row execute function schule.sterne_aufruf_zaehlen();
create trigger karte_wdh_ereignis before update on schule.karte_stand for each row execute function schule.karte_wdh_ereignis();
create trigger karte_wdh_zaehler before update on schule.karte_stand for each row execute function schule.karte_wdh_zaehler();
create trigger versuch_test_wdh after insert on schule.versuch for each row when (new.testsitzung_id is not null) execute function schule.versuch_test_wdh();
