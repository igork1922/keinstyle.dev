#!/usr/bin/env python3
"""Patches the live index.html (Cloudflare version):
  - adds the "Cases" menu item
  - adds a Case studies block (placeholders) before the conversation section
  - links service cards and footer to the new pages
  - loads assets/css/pages.css, adds Open Graph + JSON-LD
Idempotent: safe to run twice.   Usage: python3 apply_index_patch.py index.html
"""
import json
import re
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
src = path.read_text(encoding="utf-8")
SITE = "https://keinstyle.dev"

ld = {
    "@context": "https://schema.org",
    "@graph": [
        {"@type": "WebSite", "name": "KeinStyle", "url": SITE + "/"},
        {"@type": "ProfessionalService", "name": "KeinStyle", "url": SITE + "/",
         "description": "Independent development partner for web agencies and businesses: WordPress, WooCommerce, Shopware 6 and PHP development, integrations and long-term support.",
         "email": "info@keinstyle.dev", "areaServed": "Worldwide",
         "founder": {"@type": "Person", "name": "Igor Kolesny"},
         "sameAs": ["https://t.me/kolesny_igor", "https://www.instagram.com/_keinstyle_/"],
         "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Services", "itemListElement": [
             {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": f"{SITE}/{s}"}}
             for n, s in [("Shopware 6 development", "shopware6"), ("WooCommerce development", "woocommerce"),
                          ("WordPress development", "wordpress"), ("PHP development", "php-development"),
                          ("Technical audit", "technical-audit"), ("HTML / CSS / SCSS development", "html-css-scss"),
                          ("Automation", "automation"), ("AI integration", "ai-integration"), ("AI support", "ai-support"),
                          ("Docker and database work", "docker-databases"), ("React / Vue / Astro development", "react-vue-astro")]]}},
    ],
}

HEAD_EXTRA = f"""<link rel="stylesheet" href="assets/css/styles.css?v=20261209">
  <link rel="stylesheet" href="assets/css/pages.css?v=20261215">
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="KeinStyle" />
  <meta property="og:title" content="KeinStyle — Independent Development Partner" />
  <meta property="og:description" content="Independent development partner for web agencies and businesses. Custom WordPress, WooCommerce, Shopware and PHP development, integrations and long-term support." />
  <meta property="og:url" content="{SITE}/" />
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>"""


import html
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cases_data import CASES as ALL_CASES  # noqa: E402
from pages_data import PAGES  # noqa: E402

NAV = {p["slug"]: p["nav"] for p in PAGES}
e = html.escape


def card(c):
    link = f'\n              <a class="work-link" href="/{c["link"]}">{e(NAV[c["link"]])} ↗</a>' if c["link"] else ""
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in c["tags"])
    return f"""          <article class="case-card">
            <div class="case-meta"><span class="case-main">{e(c["main"])}</span></div>
            <h3>{e(c["title"])}</h3>
            <p>{e(c["desc"])}</p>
            <div class="tags">{tags}</div>{link}
          </article>"""


FEATURED = sorted((c for c in ALL_CASES if c["featured"]), key=lambda c: c["featured"])
CARDS = "\n".join(card(c) for c in FEATURED)

CASES = f"""<section class="work" id="cases" aria-labelledby="cases-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="pretitle">Case studies</p>
            <h2 id="cases-title">Selected work.<br>Real problems, solved.</h2>
          </div>
          <p class="section-intro">A few examples of how I help agencies and businesses with eCommerce, CMS and backend work.</p>
        </div>
        <div class="work-grid">
{CARDS}
        </div>
        <p class="work-all"><a class="btn btn-secondary" href="/cases">All case studies ({len(ALL_CASES)})</a></p>
      </div>
    </section>

    """

EDITS = [
    # (marker that proves the edit is already applied, old, new)
    ('href="assets/css/pages.css', '<link rel="stylesheet" href="assets/css/styles.css?v=20261209">', HEAD_EXTRA),
    ('href="#cases">Cases</a>', '<li><a href="#services">Services</a></li>',
     '<li><a href="#services">Services</a></li>\n        <li><a href="#cases">Cases</a></li>'),
    ('id="cases"', '<section class="conversation" id="conversation"', CASES + '<section class="conversation" id="conversation"'),
    ('href="/php-development">PHP</a>', '<div class="mini">PHP / JavaScript / React / APIs</div>',
     '<div class="mini"><a href="/php-development">PHP</a> / <a href="/wordpress">WordPress</a> / JavaScript / React / APIs</div>'),
    ('href="/woocommerce">WooCommerce</a> /', '<div class="mini">WooCommerce / Shopware 6</div>',
     '<div class="mini"><a href="/woocommerce">WooCommerce</a> / <a href="/shopware6">Shopware 6</a></div>'),
    ('.contact-box, .work-card', '.after-row, .socials-grid, .contact-box', '.after-row, .socials-grid, .contact-box, .work-card, .case-card'),
    ('href="/shopware6">Shopware 6</a><a', '<a href="#home">Back to top</a>',
     '<a href="/shopware6">Shopware 6</a><a href="/woocommerce">WooCommerce</a><a href="/wordpress">WordPress</a><a href="/php-development">PHP</a><a href="/privacy">Privacy</a><a href="#home">Back to top</a>'),
]

done = skipped = 0
for marker, old, new in EDITS:
    if marker in src:
        skipped += 1
        continue
    if src.count(old) != 1:
        sys.exit(f"anchor not found exactly once: {old[:60]!r} (found {src.count(old)})")
    src = src.replace(old, new)
    done += 1

# Make the "Tools of the trade" cards link to the service pages
STACK_LINKS = {
    "AI integration": "ai-integration", "AI support": "ai-support", "PHP": "php-development",
    "JavaScript": "react-vue-astro", "React": "react-vue-astro", "HTML / CSS / SCSS": "html-css-scss",
    "WordPress": "wordpress", "WooCommerce": "woocommerce", "Shopware 6": "shopware6",
    "Docker & Databases": "docker-databases", "Automation": "automation", "Technical audit": "technical-audit",
}


def link_stack(m):
    label = re.sub(r"\s+", " ", re.search(r"<strong>(.*?)</strong>", m.group(0), re.S).group(1)).strip()
    slug = STACK_LINKS.get(label)
    if not slug:
        return m.group(0)
    return f'<a class="{m.group(1)}" href="/{slug}">{m.group(2)}</a>'


src, n_links = re.subn(r'<div class="(stack-item[^"]*)">((?:(?!</div>).)*?)</div>', link_stack, src, flags=re.S)
print(f"stack cards processed: {n_links}")

path.write_text(src, encoding="utf-8")
print(f"{path}: applied {done}, already present {skipped}")
