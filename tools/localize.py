"""Insert unique local sections + FAQs into the kept town pages (run once; idempotent via marker)."""
import json,os,re,html
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C=json.load(open(f'{R}/tools/local_content.json')); E=lambda s: html.escape(s,quote=False)
CHECK='<svg class="lucide lucide-check text-primary mt-0.5 shrink-0" fill="none" height="18" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="2" viewBox="0 0 24 24" width="18" xmlns="http://www.w3.org/2000/svg"><path d="M20 6 9 17l-5-5"></path></svg>'
for town,c in C.items():
    f=f'{R}/src/pages/service-area/{town}.html'; s=open(f).read()
    if 'data-local="1"' in s: continue
    paras=''.join(f'<p class="text-muted-foreground mb-4">{E(p)}</p>' for p in c['p'])
    tips=''.join(f'<li class="flex items-start gap-2 text-foreground">{CHECK}<span>{E(t)}</span></li>' for t in c['tips'])
    sec=(f'<section class="py-12 bg-background" data-local="1"><div class="container mx-auto px-4"><div class="max-w-3xl">'
         f'<h2 class="text-2xl font-bold text-foreground mb-4">{E(c["h"])}</h2>{paras}'
         f'<h3 class="text-lg font-semibold text-foreground mt-6 mb-3">Local car care tips</h3><ul class="space-y-2">{tips}</ul></div></div></section>')
    m=re.search(r'<section[^>]*>(?:(?!<section).)*?(Neighborhoods We Serv|Areas We Service)',s,re.S)
    assert m, town
    s=s[:m.start()]+sec+s[m.start():]
    if c['faq']:
        cards=''.join(f'<div class="bg-card p-6 rounded-lg border"><h3 class="font-semibold text-foreground mb-2">{E(q)}</h3><p class="text-muted-foreground">{E(a)}</p></div>' for q,a in c['faq'])
        i=s.find('<div class="bg-card p-6 rounded-lg border">'); assert i>0, town
        s=s[:i]+cards+s[i:]
    open(f,'w').write(s); print('localized',town)
