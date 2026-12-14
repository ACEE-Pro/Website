"""Insert extra content sections (tools/deep_content.json) into pages. Idempotent via data-deep marker."""
import json,os,re,html
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C=json.load(open(f'{R}/tools/deep_content.json')); E=lambda s: html.escape(s,quote=False)
CK='<svg class="lucide lucide-check text-primary mt-0.5 shrink-0" fill="none" height="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24" width="18" xmlns="http://www.w3.org/2000/svg"><path d="M20 6 9 17l-5-5"></path></svg>'
def render(blocks):
    o=[]
    for b in blocks:
        t=b[0]
        if t=='h2': o.append(f'<h2 class="text-2xl md:text-3xl font-bold text-foreground mt-10 mb-4">{E(b[1])}</h2>')
        elif t=='h3': o.append(f'<h3 class="text-lg font-semibold text-foreground mt-6 mb-2">{E(b[1])}</h3>')
        elif t=='p': o.append(f'<p class="text-muted-foreground mb-4 leading-relaxed">{E(b[1])}</p>')
        elif t=='list': o.append('<ul class="space-y-2 mb-4">'+''.join(f'<li class="flex items-start gap-2 text-foreground">{CK}<span>{E(x)}</span></li>' for x in b[1])+'</ul>')
        elif t=='steps': o.append('<ol class="space-y-3 mb-4">'+''.join(f'<li class="flex items-start gap-3 text-foreground"><span class="flex h-7 w-7 shrink-0 items-center justify-center rounded-full bg-primary text-primary-foreground text-sm font-semibold">{i}</span><span class="pt-0.5">{E(x)}</span></li>' for i,x in enumerate(b[1],1))+'</ol>')
        elif t=='facts': o.append('<dl class="grid md:grid-cols-2 gap-4 mb-4">'+''.join(f'<div class="bg-card p-4 rounded-lg border"><dt class="text-sm text-muted-foreground">{E(k)}</dt><dd class="font-semibold text-foreground">{E(v)}</dd></div>' for k,v in b[1])+'</dl>')
        elif t=='faq': o.append('<h2 class="text-2xl md:text-3xl font-bold text-foreground mt-10 mb-4">Frequently Asked Questions</h2><div class="grid md:grid-cols-2 gap-6">'+''.join(f'<div class="bg-card p-6 rounded-lg border"><h3 class="font-semibold text-foreground mb-2">{E(q)}</h3><p class="text-muted-foreground">{E(a)}</p></div>' for q,a in b[1])+'</div>')
    return '<section class="py-12 bg-background" data-deep="1"><div class="container mx-auto px-4"><div class="max-w-4xl mx-auto">'+''.join(o)+'</div></div></section>'
for page,blocks in C.items():
    f=f'{R}/src/pages/{page}.html'; s=open(f).read()
    s=re.sub(r'<section class="py-12 bg-background" data-deep="1">.*?</div></div></section>','',s,flags=re.S)
    sec=render(blocks)
    # anchor: before the CTA section with Book Online Now!, else before Explore/Find Us/FAQ, else before </main>
    anchors=[r'<section(?:(?!<section).)*?Book Online Now!',r'<section(?:(?!<section).)*?Find Us',r'<section(?:(?!<section).)*?Surrounding Cities',r'</main>']
    if page=='about': anchors=[r'</main>']
    if page.startswith('service-area/'): anchors=[r'<section(?:(?!<section).)*?(?:Also Serving|Nearby Cities We Serve)',r'</main>']
    if page=='service-area': anchors=[r'<section(?:(?!<section).)*?Fort Collins, CO</h2>']
    for a in anchors:
        m=re.search(a,s,re.S)
        if m: s=s[:m.start()]+sec+s[m.start():]; break
    else: raise SystemExit('no anchor '+page)
    open(f,'w').write(s); print('deepened',page,'via',a[:30])
f=f'{R}/src/pages/service-area.html'; s=open(f).read()
s=s.replace('Our home base. We serve all of Fort Collins','One of our busiest service areas, a short drive from our Windsor shop. We serve all of Fort Collins').replace('Primary Service Area<','Most Requested<')
open(f,'w').write(s)
