import json,hashlib,subprocess
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,unquote
from collections import Counter
from lxml import html
import openpyxl
D=Path(__file__).parent;ROOT=D.parents[2];PUBLIC=ROOT/'public'
cfg=json.loads((ROOT/'operations/catalog-taxonomy.json').read_text(encoding='utf-8'))
cats={c['id']:c for c in cfg['categories']};types={t['id']:t for t in cfg['types']};products={p['page']:p for p in cfg['products']}
wb=openpyxl.load_workbook(ROOT/'operations/catalog.xlsx');old=openpyxl.load_workbook(ROOT/'operations/research/2026-12-13-power/catalog-taxonomy-before.xlsx')
errors=[]
def ck(ok,msg):
    if not ok:errors.append(msg)
ck(len(cats)==6 and len(types)==21 and len(products)==130,'catalog counts')
ck(list(wb['替代关系'].values)==list(old['替代关系'].values),'relations changed')
for name in ['参数','技术资料','电力应用BOM','供应证据','行业依据']:ck(list(wb[name].values)==list(old[name].values),'unexpected sheet edit '+name)
rows={r[11]:r for r in list(wb['物料'].values)[4:]}
for page,p in products.items():
    row=rows[page];ck(row[2:4]==(p['manufacturer'],p['mpn']),'key '+page)
    ck(row[4]==cats[p['categoryId']]['label'] and row[5]==types[p['typeId']]['label'],'Excel classification '+page)
    labels={i['id']:i['label'] for i in cfg['industries']};ck((row[9] or '')==' | '.join(labels[i] for i in p['industries']),'Excel industry '+page)
catalog=html.parse(str(PUBLIC/'components.html'));cards=catalog.xpath('//*[@class="product-card"]');ck(len(cards)==79,'card count')
seen=[];candidate_keys=set()
for card in cards:
    page=card.xpath('./a/@href')[0];p=products[page];seen.append(page)
    ck(card.get('data-type')==p['typeId'],'card type '+page)
    ck(card.getparent().getparent().get('data-section')==p['categoryId'],'card category '+page)
    ck(card.get('data-apps','').split()==p['industries'],'card industry '+page)
    ck(card.get('data-applications','').split()==p['applications'],'card application '+page)
    for c in json.loads(card.get('data-candidates','[]')):
        candidate_keys.add((c['manufacturer'],c['mpn']));ck(c['url'] in products,'candidate page '+c['mpn']);ck(c['mpn'].lower() in card.get('data-search'),'candidate searchable '+c['mpn'])
ck(len(set(seen))==79 and len(candidate_keys)==51,'unique originals/candidates')
ck(len(catalog.xpath('//*[@id="clear"]'))==1 and bool(catalog.xpath('//aside//*[@id="clear"]')),'clear control')
for f in PUBLIC.glob('*.html'):
    if f.name.startswith('google'):continue
    doc=html.parse(str(f));nav=doc.xpath('//nav//details[summary[normalize-space(.)="Components"]]/div/a/@href')
    ck(set(nav)=={'components.html'}|{'components.html?category='+c for c in cats},'navigation '+f.name)
    ck(len(doc.xpath('//link[@rel="canonical"]'))==1,'canonical '+f.name)
    for href in doc.xpath('//@href|//@src'):
        u=urlsplit(href)
        if u.scheme or u.netloc or not u.path:continue
        path=PUBLIC/unquote(u.path.lstrip('/'))
        if not path.suffix and not path.exists():path=path.with_suffix('.html')
        ck(path.exists(),'missing asset '+f.name+' '+href)
        if u.path=='components.html':
            for key,valid in [('category',cats),('type',types),('industry',{i['id']:i for i in cfg['industries']}),('application',{i['id']:i for i in cfg['applications']})]:
                value=parse_qs(u.query).get(key,[''])[0]
                if value:ck(value in valid,'invalid query '+f.name+' '+href)
    if f.name in products:
        p=products[f.name];crumb=doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," crumb ")]')[0]
        ck(types[p['typeId']]['label'] in crumb.text_content(),'breadcrumb '+f.name)
        prior=html.fromstring(subprocess.check_output(['git','show','HEAD:public/'+f.name],cwd=ROOT))
        for id_ in ['specifications','documents']:
            a=doc.xpath(f'//*[@id="{id_}"]')[0];b=prior.xpath(f'//*[@id="{id_}"]')[0]
            ck(' '.join(a.text_content().split())==' '.join(b.text_content().split()),'preserved '+id_+' '+f.name)
            ck(a.xpath('.//@href')==b.xpath('.//@href'),'preserved links '+f.name)
        ck(doc.xpath('//*[contains(@class,"device-photo")]//img/@src')==prior.xpath('//*[contains(@class,"device-photo")]//img/@src'),'preserved image '+f.name)
    for card in doc.xpath('//*[@class="product-card"]'):
        page=next((x for x in card.xpath('.//a/@href') if x in products),None)
        if page:ck(card.get('data-apps','').split()==products[page]['industries'],'copied card tags '+f.name)
    for text in doc.xpath('//small/text()'):
        ck(text!='TVS protection','legacy type label '+f.name)
data={'errors':errors,'originals':79,'candidates':51,'relations':54,'categories':6,'types':21,'industries':dict(Counter(i for p in cfg['products'] if p['role']=='原厂' for i in p['industries'])),'applications':dict(Counter(i for p in cfg['products'] if p['role']=='原厂' for i in p['applications'])),'taggedOriginals':sum(bool(p['applications']) for p in cfg['products'] if p['role']=='原厂')}
(D/'verification.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8');print(json.dumps(data,ensure_ascii=False));raise SystemExit(bool(errors))
