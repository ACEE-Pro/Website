"""Build the static site: src/ -> public/.  Run: python3 tools/build.py [--preview]
--preview adds <meta name="robots" content="noindex"> (the Cloudflare preview also sends a noindex header).
Images: src/images.json maps old Lovable paths to SEO names in src/static/images/.
If an image file is missing locally the page falls back to the live aceepro.com copy."""
import time
VER=time.strftime("%Y%m%d%H%M")
import json,os,re,html,shutil,sys,datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S=f'{R}/src'; SITE='https://aceepro.com'
PREVIEW='--preview' in sys.argv
OUT=f'{R}/public' if PREVIEW else f'{R}/dist'  # public/ = preview (noindex), dist/ = launch build
E=lambda s: html.escape(s or '',quote=True)
meta=json.load(open(f'{S}/pages.json')); IMG=json.load(open(f'{S}/images.json'))
back={'/images/'+v:k for k,v in IMG.items()}
part=lambda n: open(f'{S}/partials/{n}.html').read().strip()
HEAD,HEADER,FOOTER=part('head'),part('header'),part('footer')
HEAD=re.sub(r'\{\{> ([\w/-]+)\}\}',lambda mm: part(mm.group(1)),HEAD)
def img(h):
    def r(m):
        p=m.group(2)
        if p in back and not os.path.exists(f'{S}/static{p}'): p=SITE+back[p]
        return f'{m.group(1)}="{p}"'
    return re.sub(r'(src|href)="(/images/[^"]+)"',r,h)
def metatags(e):
    t=[]
    if e.get('description'): t.append(f'<meta name="description" content="{E(e["description"])}"/>')
    t.append('<meta name="author" content="ACEE Mobile Detailing LLC"/>')
    if e.get('keywords'): t.append(f'<meta name="keywords" content="{E(e["keywords"])}"/>')
    for k,v in e.get('geo',{}).items(): t.append(f'<meta name="{E(k)}" content="{E(v)}"/>')
    for k,v in e.get('og',{}).items():
        for x in (v if isinstance(v,list) else [v]): t.append(f'<meta property="og:{E(k)}" content="{E(x)}"/>')
    for k,v in e.get('twitter',{}).items():
        for x in (v if isinstance(v,list) else [v]): t.append(f'<meta name="twitter:{E(k)}" content="{E(x)}"/>')
    if e.get('canonical'): t.append(f'<link rel="canonical" href="{E(e["canonical"])}"/>')
    for s in e.get('jsonld',[]): t.append(f'<script type="application/ld+json">{json.dumps(s,ensure_ascii=False)}</script>')
    if PREVIEW or e.get('noindex'): t.append('<meta name="robots" content="noindex, nofollow"/>')
    return '\n'.join(t)
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(f'{S}/static',OUT)
urls=[]
for route,e in meta.items():
    src=f'{S}/pages'+('/index' if route=='/' else route)+'.html'
    body=open(src).read().strip()
    for _ in range(3): body=re.sub(r'\{\{> ([\w/-]+)\}\}',lambda mm: part(mm.group(1)),body)
    faqs=[(html.unescape(re.sub(r'<[^>]+>','',q)).strip(),html.unescape(re.sub(r'<[^>]+>','',a)).strip()) for q,a in re.findall(r'<div class="bg-card[^"]*"[^>]*>\s*<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>\s*</div>',body,re.S)]
    faqs=[x for x in dict.fromkeys(faqs) if x[0].endswith('?')]
    e=dict(e); e['jsonld']=list(e.get('jsonld',[]))
    if faqs and route!='/404': e['jsonld'].append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
    head=HEAD.replace('{{title}}',E(e['title'])).replace('{{meta}}',metatags(e))
    head=head.replace('.css"','.css?v='+VER+'"')
    doc=f'<!DOCTYPE html>\n<html lang="en">\n<head>\n{head}\n</head>\n<body>\n<div id="root">{img(body)}</div>\n<script src="/js/main.js?v={VER}" defer></script>\n</body>\n</html>\n'
    dst=f'{OUT}/404.html' if route=='/404' else OUT+('/index.html' if route=='/' else route+'/index.html')
    os.makedirs(os.path.dirname(dst),exist_ok=True); open(dst,'w').write(doc)
    if route!='/404' and not e.get('noindex') and e.get('sitemap',True): urls.append(route)
today=datetime.date.today().isoformat()
sm=['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in sorted(urls,key=lambda u:(u!='/',u.count('/'),u)):
    sm.append(f'  <url><loc>{SITE}{u}</loc><lastmod>{today}</lastmod></url>')
sm.append('</urlset>')
open(f'{OUT}/sitemap.xml','w').write('\n'.join(sm)+'\n')
bots=['Googlebot','Bingbot','GPTBot','OAI-SearchBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','PerplexityBot','Google-Extended','Applebot','Applebot-Extended','DuckDuckBot']
open(f'{OUT}/robots.txt','w').write('# Search engines and AI assistants are welcome to read this site.\n'+''.join(f'User-agent: {x}\nAllow: /\n\n' for x in bots)+f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
if os.path.exists(f'{S}/llms.txt'): shutil.copy2(f'{S}/llms.txt',f'{OUT}/llms.txt')
print(f'built {len(meta)} pages, sitemap {len(urls)} urls, preview={PREVIEW}')
