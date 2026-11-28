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
# the name, one span per letter (they jump in turn on hover)
html = html.replace('{{name}}', ''.join(f'<span style="--n:{i}" aria-hidden="true">{c}</span>' for i, c in enumerate('vicstyles')))
# 40 bars of the decorative equaliser, each with its own phase
html = html.replace('{{viz}}', ''.join(f'<i style="--d:{(i * 37 % 100) / 100:.2f}"></i>' for i in range(40)))
(root / 'site/index.html').write_text(html)
print('site/index.html written')
