#!/bin/sh
# Rebuild everything: preview (public/, noindex) and launch (dist/, indexable).
set -e
cd "$(dirname "$0")/.."
python3 tools/towns.py >/dev/null
python3 tools/blog.py >/dev/null
python3 tools/gallery.py >/dev/null
python3 tools/seo.py >/dev/null
python3 tools/build.py --preview
python3 tools/build.py
