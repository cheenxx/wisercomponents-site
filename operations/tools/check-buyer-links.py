from pathlib import Path
from lxml import html
from urllib.parse import urlsplit,unquote
root=Path('public');missing=[]
for p in root.glob('*.html'):
 t=html.parse(str(p))
 for href in t.xpath('//@href|//@src'):
  u=urlsplit(href)
  if u.scheme or u.netloc or not u.path:continue
  target=root/unquote(u.path.lstrip('/'))
  if not target.exists() and target.suffix:missing.append((p.name,href))
assert not missing,missing[:20]
print('All local HTML asset and document links resolve')
