import re, json, os, urllib.parse, urllib.request
KEYWORDS = ['هوش مصنوعی','chatgpt','gpt',' ai ','ربات','تلگرام','اتوماسیون','n8n','وردپرس','سایت','اکسل','excel','پایتون','python','اسکرپ','api','ورود اطلاعات','داده']
req = urllib.request.Request('https://www.karlancer.com/search', headers={'User-Agent': 'Mozilla/5.0'})
html = urllib.request.urlopen(req, timeout=60).read().decode('utf-8', 'ignore')
found, seen_slugs = [], set()
for slug in re.findall(r'href="/projects/([^"?#]+)"', html):
    if slug in seen_slugs: continue
    seen_slugs.add(slug)
    d = urllib.parse.unquote(slug); title, _, pid = d.rpartition('-')
    found.append({'id': pid, 'title': title.replace('-', ' '), 'url': 'https://www.karlancer.com/projects/' + slug})
path = 'seen.json'
seen = json.load(open(path)) if os.path.exists(path) else []
first = not seen
fresh = [f for f in found if f['id'] not in seen]
json.dump(([f['id'] for f in fresh] + seen)[:1000], open(path, 'w'))
hits = [] if first else [f for f in fresh if any(k in ' ' + f['title'].lower() + ' ' for k in KEYWORDS)]
body = '\n'.join(f"- **{h['title']}**\n  {h['url']}" for h in hits)
with open(os.environ.get('GITHUB_OUTPUT', '/dev/null'), 'a') as o:
    o.write(f"count={len(hits)}\n")
open('issue.md', 'w').write(body)
print(len(found), 'found,', len(fresh), 'new,', len(hits), 'hits')
