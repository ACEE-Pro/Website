"""Shared HTML building blocks for generated pages (town pages, blog, service page polish).
Styles live in src/static/css/site.css under the 'ax-' prefix. Keep copy free of em dashes."""
import html
E = lambda s: html.escape(s or '', quote=False)
A = lambda s: html.escape(s or '', quote=True)
BOOK = 'https://app.urable.com/virtual-shop/gcps4J2CbBRbtyAAWeKE'
PHONE, TEL = '(970) 545-8595', 'tel:9705458595'
TOWNS = [('windsor', 'Windsor'), ('fort-collins', 'Fort Collins'), ('loveland', 'Loveland'), ('greeley', 'Greeley'),
         ('timnath', 'Timnath'), ('severance', 'Severance'), ('wellington', 'Wellington'), ('johnstown', 'Johnstown')]
SERVICES = [('/services/interior-detail', 'Interior Detailing', 'Deep clean, shampoo and stain removal for the whole cabin.'),
            ('/services/ceramic-coating', 'Ceramic Coating', 'Long-term paint protection against sun, mag chloride and bugs.'),
            ('/services/paint-correction', 'Paint Correction', 'Removes swirls and light scratches to bring back the gloss.'),
            ('/services/headlight-restoration', 'Headlight Restoration', 'Clears foggy, yellow lenses for better night driving.'),
            ('/services/trim-restoration', 'Trim Restoration', 'Brings faded black plastic trim back to a deep black.'),
            ('/services/engine-bay-cleaning', 'Engine Bay Cleaning', 'Safe degrease and dressing for a clean engine bay.')]
PACKAGES = [('/packages/sonic-detail', 'Sonic Detail', 'from $150', 'Quick reset, about 1 hour.'),
            ('/packages/deluxe-detail', 'Deluxe Detail', 'from $235', 'Full interior detail with shampoo and stain removal.'),
            ('/packages/acee-signature', 'ACEE Signature', 'from $425', 'Our most complete detail, with ceramic on the full package.')]

def ico(name):
    p = {'check': '<path d="M20 6 9 17l-5-5"/>',
         'star': '<path d="M12 2l3.09 6.26L22 9.27l-5 4.87 1.18 6.88L12 17.77l-6.18 3.25L7 14.14 2 9.27l6.91-1.01z"/>',
         'pin': '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
         'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
         'shield': '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10"/>',
         'home': '<path d="M3 10 12 3l9 7v10a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',
         'drop': '<path d="M12 2.7S5 10 5 15a7 7 0 0 0 14 0c0-5-7-12.3-7-12.3Z"/>',
         'arrow': '<path d="M5 12h14M13 5l7 7-7 7"/>',
         'phone': '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.9.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
         'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M12 8v13M19 12v7a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-7M7.5 8a2.5 2.5 0 0 1 0-5C10 3 12 8 12 8s2-5 4.5-5a2.5 2.5 0 0 1 0 5"/>',
         'spark': '<path d="M12 3l1.9 5.8L20 10l-6.1 1.2L12 17l-1.9-5.8L4 10l6.1-1.2z"/>'}[name]
    return f'<svg class="ax-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'

def btns(book='Book Online', call=True, extra=None):
    o = f'<a class="acee-btn" href="{BOOK}" target="_blank" rel="noopener noreferrer">{E(book)}</a>'
    if call: o += f'<a class="acee-btn acee-btn-ghost" href="{TEL}">{ico("phone")}Call or text {PHONE}</a>'
    if extra: o += extra
    return f'<div class="acee-hero-ctas">{o}</div>'

def hero(eyebrow, h1, lead, img=None, trust=True, ctas=None, h1_accent=None):
    bg = f'<img class="ax-hero-bg" src="{A(img)}" alt="" loading="eager" fetchpriority="high"/>' if img else ''
    t = ''
    if trust:
        t = ('<ul class="ax-trust">' + ''.join(f'<li>{ico(i)}{E(x)}</li>' for i, x in
             [('star', '5.0 on Google, 150+ reviews'), ('home', 'We come to you'), ('shield', 'Family-owned in Windsor'), ('clock', 'Mon to Fri, 8 to 5')]) + '</ul>')
    title = E(h1) + (f'<br/><span class="acee-hero-accent">{E(h1_accent)}</span>' if h1_accent else '')
    return (f'<section class="ax-hero{" ax-hero-img" if img else ""}">{bg}<div class="ax-wrap">'
            f'<p class="acee-eyebrow">{E(eyebrow)}</p><h1>{title}</h1><p class="ax-lead">{lead}</p>'
            f'{ctas if ctas is not None else btns()}{t}</div></section>')

