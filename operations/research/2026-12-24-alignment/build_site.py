"""Apply the sourcing alignment to public pages and prepare an auditable XLSX edit payload."""
import json,re,html,csv,copy
from pathlib import Path
from urllib.parse import quote
from lxml import html as LH
B=Path(__file__).parent; P=Path('public'); e=html.escape
load=lambda f:json.loads((B/f).read_text(encoding='utf-8-sig'))
original=load('catalog-before.json'); tax=load('taxonomy-before.json'); additions=load('new-products.json')
media=load('media-map.json') if (B/'media-map.json').exists() else {}
for p in additions:
 for family,m in media.items():
  if p['mpn'].startswith(family):p.update(m)
 if p['mfr']=='KYOCERA AVX' and p['typeId']=='mlcc':p.update(media['MLCC_AVX'])
 p['summary']='; '.join(str(v) for k,v in p['params'][:3])
tax['applicationReviewHistory']=[{'asOf':'2026-12-13','records':copy.deepcopy(tax['applicationReview'])}]
input_map={r[2]:r for r in load('alignment-input.json')['03_库存物料映射'][1:]}
labels={'ai':'AI data center power chain','energy':'Power conversion & energy','industrial':'Industrial automation & measurement','metering':'Power protection & metering','lighting':'LED drivers & lighting power'}
pages={'ai':'industry-ai.html','energy':'industry-energy.html','industrial':'industry-industrial.html','metering':'industry-metering.html','lighting':'industry-lighting.html'}
apps={'ai':'server-power','energy':'power-conversion','industrial':'industrial-control','metering':'protection-metering','lighting':'led-power'}
tax['industries']=[{'id':k,'label':v,'aliases':{'ai':['AI & data centers'],'energy':['Power electronics'],'industrial':['Industrial electronics']}.get(k,[])} for k,v in labels.items()]
tax['applications'] += [{'id':'protection-metering','label':'Protection relays & energy metering'},{'id':'led-power','label':'LED power supplies'}]
material={r[11]:list(r) for r in original['物料'][4:]}; params={}; docs={}
for r in original['参数'][4:]:params.setdefault(r[1],[]).append([r[3],r[4]])
for r in original['技术资料'][4:]:docs.setdefault(r[1],[]).append([r[3],r[4]])
edits=[]; append={'物料':[],'参数':[],'技术资料':[]}; review=[]
for n,r in enumerate(original['参数'],1):
 if len(r)>4 and r[2]=='GD32F103RBT6' and r[3] and re.search(r'\bS?RAM\b',r[3],re.I):
  edits.append({'sheet':'参数','cell':f'E{n}','value':'20KB'})
  params[r[1]]=[[k,'20KB' if re.search(r'\bS?RAM\b',k,re.I) else v] for k,v in params[r[1]]]
for p in tax['products']:
 if p['mpn']=='GD32F103RBT6':p['attributes']['ramSize']='20KB'
def slug(s):return re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
def save(path,s):Path(path).write_text(s,encoding='utf8')
def parse(path):return LH.fromstring(Path(path).read_bytes())
def replace_element(text,xpath,new):
 tree=LH.fromstring(text); found=tree.xpath(xpath)
 if found:
  old=found[0]; old.getparent().replace(old,LH.fromstring(new))
  return '<!doctype html>\n'+LH.tostring(tree,encoding='unicode')
 return text
