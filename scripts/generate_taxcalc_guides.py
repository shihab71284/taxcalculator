"""Generate static SEO guide pages, legal pages, and sitemap.xml for TaxCalculator.BD."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent.parent
GA4_ID = "G-9Y1KYNRC3R"

GUIDES = [
    ("hs-code-lookup-bangladesh", "8-Digit HS Code Lookup & Classification in Bangladesh (FY 2025-26)",
     "How to find the exact 8-digit NBR Harmonized System (HS) code for imported goods in Bangladesh and avoid customs misclassification.",
     "What is an 8-digit HS Code in Bangladesh Customs?",
     "Bangladesh Customs uses an 8-digit Harmonized System (HS) code under the NBR First Schedule to determine exact CD, RD, SD, VAT, AIT, and AT rates for every imported product.",
     ["Always verify the 8-digit HS code on the NBR Tariff Schedule before opening an L/C.", "Wrong HS codes trigger customs assessment disputes and port demurrage at Chattogram Port.", "Use TaxCalculator.BD's instant HS Code Finder to search smartphones, laptops, solar panels, EVs, and raw materials."]),
    ("assessable-value-cif-landing-charge", "Assessable Value Formula: CIF + 1% Landing Charge Explained",
     "How Bangladesh Customs calculates Assessable Value (AV) from Cost, Insurance, and Freight (CIF) plus the statutory 1% landing charge.",
     "How is Assessable Value calculated in Bangladesh?",
     "Assessable Value (AV) = CIF Value (Cost + Insurance + Freight in BDT) + 1% Landing Charge. All customs duties start from this AV base.",
     ["Convert foreign currency invoice value using the official Bangladesh Customs exchange rate.", "Add 1% Landing Charge on top of CIF to get the Assessable Value (AV)."]),
    ("customs-duty-cd-rates-bd", "Customs Duty (CD) Slabs in Bangladesh: 0% to 25% Explained",
     "Understanding Bangladesh Customs Duty (CD) tiers for capital machinery (1%), industrial raw materials (5-10%), and finished consumer goods (25%).",
     "What are the standard Customs Duty (CD) rates in Bangladesh?",
     "CD rates generally range from 0% and 1% (capital machinery) to 5%–15% (raw/intermediate materials) and 25% (finished consumer goods).",
     ["CD is calculated directly on the Assessable Value: CD = AV × CD Rate.", "CD also increases the base for SD, VAT, and AT because Bangladesh import taxes compound sequentially."]),
    ("regulatory-duty-rd-bangladesh", "Regulatory Duty (RD) in Bangladesh Imports: When & How It Applies",
     "How Regulatory Duty (RD) works on non-essential or protected goods in Bangladesh and how it affects Total Tax Incidence (TTI).",
     "What is Regulatory Duty (RD) on imports in Bangladesh?",
     "Regulatory Duty (RD) is an additional protective duty levied on the Assessable Value of specified goods (often 3% to 20%+) to protect domestic industries or curb luxury imports.",
     ["RD = Assessable Value × RD Rate.", "RD is included in the cumulative base when calculating Supplementary Duty (SD) and 15% import VAT."]),
    ("supplementary-duty-sd-calculation", "Supplementary Duty (SD) Compounding Formula in Bangladesh",
     "How Supplementary Duty (SD) compounds on (Assessable Value + CD + RD) for vehicles, electronics, cosmetics, and luxury imports.",
     "On what base is Supplementary Duty (SD) calculated?",
     "Supplementary Duty (SD) is calculated on the combined base of (Assessable Value + Customs Duty + Regulatory Duty) × SD Rate.",
     ["Because SD compounds on AV + CD + RD, high SD rates dramatically increase Total Tax Incidence (TTI).", "Import VAT (15%) is then charged on top of (AV + CD + RD + SD)."]),
    ("import-vat-ait-at-formula", "Import VAT (15%), AIT (5%), and Advance Tax (AT) Formula Guide",
     "Exact calculation bases for 15% Import VAT, Advance Income Tax (AIT), and Advance Tax (AT) at Bangladesh Customs.",
     "What is the difference between AIT and AT at Bangladesh Customs?",
     "AIT (Advance Income Tax) is credited against your annual income tax return, whereas AT (Advance Tax) is credited against your monthly Mushak 9.1 VAT return.",
     ["Import VAT = (AV + CD + RD + SD) × 15%.", "AIT is typically 5% on Assessable Value (credited on income tax return).", "AT is typically 5% on the VAT base (refundable/adjustable for commercial importers)."]),
    ("total-tax-incidence-tti-bd", "Total Tax Incidence (TTI) Calculator Guide for Importers",
     "Why a 25% CD + 15% VAT product actually costs 58%+ in Total Tax Incidence (TTI) due to compounding duties.",
     "Why is Total Tax Incidence (TTI) higher than adding duty percentages?",
     "TTI is higher than simply adding rates because SD, VAT, and AT compound sequentially on top of prior duties (CD and RD).",
     ["TTI = (CD + RD + SD + VAT + AIT + AT) / Assessable Value × 100%.", "Always compute landed cost using TTI before pricing imported goods."]),
    ("smartphone-laptop-import-duty-bd", "Smartphone & Laptop Import Duty & VAT in Bangladesh (2025-26)",
     "Breakdown of HS Code 8517 (Smartphones) and HS Code 8471 (Laptops) import duties, VAT, and AIT in Bangladesh.",
     "What is the import duty on laptops and smartphones in Bangladesh?",
     "Laptops (HS 8471.30) generally carry lower CD/VAT concessions compared to finished smartphones (HS 8517.13), which face higher TTI to encourage local assembly.",
     ["Check exact 8-digit HS codes in TaxCalculator.BD before importing IT hardware."]),
    ("solar-panel-ev-import-duty-bd", "Solar Panel & Electric Vehicle (EV) Import Tariff Rates in Bangladesh",
     "Duty structure for HS 8541 (Solar PV Panels) and Electric Vehicles (HS 8703) in Bangladesh FY 2025-26.",
     "Do solar panels have reduced import duty in Bangladesh?",
     "Solar PV modules (HS 8541.43) typically benefit from 0% or minimal Customs Duty to support renewable energy adoption, though VAT/AIT rules vary by SRO.",
     ["Verify active NBR SRO exemptions before finalizing renewable energy shipments."]),
    ("chittagong-port-customs-clearance", "Chattogram Port Customs Assessment & Bill of Entry Checklist",
     "Step-by-step customs clearance checklist at Chattogram Custom House: Bill of Entry, ASYCUDA World, and duty payment.",
     "What documents are needed for Chattogram Port customs clearance?",
     "Importers need the Bill of Lading, Commercial Invoice, Packing List, L/C copy, Insurance cover note, and Certificate of Origin to file the Bill of Entry in ASYCUDA World.",
     ["Pre-calculate your exact CD, VAT, AIT, and AT on TaxCalculator.BD prior to ASYCUDA assessment."]),
]

LEGAL = [
    ("about", "About TaxCalculator.BD — Bangladesh Customs & Tariff Calculator",
     "TaxCalculator.BD provides fast, transparent Bangladesh Customs Tariff calculations (CD, RD, SD, VAT, AIT, AT, and TTI) for importers, C&F agents, and businesses in Chittagong and Dhaka."),
    ("contact", "Contact TaxCalculator.BD — Chittagong Advisory",
     "Address: 114, Alkaran, GPO, Kotowali, Chittagong 4000, Bangladesh. Phone: +8801578367800 | +8801917179881. Email: vatx.bd@gmail.com."),
    ("privacy", "Privacy Policy | TaxCalculator.BD",
     "All tariff calculations run locally in your browser. We do not store your invoice values or shipment data. Aggregated site usage is measured with Google Analytics 4 (G-9Y1KYNRC3R)."),
    ("terms", "Terms & Conditions | TaxCalculator.BD",
     "Tariff estimates are based on standard NBR FY 2025-26 formulas. Always verify final SRO exemptions and HS classifications with Bangladesh Customs or your licensed C&F agent."),
    ("cookies", "Cookie Policy | TaxCalculator.BD",
     "TaxCalculator.BD uses essential local storage and Google Analytics 4 (G-9Y1KYNRC3R) cookies to improve tool performance. You can manage consent via the cookie banner."),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta name="referrer" content="strict-origin-when-cross-origin" />
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com; img-src 'self' data: blob: https://www.google-analytics.com https://www.googletagmanager.com; connect-src 'self' https://www.google-analytics.com https://region1.google-analytics.com https://www.googletagmanager.com https://www.gotax.si https://docs.google.com; object-src 'none'; base-uri 'self'; form-action 'self'; manifest-src 'self'; worker-src 'self'; upgrade-insecure-requests" />
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <script>(function(){{var loaded=false;function loadGtag(){{if(loaded)return;loaded=true;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id={ga4}';document.head.appendChild(s);}}['scroll','click','touchstart','keydown'].forEach(function(e){{window.addEventListener(e,loadGtag,{{once:true,passive:true}});}});if('requestIdleCallback' in window){{requestIdleCallback(loadGtag,{{timeout:3500}});}}else{{setTimeout(loadGtag,3500);}}}})();</script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{ga4}");</script>
  <title>{title} | TaxCalculator.BD</title>
  <meta name="description" content="{desc}" />
  <meta name="robots" content="index, follow, max-image-preview:large" />
  <link rel="canonical" href="{canonical}" />
  <meta property="og:type" content="article" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{canonical}" />
  <meta property="og:image" content="https://taxcalculator.bd/og-image.svg" />
  {jsonld}
  <style>
    *{{box-sizing:border-box;margin:0;padding:0}}
    body{{font-family:'Segoe UI',system-ui,sans-serif;background:#0f172a;color:#f8fafc;line-height:1.75;padding:1.5rem 1rem 4rem}}
    .wrap{{max-width:860px;margin:0 auto}}
    nav{{display:flex;justify-content:space-between;align-items:center;margin-bottom:2rem;flex-wrap:wrap;gap:0.75rem}}
    nav a{{color:#34d399;text-decoration:none;font-weight:700;font-size:0.95rem}}
    .card{{background:#1e293b;border:1px solid #334155;border-radius:16px;padding:2rem;margin-bottom:1.5rem}}
    h1{{font-size:clamp(1.5rem,3vw,2.1rem);margin-bottom:0.75rem;color:#fff}}
    h2{{font-size:1.2rem;margin:1.35rem 0 0.5rem;color:#34d399}}
    p,li{{color:#cbd5e1;margin-bottom:0.6rem}}
    ul{{padding-left:1.3rem}}
    .cta{{display:inline-block;margin-top:1rem;background:#10b981;color:#052e16;padding:0.7rem 1.25rem;border-radius:10px;text-decoration:none;font-weight:700;font-size:0.95rem}}
    footer{{margin-top:2.5rem;text-align:center;color:#94a3b8;font-size:0.88rem}}
    footer a{{color:#34d399;text-decoration:none;margin:0 0.35rem}}
  </style>
</head>
<body>
  <div class="wrap">
    <nav>
      <a href="https://taxcalculator.bd/">← TaxCalculator.BD</a>
      <div><a href="https://taxcalculator.bd/guides/">All Guides</a> &middot; <a href="https://vatx.bd/">VATX.BD</a> &middot; <a href="https://exporter.bd/">Exporter.BD</a></div>
    </nav>
    <article class="card">
      {body}
      <a class="cta" href="https://taxcalculator.bd/">Open Free Customs Tariff Calculator →</a>
    </article>
    <footer>
      <p>TaxCalculator.BD · 114, Alkaran, GPO, Kotowali, Chittagong 4000, Bangladesh</p>
      <p style="margin-top:0.4rem">
        <a href="https://taxcalculator.bd/guides/">Guides</a> |
        <a href="https://taxcalculator.bd/about/">About</a> |
        <a href="https://taxcalculator.bd/contact/">Contact</a> |
        <a href="https://taxcalculator.bd/privacy/">Privacy</a> |
        <a href="https://taxcalculator.bd/terms/">Terms</a> |
        <a href="https://taxcalculator.bd/cookies/">Cookies</a>
      </p>
    </footer>
  </div>
</body>
</html>"""


