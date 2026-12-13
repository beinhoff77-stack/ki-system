import difflib
def abstand(alt,neu):
    a=alt.lower().split(); b=neu.lower().split()
    return round(100*difflib.SequenceMatcher(None,a,b,autojunk=False).ratio())
def klasse(w): return 'nah' if w>=55 else ('mittel' if w>=40 else 'eigenstaendig')