template=(P/'original-texas-instruments-ucc28180dr.html').read_text(encoding='utf8')
header=re.search(r'<header>.*?</header>',template,re.S).group(); footer=template[template.index('<footer'):]
def page(title,body):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="format-detection" content="telephone=no"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+e(title)+' | WiserComponents</title><link rel="stylesheet" href="style.css?v=34d0590b12ea"><link rel="stylesheet" href="buyer-improvements.css?v=20261219-layout2"><link rel="stylesheet" href="sourcing-alignment.css?v=20261224"></head><body>'+header+'<main>'+body+'</main>'+footer
def tags(ids):return '<div class="application-tags">'+''.join(f'<a class="tag" href="{pages[i]}">{e(labels[i])}</a>' for i in ids)+'</div>'
for i,p in enumerate(tax['products']):
 r=material[p['page']]; typ=p['typeId']; ids=[]
 # Tags indicate relevant board functions, never operating-voltage or qualification approval.
 if typ in ['mlcc','tantalum-capacitors','dc-dc-regulator-ics','precision-amplifiers','rs-485-transceivers','tvs-diodes','microcontrollers','spi-nor-flash']:
  ids=['energy','industrial']
 elif typ in ['isolated-amplifiers','isolated-delta-sigma-modulators','gate-drivers','isolated-dc-dc-modules']:ids=['energy','industrial','ai']
 else:ids=['energy']
 if typ in ['pfc-controllers','llc-resonant-controllers','sic-schottky-diodes','sic-mosfets','film-capacitors']:ids+=['ai']
 if typ in ['mlcc','tantalum-capacitors']:
  note='For local auxiliary rails and filtering only. Match effective capacitance, DC bias, ripple, surge, temperature and voltage derating to the actual rail; nominal voltage is not a 48/54 V bus approval.'
 elif typ=='tvs-diodes':note='For appropriately rated field or auxiliary interfaces. Match stand-off and clamp voltage, surge waveform and upstream impedance; these parts are not mains surge arresters.'
 elif typ=='dc-dc-regulator-ics':note='For auxiliary DC rails within the input range; LM2596 references must not be connected directly to a 48/54 V bus.'
 else:note=p.get('applicationNote','Validate electrical, thermal, mechanical and firmware requirements for the target design.')
 if typ in ['precision-amplifiers','rs-485-transceivers','microcontrollers','spi-nor-flash','isolated-amplifiers','isolated-delta-sigma-modulators']:ids+=['metering']
 if typ in ['mlcc','tantalum-capacitors','tvs-diodes','fast-recovery-rectifiers','silicon-schottky-rectifiers','dc-dc-regulator-ics']:ids+=['lighting']
 ids=list(dict.fromkeys(ids)); p['industries']=ids;p['applications']=list(dict.fromkeys([apps[x] for x in ids]+[a for a in p.get('applications',[]) if a=='motor-drives']))
 p['applicationNote']=note
 r[9]='; '.join(labels[x] for x in ids)
 rowno=next(n for n,row in enumerate(original['物料'],1) if len(row)>11 and row[11]==p['page'])
 edits.append({'sheet':'物料','cell':f'J{rowno}','value':r[9]})
 source=input_map.get(p['mpn']); review.append([p['mpn'],p['manufacturer'],r[9],note,source[9] if source else None,source[10] if source else None,source[11] if source else None,source[12] if source else None,p.get('applicationSource',''),'2026-12-24'])
 # Replace application tags/notes but preserve all original relationship and technical content.
 path=P/p['page']; text=path.read_text(encoding='utf8'); tree=LH.fromstring(text)
 if p['mpn'] in ['GD32F103RBT6','STM32F103RBT6']:
  for dt in tree.xpath('//*[@id="specifications"]//dt'):
   dd=dt.getnext()
   known=dict(params[p['page']])
   if dd is not None and dt.text_content() in known:dd.text=known[dt.text_content()]
  for tr in tree.xpath('//tr'):
   if re.search(r'\bS?RAM\b',tr.text_content(),re.I):
    for cell in tr.xpath('./td'):
     if cell.text_content().strip() in ['64KB','64 KB']:cell.text='20KB'
 for node in tree.xpath('//*[@id="overview"]//*[contains(concat(" ",normalize-space(@class)," ")," application-tags ") or contains(concat(" ",normalize-space(@class)," ")," application-note ")]'):
  node.getparent().remove(node)
 overview=tree.xpath('//*[@id="overview"]')
 if overview:
  overview[0].append(LH.fromstring(tags(ids)));overview[0].append(LH.fromstring('<p class="application-note">'+e(note)+'</p>'))
 save(path,'<!doctype html>\n'+LH.tostring(tree,encoding='unicode'))
