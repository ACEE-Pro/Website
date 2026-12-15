"""Generate the 8 town pages (src/pages/service-area/<town>.html) from one template.
Content: tools/towns.json (lead, why, neighborhoods, FAQs) + tools/local_content.json (local paragraphs, tips).
Shared sections: partials/reviews.html, partials/packages.html, widgets/beforeafter, widgets/estimator.
Re-run after editing the JSON, then tools/build.py."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from components import *
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = json.load(open(f'{R}/tools/towns.json'))
L = json.load(open(f'{R}/tools/local_content.json'))

for slug, t in T.items():
    n, lc = t['name'], L[slug]
    eyebrow = f'Mobile detailing in {n}, CO' + (f' {t["zip"]}' if t['zip'] else '')
    h = hero(eyebrow, 'Mobile Detailing in', E(t['lead']), img='/images/mobile-car-detailing-windsor-co.jpg', h1_accent=f'{n}, CO')
    local = ''.join(f'<p>{E(p)}</p>' for p in lc['p'])
    tips = f'<h3>Local car care tips</h3>{checks([E(x) for x in lc["tips"]])}'
    why = f'<div class="ax-panel"><h3>Why {E(n)} drivers book ACEE</h3>{checks([E(x) for x in t["why"]])}<div class="ax-mt">{btns(call=False)}</div></div>'
    intro = sec(f'<div class="ax-split"><div class="ax-text">{head(lc["h"], f"Detailing in {n}", center=False)}{local}{tips}</div>{why}</div>')
    hood_html = head(f'{n} neighborhoods we serve', 'Where we detail',
                     f'We detail all over {E(n)}. If you do not see your neighborhood, we almost certainly still come to you.') + chips(t['hoods'])
    if t['hood_notes']:
        hood_html += '<div class="ax-hoods">' + ''.join(f'<div class="ax-card"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for a, b in t['hood_notes']) + '</div>'
    hoods = sec(hood_html, soft=True)
    body = page(h, '{{> reviews}}', intro, '{{> packages}}', '{{> widgets/beforeafter}}', hoods, '{{> widgets/estimator}}',
                faq(t['faq'], f'{n} mobile detailing questions'), town_links(slug), cta(f'Book your {n} detail'))
    open(f'{R}/src/pages/service-area/{slug}.html', 'w').write(body)
    print('town page', slug, len(body))
