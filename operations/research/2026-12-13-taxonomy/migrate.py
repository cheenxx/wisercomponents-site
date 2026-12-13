"""Build the reviewed catalog taxonomy without changing part IDs or qualification records."""
import json,copy,re,hashlib
from pathlib import Path
from urllib.parse import urlsplit,parse_qs,urlencode
from lxml import html,etree
import openpyxl
D=Path(__file__).parent;ROOT=D.parents[2];PUBLIC=ROOT/'public';WORK=ROOT/'operations/research/2026-12-13-power'
taxonomy=json.loads((D/'taxonomy.json').read_text(encoding='utf-8'))
apps=json.loads((D/'applications.json').read_text(encoding='utf-8'))
cats={x['id']:x for x in taxonomy['categories']};types={x['id']:x for x in taxonomy['types']}
industry={x['id']:x for x in apps['industries']};application={x['id']:x for x in apps['applications']}
bykey={(x['manufacturer'],x['mpn']):x for x in taxonomy['products']};bypage={x['page']:x for x in taxonomy['products']}
appmap={(x['manufacturer'],x['mpn']):x for x in apps['products']}
aliases={a:c['id'] for c in cats.values() for a in [c['id'],c['label']]+c['aliases']}
book=ROOT/'operations/catalog.xlsx';before=WORK/'catalog-taxonomy-before.xlsx'
assert not before.exists(),'Baseline exists; do not re-run migration over edited files'
assert hashlib.sha256(book.read_bytes()).hexdigest()==taxonomy['sourceWorkbookSha256'],'Workbook changed since classification audit'
before.write_bytes(book.read_bytes());wb=openpyxl.load_workbook(book);edits=[]
def put(sheet,r,c,v):
    cell=wb[sheet].cell(r,c)
    if cell.value!=v:edits.append({'sheet':sheet,'cell':cell.coordinate,'value':v})
def app_for(p):return appmap.get((p['manufacturer'],p['mpn']),{'applications':[],'industries':[],'publicNote':'Application suitability requires a separate engineering review; a related original part is not an approval.'})
relations={}
for row in list(wb['替代关系'].values)[4:]:
    relations.setdefault(row[9],[]).append({'manufacturer':row[3],'mpn':row[4],'url':row[10]})
for r in range(5,wb['物料'].max_row+1):
    p=bykey[(wb['物料'].cell(r,3).value,wb['物料'].cell(r,4).value)];a=app_for(p)
    put('物料',r,5,cats[p['categoryId']]['label']);put('物料',r,6,types[p['typeId']]['label'])
    put('物料',r,10,' | '.join(industry[x]['label'] for x in a['industries']) or None)
    p['role']=wb['物料'].cell(r,2).value;p['industries']=a['industries'];p['applications']=a['applications'];p['applicationNote']=a['publicNote']
    if a.get('sourceUrl'):p['applicationSource']=a['sourceUrl']
    if any(e['sheet']=='物料' and re.search(r'\d+$',e['cell']).group()==str(r) for e in edits) and wb['物料'].cell(r,1).value=='保留':put('物料',r,1,'修改')
put('填写指南',5,2,'2026-12-13：六类导航、21个Product type。稳定ID、旧名别名和应用依据见operations/catalog-taxonomy.json。')
put('填写指南',11,2,'行业标签仅录有条件应用参考，用 | 分隔；空白表示尚未分配，不等于不适用。候选不继承原厂应用批准。具体应用、参数属性和来源按厂家+完整MPN记录于operations/catalog-taxonomy.json；图片/PDF保持既有路径。')
typealiases={a:t for t in types.values() for a in t['aliases']}
for r in range(7,wb['电力核心清单'].max_row+1):
    old=wb['电力核心清单'].cell(r,4).value
    if old in typealiases:put('电力核心清单',r,4,typealiases[old]['label'])
