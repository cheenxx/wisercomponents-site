import json,urllib.request,concurrent.futures,datetime,re,sys,hashlib
from pathlib import Path
D=Path(__file__).parent;ROOT=D.parents[2]
files=[p.name for p in (ROOT/'public').glob('*.html') if not p.name.startswith('google')]+['catalog.js','style.css','sitemap.xml']
def get(file):
    path='' if file=='index.html' else file[:-5] if file.endswith('.html') else file
    url='https://wisercomponents.com/'+path
    try:
        with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'WiserComponents-release-verification','Cache-Control':'no-cache'}),timeout=30) as r:
            raw=r.read(); status=r.status
        if file.endswith(('.webp','.png','.jpg','.pdf')):
            return {'url':url,'status':status,'matches_local':hashlib.sha256(raw).digest()==hashlib.sha256((ROOT/'public'/file).read_bytes()).digest()}
        data=raw.decode('utf-8')
        expected=(ROOT/'public'/file).read_text(encoding='utf-8')
        # Cloudflare inserts its configured analytics script at the edge. Preserve
        # that setting and compare all deployed source content after removing only it.
        normalized=re.sub(r'<script\b[^>]*src="https://static\.cloudflareinsights\.com/[^>]*>.*?</script>\s*','',data,flags=re.S)
        return {'url':url,'status':status,'matches_local':normalized.replace('\r\n','\n')==expected.replace('\r\n','\n'),'edge_analytics_injected':normalized!=data}
    except Exception as e:return {'url':url,'error':str(e),'matches_local':False}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:results=list(pool.map(get,files))
report={'checkedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'results':results,'all_match':all(x['matches_local'] for x in results)}
(ROOT/'operations/reports/2026-12-13-taxonomy-deployment.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2));raise SystemExit(not report['all_match'])