for p in additions:
 mpn=p['mpn']; p.setdefault('page','original-'+slug(p['mfr'])+'-'+slug(mpn)+'.html')
 p.setdefault('image','images/alignment/'+slug(mpn)+'.webp')
 p.setdefault('imageCaption','Manufacturer package rendering; illustrative, not a photograph of supplied stock.')
 cat=next(c['label'] for c in tax['categories'] if c['id']==p['categoryId'])
 if not any(t['id']==p['typeId'] for t in tax['types']):tax['types'].append({'id':p['typeId'],'label':p['typeLabel'],'categoryId':p['categoryId'],'aliases':[]})
 inds=p['industries']; descriptions=p['description']; summary=p['summary']
 p['applications']=[apps[x] for x in inds]
 r=['新增','原厂',p['mfr'],mpn,cat,p['typeLabel'],p['name'],summary,descriptions,'; '.join(labels[x] for x in inds),p['image'],p['page']]
 material[p['page']]=r;append['物料'].append(r);params[p['page']]=p['params'];docs[p['page']]=[['Manufacturer product information',p['url']],['Manufacturer data sheet',p['datasheet']]]
 for k,v in p['params']:append['参数'].append(['新增',p['page'],mpn,k,v,'原厂资料；核查 2026-12-24；'+p['url']])
 for k,v in docs[p['page']]:append['技术资料'].append(['新增',p['page'],mpn,k,v,'原厂资料；非库存或供货承诺；核查 2026-12-24'])
 attribute_keys={'Package':'package','Capacitance':'capacitance','Rated voltage':'ratedVoltage','Voltage rating':'ratedVoltage','Dielectric':'dielectric','Memory size':'memorySize','Memory':'memorySize','Supply voltage':'supplyVoltage','Operating temperature':'operatingTemperature','Input voltage':'inputVoltage','Clock frequency':'clockFrequency','ESR':'esr'}
 attributes={attribute_keys.get(k,slug(k).split('-')[0]+''.join(x.title() for x in slug(k).split('-')[1:])):v for k,v in p['params']}
 for key in ['capacitance','ratedVoltage']:
  if key in attributes:attributes[key]=attributes[key].replace('µ','u').replace(' ','')
 tax['products'].append({'manufacturer':p['mfr'],'mpn':mpn,'page':p['page'],'categoryId':p['categoryId'],'typeId':p['typeId'],'attributes':attributes,'attributeSources':{k:{'url':p['url'],'checkedAt':'2026-12-24'} for k in attributes},'role':'原厂','industries':inds,'applications':p.get('applications') or [apps[x] for x in inds],'applicationNote':p['limits'],'applicationSource':p['url']})
 review.append([mpn,p['mfr'],r[9],p['limits'],None,None,None,None,p['url'],'2026-12-24'])
 spec=''.join('<div><dt>'+e(str(k))+'</dt><dd>'+e(str(v))+'</dd></div>' for k,v in p['params'])
 body=f'<div class="wrap"><div class="crumb"><a href="components.html">Components</a> / <a href="components.html?category={p["categoryId"]}">{e(cat)}</a> / <a href="components.html?type={p["typeId"]}">{e(p["typeLabel"])}</a></div><section class="device-hero"><div class="device-media"><div class="device-photo"><img src="{p["image"]}" alt="{e(p["imageCaption"])}"></div><p class="source-caption">{e(p["imageCaption"])} <a href="{e(p.get("imageSource") or p["url"])}">Manufacturer source</a></p></div><div><p class="label"><a href="manufacturer-{slug(p["mfr"])}.html">{e(p["mfr"])}</a></p><h1>{e(mpn)}</h1><h2>{e(p["name"])}</h2><p>{e(summary)}</p><a class="btn" href="rfq.html?part={quote(mpn)}">Request a quote ↗</a></div></section><div class="section-links"><a href="#overview">Overview</a><a href="#specifications">Specifications</a><a href="#documents">Documents</a></div><section class="product-block" id="overview"><h2>Product overview</h2><p>{e(descriptions)}</p>{tags(inds)}<p class="application-note">{e(p["limits"])}</p><p>Catalog reference for sourcing enquiries. Stock, traceability and delivery are confirmed for each request.</p></section><section class="product-block" id="specifications"><h2>Technical specifications</h2><dl class="param-list">{spec}</dl></section><section class="product-block" id="documents"><h2>Technical documents</h2>'+''.join(f'<a class="doclink" href="{e(u)}">{e(n)} ↗</a>' for n,u in docs[p['page']])+'<p class="document-note">Manufacturer sources checked 24 December 2026. Review the current data sheet and full ordering suffix before qualification.</p></section></div>'
 save(P/p['page'],page(mpn+' '+p['mfr'],body))
