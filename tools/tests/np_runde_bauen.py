# Erzeugt supabase/migrations/20270111_np_runde.sql, tools/tests/aus/np_runde_{einspielen,probe,ruecknahme}.sql aus np_runde_vorlage.sql / np_runde_rueck.sql.
# Aufruf: python3 -I tools/tests/np_runde_bauen.py   (vom Repo-Wurzelverzeichnis)
import hashlib, re, pathlib
t = pathlib.Path('tools/tests'); vor = (t / 'np_runde_vorlage.sql').read_text(); rue = (t / 'np_runde_rueck.sql').read_text()
md5 = {}
for k, tag in (('h', 'w1'), ('w', 'w2'), ('k', 'w3'), ('n', 'w4'), ('v', 'w5')):
    m = re.search(r'\$%s\$(.*?)\$%s\$' % (tag, tag), vor, re.S); md5[k] = hashlib.md5(m.group(1).encode()).hexdigest()
def fill(s, probe=None):
    for k, v in md5.items(): s = s.replace('@@MD5_%s@@' % k, v)
    return s.replace('@@PROBE@@', probe) if probe else s
pathlib.Path('supabase/migrations/20270111_np_runde.sql').write_text(fill(vor, 'false'))
(t / 'aus/np_runde_einspielen.sql').write_text(fill(vor, 'false'))
(t / 'aus/np_runde_probe.sql').write_text(fill(vor, 'true'))
(t / 'aus/np_runde_ruecknahme.sql').write_text(fill(rue))
print(md5)
for f in ('supabase/migrations/20270111_np_runde.sql', 'tools/tests/aus/np_runde_einspielen.sql', 'tools/tests/aus/np_runde_probe.sql', 'tools/tests/aus/np_runde_ruecknahme.sql'):
    b = pathlib.Path(f).read_bytes(); print(f, len(b), hashlib.md5(b).hexdigest())
