-- STUFE3-REGEL-C: Stand von schule.einheit_lesen_intern(bigint, bigint) (Feld uebungen) und der Regel lesen – REINE SELECT-Abfrage, ändert nichts. Ein JSON.
-- Erzeugt von tools/tests/stufe3_regel_einspielen.py. md5 vor dem Einspielen -> EL_LIVE_MD5 im Erzeuger (harte Bindung). secdef/aufrufer: läuft die
-- Hilfsfunktion (revoke from public) im Recht des Eigentümers?
select jsonb_build_object(
  'einheit_lesen_intern', (select jsonb_build_object('md5', md5(p.prosrc), 'stelle_alt', ((length(p.prosrc) - length(replace(p.prosrc, '''uebungen'', v_ueb,', ''))) / 18), 'stelle_neu', ((length(p.prosrc) - length(replace(p.prosrc, '''uebungen'', schule.stufe3_uebungen_markieren(v_ueb),', ''))) / 52),
                                                     'secdef', p.prosecdef, 'eigentuemer', pg_get_userbyid(p.proowner), 'volatil', p.provolatile)
                             from pg_proc p where p.oid = to_regprocedure('schule.einheit_lesen_intern(bigint, bigint)')),
  'api_einheit_lesen', (select coalesce(jsonb_agg(jsonb_build_object('signatur', p.oid::regprocedure::text, 'secdef', p.prosecdef,
                                                                     'eigentuemer', pg_get_userbyid(p.proowner), 'ruft_intern', position('einheit_lesen_intern' in p.prosrc) > 0)), '[]')
                          from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'api' and p.proname = 'schule_einheit_lesen'),
  'karte_buchen', (select jsonb_build_object('md5', md5(p.prosrc), 'secdef', p.prosecdef, 'eigentuemer', pg_get_userbyid(p.proowner))
                     from pg_proc p where p.oid = to_regprocedure('schule.karte_buchen(bigint, bigint, boolean, smallint, timestamp with time zone)')),
  'eingespielt', jsonb_build_object('tabelle', to_regclass('schule.aufgabe_nicht_schwer') is not null, 'funktion', to_regprocedure('schule.aufgabe_schwer_zaehlt(schule.aufgabe)') is not null,
                                    'markieren', to_regprocedure('schule.stufe3_uebungen_markieren(jsonb)') is not null,
                                    'regel', (select r.wert from schule.regel r where r.schluessel = 'stufe3_nicht_schwer_an')))::text einheit_lesen;
