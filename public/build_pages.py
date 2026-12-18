#!/usr/bin/env python3
"""Generates shopware6.html, woocommerce.html, wordpress.html, php-development.html,
sitemap.xml and llms.txt from one shared header/footer template.

Header, footer, theme bootstrap and class names are taken from the live index.html,
and all styling comes from assets/css/styles.css (+ the small assets/css/pages.css).

Usage:  python3 build_pages.py      (run from the site root, next to index.html)
Edit the text in pages_data.py, run again, deploy the generated files.
"""
import html
import json
from pathlib import Path

from pages_data import PAGES
from scenes import scene
from cases_data import CASES, CATS, BY_ID, RELATED_CASES

SITE = "https://keinstyle.dev"
EMAIL = "info@keinstyle.dev"
ASSET_V = "20261215"
LASTMOD = "2026-12-17"
OUT = Path(__file__).resolve().parent
e = html.escape
BY_SLUG = {p["slug"]: p for p in PAGES}

LOGO = """<svg width="34" height="34" viewBox="0 0 34 34" fill="none" xmlns="http://www.w3.org/2000/svg" class="site-logo"> <style> .site-logo { --logo-accent: var(--accent); } </style> <path d="M34 17C34 26.3888 26.3888 34 17 34C7.61116 34 0 26.3888 0 17C0 7.61116 7.61116 0 17 0C26.3888 0 34 7.61116 34 17Z" fill="var(--logo-accent)"/> <path d="M17.6925 3.63544C17.6925 3.06178 18.1587 2.59241 18.7305 2.63761C24.0134 3.05518 28.4593 6.63357 30.3682 11.5824C30.6161 12.2251 30.1182 12.8848 29.4294 12.8848H26.2792C25.7056 12.8848 25.2405 12.4197 25.2405 11.8461V7.77735C25.2405 7.39557 24.931 7.08607 24.5492 7.08607C24.1674 7.08607 23.858 7.39557 23.858 7.77735V13.2303C23.858 13.804 24.323 14.269 24.8966 14.269H30.2566C30.7584 14.269 31.1924 14.6274 31.2539 15.1255C31.3296 15.739 31.3686 16.3647 31.3686 17C31.3686 24.5867 25.799 30.8034 18.731 31.3623C18.1592 31.4076 17.6925 30.9382 17.6925 30.3646V22.341C17.6925 21.7673 18.1575 21.3023 18.7312 21.3023H22.8147C23.3883 21.3023 23.8534 21.7673 23.8534 22.341V26.3723C23.8534 26.7541 24.1628 27.0636 24.5446 27.0636C24.9264 27.0636 25.2359 26.7541 25.2359 26.3723V21.3046C25.2359 21.3033 25.2369 21.3023 25.2382 21.3023C25.2395 21.3023 25.2405 21.3012 25.2405 21.3V20.6102C25.2405 20.2279 24.9306 19.9181 24.5484 19.9181H18.7312C18.1575 19.9181 17.6925 19.453 17.6925 18.8794V3.63544Z" fill="white"/> <path d="M16.2729 30.3646C16.2729 30.9382 15.8071 31.4076 15.2353 31.3624C13.6014 31.2333 12.0476 30.8018 10.6241 30.121C10.279 29.956 10.0701 29.6013 10.0701 29.2187V22.341C10.0701 21.7673 10.5351 21.3023 11.1088 21.3023H15.2342C15.8079 21.3023 16.2729 21.7673 16.2729 22.341V30.3646Z" fill="white"/> <path d="M16.2729 18.8794C16.2729 19.4531 15.8079 19.9181 15.2342 19.9181H9.72623C9.15257 19.9181 8.68753 20.3831 8.68753 20.9568V26.9862C8.68753 27.8276 7.7517 28.2994 7.1403 27.7214C4.3512 25.0845 2.59674 21.258 2.59674 17C2.59674 12.8512 4.41031 9.07114 7.12616 6.42894C7.73557 5.83606 8.68753 6.30465 8.68753 7.15488V13.5777C8.68753 13.9595 8.99703 14.269 9.37881 14.269C9.7606 14.269 10.0701 13.9595 10.0701 13.5777V5.03706C10.0701 4.63442 10.3018 4.26664 10.6699 4.10346C11.9417 3.53964 13.6527 2.89043 15.2379 2.67248C15.8062 2.59434 16.2729 3.06178 16.2729 3.63544V18.8794Z" fill="white"/> </svg>"""