by_mpn={p['mpn']:p for p in sorted(tax['products'],key=lambda p:p['role']=='原厂')}
relations={}
for r in original['替代关系'][4:]:relations.setdefault(r[9],[]).append({'manufacturer':r[3],'mpn':r[4],'url':r[10]})
def card(p):
 r=material[p['page']]; cs=relations.get(p['page'],[]); text=' '.join(str(x or '') for x in [p['mpn'],p['manufacturer'],r[5],r[6],r[7],*p.get('attributes',{}).values(),*[c['mpn'] for c in cs]])
 return f'<article class="product-card" data-family="{e(r[5])}" data-apps="{" ".join(p["industries"])}" data-type="{p["typeId"]}" data-applications="{" ".join(p["applications"])}" data-search="{e(text.lower())}" data-attributes="{e(json.dumps(p.get("attributes",{}),ensure_ascii=False))}" data-candidates="{e(json.dumps(cs,ensure_ascii=False))}"><a href="{p["page"]}"><div class="product-photo"><img loading="lazy" src="{e(r[10])}" alt="{e(p["manufacturer"]+" "+p["mpn"])}"></div><div class="card-copy"><small>{e(p["manufacturer"])}</small><h3>{e(p["mpn"])}</h3><p>{e(r[6])}</p><span>{e(r[7])}</span></div></a>'+ (f'<a class="candidate-badge" href="{p["page"]}">{len(cs)} second-source candidate'+('s' if len(cs)>1 else '')+' to review →</a>' if cs else '')+'</article>'
def grid(mpns):return '<div class="product-grid">'+''.join(card(by_mpn[m]) for m in mpns if m in by_mpn)+'</div>'
def links(items):return '<ul class="application-links">'+''.join(f'<li><a href="{u}">{e(t)}</a><small>{e(d)}</small></li>' for u,t,d in items)+'</ul>'
def section(h,t):return '<section class="alignment-section"><h2>'+e(h)+'</h2>'+t+'</section>'
def mast(h,lead):return '<section class="mast"><div class="wrap"><a class="industry-back" href="industries.html">Industries</a><h1>'+e(h)+'</h1><p>'+e(lead)+'</p></div></section>'
def endcta():return '<section class="alignment-cta"><div><h2>Working around a component gap?</h2><p>Send the full ordering code, quantity, required date and board function. We will confirm sourcing options and the evidence needed for your build.</p></div><a class="btn" href="rfq.html">Send your shortage list ↗</a></section>'
topics=[('collection-high-capacitance-mlcc.html','High-capacitance & high-voltage MLCCs','Match capacitance at operating bias, case size and temperature.'),('collection-tantalum.html','Tantalum capacitors','Compare MnO₂ and polymer technologies, surge limits and rail derating.'),('collection-power-semiconductors.html','SiC, IGBTs & rectifiers','Separate active design references from legacy lifecycle sourcing.'),('collection-power-control.html','PFC, LLC & gate drive','Select by topology, sensing, isolation and power-stage requirements.'),('collection-stm32f103.html','STM32F103 & Asian candidates','Review exact packages and firmware migration before any substitution.')]
topic_links=links(topics)
# Rebuild catalog cards and config in place, retaining the existing search controls and buyer UI.
path=P/'components.html'; tree=parse(path)
for group in tree.xpath('//section[@class="product-group"]'):
 group.xpath('.//div[@class="product-grid"]')[0].getparent().remove(group.xpath('.//div[@class="product-grid"]')[0])
 group.append(LH.fromstring('<div class="product-grid">'+''.join(card(p) for p in tax['products'] if p['role']=='原厂' and p['categoryId']==group.get('data-section'))+'</div>'))
tree.xpath('//*[@id="catalog-config"]')[0].text=json.dumps({k:tax[k] for k in ['categories','types','industries','applications']},ensure_ascii=False)
save(path,'<!doctype html>\n'+LH.tostring(tree,encoding='unicode'))
# Manufacturer indexes retain all original and candidate links under existing filenames.
for mfr in sorted({p['mfr'] for p in additions}):
 name='manufacturer-'+slug(mfr)+'.html'; selection=[p for p in tax['products'] if p['manufacturer']==mfr or (mfr=='Winbond' and p['manufacturer'].startswith('Winbond'))]
 save(P/name,page(mfr+' components',mast(mfr,'Manufacturer component references for OEM sourcing enquiries.')+'<div class="wrap sector">'+grid([p['mpn'] for p in selection])+endcta()+'</div>'))
