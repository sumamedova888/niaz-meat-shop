#!/usr/bin/env python3
"""Generate the 4 language pages (ka at /, en/az/tr in subfolders).
Edit _src/i18n.json or _src/template.html, then run:  python3 _src/build.py
"""
import json, re, pathlib, urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "_src"
data = json.loads((SRC / "i18n.json").read_text(encoding="utf-8"))
tpl = (SRC / "template.html").read_text(encoding="utf-8")
c, langs = data["config"], data["langs"]
ORDER = ["az", "ka", "en", "tr"]

for code in ORDER:
    t = langs[code]
    hreflang = "\n".join(
        f'<link rel="alternate" hreflang="{k}" href="{c["site_url"]}{langs[k]["path"]}">' for k in ORDER
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{c["site_url"]}/">'
    switch = "".join(
        f'<a href="{langs[k]["path"]}" hreflang="{k}" lang="{k}"'
        + (' aria-current="true"' if k == code else "")
        + f'>{langs[k]["label"]}</a>' for k in ORDER
    )
    ticker = "".join(f"<span>{t[v]}</span>" for v in ["halal", "v1", "v3", "v4"] * 5)
    def tag(i):
        wide = i == 11
        cls = "tag tag--wide reveal" if wide else "tag reveal"
        badge = f'<span class="tag__new">{t["new"]}</span>' if wide else ""
        return (f'<li class="{cls}"><span class="tag__no">No. {i:02d}</span>{badge}'
                f'<h3>{t[f"c{i}_t"]}</h3><p>{t[f"c{i}_d"]}</p><span class="avail">{t["avail"]}</span></li>')
    cuts = "".join(tag(i) for i in range(1, 12))
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "ButcherShop",
        "name": "Niaz Organic Meat", "url": c["site_url"] + t["path"],
        "telephone": c["phone_tel"], "image": c["site_url"] + "/assets/og-image.png",
        "logo": c["site_url"] + "/assets/logo-badge.webp", "foundingDate": c["est"], "openingHours": "Mo-Su 07:00-",
        "address": {"@type": "PostalAddress", "streetAddress": t["address"], "addressLocality": "Karajalari", "addressCountry": "GE"},
        "hasMap": c["maps_link"], "priceRange": "₾₾",
        "sameAs": [c["tiktok"]],
    }, ensure_ascii=False)
    q = urllib.parse.quote
    extra = {
        "hreflang": hreflang, "langswitch": switch, "ticker": ticker, "cuts": cuts, "jsonld": jsonld,
        "wa_order": q(t["wa_order"]), "wa_list": q(t["wa_list"]),
    }

    def sub(m):
        ns, key = m.group(1), m.group(2)
        if ns == "t": return t[key]
        if ns == "c": return c[key]
        return extra[key]
    html = re.sub(r"\{\{(?:(t|c)\.)?([a-z0-9_]+)\}\}", lambda m: sub(m) if m.group(1) else extra[m.group(2)], tpl)
    out = ROOT / t["path"].strip("/") / "index.html" if t["path"] != "/" else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    print("wrote", out.relative_to(ROOT))

# sitemap
urls = "".join(f"<url><loc>{c['site_url']}{langs[k]['path']}</loc></url>" for k in ORDER)
(ROOT / "sitemap.xml").write_text(
    f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {c['site_url']}/sitemap.xml\n", encoding="utf-8")
