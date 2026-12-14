# ACEE Mobile Detailing site, phase 1 (exact copy of aceepro.com)

Pulled Dec 14 2026 from the live Lovable site with TinyFish (Branson approved). Nothing on the live site, Lovable or domain was changed.

- `public/` is the finished static site: 51 pages + 404, same URLs, wording, prices, layout and Lovable's own compiled CSS.
- Images, the BBB seal, Google Map and YouTube embeds still load from aceepro.com/Google/YouTube (hotlinked). Before launch the ~40 photos in aceepro.com/assets must be copied into `public/assets/` (Lovable GitHub export or Amos's originals).
- Preview-only changes: `noindex` robots meta on every page, Facebook pixel and Google site-verification left out. Remove noindex + re-add those at launch.
- Recreated by hand (not in the scraped HTML): Services/More nav dropdowns, mobile menu, and the Deluxe/Signature "Included with..." dropdown lists (read from the live site by clicking them open).
- Rebuild: `python3 tools/build.py` (reads `scrape/pages.json`, `scrape/accordions.json`, `tools/site.js`; paths inside are /home/user/..., adjust).
- Deploy: any static host. Plan is a private GitHub repo + Cloudflare (Branson's account).
