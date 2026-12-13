import difflib
def abstand(alt,neu):
    a=alt.lower().split(); b=neu.lower().split()
    return round(100*difflib.SequenceMatcher(None,a,b,autojunk=False).ratio())
