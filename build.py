#!/usr/bin/env python3
"""Builds site/index.html from template.html, inlining the Simple Icons SVGs (CC0) from icons/."""
import re, pathlib
root = pathlib.Path(__file__).parent
def icon(name):
    svg = (root / 'icons' / f'{name}.svg').read_text()
    path = re.search(r'<path d="([^"]+)"', svg).group(1)
    return f'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="{path}"/></svg>'
html = (root / 'template.html').read_text()
html = re.sub(r'\{\{icon:(\w+)\}\}', lambda m: icon(m.group(1)), html)
(root / 'site/index.html').write_text(html)
print('site/index.html written')
