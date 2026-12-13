import importlib.util as u
sp=u.spec_from_file_location("sitzungsplan","/home/claude/skripte/lernweg/sitzungsplan.py");P=u.module_from_spec(sp);sp.loader.exec_module(P)
o=P.mc(5,1)
z=['| Tag | Wo | Neue Sitzung | neu: Wörter | neu: Ziele | neu: Satz-Geg. | fällig: Wörter | fällig: Ziele + Satz | fällig gesamt (Mittel / 90 %) | Aufgaben bei Bündelung 2 | gekonnt (Gegenstände) |','|---|---|---|---|---|---|---|---|---|---|---|']
mis={18:' + Mischrunde 1 (6)',22:' + Mischrunde 2 (6)'}
for d in range(1,29):
    r=o[d];wo=['Mo','Di','Mi','Do','Fr','Sa','So'][(d-1)%7]
    if not r['lern']:
        z.append('| %d | %s | frei | 0 | 0 | 0 | 0 | 0 | 0 | 0 | %.0f |'%(d,wo,r['gek'])); continue
    s=', '.join(x.split(' ')[0] for x in r['sess']) or '(nur Wiederholung)'
    z.append('| %d | %s | %s%s | %d | %d | %d | %.1f | %.1f | %.1f / %d | %.1f | %.0f |'%(d,wo,s,mis.get(d,''),r['neu']['wort'],r['neu']['ziel'],r['neu']['satz'],r['dw'],r['dz']+r['ds'],r['due'],r['p90'],r['due']/2,r['gek']))
open('/home/claude/skripte/lernweg/out/plan_basis_kompakt.md','w').write('\n'.join(z))
print('\n'.join(z))
import statistics
lt=[o[d]['due'] for d in o if o[d]['lern'] and o[d]['due']>0]
print('Median',statistics.median(lt),'max',max(lt))