config={'schemaVersion':1,'categories':list(cats.values()),'types':list(types.values()),'industries':apps['industries'],'applications':apps['applications']}
catalog_data={**config,'products':taxonomy['products'],'applicationReview':apps['products'],'counts':taxonomy['counts']}
(ROOT/'operations/catalog-taxonomy.json').write_text(json.dumps(catalog_data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(WORK/'taxonomy-catalog-changes.json').write_text(json.dumps(edits,ensure_ascii=False,indent=2),encoding='utf-8')
def link(parent,text,href,cls=None):
    a=etree.SubElement(parent,'a',href=href);a.text=text
    if cls:a.set('class',cls)
    return a
def save(doc,path):path.write_bytes(etree.tostring(doc,method='html',encoding='utf-8',doctype='<!doctype html>'))
docs={p.name:html.parse(str(p)) for p in PUBLIC.glob('*.html') if not p.name.startswith('google')}
catalog=docs['components.html']
cards={a.xpath('.//a/@href')[0]:a for a in catalog.xpath('//*[@class="product-card"]')}
assert len(cards)==79
for name,doc in docs.items():
    # Update every common navigation and every existing category link.
    for nav in doc.xpath('//nav//details[summary[normalize-space(.)="Components"]]/div'):
        nav.clear();link(nav,'All components','components.html')
        for c in cats.values():link(nav,c['label'],'components.html?'+urlencode({'category':c['id']}))
    for a in doc.xpath('//a[@href]'):
        u=urlsplit(a.get('href'));q=parse_qs(u.query)
        if u.path=='components.html' and q.get('category') and q['category'][0] in aliases:
            cid=aliases[q['category'][0]];q['category']=[cid]
            a.set('href',u.path+'?'+urlencode(q,doseq=True))
            if not len(a) and (a.text or '').strip() in aliases:a.text=cats[cid]['label']
    # All copies of original product cards use the same reviewed dimensions.
    for card in doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," product-card ")]'):
        pages=card.xpath('.//a/@href');p=next((bypage[x] for x in pages if x in bypage),None)
        if not p:continue
        a=app_for(p);t=types[p['typeId']]
        card.set('data-type',t['id']);card.set('data-family',t['label']);card.set('data-apps',' '.join(a['industries']));card.set('data-applications',' '.join(a['applications']))
        card.set('data-candidates',json.dumps(relations.get(p['page'],[]),ensure_ascii=False))
        extra=' '.join([t['label']]+t['aliases']+[str(v) for v in p['attributes'].values()])
        card.set('data-search',(card.get('data-search','')+' '+extra).lower())
    p=bypage.get(name)
    if p:
        c=cats[p['categoryId']];t=types[p['typeId']];a=app_for(p)
        crumb=doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," crumb ")]')
        if crumb:
            crumb=crumb[0];crumb.clear();crumb.set('class','crumb');link(crumb,'Components','components.html').tail=' / '
            link(crumb,c['label'],'components.html?category='+c['id']).tail=' / '
            link(crumb,t['label'],'components.html?'+urlencode({'category':c['id'],'type':t['id']}))
        overview=doc.xpath('//*[@id="overview"]')
        if overview:
            overview=overview[0]
            for old in overview.xpath('.//a[contains(concat(" ",normalize-space(@class)," ")," tag ")]'):
                par=old.getparent();par.remove(old)
                if len(par)==0 and not (par.text or '').strip():par.getparent().remove(par)
            tags=etree.SubElement(overview,'div',{'class':'application-tags'})
            for iid in a['industries']:link(tags,industry[iid]['label'],'industry-'+iid+'.html','tag').tail=' '
            for aid in a['applications']:link(tags,application[aid]['label'],'components.html?application='+aid,'tag').tail=' '
            para=etree.SubElement(overview,'p',{'class':'application-note'});para.text=a['publicNote']
            if a['applications']:para.text+=' Application references require validation for the target design.'
            elif p['role']=='原厂':para.text+=' Browse all components for parts without an application tag.'
    # The catalog is a selected range rather than a complete industry BOM.
    if name in ['industry-ai.html','industry-energy.html','industry-industrial.html']:
        intro=doc.xpath('//main//*[contains(concat(" ",normalize-space(@class)," ")," sector ")]')
        if intro:
            para=etree.Element('p',{'class':'catalog-scope'});para.text='Selected component references for these applications. This catalog is not a complete system BOM; operating conditions and qualification determine suitability.';intro[0].insert(0,para)
    if name=='industry-ai.html':
        for grid in doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," sector-parts ")]//div[@class="product-grid"]'):
            grid.clear();grid.set('class','product-grid')
            for p in taxonomy['products']:
                if p['role']=='原厂' and 'server-power' in p['applications']:grid.append(copy.deepcopy(cards[p['page']]))
        for ul in doc.xpath('//ul[@class="application-links"]'):
            ul.clear();ul.set('class','application-links')
            for cid,note in [('power-management','PFC and resonant control for suitable server supply architectures.'),('power-semiconductors','Switching and rectification with voltage and thermal validation.')]:
                li=etree.SubElement(ul,'li');link(li,cats[cid]['label'],'components.html?'+urlencode({'category':cid,'industry':'ai'}));etree.SubElement(li,'small').text=note