def write_page(rel: str, title: str, desc: str, body: str, jsonld: str = "") -> str:
    out = ROOT / rel
    out.parent.mkdir(parents=True, exist_ok=True)
    canon = f"https://taxcalculator.bd/{rel.replace('index.html', '')}"
    out.write_text(TEMPLATE.format(ga4=GA4_ID, title=title, desc=desc, canonical=canon, body=body, jsonld=jsonld), encoding="utf-8")
    return canon


def main() -> None:
    urls = ["https://taxcalculator.bd/", "https://taxcalculator.bd/pricing.html"]
    links = []
    for slug, title, desc, fq, fa, pts in GUIDES:
        ld = f'<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":fq,"acceptedAnswer":{"@type":"Answer","text":fa}}]})}</script>'
        pts_html = "".join(f"<li>{p}</li>" for p in pts)
        body = f"<h1>{title}</h1><p>{desc}</p><h2>Key Rules &amp; Formula</h2><ul>{pts_html}</ul><h2>FAQ</h2><p><strong>{fq}</strong></p><p>{fa}</p>"
        u = write_page(f"guides/{slug}/index.html", title, desc, body, ld)
        urls.append(u)
        links.append(f'<li><a href="{u}" style="color:#34d399;font-weight:600">{title}</a> — {desc}</li>')

    urls.append(write_page("guides/index.html", "Bangladesh Customs & HS Code Tariff Guides (FY 2025-26)", "Complete 10-part guide to Bangladesh import duties, CD, RD, SD, VAT, AIT, AT, and TTI.", f"<h1>Bangladesh Customs &amp; Tariff Guides</h1><ul>{''.join(links)}</ul>"))
    for slug, title, txt in LEGAL:
        urls.append(write_page(f"{slug}/index.html", title, txt, f"<h1>{title}</h1><p>{txt}</p>"))

    entries = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>2026-11-29</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>{'1.0' if u == 'https://taxcalculator.bd/' else '0.8'}</priority>\n  </url>" for u in urls)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n', encoding="utf-8")
    print(f"Generated {len(urls)} URLs for TaxCalculator.BD")


if __name__ == "__main__":
    main()
