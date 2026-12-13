import sys,json,re
d=json.loads(open(sys.argv[1],encoding='utf-8').read())
ms=[m for m in d['nachrichten'] if m['id']>1815 and m['von'].startswith('ChatGPT') and m['text'].startswith('KONZEPT E')]
ms.sort(key=lambda m:m['id'])
print([ (m['id'],m['text'][:22],len(m['text'])) for m in ms])
print('ENDE' , any('KONZEPT E ENDE' in m['text'] for m in ms))
others=[(m['id'],m['von'],m['text'][:80]) for m in d['nachrichten'] if m['id']>1815 and not m['text'].startswith('KONZEPT E')]
print('sonst',others)
body='\n\n'.join(re.sub(r'^KONZEPT E Teil \d+/\d+\s*','',m['text']).replace('KONZEPT E ENDE','').strip() for m in ms)
open(sys.argv[2],'w',encoding='utf-8').write(body+'\n')
