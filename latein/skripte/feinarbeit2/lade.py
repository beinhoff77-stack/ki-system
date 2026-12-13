import json,unicodedata,re
W=json.load(open('/home/claude/skripte/feinarbeit2/eingang/woerter.json'))
G=json.load(open('/home/claude/skripte/feinarbeit2/eingang/stichwort_gruppen.json'))
def strip(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return s.lower()