HEADER = """<header class="nav">
    <div class="header-wrapper wrap">
      <a class="brand" href="/" aria-label="KeinStyle home">
        <div class="brand-mark">__LOGO__</div>
        <span>kein<span style="color:var(--accent)">style</span><span style="font-weight:500;color:#8d9586">.dev</span></span>
      </a>

      <button class="menu-toggle" type="button" aria-label="Open navigation menu" aria-expanded="false" aria-controls="main-navigation">
        <svg class="icon-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
        <svg class="icon-close" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>
      </button>

      <nav class="nav-links" id="main-navigation" aria-label="Main navigation">
        <ul class="main-menu">
          <li><a href="/#services">Services</a></li>
          <li><a href="/#cases">Cases</a></li>
          <li><a href="/#perspective">Perspective</a></li>
          <li><a href="/#stack">Expertise</a></li>
          <li><a href="/#approach">Approach</a></li>
          <li><a href="/#attitude">Attitude</a></li>
        </ul>

        <div class="nav-actions">
          <div class="theme-control" aria-label="Color theme">
            <span class="sun" aria-hidden="true">☀</span>
            <label class="theme-switch" title="Toggle light or dark theme">
              <input id="theme-toggle" type="checkbox" role="switch" aria-label="Use dark theme">
                <span class="theme-switch-track"></span>
              </label>
              <span class="moon" aria-hidden="true">☾</span>
              <button class="theme-auto" id="theme-auto" type="button" aria-pressed="true" title="Follow device appearance">Auto</button>
          </div>

          <a class="nav-cta" href="/#contact">Let’s talk</a>
        </div>
      </nav>
    </div>
  </header>

  <div class="menu-backdrop" id="menu-backdrop" aria-hidden="true"></div>""".replace("__LOGO__", LOGO)

FOOTER = """<footer class="footer">
    <div class="wrap footer-inner">
      <a class="brand" href="/"><span>kein<span style="color:var(--accent)">style</span><span style="font-weight:500;color:#8d9586">.dev</span></span></a><small>INDEPENDENT DEVELOPMENT PARTNER © <span id="year">2026</span> KEINSTYLE</small><div class="footer-links">__LINKS__<a href="/privacy">Privacy</a><a href="mailto:__EMAIL__">Email</a></div>
    </div>
  </footer>""".replace("__EMAIL__", EMAIL)

PROCESS = [
    ("Tell me what you need", "A few lines about the project, the stack and where you are stuck. No formal brief required."),
    ("Get a clear reply", "A practical answer on the next step, the sensible level of solution and an honest estimate."),
    ("Focused implementation", "I work inside your repository and process, with written updates and trade-offs explained."),
    ("Handover and support", "Readable, documented code — and ongoing support if it makes sense for the project."),
]


def url_of(slug):
    return f"{SITE}/{slug}"


