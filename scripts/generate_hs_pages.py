import csv
import html
import json
import os
from datetime import date

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE_DIR, "tariff-db.csv")
OUT_DIR = os.path.join(BASE_DIR, "hs")
SITEMAP_PATH = os.path.join(BASE_DIR, "hs-sitemap.xml")
MAX_PAGES = 500
TODAY = date.today().isoformat()


def calc_sample_duty(row, av=100000.0):
    cd_r = float(row.get("cd") or 0)
    rd_r = float(row.get("rd") or 0)
    sd_r = float(row.get("sd") or 0)
    vat_r = float(row.get("vat") or 0)
    ait_r = float(row.get("ait") or 0)
    at_r = float(row.get("at") or 0)

    cd = av * (cd_r / 100.0)
    rd = av * (rd_r / 100.0)
    sd = (av + cd + rd) * (sd_r / 100.0) if sd_r <= 100 else sd_r
    cv = av + cd + rd + sd
    vat = cv * (vat_r / 100.0)
    ait = av * (ait_r / 100.0)
    at = cv * (at_r / 100.0)
    total_tax = cd + rd + sd + vat + ait + at
    return round(total_tax, 2), round(av + total_tax, 2), round((total_tax / av) * 100.0, 2)


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    generated_urls = []

    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader):
            if idx >= MAX_PAGES:
                break
            hs = (row.get("hs") or "").strip()
            if not hs:
                continue
            raw_desc = (row.get("desc") or "").strip()
            desc = html.escape(raw_desc)
            short_desc = html.escape(raw_desc[:55] + ("..." if len(raw_desc) > 55 else ""))
            total_tax, total_landed, tti_pct = calc_sample_duty(row)
            canonical = f"https://taxcalculator.bd/hs/{hs}/"
            generated_urls.append(canonical)

            schema = {
                "@context": "https://schema.org",
                "@graph": [
                    {
                        "@type": "BreadcrumbList",
                        "itemListElement": [
                            {"@type": "ListItem", "position": 1, "name": "TaxCalculator.BD", "item": "https://taxcalculator.bd/"},
                            {"@type": "ListItem", "position": 2, "name": f"HS {hs}", "item": canonical},
                        ],
                    },
                    {
                        "@type": "FAQPage",
                        "mainEntity": [
                            {
                                "@type": "Question",
                                "name": f"What is the Bangladesh customs duty and TTI for HS Code {hs}?",
                                "acceptedAnswer": {
                                    "@type": "Answer",
                                    "text": f"For HS {hs} ({raw_desc[:80]}), CD is {row['cd']}%, SD is {row['sd']}%, VAT is {row['vat']}%, AIT is {row['ait']}%, RD is {row['rd']}%, AT is {row['at']}%, with ~{tti_pct}% TTI.",
                                },
                            }
                        ],
                    },
                ],
            }

            page_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta name="referrer" content="strict-origin-when-cross-origin" />
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://www.googletagmanager.com; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' data: https://fonts.gstatic.com; img-src 'self' data: blob: https://www.google-analytics.com https://www.googletagmanager.com; connect-src 'self' https://www.google-analytics.com https://region1.google-analytics.com https://www.googletagmanager.com https://www.gotax.si https://docs.google.com; object-src 'none'; base-uri 'self'; form-action 'self'; manifest-src 'self'; worker-src 'self'; upgrade-insecure-requests" />
  <script>(function(){{var loaded=false;function loadGtag(){{if(loaded)return;loaded=true;var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id=G-9Y1KYNRC3R';document.head.appendChild(s);}}['scroll','click','touchstart','keydown'].forEach(function(e){{window.addEventListener(e,loadGtag,{{once:true,passive:true}});}});if('requestIdleCallback' in window){{requestIdleCallback(loadGtag,{{timeout:3500}});}}else{{setTimeout(loadGtag,3500);}}}})();</script>
  <script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-9Y1KYNRC3R");</script>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>HS Code {hs} Import Duty Bangladesh ({short_desc}) | TaxCalculator.BD</title>
  <meta name="description" content="Bangladesh Customs Duty for HS Code {hs} ({short_desc}): CD {row['cd']}%, SD {row['sd']}%, VAT {row['vat']}%, AIT {row['ait']}%, RD {row['rd']}%, AT {row['at']}% (TTI ~{tti_pct}%)." />
  <link rel="canonical" href="{canonical}" />
  <script type="application/ld+json">{json.dumps(schema)}</script>
  <style>
    body{{font-family:system-ui,-apple-system,sans-serif;max-width:880px;margin:32px auto;padding:0 18px;color:#0f172a;background:#f8fafc;line-height:1.6}}
    .card{{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:20px;margin:18px 0;box-shadow:0 2px 10px rgba(15,23,42,.04)}}
    table{{width:100%;border-collapse:collapse;font-size:.94rem}}
    th,td{{padding:10px;border-bottom:1px solid #e2e8f0;text-align:left}}
    th{{color:#475569;font-weight:700}}
    .btn{{display:inline-block;background:#059669;color:#fff;padding:10px 16px;border-radius:10px;text-decoration:none;font-weight:700;margin-right:8px}}
    .btn-sec{{display:inline-block;background:#0f172a;color:#fff;padding:10px 16px;border-radius:10px;text-decoration:none;font-weight:700}}
  </style>
</head>
<body>
  <p><a href="https://taxcalculator.bd/">← TaxCalculator.BD</a> · <a href="https://taxcalculator.bd/pwd-gp-calculator/">PWD &amp; GP Rate</a> · <a href="https://taxcalculator.bd/vat-tds-suite/">VAT &amp; TDS Suite</a></p>
  <h1>HS Code {hs} — Bangladesh Customs Duty &amp; TTI (FY 2025-26)</h1>
  <p><strong>Commodity Description:</strong> {desc}</p>
  <div class="card">
    <h2>Statutory Duty Structure (NBR Tariff)</h2>
    <table>
      <tr><th>Customs Duty (CD)</th><td>{row['cd']}%</td><th>Supplementary Duty (SD)</th><td>{row['sd']}%</td></tr>
      <tr><th>Value Added Tax (VAT)</th><td>{row['vat']}%</td><th>Advance Income Tax (AIT)</th><td>{row['ait']}%</td></tr>
      <tr><th>Regulatory Duty (RD)</th><td>{row['rd']}%</td><th>Advance Tax (AT)</th><td>{row['at']}%</td></tr>
    </table>
  </div>
  <div class="card">
    <h2>Sample Calculation (Assessable Value: BDT 1,00,000)</h2>
    <p>Estimated Total Tax &amp; Duties: <strong>BDT {total_tax:,.2f}</strong> (~<strong>{tti_pct}% TTI</strong>) · Total Landed Cost: <strong>BDT {total_landed:,.2f}</strong></p>
    <a class="btn" href="https://taxcalculator.bd/">Calculate Custom Assessable Value →</a>
    <a class="btn-sec" href="https://taxcalculator.bd/pricing.html">Pro Bulk BOQ Export</a>
  </div>
</body>
</html>"""

            hs_dir = os.path.join(OUT_DIR, hs)
            os.makedirs(hs_dir, exist_ok=True)
            with open(os.path.join(hs_dir, "index.html"), "w", encoding="utf-8") as out_f:
                out_f.write(page_html)

    sitemap_lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for u in generated_urls:
        sitemap_lines.append(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>")
    sitemap_lines.append("</urlset>")

    with open(SITEMAP_PATH, "w", encoding="utf-8") as sf:
        sf.write("\n".join(sitemap_lines))

    print(f"Generated {len(generated_urls)} HS Code SEO pages and {SITEMAP_PATH}")


if __name__ == "__main__":
    main()
