# ACEE Mobile Detailing website (aceepro.com rebuild)

Static site rebuilt from the live Lovable site (Dec 2026). No framework, no build server needed: `public/` is the finished site.

## Folders
- `src/partials/` shared `head.html`, `header.html` (nav), `footer.html`. Edit once, every page updates.
- `src/pages/` one file per page (body only, `{{> header}}` / `{{> footer}}` placeholders). Path = URL.
- `src/pages.json` per-page SEO: title, description, canonical, social tags, JSON-LD, sitemap on/off.
- `src/static/css/` `lovable.css` (original compiled styles) + `site.css` (our additions).
- `src/static/js/main.js` dropdown menus, mobile menu, package "what's included" toggles.
- `src/static/images/` photos with SEO file names (map in `src/images.json`).
- `originals/` untouched backup of every file pulled from the old Lovable site. Never edit.
- `public/` BUILD OUTPUT, do not edit by hand. Includes `sitemap.xml`, `robots.txt`.
- `tools/build.py` builds `src/` -> `public/`. `tools/seo.py` sets titles/descriptions/schema.

## Build
    python3 tools/seo.py       # only after changing SEO settings in it
    python3 tools/build.py --preview   # preview: adds noindex
    python3 tools/build.py             # launch build: no noindex

## Preview
https://acee-preview.bm-client-previews.workers.dev reads `public/` from `main` (about 1 minute delay).
Before launch: run the build WITHOUT `--preview`, point aceepro.com at the new host, and keep Lovable as a fallback.

## Content helpers (Dec 2026)
- `tools/localize.py` / `tools/local_content.json`: unique local sections on the 8 town pages.
- `tools/deepen.py` / `tools/deep_content.json`: extra content on service, package, about, contact and hub pages.
- `tools/gallery.py` / `tools/before_after.json`: before/after sliders (home widget, /gallery, service pages). Images in `src/static/images/before-after/`.
- After any change: `python3 tools/seo.py && python3 tools/build.py --preview`, then commit and push. The preview updates in about 15 seconds.
- House rules: no em dashes; Sonic is always "from $150"; hours Mon–Fri 8–5.

## Generated pages (Dec 15)
- Town pages: `python3 tools/towns.py` (content in `tools/towns.json` + `tools/local_content.json`). Do not hand-edit `src/pages/service-area/<town>.html`.
- Blog: `python3 tools/blog.py` (posts in `tools/blog_posts.py`), then `tools/seo.py`.
- Service/package pages were restyled once by `tools/polish_services.py` (marker `data-polished`); edit those pages directly now.
- Shared building blocks: `tools/components.py`, styles under `ax-` in `site.css`. Shared partials: `reviews.html`, `packages.html`.
- Full rebuild: `sh tools/build_all.sh` (writes `public/` for the preview AND `dist/` for the real site). Commit both.
- `dist/` is served at aceepro.com by the Cloudflare Worker `acee-site` once DNS is moved. `public/` stays the noindex preview.