def head(title, desc, canonical, extra=""):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <link rel="canonical" href="{canonical}">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="theme-color" content="#f7f7f5" />
  <meta name="description" content="{e(desc)}" />
  <title>{e(title)}</title>
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="KeinStyle" />
  <meta property="og:title" content="{e(title)}" />
  <meta property="og:description" content="{e(desc)}" />
  <meta property="og:url" content="{canonical}" />
  <meta name="twitter:card" content="summary" />
  <link rel="preload" href="/assets/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="/assets/fonts/dm-mono-400-latin.woff2" as="font" type="font/woff2" crossorigin>
  <script>
    (function () {{
      var saved = null;
      try {{ saved = localStorage.getItem('keinstyle-theme'); }} catch (e) {{}}
      var prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
      var theme = saved === 'light' || saved === 'dark' ? saved : (prefersDark ? 'dark' : 'light');
      document.documentElement.dataset.theme = theme;
    }})();
  </script>
  <link rel="stylesheet" href="/assets/css/styles.css?v=20261209">
  <link rel="stylesheet" href="/assets/css/pages.css?v={ASSET_V}">
{extra}</head>"""


def jsonld(obj):
    return '  <script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>\n"


def work_card(tag, link_href, link_label):
    return f"""          <article class="work-card">
            <div class="work-visual"><div class="mock-window"><div class="mock-bar"></div><div class="mock-line"></div><div class="mock-line short"></div><div class="mock-cards"><span></span><span></span><span></span></div></div></div>
            <div class="work-copy">
              <h3>[Project title]</h3>
              <p>[What the client needed, what was built or changed, and the measurable result — one or two sentences.]</p>
              <div class="tags"><span class="tag">{e(tag)}</span><span class="tag">[Stack]</span></div>
            </div>
          </article>"""


def case_card(c, num=None, with_cat=False):
    n = f'<span class="case-num">{num:02d}</span>' if num else ""
    cat = f' data-cat="{c["cat"]}"' if with_cat else ""
    link = ""
    if c["link"]:
        link = f'<a class="work-link" href="/{c["link"]}">{e(BY_SLUG[c["link"]]["nav"])} ↗</a>'
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in c["tags"])
    return (f'          <article class="case-card"{cat}>\n'
            f'            <div class="case-meta">{n}<span class="case-main">{e(c["main"])}</span></div>\n'
            f'            <h3>{e(c["title"])}</h3>\n            <p>{e(c["desc"])}</p>\n'
            f'            <div class="tags">{tags}</div>\n            {link}\n          </article>')


def render(p):
    url = url_of(p["slug"])
    name = p["title"].split(" — ")[0]
    ld = jsonld({
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "KeinStyle", "inLanguage": "en",
             "publisher": {"@id": SITE + "/#person"}},
            {"@type": "Person", "@id": SITE + "/#person", "name": "Igor Kolesny", "url": SITE + "/", "email": EMAIL,
             "jobTitle": "Independent development partner", "worksFor": {"@type": "Organization", "name": "KeinStyle", "url": SITE + "/"},
             "knowsAbout": sorted({t for q in PAGES for t in q["stack"]}),
             "sameAs": ["https://t.me/kolesny_igor", "https://www.instagram.com/_keinstyle_/"]},
            {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "KeinStyle", "item": SITE + "/"},
                {"@type": "ListItem", "position": 2, "name": "Services", "item": SITE + "/#services"},
                {"@type": "ListItem", "position": 3, "name": p["nav"], "item": url}]},
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["desc"],
             "inLanguage": "en", "isPartOf": {"@id": SITE + "/#website"}, "breadcrumb": {"@id": url + "#breadcrumb"},
             "about": {"@id": url + "#service"}, "mainEntity": {"@id": url + "#service"},
             "dateModified": LASTMOD, "author": {"@id": SITE + "/#person"}},
            {"@type": "Service", "@id": url + "#service", "name": name, "serviceType": p["nav"],
             "description": p["summary"], "url": url, "areaServed": [{"@type": "Place", "name": "Europe"}, {"@type": "Place", "name": "Worldwide"}],
             "provider": {"@id": SITE + "/#person"}, "audience": {"@type": "Audience", "audienceType": "Web agencies and businesses"},
             "keywords": ", ".join(p["stack"]),
             "hasOfferCatalog": {"@type": "OfferCatalog", "name": p["nav"] + " services", "itemListElement": [
                 {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": d}} for t, d in p["what"]]}},
            {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"}, "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
        ],
    })

    what = "\n".join(
        f'          <article class="service"><span class="service-num">{i:02d} / {e(p["nav"].upper())}</span><h3>{e(t)}</h3><p>{e(d)}</p></article>'
        for i, (t, d) in enumerate(p["what"], 1))
    fits = "\n".join(
        f"          <li><span>{i:02d}</span><div><h3>{e(x)}</h3></div></li>" for i, x in enumerate(p["fits"], 1))
    stack = "\n".join(
        f'          <div class="stack-item">{"<span class=" + chr(34) + "status-badge status-core" + chr(34) + ">CORE</span>" if i == 0 else ""}<strong>{e(t)}</strong></div>'
        for i, t in enumerate(p["stack"]))
    steps = "\n".join(
        f'            <div class="step"><span class="step-num">{i:02d}</span><div><h3>{e(t)}</h3><p>{e(d)}</p></div></div>'
        for i, (t, d) in enumerate(p.get("process", PROCESS), 1))
    process_title = p.get("process_title", "How we would work together.")
    faq = "\n".join(
        f'          <details class="faq-item"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in p["faq"])
    related = "".join(f'<a href="/{BY_SLUG[s]["slug"]}">{e(BY_SLUG[s]["nav"])}</a>' for s in p["related"])
    cards = "\n".join(case_card(BY_ID[i]) for i in RELATED_CASES[p["slug"]])
    footer = FOOTER.replace("__LINKS__", "".join(
        f'<a href="/{BY_SLUG[s]["slug"]}">{e(BY_SLUG[s]["nav"])}</a>' for s in p["related"]) + '<a href="/">Home</a>')

    return f"""{head(p['title'], p['desc'], url, ld)}
