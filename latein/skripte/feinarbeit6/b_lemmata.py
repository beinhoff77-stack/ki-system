# Feinarbeit 6: lemmata.json - nur Felder, die den Buchwortlaut kopieren (python3 -I). Sicherung: lemmata.json.vor_feinarbeit6
import json
P='/home/claude/latein/bestand/lemmata.json'
s=open(P,encoding='utf-8').read(); L=json.loads(s); assert json.dumps(L,ensure_ascii=False,indent=1)==s
LOG=[]
def log(wid,feld,alt,neu,beleg): LOG.append(dict(datei='bestand/lemmata.json',stelle=wid,feld=feld,alt=alt,neu=neu,beleg=beleg))
lem={l['lemma_id']:l for l in L['lemmata']}
R6='Runde 6 Band 3'
def lat(lid,wid,alt,neu,zeile,grund=True):
    l=lem[lid]
    if grund:
        gneu=neu.split(',')[0]; assert l['grundform']==alt.split(',')[0]
        log(f'{lid} ({wid})','grundform',l['grundform'],gneu,f'{R6}, Zeile {zeile}'); l['grundform']=gneu
    a=[x for x in l['auftreten'] if x['wort_id']==wid]; assert len(a)==1 and a[0]['buch_latein']==alt
    a[0]['buch_latein']=neu; log(f'{lid} ({wid})','auftreten[].buch_latein',alt,neu,f'{R6}, Zeile {zeile}')
    assert l['stammformen_voll']['angabe']==alt
    l['stammformen_voll']['angabe']=neu; log(f'{lid} ({wid})','stammformen_voll.angabe',alt,neu,f'{R6}, Zeile {zeile}')
lat('L-fiducia','W-B3-L55-13','fidūcia, -ae f','fīdūcia, -ae f','T1-1')
lat('L-ignominia','W-B3-L59-18','ignōminia, -ae f','īgnōminia, -ae f','T2-2')
lat('L-consentire','W-B3-L68-19','cōnsentīre, cōnsentiō, cōnsēnsī, cōnsēnsum','cōnsentīre, cōnsēntiō, cōnsēnsī, cōnsēnsum','T1-3',grund=False)
DE={'W-B3-L52-18':('das Kleid steht mir','T4-1'),'W-B3-L52-19':('Für einen Senator schickt es sich, die Toga zu tragen.','T4-2'),
    'W-B3-L54-13':('stolz auf den Sieg/hochmütig wegen des Siegs','T4-3'),'W-B3-L57-26':('die untergehende Sonne, der Sonnenuntergang; der Westen','T4-4'),
    'W-B3-L58-15':('ich halte mich in Italien auf/befinde mich in Italien','T4-5'),'W-B3-L58-16':('ich beschäftige mich mit den Künsten','T4-6'),
    'W-B3-L58-27':('Ich verwende Mühe auf die Götterverehrung.','T4-7'),'W-B3-L58-28':('Ich verbringe Zeit bei der Götterverehrung.','T4-8'),
    'W-B3-L66-21':('der/die/das ja','T4-9')}
nl={x['wort_id']:x for x in L['nicht_lemmatisiert']}
for wid,(de,z) in DE.items():
    x=nl[wid]; assert x['buch_deutsch']==''; x['buch_deutsch']=de; log(wid,'nicht_lemmatisiert[].buch_deutsch','',de,f'{R6}, Zeile {z}')
open(P,'w',encoding='utf-8').write(json.dumps(L,ensure_ascii=False,indent=1))
json.dump(LOG,open('/home/claude/skripte/feinarbeit6/b_lemmata_log.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(len(LOG))
