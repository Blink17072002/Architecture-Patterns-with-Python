import json
from urllib.request import urlopen
from urllib.parse import urlencode

# Do a search with urllib

params = dict(q='Sausages', format='json')
print(f'Params: {params}')
handle = urlopen('http://api.duckduckgo.com' + '?' + urlencode(params))
print(f'Handle: {handle}')

raw_text = handle.read().decode('utf8')
print(f'raw_text: {raw_text}')

parsed = json.loads(raw_text)
print(f'Parsed: {parsed}')


results = parsed['RelatedTopics']
for r in results:
    if 'Text' in r:
        print(r['FirstURL'] +' - ' + r['Text'])