def sec(inner, soft=False, narrow=False, cls='', id_=None):
    i = f' id="{id_}"' if id_ else ''
    return f'<section class="ax-sec{" ax-soft" if soft else ""} {cls}"{i}><div class="ax-wrap{" ax-narrow" if narrow else ""}">{inner}</div></section>'

def head(h2, eyebrow=None, sub=None, center=True):
    e = f'<p class="acee-eyebrow">{E(eyebrow)}</p>' if eyebrow else ''
    s = f'<p class="ax-sub">{sub}</p>' if sub else ''
    return f'<div class="ax-head{" ax-center" if center else ""}">{e}<h2>{E(h2)}</h2>{s}</div>'

def checks(items):
    return '<ul class="ax-checks">' + ''.join(f'<li>{ico("check")}<span>{x}</span></li>' for x in items) + '</ul>'

def cards(items, cols=3):
    """items: (icon or None, title, text, href or None)"""
    o = []
    for ic, t, x, href in items:
        i = f'<span class="ax-card-ico">{ico(ic)}</span>' if ic else ''
        body = f'{i}<h3>{E(t)}</h3><p>{x}</p>'
        o.append(f'<a class="ax-card ax-card-link" href="{href}">{body}<span class="ax-more">Learn more {ico("arrow")}</span></a>' if href else f'<div class="ax-card">{body}</div>')
    return f'<div class="ax-grid ax-cols-{cols}">' + ''.join(o) + '</div>'

def faq(pairs, title='Frequently Asked Questions', eyebrow='FAQ', soft=False):
    # bg-card + h3 + p is what tools/build.py reads to emit FAQPage schema
    items = ''.join(f'<div class="bg-card ax-faq-item"><h3>{E(q)}</h3><p>{E(a)}</p></div>' for q, a in pairs)
    return sec(head(title, eyebrow) + f'<div class="ax-faq">{items}</div>', soft=soft)

def chips(items):
    return '<ul class="ax-chips">' + ''.join(f'<li>{ico("pin")}{E(x)}</li>' for x in items) + '</ul>'

def town_links(exclude=None, title='Other towns we serve', soft=True):
    links = ''.join(f'<a class="ax-town" href="/service-area/{s}">{ico("pin")}<span>{n}</span></a>' for s, n in TOWNS if s != exclude)
    return sec(head(title, 'Service area', 'Same prices everywhere we go. <a href="/service-area">See the full service area</a>.') +
               f'<div class="ax-towns">{links}</div>', soft=soft)

def related(exclude=None, title='Explore our services'):
    pk = '<div class="ax-grid ax-cols-3">' + ''.join(
        f'<a class="ax-card ax-card-link" href="{h}"><h3>{E(n)} <span class="ax-price">{E(p)}</span></h3><p>{E(d)}</p><span class="ax-more">See package {ico("arrow")}</span></a>'
        for h, n, p, d in PACKAGES if h != exclude) + '</div>'
    sv = '<div class="ax-grid ax-cols-3 ax-mt">' + ''.join(
        f'<a class="ax-card ax-card-link ax-card-sm" href="{h}"><h3>{E(n)}</h3><p>{E(d)}</p></a>' for h, n, d in SERVICES if h != exclude) + '</div>'
    return sec(head(title, 'Packages and services') + pk + sv)

def cta(title='Ready for a like-new finish?', text='Book online in a couple of minutes, or call or text us. We come to your home or workplace anywhere in Northern Colorado, or you can drop off at our Windsor shop by appointment.'):
    return (f'<section class="ax-cta"><div class="ax-wrap ax-center"><h2>{E(title)}</h2><p>{E(text)}</p>{btns("Book Online Now")}'
            f'<p class="ax-cta-small">ACEE Mobile Detailing, 7287 Greenridge Rd Unit 2B, Windsor, CO 80550. Mon to Fri, 8am to 5pm. You provide access to water and power.</p></div></section>')

def page(*parts):
    return '{{> header}}<main class="ax-main">' + ''.join(parts) + '</main>{{> footer}}'