about=parse(P/'about.html')
for mfr in sorted({p['mfr'] for p in additions}):
 href='manufacturer-'+slug(mfr)+'.html'
 if not about.xpath('//a[@href="'+href+'"]'):
  grids=about.xpath('//*[@id="partners"]//div[@class="maker-grid"]')
  if grids:grids[-1].append(LH.fromstring('<article class="maker-card"><a href="'+href+'"><h3>'+e(mfr)+' ↗</h3><p>Manufacturer references for component sourcing and technical review.</p></a></article>'))
save(P/'about.html','<!doctype html>\n'+LH.tostring(about,encoding='unicode'))
# Industry pages describe where parts sit in a board, with illustrative selections rather than complete BOMs.
ai=section('From the mains input to monitored distribution','<div class="system-blocks"><article><h3>Server PSU & power shelves</h3><p>PFC shapes the AC input current; LLC or another isolated converter supplies the rack bus. UCC28070PWR is an interleaved boost-PFC reference, while UCC256404DDBR addresses suitable LLC half bridges.</p></article><article><h3>BBU & 48/54 V distribution</h3><p>LM5069MM-2/NOPB manages hot-swap inrush and external-MOSFET stress. INA240A1PWR measures shunt current. A BBU also needs a battery charger, battery protection and control matched to its chemistry; these examples do not form a complete BBU.</p></article><article><h3>UPS & PDU monitoring</h3><p>Power switches, isolated sampling and metering ADCs support conversion and monitoring. ADS131M04IPWR requires an appropriate analog front end and system isolation for mains measurements.</p></article></div>')
ai+=section('The sourcing boundary','<p>Our AI data center coverage is the power chain: server PSU, BBU auxiliary and protection circuits, power shelves, data center UPS and PDU electronics. GPU, HBM, DRAM, accelerator-core VRM, DrMOS and multiphase processor power are outside this catalog.</p><p>High-voltage SiC and film capacitors belong to suitable front ends or DC links. Low-voltage MLCC and tantalum parts belong on appropriately rated auxiliary rails. Confirm insulation, cooling and transient headroom for each design.</p>')
ai+=section('Power-chain product references',grid(['UCC28070PWR','UCC28180DR','UCC256404DDBR','LM5069MM-2/NOPB','INA240A1PWR','ADS131M04IPWR','C3D10065A','C3M0075120K','UCC21750QDWRQ1','UCC14141QDWNRQ1','AMC1301DWVR','B32716H8306K000']+[p['mpn'] for p in additions if p['categoryId']=='capacitors']))
ai+=section('Higher-voltage distribution: an architecture watch','<p>800 V DC distribution is an architecture topic, not evidence that a particular part is scarce. A bus rating alone does not qualify a switch, driver, capacitor or isolation barrier. GaN, 1500/1700 V devices and large SiC modules are not added as a complete solution here.</p><a href="shortage-watch.html#architecture">Read the architecture and sourcing notes →</a>')
save(P/'industry-ai.html',page(labels['ai'],mast(labels['ai'],'Components for server PSU, BBU, power shelves and data center UPS/PDU electronics.')+'<div class="wrap sector">'+ai+topic_links+endcta()+'</div>'))
industrial=section('Board functions across factory controls','<div class="system-blocks"><article><h3>PLC & remote I/O</h3><p>MCUs run the control logic, RS-485 transceivers connect field buses, and TVS devices protect suitable low-voltage interfaces. Auxiliary DC/DC regulators and local MLCC/tantalum capacitors support controller rails.</p></article><article><h3>Transmitters & test instruments</h3><p>Precision amplifiers condition sensor signals. Current-sense amplifiers and simultaneous ADCs support measurements when their input range, noise and calibration match the application.</p></article><article><h3>Firmware & configuration storage</h3><p>64 Mb and 256 Mb serial NOR references support firmware and data retention. Check voltage, address mode, erase commands, boot ROM compatibility and endurance; capacity alone does not establish interchangeability.</p></article></div>')
industrial+=section('Components for control, interfaces and sensing',grid(['STM32F103C8T6','STM32F103RBT6','STM32F407VGT6','OPA335AIDBVR','MAX485ESA+T','LM2596S-ADJ/NOPB','SMBJ24A-13-F','INA240A1PWR','ADS131M04IPWR','W25Q64JVSSIQ']+[p['mpn'] for p in additions if p['typeId']=='spi-nor-flash']))
industrial+=section('STM32F103 and documented Asian candidates','<p>Existing candidate relationships are starting points for engineering review. The table distinguishes package and nominal memory references from proven board compatibility.</p><div id="mcu-comparison-slot"></div><p><a href="collection-stm32f103.html">Open the comparison, product pages and documents →</a></p>')
industrial+=section('Local power and passive support',grid(['LM2596S-5.0/NOPB','TAJB226K016RNJ','T491D476K025AT','C3216X5R1V226MTJ00E']))
industrial+=section('Related applications',links([(pages['metering'],labels['metering'],'Protection relays, meters and power instruments.'),(pages['lighting'],labels['lighting'],'LED current regulation and isolated auxiliary power.')]))
save(P/'industry-industrial.html',page(labels['industrial'],mast(labels['industrial'],'Control, signal conditioning, field interfaces and auxiliary rails for long-life equipment.')+'<div class="wrap sector">'+industrial+endcta()+'</div>'))
metering=section('Protection relays, meters & power instruments','<div class="system-blocks"><article><h3>Acquire current and voltage</h3><p>ADS131M04IPWR provides four simultaneous 24-bit channels. Use correctly rated shunts, transformers or sensing networks, input filters and calibration. The ADC is not an isolation barrier.</p></article><article><h3>Condition and process</h3><p>INA240A1PWR suits shunt-current monitoring within its common-mode range. OPA335AIDBVR supports precision low-voltage signal conditioning; MCUs handle measurement processing and communications.</p></article><article><h3>Communicate and protect</h3><p>RS-485 and appropriately selected TVS protection support field interfaces. Isolation, surge coordination, EMC and metering accuracy are properties of the complete product and require system qualification.</p></article></div>')
metering+=section('Selected component references',grid(['ADS131M04IPWR','INA240A1PWR','OPA335AIDBVR','AMC1301DWVR','AMC1306M05DWVR','STM32F103RBT6','MAX485ESA+T','SMBJ24A-13-F']))
metering+=section('What to include with a sourcing enquiry','<p>Specify the sensing topology, channel count, input range, accuracy class, isolation needs, field-bus voltage and the full approved ordering codes. An alternative component needs a repeatable calibration and protection test plan.</p>')
save(P/'industry-metering.html',page(labels['metering'],mast(labels['metering'],'Components for acquisition, control and communications in power-system instruments.')+'<div class="wrap sector">'+metering+endcta()+'</div>'))
lighting=section('From isolated power to regulated LED current','<div class="system-blocks"><article><h3>AC/DC front end</h3><p>UCC28740D is a flyback-controller reference for isolated power supplies with optocoupled voltage feedback. It requires an external power stage and transformer. PFC is a separate design choice governed by power and compliance requirements.</p></article><article><h3>DC LED current regulation</h3><p>TPS92512DGQR is a buck LED-driver reference with a 4.5–42 V input range and a 2.5 A switch-current capability. Check string voltage, switching losses, current ripple and thermal limits. It does not connect directly to mains or a 48/54 V bus.</p></article><article><h3>Rectification & rail protection</h3><p>Rectifiers, MLCCs and correctly derated capacitors support the output and auxiliary rails. Low-voltage TVS references protect suitable DC nodes; they do not replace mains surge protection.</p></article></div>')
lighting+=section('LED power product references',grid(['TPS92512DGQR','UCC28740D','UCC28180DR','SS34-E3/57T','MUR860G','SMBJ24A-13-F','C3216X5R1V226MTJ00E']))
lighting+=section('Selection details that matter','<p>Share input voltage, LED string voltage/current, isolation class, dimming method, ambient temperature and lifetime target. Electrolytics, magnetics and connectors can be discussed as supporting RFQ lines; they are not represented as a stocked catalog range.</p>')
save(P/'industry-lighting.html',page(labels['lighting'],mast(labels['lighting'],'LED current control, isolated front ends and supporting components.')+'<div class="wrap sector">'+lighting+endcta()+'</div>'))
# Five curated collections; separate selection guidance from the dated sourcing watch.
groups=[([p['mpn'] for p in tax['products'] if p['role']=='原厂' and p['typeId']=='mlcc' and ('22' in str(p['attributes'].get('capacitance','')) or p['mpn'].startswith('GRM55') or p['mpn'] in [n['mpn'] for n in additions])],'Check effective capacitance at operating DC bias, temperature, flex risk and voltage headroom. A 50 V-rated part does not qualify for direct use on a 54 V bus. These references are not designated AI-grade.'),([p['mpn'] for p in tax['products'] if p['role']=='原厂' and p['typeId'] in ['tantalum-capacitors','polymer-tantalum-capacitors']],'MnO₂ and polymer tantalum have different surge, ESR, leakage and derating behavior. Match case size and actual rail stress. Existing Asian candidates require engineering qualification.'),([p['mpn'] for p in tax['products'] if p['role']=='原厂' and p['categoryId']=='power-semiconductors'],'Check voltage transients, conduction and switching losses, recovery behavior, thermal path and package. C3M0030090K and IMW120R045M1XKSA1 remain lifecycle references for existing designs, not stock guarantees.'),([p['mpn'] for p in tax['products'] if p['role']=='原厂' and p['categoryId']=='power-management'],'Topology determines controller selection. Interleaved boost PFC, LLC, isolated gate drive, hot swap and LED buck controllers are different functions, not interchangeable replacements.'),(['STM32F103C8T6','STM32F103RBT6','GD32F103C8T6','GD32F103RBT6','APM32F103C8T6'],'Candidate status is not customer approval. Verify full pin mapping, boot behavior, clock tree, register/peripheral differences, analog performance, flash tools and production firmware on the target board.')]
for (filename,title,intro),(mpns,note) in zip(topics,groups):
 body=mast(title,intro)+'<div class="wrap sector">'+section('Selection and sourcing scope','<p>'+e(note)+'</p>')
 if filename=='collection-stm32f103.html':body+='<div id="mcu-comparison-slot"></div>'
 body+=grid(mpns)+section('Sourcing status','<p>Send an exact ordering code for stock and traceability checks. Category-level market reports do not prove a shortage for these parts.</p><a href="shortage-watch.html">Read the dated sourcing watch →</a>')+endcta()+'</div>'
 save(P/filename,page(title,body))
