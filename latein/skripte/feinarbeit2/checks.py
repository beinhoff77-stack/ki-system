import json,collections,hashlib,re
B='/home/claude/skripte/feinarbeit2/eingang/'
W=json.load(open(B+'woerter.json')); D={x['id']:x for x in W}; ORD={x['id']:i for i,x in enumerate(W)}
J=json.load(open('/home/claude/latein/bestand/lemmata.json'))
L=J['lemmata'];N=J['nicht_lemmatisiert']
ok=True
def chk(c,m):
    global ok
    print(('OK   ' if c else 'FAIL ')+m)
    if not c: ok=False
lw={x['id'] for x in W if x['art'] in('lernwort','kasten_stammform')}
cnt=collections.Counter(a['wort_id'] for l in L for a in l['auftreten'])
chk(set(cnt)==lw and all(v==1 for v in cnt.values()),f'jede lernwort/kasten-ID in genau einem Lemma ({len(cnt)} von {len(lw)})')
nl=collections.Counter(n['wort_id'] for n in N)
chk(all(v==1 for v in nl.values()) and set(nl)==set(D)-lw,f'nicht_lemmatisiert = Rest, je einmal ({len(nl)})')
alle=collections.Counter(list(cnt)+list(nl))
chk(set(alle)==set(D) and all(v==1 for v in alle.values()) and len(alle)==1753,f'alle 1753 IDs genau einmal ({len(alle)})')
chk(not (set(cnt)&set(nl)),'keine Ueberschneidung Lemma/nicht_lemmatisiert')
# Reihenfolge
chk(all([ORD[a['wort_id']] for a in l['auftreten']]==sorted(ORD[a['wort_id']] for a in l['auftreten']) for l in L),'auftreten in Buchreihenfolge je Lemma')
firsts=[ORD[l['auftreten'][0]['wort_id']] for l in L]
chk(firsts==sorted(firsts),'Lemmata nach erster Einfuehrung sortiert')
chk(all(l['erste_einfuehrung']['wort_id']==l['auftreten'][0]['wort_id'] and l['erste_einfuehrung']['band']==l['auftreten'][0]['band'] and l['erste_einfuehrung']['lektion']==l['auftreten'][0]['lektion'] for l in L),'erste_einfuehrung = erstes Auftreten')
chk(len({l['lemma_id'] for l in L})==len(L),'lemma_id eindeutig')
chk(all(re.fullmatch(r'L-[a-z\-]+?(-\d)?',l['lemma_id']) for l in L),'lemma_id nur a-z und -')
OKF={'erstes_auftreten','stammform_perfekt_neu','stammform_ppp_neu','bedeutung_neu','bedeutung_geaendert','formangabe_neu','nur_wiederholung','sonstiges'}
chk(all(set(a['was_neu'])<=OKF and a['was_neu'] for l in L for a in l['auftreten']),'was_neu nur erlaubte Werte, nie leer')
chk(all((a['was_neu']==['erstes_auftreten'])==(i==0) and ('erstes_auftreten' in a['was_neu'])==(i==0) for l in L for i,a in enumerate(l['auftreten'])),'erstes_auftreten nur beim ersten Auftreten, dort allein')
chk(all(a['buch_latein']==D[a['wort_id']]['buch_latein'] and a['buch_deutsch']==D[a['wort_id']]['buch_deutsch'] and a['art']==D[a['wort_id']]['art'] for l in L for a in l['auftreten']),'buch_latein/buch_deutsch/art unveraendert uebernommen')
chk(all({b['deutsch'] for b in l['bedeutungen_gesamt']}=={a['buch_deutsch'] for a in l['auftreten']} for l in L),'bedeutungen_gesamt = exakt alle Buchtexte der Auftreten')
def flat(s): return re.sub(r'\s+',' ',s)
chk(all(len({flat(b['deutsch']) for b in l['bedeutungen_gesamt']})==len(l['bedeutungen_gesamt']) for l in L),'keine doppelten Bedeutungstexte')
wnd={x['id'] for x in W if x['art']=='wendung'}
refs=collections.Counter(w for l in L for w in l['wendungen'])
chk(set(refs)<=wnd,'wendungen-Verweise nur auf art=wendung')
unk={u['wort_id'] for u in J['unklar']}
chk(set(refs)|unk==wnd and not (set(refs)&unk),f'jede Wendung entweder einem Lemma zugeordnet oder unklar ({len(set(refs))}+{len(unk)}={len(wnd)})')
chk(all(n['wort_id'] in wnd or D[n['wort_id']]['art']=='wortangabe_lektuere' for n in N),'nicht_lemmatisiert nur wendung/wortangabe_lektuere')
# erste Einfuehrung nicht Kasten
chk(all(l['auftreten'][0]['art']=='lernwort' for l in L),'jedes Lemma beginnt mit Lernwort')
# Zahlen
Z=J['zahlen']
chk(Z['lemmata_gesamt']==len(L)==sum(Z['lemmata_neu_je_band'].values()),'Zahlen: Lemmata gesamt = Summe Baende')
tab=Z['kumuliert_je_lektion']
chk(len(tab)==68 and tab[-1]['summe_bis_dahin']==len(L) and sum(t['neue_lemmata'] for t in tab)==len(L),'Zahlen: 68 Lektionen, Summe passt')
chk(Z['eintraege_lemmatisiert']+Z['nicht_lemmatisiert']['gesamt']==1753,'Zahlen: 1451+302=1753')
chk(sum(1 for l in L if len(l['auftreten'])>1)==Z['lemmata_mit_mehreren_auftreten'],'Zahlen: mehrfach')
# Lektionen-Konsistenz: einfuehrungs-Lektion pro Band
bc=collections.Counter(l['erste_einfuehrung']['band'] for l in L)
chk({'Band 1':bc[1],'Band 2':bc[2],'Band 3':bc[3]}==Z['lemmata_neu_je_band'],'Zahlen: je Band neu stimmt')
# Eingangskopie vs aktueller Bestand
for f in ('woerter.json','stichwort_gruppen.json'):
    a=hashlib.md5(open(B+f,'rb').read()).hexdigest(); b=hashlib.md5(open('/home/claude/latein/bestand/'+f,'rb').read()).hexdigest()
    print('INFO',f,'Kopie==aktueller Bestand:',a==b)
print('ALLES OK' if ok else 'FEHLER')
