"""Restyle the service and package pages onto the shared 'ax' layout.
Keeps each page's own content sections, but: new hero, one merged FAQ, consistent section bands,
related packages/services + towns, closing CTA. Removes leftover Lovable chat-widget markup.
Idempotent: pages already converted (marker data-polished) are re-read from their ax sections."""
import os, re, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from components import *
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda x: ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())
PAGES = {
 'services/interior-detail': ('Interior detailing', 'interior-car-detailing-northern-colorado.jpg'),
 'services/ceramic-coating': ('Ceramic coating', 'ceramic-coating-windsor-co.jpg'),
 'services/paint-correction': ('Paint correction', 'exterior-car-detailing-windsor-co.jpg'),
 'services/headlight-restoration': ('Headlight restoration', 'headlight-restoration-windsor-co.jpg'),
 'services/trim-restoration': ('Trim restoration', 'exterior-car-detailing-windsor-co.jpg'),
 'services/engine-bay-cleaning': ('Engine bay cleaning', 'engine-bay-cleaning-windsor-co.jpg'),
 'services/sonic-detail': ('Sonic Detail', 'mobile-car-detailing-windsor-co.jpg'),
 'services/sonic-complete-detail': ('Sonic Complete', 'mobile-car-detailing-windsor-co.jpg'),
 'packages/sonic-detail': ('Package', 'mobile-car-detailing-windsor-co.jpg'),
 'packages/deluxe-detail': ('Package', 'interior-car-detailing-northern-colorado.jpg'),
 'packages/acee-signature': ('Our most complete package', 'ceramic-coating-windsor-co.jpg'),
}

def pieces(s):
    """Top-level <section>s and {{> partial}} tokens inside <main>, in order."""
    out, depth, start = [], 0, None
    for m in re.finditer(r'<(/?)section\b[^>]*>|\{\{> [\w/-]+\}\}', s):
        if m.group(0).startswith('{{'):
            if depth == 0: out.append(m.group(0))
            continue
        if not m.group(1):
            if depth == 0: start = m.start()
            depth += 1
        else:
            depth -= 1
            if depth == 0: out.append(s[start:m.end()])
    return out

def inner(sec):
    cls = re.match(r'<section\b[^>]*class="([^"]*)"', sec)
    if cls and re.search(r'\b(bg-secondary|bg-muted|rounded-2xl)', cls.group(1)):
        return '<div' + sec[len('<section'):-len('</section>')] + '</div>'  # section carries its own card styling
    return re.sub(r'^<section\b[^>]*>', '', sec)[:-len('</section>')]

for page, (eyebrow, img) in PAGES.items():
    f = f'{R}/src/pages/{page}.html'; s = open(f).read()
    if 'data-polished' in s:
        print('skip (already polished)', page); continue
    main = s[s.find('<main'):s.rfind('</main>')]
    ps = pieces(main)
    first = ps.pop(0)
    h1 = J(re.search(r'<h1[^>]*>(.*?)</h1>', first, re.S).group(1))
    paras = [p for p in re.findall(r'<p[^>]*>(.*?)</p>', first, re.S)]
    lead = J(paras[0]) if paras else ''
    body, faqs, ctas = [], [], 0
    if len(paras) > 1:
        body.append(('<div class="ax-text">' + ''.join(f'<p>{p}</p>' for p in paras[1:]) + '</div>', False))
    for p in ps:
        if p.startswith('{{'):
            body.append((p, None)); continue
        hd = re.search(r'<h2[^>]*>(.*?)</h2>', p, re.S); hd = J(hd.group(1)) if hd else ''
        if 'data-ba="1"' in p:
            body.append((p, None)); continue
        def grab(block):
            for q, a in re.findall(r'<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', block, re.S):
                q, a = J(q), J(a)
                if q.endswith('?') and q.lower() not in [x[0].lower() for x in faqs]: faqs.append((q, a))
        if 'Frequently Asked' in hd or hd.startswith('FAQ'):
            grab(p); continue
        if 'Frequently Asked Questions</h2>' in p:
            k = p.index('Frequently Asked Questions</h2>'); grab(p[k:])
            p = re.sub(r'<h2[^>]*>Frequently Asked Questions</h2>.*$', '', p, flags=re.S) + '</div></div></section>'
        if hd.startswith(('Explore Our Other', 'Explore More', 'Service Areas')):
            continue
        if not hd and 'Book' in p and len(J(p)) < 60:
            continue  # lone book button rows; the page now ends with a CTA band
        wide = 'grid md:grid-cols-3' in p or 'bg-secondary rounded-2xl' in p or 'max-w-6xl' in p
        x = inner(p)
        x = re.sub(r'<h2 class="[^"]*"', '<h2 class="ax-h2"', x, count=1)
        body.append((x, wide))
    out, soft = [hero(eyebrow, h1, E(lead), img=f'/images/{img}')], False
    for x, wide in body:
        if wide is None: out.append(x); continue
        out.append(sec(x, soft=soft, narrow=not wide)); soft = not soft
    if faqs: out.append(faq(faqs, soft=soft))
    out += [related(exclude='/' + page), town_links(None, 'Mobile detailing across Northern Colorado', soft=True), cta()]
    res = page_html = '{{> header}}<main class="ax-main" data-polished="1">' + ''.join(out) + '</main>{{> footer}}'
    if page == 'services/ceramic-coating':  # product photo appeared twice
        k = [m.start() for m in re.finditer(r'<section class="ax-sec[^"]*"><div class="ax-wrap ax-narrow"><div class="bg-white rounded-2xl', res)]
        if len(k) > 1: res = res[:k[1]] + res[res.index('</section>', k[1]) + 10:]
    open(f, 'w').write(res)
    print('polished', page, 'faqs', len(faqs), 'sections', len(body))
