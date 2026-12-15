"""Before/after sliders: home widget, /gallery page, and service-page sections. Idempotent."""
import json,re,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P=json.load(open(f'{R}/tools/before_after.json'))
def src(slug,tag): return f'/images/before-after/{slug}-{tag}-car-detailing-northern-colorado.webp'
def slider(p,eager=False):
    a,b,slug,label,svc,_=p; lz='eager' if eager else 'lazy'
    return (f'<figure class="acee-ba-item"><div class="acee-ba" data-ba>'
            f'<img class="acee-ba-after" src="{src(slug,"after")}" alt="{label} after ACEE {svc.lower()}" width="720" height="960" loading="{lz}"/>'
            f'<div class="acee-ba-before"><img src="{src(slug,"before")}" alt="{label} before detailing" width="720" height="960" loading="{lz}"/></div>'
            f'<span class="acee-ba-tag acee-ba-tag-b">Before</span><span class="acee-ba-tag acee-ba-tag-a">After</span>'
            f'<div class="acee-ba-handle" aria-hidden="true"><span></span></div>'
            f'<input class="acee-ba-range" type="range" min="0" max="100" value="50" aria-label="Drag to compare before and after: {label}"/></div>'
            f'<figcaption><strong>{label}</strong><span>{svc}</span></figcaption></figure>')
def section(title,sub,items,cls='',more=True):
    link='<p class="acee-ba-more"><a href="/gallery">See more before and afters →</a></p>' if more else ''
    return (f'<section class="acee-ba-section {cls}" data-ba="1"><div class="container mx-auto px-4">'
            f'<div class="acee-ba-head"><p class="acee-eyebrow">Real ACEE results</p><h2>{title}</h2><p>{sub}</p></div>'
            f'<div class="acee-ba-grid">'+''.join(slider(p,i==0) for i,p in enumerate(items))+f'</div>{link}</div></section><!--/ba-->')
by=lambda k:[p for p in P if p[5]==k]
# home widget: 3 strongest
home=[P[0],P[2],[p for p in P if p[5]=='headlight'][0]]
open(f'{R}/src/partials/widgets/beforeafter.html','w').write(section('See the Difference','Drag the slider on any photo. These are real jobs from around Northern Colorado, shot on Amos\'s phone before and after.',home))
# service pages
svc={'services/interior-detail':by('interior')[:3],'services/engine-bay-cleaning':by('engine'),'services/headlight-restoration':by('headlight'),
     'packages/deluxe-detail':[P[3],P[9]],'packages/acee-signature':[P[1],P[8]],'packages/sonic-detail':[P[6],P[10]],'services/sonic-detail':[P[6]]}
for page,items in svc.items():
    f=f'{R}/src/pages/{page}.html'; s=open(f).read()
    sec=section('Before and After','Real results from ACEE jobs. Drag the slider to compare.',items)
    if 'data-ba="1"' in s:  # replace in place, keep its position
        s=re.sub(r'<section class="acee-ba-section[^"]*" data-ba="1">.*?<!--/ba-->',lambda m:sec,s,count=1,flags=re.S)
        open(f,'w').write(s); print('ba ->',page,len(items)); continue
    for a in [r'<section(?:(?!<section).)*?Book Online Now!',r'</main>']:
        m=re.search(a,s,re.S)
        if m: s=s[:m.start()]+sec+s[m.start():]; break
    open(f,'w').write(s); print('ba ->',page,len(items))
# gallery page
groups=[('Interior Detailing','Spills, crumbs, pet hair, mud and stains, cleaned out and reset.',by('interior')),
        ('Engine Bay Cleaning','Degreased, rinsed safely and dressed.',by('engine')),
        ('Headlight Restoration','Foggy, yellowed lenses brought back to clear.',by('headlight'))]
body=('{{> header}}<main class="pt-20">'
 '<section class="acee-page-hero"><div class="container mx-auto px-4"><p class="acee-eyebrow">Gallery</p>'
 '<h1>Before and After Car Detailing in Northern Colorado</h1>'
 '<p>Every photo here is a real ACEE Mobile Detailing job, taken by our team in driveways and parking lots across Windsor, Fort Collins, Loveland, Greeley and the rest of Larimer and Weld counties. Drag the slider on any photo to see the difference. No filters and no stock photos.</p>'
 '<div class="acee-hero-ctas"><a class="acee-btn" href="https://app.urable.com/virtual-shop/gcps4J2CbBRbtyAAWeKE" target="_blank" rel="noopener noreferrer">Book Online</a><a class="acee-btn acee-btn-ghost" href="tel:9705458595">Call (970) 545-8595</a></div></div></section>')
for t,sub,items in groups:
    body+=section(t,sub,items,'acee-ba-gallery',more=False)
body+=('<section class="acee-ba-section" data-ba="1"><div class="container mx-auto px-4 acee-ba-head"><h2>Want results like these?</h2>'
 '<p>Pick a package, choose your vehicle size and book a time. We come to you with everything needed. Just have a hose spigot and an outlet handy.</p>'
 '<p><a href="/packages/sonic-detail">Sonic Detail from $150</a> · <a href="/packages/deluxe-detail">Deluxe Detail from $235</a> · <a href="/packages/acee-signature">ACEE Signature from $425</a></p></div></section><!--/ba-->'
 '</main>{{> footer}}')
open(f'{R}/src/pages/gallery.html','w').write(body); print('gallery',sum(len(g[2]) for g in groups))
