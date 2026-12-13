import json, re, sys
sys.path.insert(0, '/home/claude/skripte/stammformen_vorschlag')
import tabelle as T
P='/home/claude/latein/plan/formen_erzeugung/'
d=json.load(open(P+'stammformen_luecke.json'))
E=[x for x in d['verben']['einzelfaelle'] if x['status']!='geschlossen']
def norm(s): return re.sub(r'\s+',' ',s).strip()
out=[]
for x in E:
    i=x['lemma_id']; key=i[2:]; inf=x['nennform']; ang=norm(x['angabe_bestand'])
    toks=[t.strip() for t in re.sub(r'\([^)]*\)','',ang).split(',')]
    praes_b=toks[1] if len(toks)>1 else ''
    zw=''
    if key in T.M:
        p,perf,ppp,hint,kl,reg,sich,gr,zw=T.M[key]
    elif key in T.DEP_A:
        p,perf,ppp,hint,kl,reg,sich,gr,zw=('',T.DEP_A[key],'','Deponens: PPP im Perfekt enthalten',T.KA+' (Deponens)','ja','sicher','','')
    elif key in T.I_SONDER:
        p,perf,ppp,hint,kl,reg,sich,gr,zw=T.I_SONDER[key]
    elif key in T.I_REG:
        st=inf[:-3]; p,perf,ppp,hint,kl,reg,sich,gr,zw=('',st+'īvī',st+'ītum','',T.KI,'ja','sicher','','')
        if key in ('nescire',): sich,gr='wahrscheinlich','PPP nescītum selten.'
        if key in ('dormire',): sich,gr='wahrscheinlich','intransitiv: PPP dormītum kaum gebraucht.'
        if key in ('servire','impedire'): pass
    elif key in T.E_ITUM:
        st=inf[:-3]; p,perf,ppp,hint,kl,reg,sich,gr,zw=('',st+'uī',st+'itum','',T.KE,'ja','sicher','','')
        if key=='placere': sich,gr='wahrscheinlich','PPP placitum nur unpersönlich gebraucht.'
        if key=='apparere': sich,gr='wahrscheinlich','PPP appāritum selten.'
        if key=='merere': pass
    elif key in T.E_KEIN:
        st=inf[:-3]; p,perf,ppp,hint,kl,reg,sich,gr,zw=('',st+'uī','','kein PPP'+('; '+T.FUT[key] if key in T.FUT else ''),T.KE,'ja','sicher','','')
        if key=='arcere': sich,gr='wahrscheinlich','Simplex arcēre ohne PPP, nur Komposita (coërcitum) haben eines.'
    elif inf.endswith('āre'):
        st=inf[:-3]; p,perf,ppp,hint,kl,reg,sich,gr,zw=('',st+'āvī',st+'ātum','',T.KA,'ja','sicher','','')
        if key in T.A_INTR: sich,gr='wahrscheinlich',T.INTR
    else:
        raise SystemExit('fehlt: '+i)
    if not p:
        if key in ('cernere',): p='cernō'
        elif praes_b: p=praes_b
        else:
            st=inf[:-3]
            p={'ā':st+'ō','ē':st+'eō','ī':st+'iō'}.get(inf[-3],'?')
    out.append(dict(kennung=i,nennform_bestand=inf,angabe_bestand=ang,
        praesens=p,infinitiv=inf,perfekt=perf,ppp=(ppp if ppp else None),
        ppp_hinweis=hint or None,konjugationsklasse=kl,regelmaessig_nach_muster=reg,
        sicherheit=sich,begruendung=gr or None,zweifel_am_bestand=zw or None,
        herkunft='eigen, ungeprüft'))
json.dump(dict(stand='2026-12-13',rolle='autor',herkunft='eigen, ungeprüft',gesamt=len(out),eintraege=out),
    open(P+'stammformen_vorschlag_autor.json','w'),ensure_ascii=False,indent=1)
print(len(out))
