import json,re,os,html,sys
SRC='/home/user/scrape'; OUT='/home/user/acee-site/public'
P=json.load(open(f'{SRC}/pages.json')); ACC=json.load(open(f'{SRC}/accordions.json'))
ORIGIN='https://aceepro.com'
MENUS={'Services':[('/packages/sonic-detail','Sonic Detail'),('/packages/deluxe-detail','Deluxe Detail'),('/packages/acee-signature','ACEE Signature'),('/services/engine-bay-cleaning','Engine Bay Cleaning'),('/services/headlight-restoration','Headlight Restoration'),('/services/trim-restoration','Trim Restoration'),('/services/ceramic-coating','Ceramic Coating'),('/services/paint-correction','Paint Correction')],
       'More':[('/blog','Blog'),('/partners','Partners'),('/careers','Careers')]}
E=lambda s: html.escape(s or '',quote=True)
def head(v,path):
    m=v.get('meta') or {}; og=m.get('og',{}); tw=m.get('twitter',{}); oth=m.get('other',{})
    t=[f'<meta charset="UTF-8"/>',f'<meta name="viewport" content="{E(m.get("viewport","width=device-width, initial-scale=1.0"))}"/>',
       f'<title>{E(v["title"])}</title>']
    if v.get('description'): t.append(f'<meta name="description" content="{E(v["description"])}"/>')
    if v.get('author') : pass
    t.append('<meta name="author" content="ACEE Mobile Detailing LLC"/>')
    if m.get('keywords'): t.append(f'<meta name="keywords" content="{E(m["keywords"])}"/>')
    for k,val in oth.items():
        if k=='google-site-verification': continue
        t.append(f'<meta name="{E(k)}" content="{E(val)}"/>')
    for k,val in og.items():
        for x in (val if isinstance(val,list) else [val]): t.append(f'<meta property="og:{E(k)}" content="{E(x)}"/>')
    for k,val in tw.items():
        for x in (val if isinstance(val,list) else [val]): t.append(f'<meta name="twitter:{E(k)}" content="{E(x)}"/>')
    if m.get('canonical'): t.append(f'<link rel="canonical" href="{E(m["canonical"])}"/>')
    t.append('<meta name="robots" content="noindex, nofollow"/>')  # PREVIEW ONLY: remove at launch
    t.append('<link rel="icon" href="/favicon.svg" type="image/svg+xml"/>')
    t.append('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,600;1,700&amp;family=DM+Sans:wght@400;500;600;700&amp;display=swap" rel="stylesheet"/>')
    t.append('<link href="/assets/index-DKN3pwZj.css" rel="stylesheet"/>')
    t.append('<link href="https://fonts.bunny.net/css?family=Roboto" rel="stylesheet"/><link href="https://fonts.bunny.net/css?family=Roboto:bold" rel="stylesheet"/>')
    t.append('<link href="/assets/site.css" rel="stylesheet"/>')
    return '\n'.join(t)
ACC_TMPL='<div class="acee-acc-panel overflow-hidden text-sm" role="region" hidden><div class="pb-4 pt-0"><ul class="space-y-2">{}</ul></div></div>'
def body(h,path):
    h=re.sub(r'opacity: 0; transform: [^;"]*;?','opacity: 1; transform: none;',h)
    h=h.replace('opacity: 0;','opacity: 1;')
    h=re.sub(r'(src|href)="(/assets/[^"]+)"',lambda m:f'{m.group(1)}="{ORIGIN}{m.group(2)}"',h)
    h=re.sub(r'srcset="([^"]+)"',lambda m:'srcset="'+re.sub(r'(^|, *)(/assets/)',lambda k:k.group(1)+ORIGIN+k.group(2),m.group(1))+'"',h)
    # accordions: track last package heading
    out=[];pos=0;pkg=None;miss=0
    for m in re.finditer(r'<h3[^>]*>([^<]{3,60})</h3>|(<button aria-controls="[^"]*" aria-expanded="false"[^>]*data-radix-collection-item=""[^>]*>(Included with[^<]*)<svg.*?</svg></button></h3>)',h,re.S):
        if m.group(1):
            if m.group(1) in ('Sonic Detail','Deluxe Detail','ACEE Signature Detail'): pkg=m.group(1)
            continue
        key=f'{pkg}|{m.group(3)}'; items=ACC.get(key)
        if not items: miss+=1; continue
        li=''.join(f'<li class="flex items-start gap-2 text-sm" style="opacity:.8"><svg class="lucide lucide-check mt-0.5 shrink-0" fill="none" height="16" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24" width="16" xmlns="http://www.w3.org/2000/svg"><path d="M20 6 9 17l-5-5"></path></svg>{E(x)}</li>' for x in items)
        out.append(h[pos:m.end()]); out.append(ACC_TMPL.format(li)); pos=m.end()
    out.append(h[pos:]); h=''.join(out)
    if miss: print('acc miss',path,miss,file=sys.stderr)
    # nav dropdown menus
    for name,items in MENUS.items():
        links=''.join(f'<a role="menuitem" class="block px-4 py-2 text-sm hover:bg-black/5 rounded" href="{u}">{E(t)}</a>' for u,t in items)
        h=re.sub(r'(<button aria-expanded="false" aria-haspopup="menu"[^>]*>'+name+r'<svg.*?</svg></button>)',
                 lambda m:f'<div class="relative acee-dd">{m.group(1)}<div class="acee-dd-menu" role="menu" hidden>{links}</div></div>',h,count=1,flags=re.S)
    # mobile menu
    mob=''.join(f'<a class="block py-2 text-white/90" href="{u}">{E(t)}</a>' for u,t in [('/','Home')]+MENUS['Services']+[('/about','About'),('/service-area','Service Area'),('/contact','Contact Us')]+MENUS['More'])
    mob+='<a class="block mt-3 text-center rounded-lg py-3 font-semibold" style="background:#fff;color:rgb(15,7,76)" href="https://app.urable.com/virtual-shop/gcps4J2CbBRbtyAAWeKE" target="_blank" rel="noopener noreferrer">Book Online</a>'
    h=h.replace('</nav>',f'<div class="acee-mobile md:hidden container mx-auto px-4 pb-4" hidden>{mob}</div></nav>',1)
    return h
JS=open('/home/user/tools/site.js').read()
def page(path,v):
    return f'<!DOCTYPE html>\n<html lang="en">\n<head>\n{head(v,path)}\n</head>\n<body>\n{body(v["html"],path)}\n<script>{JS}</script>\n</body>\n</html>\n'
os.makedirs(OUT,exist_ok=True)
n=0
for path,v in P.items():
    if path=='/this-page-does-not-exist-xyz':
        v=dict(v); v['meta']=dict(v.get('meta') or {}); v['meta'].pop('canonical',None)
        open(f'{OUT}/404.html','w').write(page(path,v)); continue
    d=OUT+path.rstrip('/'); os.makedirs(d,exist_ok=True)
    open(f'{d}/index.html','w').write(page(path,v)); n+=1
print('pages',n)
