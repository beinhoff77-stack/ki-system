function pruefen(bestand, stufen, englisch, entwurf) {
  function index(daten) {
    const m = new Map(daten.lemmata.map(x => [x.lemma_id, x]));
    if (m.size !== daten.lemmata.length || !m.size || m.has(undefined)) throw Error('Kennungen prüfen');
    return m;
  }
  const b = index(bestand), w = index(stufen), e = index(englisch);
  if (b.size !== w.size || b.size !== e.size) throw Error('Umfang weicht ab');
  const vorschlaege = entwurf.vorschlaege;
  if (!vorschlaege || Object.keys(vorschlaege).length !== b.size) throw Error('Umfang Merkhilfen');
  for(const [id,t] of Object.entries(vorschlaege)) {
    if (!b.has(id) || !(t===null || (typeof t==='string' && t.trim().length>=8 && !/[\n\r\uFFFD]/.test(t)))) throw Error('Merkhilfe prüfen '+id);
  }
  const bezug = new Map(entwurf.lernpaare.map(([basis,wort]) => [wort,basis]));
  if (bezug.size !== entwurf.lernpaare.length) throw Error('Doppelter Bezug');
  for (const [id,x] of w) {
    const v = x.komposita_regel?.grundverb;
    if (v && bezug.has(id)) throw Error('Bezug schon vorhanden '+id);
    if (v) bezug.set(id,v);
    if (!b.has(id) || !e.get(id)?.englisch_v3 || ![1,2,3].includes(x.stufe_v2)) throw Error(id);
  }
  for(const id of [...bezug.keys(), ...bezug.values(), ...Object.keys(entwurf.merkhilfen)]) {
    if (!b.has(id)) throw Error('Unbekannt '+id);
  }
  return [...w.values()].map(x => {
    const id = x.lemma_id, gesehen = new Set();
    let gruppe = id;
    while (bezug.has(gruppe)) {
      if (gesehen.has(gruppe)) throw Error('Kreis '+gruppe);
      gesehen.add(gruppe); gruppe = bezug.get(gruppe);
    }
    const basis = bezug.get(id), l = x.lektion;
    const zeit = !basis ? null : w.get(basis).lektion < l ? 'früher' : w.get(basis).lektion === l ? 'gleiche Lektion' : 'später';
    return {id,lektion:l,stufe:x.stufe_v2,stufe_alternativ:x.stufe_v2_mit_komposita,englisch:e.get(id).englisch_v3,
      bisherige_bruecke:e.get(id).bruecke_en,erster_entwurf:entwurf.merkhilfen[id]||null,merkhilfe_entwurf:vorschlaege[id],freigegeben:false,
      bezug:basis||null, bezug_zeit:zeit,gruppe:gesehen.size||[...bezug.values()].includes(id)?gruppe:null,
      quelle:x.komposita_regel?.grundverb?'Komposita V2':basis?'Lernpaar':'offen'};
  });
}

const zeilen = pruefen(require('../../bestand/lemmata.json'),require('../wichtigkeit_woerter_v2.json'),require('../englisch_v3.json'),require('./entwurf.json'));
console.log(JSON.stringify(zeilen,null,2));