# Energy flagship: retain established applications and visual layout, add dated sourcing notes and welding.
path=P/'industry-energy.html'; tree=parse(path)
for old in tree.xpath('//*[contains(@class,"alignment-added")]'):old.getparent().remove(old)
for a in tree.xpath('//article[@class="energy-app"]'):
 h=a.xpath('string(.//h3)'); link='collection-power-semiconductors.html' if any(x in h.lower() for x in ['solar','storage','motor','uninterruptible']) else 'collection-power-control.html'
 a.append(LH.fromstring('<p class="alignment-added sourcing-note">Sourcing review, 24 Dec 2026: <a href="'+link+'">review exact power-stage and control references</a>. Manufacturer references support function; a current MPN shortage has not been established. <a href="shortage-watch.html">Sources and lifecycle notes</a>.</p>'))
main=tree.xpath('//main')[0]
main.insert(len(main)-1,LH.fromstring('<section class="wrap energy-section alignment-added"><h2>Welding & industrial rectifier supplies</h2><p>IGBTs, fast-recovery rectifiers, gate drivers and current sensing support suitable welding power stages. Check pulse duty, switching loss, isolation and cooling against the actual topology.</p>'+grid(['IKW40N120H3FKSA1','MUR860G','UCC21750QDWRQ1','AMC1301DWVR'])+'</section>'))
main.insert(len(main)-1,LH.fromstring('<section class="wrap energy-section alignment-added"><h2>Explore five component sourcing collections</h2>'+topic_links+'</section>'))
save(path,'<!doctype html>\n'+LH.tostring(tree,encoding='unicode'))
# Industry directory and homepage positioning.
directory=''
for k,mpns in [('energy',['IKW40N120H3FKSA1','UCC28180DR']),('industrial',['STM32F103C8T6','INA240A1PWR']),('metering',['ADS131M04IPWR','OPA335AIDBVR']),('ai',['UCC28070PWR','LM5069MM-2/NOPB']),('lighting',['TPS92512DGQR','UCC28740D'])]:
 directory+=section(labels[k],'<p><a href="'+pages[k]+'">Explore board functions, selection notes and components →</a></p>'+grid(mpns))
