import json,math
S=json.load(open('/home/claude/ergebnisse/feinarbeit9/_stichprobe_roh.json'))
F={ # id: (schwere, vorschlag, grund)
'L-terra':('klar','land; earth','DE "das Land; die Erde": "earth" fehlt'),
'L-lumen':('klar','light; eye','DE nennt auch "das Auge" (Augenlicht, Auge): "eye" fehlt'),
'L-aequus':('klar','equal, level; fair, just','DE "gleich, gerecht": "fair/just" fehlt'),
'L-praemium':('klar','reward, prize','"bounty" ist unüblich (Kopfgeld/Prämie); DE nennt "Preis" im Sinn von Siegespreis: "prize" fehlt'),
'L-auctoritas':('klar','authority, influence','"clout" ist umgangssprachlich, nicht schulüblich; Reihenfolge nach DE (Ansehen, Einfluss)'),
'L-noscere':('leicht','to get to know, recognize; (perf.) to know','DE "erkennen" fehlt'),
'L-temptare':('leicht','to try; to attack; to test, touch','DE "angreifen; betasten" fehlt im EN; "test" ersetzt sie nur halb'),
'L-discedere':('leicht','to part, go apart; to go away, depart','DE "auseinandergehen" fehlt'),
'L-afferre':('leicht','to bring to, carry to; to report','DE "melden" fehlt'),
'L-prohibere':('leicht','to keep away, hinder, prevent','DE "hindern, verhindern": "prevent/hinder" fehlt, "restrain" trifft nur teilweise'),
'L-beatus':('formal','happy, blessed','vier Entsprechungen (Regel: höchstens drei); "prosperous, fortunate" gehören nicht zu DE "glücklich"'),
}
out=[]
for x in S:
    f=F.get(x['lemma_id'])
    out.append({**x,'urteil':'fehler' if f and f[0] in('klar','leicht') else ('formal' if f else 'ok'),
      'schwere':f[0] if f else None,'vorschlag':f[1] if f else None,'begruendung':f[2] if f else None,
      'online_geprueft':False})
k=sum(1 for o in out if o['schwere']=='klar'); l=sum(1 for o in out if o['schwere']=='leicht'); fo=sum(1 for o in out if o['schwere']=='formal')
def wil(k,n,z=1.96):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return round(c-h,3),round(c+h,3)
meta={'seed':1212,'grundgesamtheit_nicht_strittig':1171,'stichprobe':60,'klare_fehler':k,'leichte_maengel':l,'formal':fo,
 'quote_klar':round(k/60,3),'quote_klar_plus_leicht':round((k+l)/60,3),'konfidenz95_klar':wil(k,60),'konfidenz95_klar_plus_leicht':wil(k+l,60),
 'art_der_fehler':'Fast alle Fälle sind Unvollständigkeit: eine zweite DE-Bedeutung fehlt im Englischen (terra, lumen, aequus, praemium, noscere, temptare, discedere, afferre). Keine einzige sachlich falsche Hauptbedeutung.',
 'hinweis':'Prüfung nach eigener Wörterbuchkenntnis (Lewis & Short/Wiktionary), NICHT online: Wörterbuch-Hosts waren gesperrt, Websuche nur für Teil 1a (5 Fälle). Daher Fehlerquote eher untere Schätzung bei Nuancen.',
 'zusatz_skript':'gruppen_check.py: 289 von 1272 Lemmata haben im EN weniger Semikolon-Gruppen als im DE (grobe Heuristik, viele harmlos); Beispiele für echte Lücken: fortuna (fate; luck), magnus (important), rogare (request), sed (sondern), fabula (play).'}
json.dump({'meta':meta,'eintraege':out},open('/home/claude/ergebnisse/feinarbeit9/englisch_stichprobe.json','w'),ensure_ascii=False,indent=1)
print(meta)
