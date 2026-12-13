import re,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3];PUBLIC=ROOT/'public'
versions={name:hashlib.sha256((PUBLIC/name).read_bytes()).hexdigest()[:12] for name in ['style.css','catalog.js']}
for p in PUBLIC.glob('*.html'):
    if p.name.startswith('google'):continue
    s=p.read_bytes().decode('utf-8')
    for name,v in versions.items():s=re.sub(re.escape(name)+r'(?:\?v=[a-z0-9]+)?',name+'?v='+v,s)
    p.write_bytes(s.encode('utf-8'))
print(versions)
