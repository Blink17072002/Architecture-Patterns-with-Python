import requests


# Both code do the same thing but, this is easier to read because it operates at a higher level of abstraction.

params = dict(q='Sausages', format='json')
parsed = requests.get('http://api.duckduckgo.com/', params=params).json()
results = parsed['RelatedTopics']

for r in results:
    if 'Text' in r:
        print(r['FirstURL'] + ' - ' + r['Text'])
