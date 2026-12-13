import os,re,json,sys
exec(open('pruefung_latein.py').read().split("funde=[]")[0])
def maxrun(s):
    run=best=0
    for t in tok(s):
        if latein(t): run+=1; best=max(best,run)
        else: run=0
    return best
res=[]
for dn in ['work_lt1a','work_lt1b','work_lt2a','work_lt2b','work_lt3a','work_lt3b']:
    for root,ds,fs in os.walk('/home/claude/'+dn):
        for f in fs:
            p=os.path.join(root,f)
            try: s=open(p,encoding='utf-8',errors='replace').read()
            except Exception as e: s=''
            # längster Lauf zeilenweise (JSON/py-Zeilen)
            mr=max([maxrun(l) for l in s.split('\n')]+[0])
            res.append((p,os.path.getsize(p),mr))
for r in sorted(res): print(r[2],r[1],r[0])
