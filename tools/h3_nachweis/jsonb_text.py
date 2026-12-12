import json
def jstr(s):
    o='"'
    for ch in s:
        if ch=='"': o+='\\"'
        elif ch=='\\': o+='\\\\'
        elif ch=='\n': o+='\\n'
        elif ch=='\r': o+='\\r'
        elif ch=='\t': o+='\\t'
        elif ch=='\b': o+='\\b'
        elif ch=='\f': o+='\\f'
        elif ord(ch)<0x20: o+='\\u%04x'%ord(ch)
        else: o+=ch
    return o+'"'
def jb(v):
    if v is None: return 'null'
    if v is True: return 'true'
    if v is False: return 'false'
    if isinstance(v,(int,)): return str(v)
    if isinstance(v,float):
        r=repr(v); 
        return r[:-2] if r.endswith('.0') and False else r
    if isinstance(v,str): return jstr(v)
    if isinstance(v,list): return '['+', '.join(jb(x) for x in v)+']'
    if isinstance(v,dict):
        ks=sorted(v.keys(), key=lambda k:(len(k.encode()),k.encode()))
        return '{'+', '.join(jstr(k)+': '+jb(v[k]) for k in ks)+'}'
    raise TypeError(v)