<body data-theme="light">
  <script>document.body.dataset.theme = document.documentElement.dataset.theme || 'light';</script>

  {HEADER}

  <main id="home" class="main" role="main">
    <section class="page-hero">
      <div class="wrap page-hero-inner">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/#services">Services</a> / <span>{e(p['nav'])}</span></nav>
        <p class="pretitle">{e(p['eyebrow'])}</p>
        <h1>{e(p['h1'])}</h1>
        <p class="lead">{e(p['lead'])}</p>
        <div class="actions">
          <a class="btn btn-primary" href="/#contact">Discuss a project</a>
          <a class="btn btn-secondary" href="#what">What I can help with</a>
        </div>
      </div>
    </section>

    <section class="summary" aria-label="Summary">
      <div class="wrap">
        <p class="pretitle">In short</p>
        <p class="summary-text">{e(p['summary'])}</p>
      </div>
    </section>

    <section class="services" id="what" aria-labelledby="what-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="pretitle">What I do</p>
            <h2 id="what-title">{e(p['nav'])} work,<br>end to end.</h2>
          </div>
          <p class="section-intro">Practical, well-scoped work with direct communication — from a single feature to ongoing development capacity.</p>
        </div>
        <div class="services-list">
{what}
        </div>
      </div>
    </section>

    <section class="attitude" aria-labelledby="fits-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="pretitle">When this fits</p>
            <h2 id="fits-title">You probably need this if…</h2>
          </div>
        </div>
        <ol class="attitude-list">
{fits}
        </ol>
      </div>
    </section>

    <section class="work" aria-labelledby="cases-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="pretitle">Selected work</p>
            <h2 id="cases-title">Related work.</h2>
          </div>
          <p class="section-intro">Examples of similar projects I have worked on.</p>
        </div>
        <div class="work-grid">
{cards}
        </div>
        <p class="work-note">More projects on the <a href="/cases">case studies page</a>.</p>
      </div>
    </section>

    <section class="stack" aria-labelledby="stack-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="pretitle">Tools of the trade</p>
            <h2 id="stack-title">Tools I use here.</h2>
          </div>
        </div>
        <div class="stack-grid">
{stack}
        </div>
      </div>
    </section>

    <section class="approach" aria-labelledby="process-title">
      <div class="wrap approach-grid">
        <div class="section-head">
          <p class="pretitle">A straightforward way of working</p>
          <h2 id="process-title" class="approach-title">{e(process_title)}</h2>
          <p class="approach-copy">No big-agency layers or unnecessary process. Direct communication, thoughtful implementation and a focus on getting the job done properly.</p>
        </div>
        <div class="steps">
{steps}
        </div>
      </div>
    </section>

    <section class="faq" aria-labelledby="faq-title">
      <div class="wrap faq-wrap">
        <div>
          <p class="pretitle">FAQ</p>
          <h2 id="faq-title" class="faq-title">Common questions.</h2>
        </div>
        <div class="faq-list">
{faq}
        </div>
      </div>
    </section>

    <section class="related-row" aria-labelledby="related-title">
      <div class="wrap">
        <p class="pretitle" id="related-title">Related services</p>
        <div class="related-tags">{related}</div>
      </div>
    </section>

    <section class="socials" aria-labelledby="next-title">
      <div class="wrap socials-grid">
        <div class="socials-copy">
          <p class="pretitle">Next step</p>
          <h2 id="next-title">Let’s talk about your {e(p['nav'])} project.</h2>
          <p>No sales calls, no formal pitches. Share a few lines about the project and you’ll get a clear, practical reply on the next step.</p>
          <p class="page-cta-btn"><a class="btn btn-primary" href="/#contact">Send an inquiry</a></p>
        </div>
        <div class="next-visual" aria-hidden="true">
          {scene(p["scene"])}
        </div>
      </div>
    </section>
  </main>

  {footer}

  <script src="/assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def render_cases():
    url = f"{SITE}/cases"
    title = "Case Studies — WordPress, WooCommerce, Shopware, PHP & Cloudflare Projects"
    desc = "Selected projects: custom Shopware 6 and WooCommerce development, WordPress plugins, PHP backends, API integrations, automation, AI integration, serverless apps and hosting work."
    ld = jsonld({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "KeinStyle", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Case studies", "item": url}]},
        {"@type": "CollectionPage", "name": "Case studies", "url": url, "description": desc,
         "mainEntity": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i, "name": c["title"], "description": c["desc"]}
             for i, c in enumerate(CASES, 1)]}}]})
    chips = "".join(
        f'<button class="chip" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(v)}</button>'
        for k, v in CATS)
    cards = "\n".join(case_card(c, i, True) for i, c in enumerate(CASES, 1))
    footer = FOOTER.replace("__LINKS__", "".join(
        f'<a href="/{x}">{e(BY_SLUG[x]["nav"])}</a>' for x in ("shopware6", "woocommerce", "wordpress")) + '<a href="/">Home</a>')
    return f"""{head(title, desc, url, ld)}
<body data-theme="light">
  <script>document.body.dataset.theme = document.documentElement.dataset.theme || 'light';</script>

  {HEADER}

  <main id="home" class="main" role="main">
    <section class="page-hero">
      <div class="wrap page-hero-inner">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Case studies</span></nav>
        <p class="pretitle">Case studies</p>
        <h1>Selected work.<br>Real problems, solved.</h1>
        <p class="lead">A closer look at the kind of projects I take on: custom eCommerce and CMS development, backend systems, integrations, automation and infrastructure.</p>
        <div class="actions">
          <a class="btn btn-primary" href="/#contact">Discuss a project</a>
          <a class="btn btn-secondary" href="#all-cases">Browse all cases</a>
        </div>
      </div>
    </section>

    <section class="work" id="all-cases" aria-labelledby="all-title">
      <div class="wrap">
        <div class="section-head">
          <div>
            <p class="pretitle">All projects</p>
            <h2 id="all-title">{len(CASES)} case studies.</h2>
          </div>
          <p class="section-intro">Filter by area. Client names are not shown; the work is described by what was built and with what.</p>
        </div>
        <div class="chips" role="group" aria-label="Filter case studies">{chips}</div>
        <div class="work-grid case-grid" id="case-grid">
{cards}
        </div>
        <p class="work-note" id="case-empty" hidden>No projects in this category yet.</p>
      </div>
    </section>

    <section class="socials" aria-labelledby="next-title">
      <div class="wrap socials-grid">
        <div class="socials-copy">
          <p class="pretitle">Next step</p>
          <h2 id="next-title">Have a similar project?</h2>
          <p>No sales calls, no formal pitches. Share a few lines about the project and you’ll get a clear, practical reply on the next step.</p>
          <p class="page-cta-btn"><a class="btn btn-primary" href="/#contact">Send an inquiry</a></p>
        </div>
        <div class="next-visual" aria-hidden="true">
          {scene("code")}
        </div>
      </div>
    </section>
  </main>

  {footer}

  <script src="/assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def render_privacy():
    url = f"{SITE}/privacy"
    title = "Privacy Policy — KeinStyle"
    desc = "How keinstyle.dev handles data: hosting on Cloudflare, email contact via Cloudflare Email Routing, and no cookies, analytics or third-party trackers."
    ld = jsonld({"@context": "https://schema.org", "@graph": [
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "KeinStyle", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Privacy Policy", "item": url}]},
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc, "inLanguage": "en",
         "dateModified": LASTMOD, "isPartOf": {"@type": "WebSite", "url": SITE + "/", "name": "KeinStyle"}}]})
    footer = FOOTER.replace("__LINKS__", "".join(
        f'<a href="/{x}">{e(BY_SLUG[x]["nav"])}</a>' for x in ("shopware6", "woocommerce", "wordpress")) + '<a href="/">Home</a>')
    blocks = [
        ("Who is responsible", "Controller and contact",
         f"This website is operated by <strong>KeinStyle</strong> (Independent Development Partner). For any privacy question, write to <a href=\"mailto:{EMAIL}\">{EMAIL}</a>."),
        ("Hosting & CDN", "Cloudflare",
         "The site is hosted on Cloudflare. To deliver pages quickly and keep the site secure, Cloudflare processes technical data such as your IP address, browser type and time of access. I do not use this data to identify you."),
        ("Email contact", "Cloudflare Email Routing",
         f"If you click a <code>mailto:</code> link and send an email, your email address and the content of your message are processed solely to answer your request. Incoming mail is routed through Cloudflare Email Routing."),
        ("Cookies & trackers", "None",
         "This site does not use marketing cookies, analytics or third-party trackers, so there is no cookie banner. Your light/dark theme choice is stored only in your own browser (local storage) and is never sent to a server."),
    ]
    items = "\n".join(
        f'          <article class="service"><span class="service-num">{i:02d} / {e(k.upper())}</span><h3>{e(t)}</h3><p>{body}</p></article>'
        for i, (t, k, body) in enumerate(blocks, 1))
    return f"""{head(title, desc, url, ld)}
