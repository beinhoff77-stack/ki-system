import json, re, unicodedata
L=json.load(open('/home/claude/latein/bestand/lemmata.json'))['lemmata']
E={e['lemma_id']:e for e in json.load(open('/home/claude/latein/plan/englisch_v2.json'))['lemmata']}
W={e['lemma_id']:e for e in json.load(open('/home/claude/latein/plan/wichtigkeit_woerter_v2.json'))['lemmata']}
def norm(s):
    s=unicodedata.normalize('NFD',s)
    s=''.join(c for c in s if not unicodedata.combining(c))
    return s.lower()
def first(s):
    return re.split(r'[/,(]',s)[0].strip()
G=[norm(first(l['grundform'])) for l in L]
LEKT=[(l['erste_einfuehrung']['band'],l['erste_einfuehrung']['lektion']) for l in L]
def lek(i):
    b,k=LEKT[i]; return f"{b}.{k}"
