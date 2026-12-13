# Feinarbeit 6: fuer_gpt-Prüfdateien neu erzeugen (python3 -I)
import json,shutil,sys
B='/home/claude/latein'
def gen(d):
    o=["Adeamus Band 3, Lernwortschatz Lektionen 51-68 (S.112-132), Fassung v1. Format: Lektion.Position | Latein | Deutsch. ' // ' trennt Wendungen unter dem Stichwort.",""]
    f=lambda s:s.replace('\n',' // ')
    for l in d['lektionen']:
        o.append(f"## Lektion {l['nr']} (S.{l['seite']})")
        for w in l['woerter']: o.append(f"{l['nr']}.{w['pos']} | {f(w['latein'])} | {f(w['deutsch'])}")
    return '\n'.join(o)+'\n'
if __name__=='__main__':
    # Prüfung des Erzeugers an der Vorversion
    alt=json.load(open(B+'/band3/wortschatz/band3_wortschatz_v1.json.vor_feinarbeit6'))
    assert gen(alt)==open(B+'/fuer_gpt/band3_wortschatz_v1_pruefdatei.txt.vor_feinarbeit6',encoding='utf-8').read(),'Erzeuger reproduziert Vorversion nicht'
    neu=json.load(open(B+'/band3/wortschatz/band3_wortschatz_v1.json'))
    open(B+'/fuer_gpt/band3_wortschatz_v1_pruefdatei.txt','w',encoding='utf-8').write(gen(neu))
    shutil.copyfile(B+'/band3/grammatik/band3_grammatik_L60-68_A.json',B+'/fuer_gpt/band3_grammatik_L60-68_A.json')
    print('ok')