<body data-theme="light">
  <script>document.body.dataset.theme = document.documentElement.dataset.theme || 'light';</script>

  {HEADER}

  <main id="home" class="main" role="main">
    <section class="page-hero">
      <div class="wrap page-hero-inner">
        <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <span>Privacy Policy</span></nav>
        <p class="pretitle">Privacy</p>
        <h1>Privacy Policy.</h1>
        <p class="lead">Short and plain: what happens with your data when you visit this site or write to me. Last updated: {LASTMOD}.</p>
      </div>
    </section>

    <section class="services" aria-label="Privacy Policy">
      <div class="wrap">
        <div class="services-list privacy-list">
{items}
        </div>
      </div>
    </section>
  </main>

  {footer}

  <script src="/assets/js/site.js?v={ASSET_V}" defer></script>
</body>
</html>
"""


def main():
    for p in PAGES:
        (OUT / f"{p['slug']}.html").write_text(render(p), encoding="utf-8")
        print("wrote", f"{p['slug']}.html")
    (OUT / "privacy.html").write_text(render_privacy(), encoding="utf-8")
    (OUT / "cases.html").write_text(render_cases(), encoding="utf-8")
    print("wrote cases.html")
    urls = [SITE + "/", SITE + "/cases"] + [url_of(p["slug"]) for p in PAGES] + [SITE + "/privacy"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f"  <url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in urls) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm, encoding="utf-8")
    llms = ("# KeinStyle\n\n> Independent development partner for web agencies and businesses (Igor Kolesny). "
            "Custom WordPress, WooCommerce, Shopware 6 and PHP development, integrations and long-term support.\n\n## Services\n\n"
            + "".join(f"- [{p['nav']}]({url_of(p['slug'])}): {p['desc']}\n" for p in PAGES)
            + f"\n## Case studies\n\n- [All case studies]({SITE}/cases): selected projects in eCommerce, WordPress, PHP, automation, AI integration and infrastructure.\n"
            + f"\n## Legal\n\n- [Privacy Policy]({SITE}/privacy): hosting on Cloudflare, email contact, no cookies or trackers.\n"
            + f"\n## Contact\n\n- Email: {EMAIL}\n- Website: {SITE}/\n")
    (OUT / "llms.txt").write_text(llms, encoding="utf-8")
    print("wrote sitemap.xml, llms.txt")


if __name__ == "__main__":
    main()