save(P/'industries.html',page('Industries',mast('Components for power and industrial OEMs','Start with your board function, then review exact ordering codes and qualification needs.')+'<div class="wrap sector">'+directory+endcta()+'</div>'))
text=(P/'index.html').read_text(encoding='utf8')
text=text.replace('Find original parts for urgent builds and compare Asian second sources for your production BOM.','WiserComponents helps overseas OEMs source hard-to-find parts for power electronics and industrial control boards: original stock, verifiable Asian second sources, and replacement options for mature parts facing obsolescence or long lead times.')
text=text.replace('We bring new products from leading Asian manufacturers to engineers designing smart vehicles, AI data centers, clean energy systems, robots and more.','We connect power electronics and industrial control OEMs with Asian component manufacturers, with a focused range for AI data center power supplies and distribution.')
text=text.replace('Power delivery for servers and accelerator boards','Server PSU, BBU, power shelves and UPS/PDU electronics').replace('Decouple processor rails during load transients.','Filter suitably rated auxiliary rails in power supplies.')
tree=LH.fromstring(text); lead=tree.xpath('//p[@class="lead"]')
if lead and not tree.xpath('//*[@id="stock-scope"]'):lead[0].addnext(LH.fromstring('<p class="source-caption" id="stock-scope">For urgent builds and top-up orders. Stock, traceability and delivery are confirmed per enquiry; second sources require application-specific qualification.</p>'))
watch=tree.xpath('//*[@id="supply-watch"]')
if watch and not tree.xpath('//*[@id="watch-link"]'):watch[0].append(LH.fromstring('<p id="watch-link"><a href="shortage-watch.html">24 Dec 2026 sourcing watch: component scope, sources and lifecycle checks →</a></p>'))
main=tree.xpath('//main')[0]
if not tree.xpath('//*[@id="sourcing-collections"]'):main.append(LH.fromstring('<section class="wrap alignment-section" id="sourcing-collections"><h2>Start with your component gap</h2>'+topic_links+'<p><a href="industry-metering.html">Power protection & metering</a> · <a href="industry-lighting.html">LED drivers & lighting power</a></p></section>'))
save(P/'index.html','<!doctype html>\n'+LH.tostring(tree,encoding='unicode'))
# Every navigation entry exposes the new scope consistently.
for path in P.glob('*.html'):
 if path.name.startswith('google'):continue
 text=path.read_text(encoding='utf8')
 text=text.replace('AI &amp; data centers','AI data center power chain').replace('Industrial automation &amp; drives','Industrial automation &amp; measurement')
 if 'sourcing-alignment.css' not in text:text=text.replace('</head>','<link rel="stylesheet" href="sourcing-alignment.css?v=20261224"></head>')
 needle='<a href="industry-industrial.html">Industrial automation &amp; measurement</a>'
 if needle in text and '<a href="industry-metering.html">Power protection &amp; metering</a>' not in text:
  text=text.replace(needle,needle+'<a href="industry-metering.html">Power protection &amp; metering</a><a href="industry-lighting.html">LED drivers &amp; lighting power</a>')
 save(path,text)
