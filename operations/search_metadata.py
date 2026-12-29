"""Refresh indexable metadata from the public English pages. Requires lxml."""
from pathlib import Path
from html import escape
from urllib.parse import urljoin
import json
import re
import xml.etree.ElementTree as ET
from lxml import html

ROOT = Path(__file__).resolve().parents[1] / "public"
BASE = "https://wisercomponents.com/"
MARK = re.compile(r'<!-- search metadata -->.*?<!-- /search metadata -->', re.S)
descriptions = {
    "index": "Source original electronic components for urgent OEM builds and compare Asian second sources by manufacturer part number, package and electrical specifications.",
    "components": "Search manufacturer part numbers for semiconductors, capacitors and protection devices. Review specifications, technical documents and Asian second-source candidates.",
    "industries": "Explore power electronics, industrial automation, protection and metering, LED power, and the AI data center power chain.",
    "about": "Meet WiserComponents: AI-powered component sourcing, our story, quality commitment and supply chain support for global OEMs and EMS.",
    "manufacturers": "Explore the manufacturers represented in the WiserComponents component catalog and sourcing network. Manufacturer directory, page 1.",
    "manufacturers-2": "Explore the manufacturers represented in the WiserComponents component catalog and sourcing network. Manufacturer directory, page 2.",
    "contact": "Contact the WiserComponents sourcing team about an urgent component requirement or a second-source review.",
    "rfq": "Request a component quotation using the full ordering code, required quantity, destination and delivery date.",
    "terms": "Read the terms for using the WiserComponents component catalog, comparing alternative parts and submitting OEM sourcing enquiries.",
    "privacy": "Learn how WiserComponents handles contact details and component requirements submitted in an enquiry or RFQ.",
}

def read_text(element, xpath):
    return " ".join(element.xpath(f"string({xpath})").split())

sitemap = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
counts = {"pages": 0, "products": 0}
for path in sorted(ROOT.glob("*.html")):
    if re.fullmatch(r"google[0-9a-f]+\.html", path.name):
        continue
    source = MARK.sub("", path.read_bytes().decode("utf-8"))
    page = html.fromstring(source)
    url = BASE + ("" if path.stem == "index" else path.stem)
    data = None
    if path.name.startswith(("original-", "candidate-")):
        hero = page.xpath('//section[@class="device-hero"]')[0]
        mpn = read_text(hero, ".//h1")
        maker = read_text(hero, './/p[@class="label"]')
        maker = maker if any(c.isalnum() for c in maker) else ""
        kind = read_text(hero, ".//h2")
        specs = read_text(hero, './/p[not(@class)]')
        identity = " ".join(filter(None, [maker, mpn]))
        description = f"{identity} — {kind}. {specs}."
        if page.xpath('//*[@id="related"]//article'):
            description += (" Review Asian second-source candidates." if path.name.startswith("original-")
                            else " Compare original part references.")
        data = {"@context":"https://schema.org","@type":"Product","@id":url+"#product",
                "url":url,"name":identity,"mpn":mpn,"category":kind,"description":description}
        if maker:
            data["manufacturer"] = {"@type":"Organization","name":maker}
        photo = hero.xpath(".//img/@src")
        if photo:
            data["image"] = urljoin(BASE, photo[0])
        data["additionalProperty"] = [
            {"@type":"PropertyValue","name":field.text_content(),"value":read_text(field,"following-sibling::dd[1]")}
            for field in page.xpath('//*[@id="specifications"]//dt')
        ]
        counts["products"] += 1
    else:
        description = descriptions.get(path.stem) or " ".join([
            read_text(page,"//main//h1"),read_text(page,"(//main//h1/following::p)[1]")]).strip()
    tags = [f'<link rel="canonical" href="{escape(url)}">',
            f'<meta name="description" content="{escape(description)}">']
    if data:
        tags.append('<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace("<","\\u003c")+"</script>")
    block = "<!-- search metadata -->"+"".join(tags)+"<!-- /search metadata -->"
    path.write_bytes(source.replace("</head>",block+"</head>",1).encode("utf-8"))
    ET.SubElement(ET.SubElement(sitemap,"url"),"loc").text=url
    counts["pages"] += 1
ET.indent(sitemap)
ET.ElementTree(sitemap).write(ROOT/"sitemap.xml",encoding="utf-8",xml_declaration=True)
print(counts)
