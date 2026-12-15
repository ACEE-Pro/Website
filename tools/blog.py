"""Generate /blog (index) and /blog/<slug> article pages from tools/blog_posts.py.
Also writes their SEO entries (title, description, BlogPosting schema) into src/pages.json.
Run, then tools/seo.py and tools/build.py. To add a post: append to POSTS and re-run."""
import os, re, sys, json, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from components import *
from blog_posts import POSTS
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SITE = 'https://aceepro.com'
fmt = lambda d: datetime.date.fromisoformat(d).strftime('%b %-d, %Y')
POSTS = sorted(POSTS, key=lambda p: p['date'], reverse=True)

def words(p): return len(re.sub(r'<[^>]+>', ' ', render(p['body'])).split())

def card(p, tag='h2'):
    return (f'<a class="ax-post" href="/blog/{p["slug"]}"><img src="{p["img"]}" alt="{A(p["title"])}" loading="lazy" width="640" height="400"/>'
            f'<div class="ax-post-body"><span class="ax-post-cat">{E(p["cat"])}</span><{tag}>{E(p["title"])}</{tag}><p>{E(p["excerpt"])}</p>'
            f'<div class="ax-post-meta"><span>{fmt(p["date"])} · {max(2, round(words(p) / 220))} min read</span><b>Read more →</b></div></div></a>')

def render(blocks):
    o = []
    for kind, v in blocks:
        if kind == 'p': o.append(f'<p>{v}</p>')
        elif kind in ('h2', 'h3'): o.append(f'<{kind}>{E(v)}</{kind}>')
        elif kind in ('ul', 'ol'): o.append(f'<{kind}>' + ''.join(f'<li>{x}</li>' for x in v) + f'</{kind}>')
    return ''.join(o)

meta = json.load(open(f'{R}/src/pages.json'))
# index
idx = page(hero('ACEE Mobile Detailing Blog', 'Car care tips for', 'Practical advice from a family-owned detailing team in Windsor: keeping your car clean, protecting paint from Colorado weather, and getting the most out of every detail.', trust=False, h1_accent='Northern Colorado drivers', ctas=btns()),
           sec(f'<div class="ax-posts">{"".join(card(p) for p in POSTS)}</div>', soft=True), cta())
open(f'{R}/src/pages/blog.html', 'w').write(idx)
os.makedirs(f'{R}/src/pages/blog', exist_ok=True)
for i, p in enumerate(POSTS):
    url = f'{SITE}/blog/{p["slug"]}'
    others = [q for q in POSTS if q is not p][:3]
    byline = f'<div class="ax-byline"><span>{fmt(p["date"])}</span><span>{E(p["cat"])}</span><span>By the ACEE Mobile Detailing team, Windsor, CO</span></div>'
    hero_html = (f'<section class="ax-hero"><div class="ax-wrap"><p class="ax-crumbs"><a href="/">Home</a> / <a href="/blog">Blog</a></p>'
                 f'<h1>{E(p["title"])}</h1><p class="ax-lead">{E(p["excerpt"])}</p>{byline}</div></section>')
    art = (f'<section class="ax-sec"><div class="ax-wrap"><article class="ax-article"><img class="ax-article-img" src="{p["img"]}" alt="{A(p["title"])}" width="1200" height="675"/>'
           f'<div class="ax-prose">{render(p["body"])}</div>'
           f'<div class="ax-panel ax-mt"><h3>Want us to handle it?</h3><p class="ax-sub">We come to your home or workplace in Windsor, Fort Collins, Loveland, Greeley and nearby towns. Sonic Detail from $150. You provide water and power, we bring the rest.</p><div class="ax-mt">{btns()}</div></div>'
           f'</article></div></section>')
    more = sec(head('Keep reading', 'More from the blog') + '<div class="ax-posts">' + ''.join(card(q, 'h3') for q in others) + '</div>', soft=True)
    open(f'{R}/src/pages/blog/{p["slug"]}.html', 'w').write(page(hero_html, art, more, cta()))
    route = f'/blog/{p["slug"]}'
    e = meta.get(route, {}); e.update({'title': p['seo_title'], 'description': p['desc'], 'header': 'shared', 'footer': 'custom',
        'article': {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p['title'], "description": p['desc'],
                    "datePublished": p['date'], "dateModified": p['date'], "image": SITE + p['img'], "mainEntityOfPage": url,
                    "author": {"@type": "Organization", "name": "ACEE Mobile Detailing", "url": SITE + "/"},
                    "publisher": {"@id": f"{SITE}/#business"}}})
    meta[route] = e
    print('post', route, words(p), 'words')
json.dump(meta, open(f'{R}/src/pages.json', 'w'), indent=1)