tax['counts']['products']=len(tax['products']);tax['counts']['alignmentAdded']=len(additions)
tax['applicationReview']=[{'manufacturer':p['manufacturer'],'mpn':p['mpn'],'applications':p['applications'],'industries':p['industries'],'basis':'功能级导航；非客户BOM或已批准应用。附件评分保留在行业对齐复核表。','sourceUrl':p.get('applicationSource',''),'publicNote':p['applicationNote']} for p in tax['products']]
save('operations/catalog-taxonomy.json',json.dumps(tax,ensure_ascii=False,indent=2)+'\n')
payload={'edits':edits,'append':append,'review':review,'baseline':{k:{'rows':len(v),'cols':len(v[3])} for k,v in original.items() if k in append}}
save(B/'catalog-payload.json',json.dumps(payload,ensure_ascii=False,indent=2))
save(B/'new-products-final.json',json.dumps(additions,ensure_ascii=False,indent=2))
# Keep the inventory ledger's commercial fields untouched; only synchronize industry labels.
inv=Path('operations/acquisition/inventory-template.csv')
with inv.open(encoding='utf-8-sig',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;rows=list(reader)
industry_key=next((k for k in fields if k=='行业标签'),None);mpn_key=next((k for k in fields if k in ['mpn','完整料号','完整料号mpn']),None)
if industry_key and mpn_key:
 for r in rows:
  p=by_mpn.get(r[mpn_key])
  if p:r[industry_key]='; '.join(labels[x] for x in p['industries'])
 with inv.open('w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
print(json.dumps({'products':len(tax['products']),'added':len(additions),'industryLabels':len(edits),'inventoryUpdated':bool(industry_key and mpn_key)}))
from customer_copy import apply_cleanup
apply_cleanup()
