"""Customer copy layer. Research and audit commentary belongs in operations only."""
from pathlib import Path
from lxml import html
import re,json,hashlib,zipfile
ROOT=Path(__file__).resolve().parents[3]; PUBLIC=ROOT/'public'; OUT=Path(__file__).parent/'customer-copy'
def apply_cleanup():
 OUT.mkdir(exist_ok=True)
 if not (OUT/'baseline.json').exists():
  files=list(PUBLIC.glob('*.html'))+[PUBLIC/'sitemap.xml']
  (OUT/'baseline.json').write_text(json.dumps({p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files},indent=2))
  with zipfile.ZipFile(OUT/'before.zip','w',zipfile.ZIP_DEFLATED) as z:
   for p in files:z.write(p,p.relative_to(ROOT).as_posix())
 def replace(el,text):
  for child in list(el):el.remove(child)
  el.text=text
 changes=[]; removed=[]
 replacements={
  'The sourcing boundary':'Components across the power chain',
  'Power-chain product references':'Components for the power chain',
  'Selected component references':'Explore components',
  'LED power product references':'Components for LED power supplies',
  'Manufacturer component references for OEM sourcing enquiries.':'Explore product specifications, packages and manufacturer data sheets.',
  'Manufacturer references for component sourcing and technical review.':'Serial NOR flash for embedded firmware and configuration storage.',
  'STM32F103 and documented Asian candidates':'STM32F103 second-source comparison',
  'STM32F103C8T6 comparison references':'Compare STM32F103C8T6 and second-source candidates',
  'Original comparison reference':'Original part',
  'Selection and sourcing scope':'Selection guide',
  'Sourcing status':'Request availability',
  'Send an exact ordering code for stock and traceability checks. Category-level market reports do not prove a shortage for these parts.':'Send the full ordering code, required quantity and delivery destination for availability and traceability details.',
  'Read the dated sourcing watch →':'Explore shortage sourcing →',
  '800 V DC distribution is an architecture topic, not evidence that a particular part is scarce. A bus rating alone does not qualify a switch, driver, capacitor or isolation barrier. GaN, 1500/1700 V devices and large SiC modules are not added as a complete solution here.':'Higher-voltage DC distribution places additional demands on switch ratings, insulation, protection and cooling. Share your bus voltage, converter topology and component list for a focused sourcing review.',
  'Read the architecture and sourcing notes →':'Explore power-chain sourcing →',
  'Check voltage transients, conduction and switching losses, recovery behavior, thermal path and package. C3M0030090K and IMW120R045M1XKSA1 remain lifecycle references for existing designs, not stock guarantees.':'Compare voltage transients, switching losses, recovery behavior, thermal performance and package. For obsolete devices in existing equipment, include the approved ordering code and replacement requirements with your enquiry.',
  'Nominal footprint alone does not establish compatibility. Check mechanical tolerances, startup/reset, ADC behavior, flash timing, peripherals, firmware tools and errata. No customer approval or drop-in interchangeability is established here.':'Before a substitution, validate mechanical tolerances, startup/reset, ADC behavior, flash timing, peripherals, firmware tools and errata on the target board.',
  'Catalog reference for sourcing enquiries. Stock, traceability and delivery are confirmed for each request.':'Request availability, lot traceability and delivery options for your required quantity.',
  'The manufacturer lists this part as active. Lifecycle status was checked on 13 December 2026.':'Contact us for current availability and lifecycle information for this ordering code.',
 }
 limits={
  '22201C226MAT2A':'Check effective capacitance at operating DC bias, ripple, board flex, land pattern and temperature. Confirm the termination and tolerance suffix against your approved BOM.',
  '12105C106MAT2A':'Check effective capacitance at operating DC bias, ripple, board flex, land pattern and temperature. Use a suitable voltage margin; this 50 V part must not be connected directly across a 54 V rail.',
  'TCJD107M025R0040E':'Polarized capacitor for suitably rated low-voltage rails. Check voltage and temperature derating, surge, ripple current and regulator stability. Replacing an MnO₂ capacitor with polymer requires a circuit review.',
  'W25Q256JVFIQ':'SOIC and WSON versions use different footprints. Check 4-byte addressing, boot-ROM support and the instruction set. The IQ option has QE fixed to 1. This device supports Standard, Dual and Quad SPI.',
  'W25Q256JVEIQ':'SOIC and WSON versions use different footprints. Check 4-byte addressing, boot-ROM support and the instruction set. The IQ option has QE fixed to 1. This device supports Standard, Dual and Quad SPI.',
 }
 for path in PUBLIC.glob('*.html'):
  if path.name.startswith('google'):continue
  before=path.read_text(encoding='utf8');tree=html.fromstring(before);modified=False
  for el in tree.xpath('//main//p|//main//h2|//main//small|//main//td|//main//a'):
   s=' '.join(el.text_content().split())
   if s in replacements:replace(el,replacements[s]);modified=True
  for el in tree.xpath('//p[contains(concat(" ",normalize-space(@class)," ")," sourcing-note ")]'):
   removed.append({'page':path.name,'text':el.text_content()});el.getparent().remove(el);modified=True
  for el in tree.xpath('//p[@class="document-note"]'):
   if 'Manufacturer sources checked' in el.text_content():el.getparent().remove(el);modified=True
  for el in tree.xpath('//p[@class="watch-source"]'):
   if path.name!='shortage-watch.html' and el.text_content().startswith('Sources: ST'):
    removed.append({'page':path.name,'text':el.text_content()})
    replace(el,'Data sheets: ')
    for label,url in [('STM32F103','documents/C8734.pdf'),('GD32F103','documents/C77994.pdf'),('APM32F103','documents/C393540.pdf')]:
     a=html.Element('a',href=url);a.text=label;a.tail='  ';el.append(a)
    modified=True
  h1=tree.xpath('string(//h1)')
  if h1 in limits:
   for el in tree.xpath('//*[@id="overview"]//p[@class="application-note"]'):replace(el,limits[h1]);modified=True
  if path.name=='index.html':
   for el in tree.xpath('//section[@class="hero"]//p[@class="lead"]'):
    if el.text_content().startswith('WiserComponents helps overseas OEMs source hard-to-find'):
     replace(el,'Find original parts for urgent builds and compare Asian second sources for your production BOM.');modified=True
   for el in tree.xpath('//*[@id="stock-scope"]'):el.getparent().remove(el);modified=True
   for el in tree.xpath('//*[@id="supply-watch"]//small'):
    if 'checked' in el.text_content():replace(el,'Support for existing equipment and production BOMs');modified=True
   for el in tree.xpath('//*[@id="watch-link"]/a'):replace(el,'Explore sourcing support for hard-to-find and end-of-life components →');modified=True
   for el in tree.xpath('//*[@id="supply-watch"]//p'):
    if 'Existing reference-design use does not establish' in el.text_content():replace(el,'This device is obsolete. Send the approved ordering code and required quantity for legacy sourcing or an engineering-led replacement review.');modified=True
  if path.name=='shortage-watch.html':
   removed.append({'page':path.name,'text':tree.xpath('string(//main)')})
   main=tree.xpath('//main')[0]
   content='''<main><section class="mast"><div class="wrap"><p class="label">COMPONENT SOURCING FOR OEMs</p><h1>Keep your production moving</h1><p>Sourcing support for hard-to-find components, urgent builds and long-life equipment.</p></div></section><div class="wrap sector"><p>Send your shortage list with full manufacturer part numbers, quantities and required dates. We focus on power electronics and industrial control boards, helping you source original parts and evaluate Asian second-source options.</p>'''
   cards=[
    ('High-capacitance & high-voltage MLCCs','Find ceramic capacitors for power-rail filtering and auxiliary supplies. Specify capacitance, voltage, dielectric, case size and tolerance so the search follows your approved BOM.','collection-high-capacitance-mlcc.html'),
    ('Tantalum & polymer capacitors','Source molded MnO₂ and conductive-polymer tantalum capacitors. Compare case dimensions, ESR, ripple and derating when evaluating an alternative.','collection-tantalum.html'),
    ('Power switches & rectifiers','Explore MOSFETs, SiC devices, IGBTs and rectifiers for UPS, inverters, charging modules, motor drives and industrial power supplies.','collection-power-semiconductors.html'),
    ('Power control & sensing','Source PFC and LLC controllers, gate drivers, isolated bias supplies and sensing devices for your converter topology.','collection-power-control.html'),
    ('MCUs & serial NOR','Support existing control platforms with exact-code MCU sourcing and second-source evaluation. Explore 64 Mb and 256 Mb serial NOR for firmware and configuration storage.','industry-industrial.html'),
    ('Industrial interfaces & protection','Source RS-485 transceivers, precision amplifiers, TVS devices and supporting passives for control boards and field interfaces.','industry-industrial.html')]
   for h,p,u in cards:content+='<section class="alignment-section"><h2>'+h+'</h2><p>'+p+'</p><a href="'+u+'">Explore components →</a></section>'
   content+='''<section class="alignment-section"><h2>End-of-life and legacy component sourcing</h2><p>For equipment with a long service life, send the original ordering code, acceptable date-code range and traceability requirements. Where a replacement is needed, include the operating conditions and qualification criteria for engineering review.</p><a href="collection-power-semiconductors.html">Explore power-device options →</a></section><section class="alignment-section" id="architecture"><h2>AI data center power-chain sourcing</h2><p>Find components for server power supplies, BBU auxiliary circuits, power shelves and UPS/PDU electronics. Share the bus voltage and circuit function to narrow the search to suitable power, control and sensing devices.</p><a href="industry-ai.html">Explore the AI power chain →</a></section><section class="alignment-cta"><div><h2>Send us your shortage list</h2><p>Include manufacturer part numbers, quantities, delivery destination and required dates.</p></div><a class="btn" href="rfq.html">Request sourcing support ↗</a></section></div></main>'''
   main.getparent().replace(main,html.fromstring(content));tree.xpath('//title')[0].text='Shortage sourcing for power & industrial OEMs | WiserComponents';modified=True
  if modified:
   path.write_text('<!doctype html>\n'+html.tostring(tree,encoding='unicode'),encoding='utf8');changes.append(path.name)
 if removed:(OUT/'internal-copy-archive.json').write_text(json.dumps(removed,ensure_ascii=False,indent=2),encoding='utf8')
 print('Customer copy updated:',len(changes),'pages')
if __name__=='__main__':apply_cleanup()