# Rebuild category groups without altering product identities or relation links.
groups=catalog.xpath('//*[@data-section]');parent=groups[0].getparent();start=parent.index(groups[0])
for group in groups:parent.remove(group)
for i,c in enumerate(cats.values()):
    section=etree.Element('section',{'class':'product-group','data-section':c['id']});etree.SubElement(section,'h2').text=c['label'];grid=etree.SubElement(section,'div',{'class':'product-grid'})
    for page,card in cards.items():
        if bypage[page]['categoryId']==c['id']:grid.append(card)
    parent.insert(start+i,section)
aside=catalog.xpath('//aside[@class="browse"]')[0];aside.clear();aside.set('class','browse');etree.SubElement(aside,'h2').text='Product categories'
for c in [{'id':'','label':'All components'}]+list(cats.values()):etree.SubElement(aside,'button',{'type':'button','data-cat':c['id'],'aria-pressed':str(not c['id']).lower()}).text=c['label']
for id_,label,items,all_ in [('family','Product type',list(types.values()),'All product types'),('industry','Industry',apps['industries'],'All industries'),('application','Application',apps['applications'],'All applications')]:
    lab=etree.SubElement(aside,'label');lab.text=label;sel=etree.SubElement(lab,'select',id=id_);etree.SubElement(sel,'option',value='').text=all_
    for item in items:etree.SubElement(sel,'option',value=item['id']).text=item['label']
etree.SubElement(aside,'p',{'class':'filter-help'}).text='Application tags are selection references, not proof of customer use or approved substitutions. Untagged parts remain in All components.'
catalog.xpath('//*[@id="lookup"]')[0].set('placeholder','Part number, manufacturer or product type')
form=catalog.xpath('//*[@id="component-search"]')[0];chips=etree.Element('div',{'id':'active-filters','aria-label':'Active filters'});form.addnext(chips)
data=etree.SubElement(catalog.xpath('//body')[0],'script',{'id':'catalog-config','type':'application/json'});data.text=json.dumps(config,ensure_ascii=False).replace('</','<\/')
# Config must appear before the deferred-free catalog.js executes.
script=catalog.xpath('//script[contains(@src,"catalog.js")]')[0];data.getparent().remove(data);script.addprevious(data)
for name,doc in docs.items():save(doc,PUBLIC/name)
css='''\n/* Catalog taxonomy and application filters */
.browse label{display:block;margin-top:18px}.browse select{width:100%;max-width:100%}.filter-help,.application-note,.catalog-scope{font-size:14px;line-height:1.55;color:var(--muted)}
#active-filters{display:flex;flex-wrap:wrap;gap:8px;margin-block:12px}.filter-chip{font:inherit;font-size:13px;border:1px solid var(--line);border-radius:16px;padding:5px 10px;background:#f4f7f8;cursor:pointer}.candidate-match{padding:10px 14px;border-top:1px solid var(--line);font-size:13px;overflow-wrap:anywhere}.application-tags{display:flex;flex-wrap:wrap;gap:6px}
'''
with (PUBLIC/'style.css').open('ab') as f:f.write(css.encode('utf-8'))
(D/'migration.json').write_text(json.dumps({'cellsChanged':len(edits),'publicPages':len(docs),'categories':6,'productTypes':21,'originals':79,'candidates':51,'candidateApplications':'Not inherited; review required'},indent=2),encoding='utf-8')
print('Migrated',len(docs),'HTML pages;',len(edits),'workbook edits prepared')
