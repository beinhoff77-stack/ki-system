"""Kanonische Textform wie Postgres jsonb::text (für Fingerabdrücke ohne Datenbankzugriff)."""
import json
from decimal import Decimal
import hashlib


def laden(text):
    return json.loads(text, parse_float=Decimal, parse_int=int)


def _s(x):
    out = ['"']
    for ch in x:
        o = ord(ch)
        if ch == '"': out.append('\\"')
        elif ch == '\\': out.append('\\\\')
        elif ch == '\b': out.append('\\b')
        elif ch == '\f': out.append('\\f')
        elif ch == '\n': out.append('\\n')
        elif ch == '\r': out.append('\\r')
        elif ch == '\t': out.append('\\t')
        elif o < 0x20: out.append('\\u%04x' % o)
        else: out.append(ch)
    out.append('"')
    return ''.join(out)


def text(v):
    """jsonb::text: Schlüssel nach (Länge, Bytes), ': ' und ', ' als Trenner."""
    if v is None: return 'null'
    if v is True: return 'true'
    if v is False: return 'false'
    if isinstance(v, str): return _s(v)
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, int): return str(v)
    if isinstance(v, (float, Decimal)):
        d = Decimal(str(v)) if isinstance(v, float) else v
        return format(d, 'f')
    if isinstance(v, list): return '[' + ', '.join(text(x) for x in v) + ']'
    if isinstance(v, dict):
        ks = sorted(v, key=lambda k: (len(k.encode()), k.encode()))
        return '{' + ', '.join(_s(k) + ': ' + text(v[k]) for k in ks) + '}'
    raise TypeError(type(v))


def md5(s):
    return hashlib.md5(s.encode('utf-8')).hexdigest()
