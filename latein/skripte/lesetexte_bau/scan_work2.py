import os,re,unicodedata
FW={'et','in','est','non','ad','cum','ut','quod','sed','nam','enim','autem','sunt','erat','neque','atque','ab','ex','quae','qui','quam','eum','eam','se','sibi','nos','vos','hic','haec','tum','iam','igitur','tamen','nec','si','ne','quo','sic','esse'}
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
out=[]
for dn in ['work_lt1a','work_lt1b','work_lt2a','work_lt2b','work_lt3a','work_lt3b']:
    for root,ds,fs in os.walk('/home/claude/'+dn):
        for f in sorted(fs):
            p=os.path.join(root,f); lines=open(p,encoding='utf-8',errors='replace').read().split('\n')
            cnt=0;ex=''
            for l in lines:
                ts=re.findall(r'[a-z]+',n(l))
                if len(ts)>=6 and sum(t in FW for t in ts)>=3 and sum(t in {'der','die','das','und','ist','nicht','mit','von','den','dem','ein','eine','wird','im','zu','auf','als','für','bei'} for t in ts)<2:
                    cnt+=1; ex=ex or l[:90]
            out.append((cnt,p,ex))
for c,p,e in out:
    if c: print(c,p.replace('/home/claude/',''),'|',e)
