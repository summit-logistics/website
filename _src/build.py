"""Builds the Summit Logistics static site.

Run from the repository root:  python3 _src/build.py
Every page shares the header, footer and styles in assets/. Edit page content below,
then rebuild and push; GitHub Pages publishes main automatically.
"""
import datetime
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = 'https://summitlogistics.co.uk/'
EMAIL = 'hello@summitlogistics.co.uk'
ADDRESS = 'Base Camp, 1 Rhodes Way, Watford, Hertfordshire, WD24 4YW'
FONTS = 'https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,600..900&family=Barlow:wght@400;500;600;700&display=swap'

NAV = [
    ('services.html', 'Services'),
    ('sectors.html', 'Sectors'),
    ('overseas.html', 'Overseas brands'),
    ('warehouse.html', 'Warehouse'),
    ('security.html', 'Security'),
    ('how-it-works.html', 'How it works'),
]

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

# Line icons: granite strokes with one signal-yellow shape.
ICONS = {
    'box': '<path d="M8 18l16-8 16 8v16l-16 8-16-8z" fill="#F7C51E" stroke="none" opacity=".9"/><path d="M8 18l16-8 16 8v16l-16 8-16-8zM8 18l16 8 16-8M24 26v16"/>',
    'truck': '<rect x="6" y="15" width="22" height="16" rx="2" fill="#F7C51E" stroke="none"/><path d="M6 15h22v16H6zM28 21h8l6 6v4H28"/><circle cx="14" cy="34" r="3.5" fill="#fff"/><circle cx="34" cy="34" r="3.5" fill="#fff"/>',
    'return': '<circle cx="28" cy="26" r="12" fill="#F7C51E" stroke="none"/><path d="M16 12l-8 8 8 8"/><path d="M8 20h20a10 10 0 010 20h-6"/>',
    'rack': '<rect x="12" y="10" width="7" height="12" fill="#F7C51E" stroke="none"/><path d="M8 6v36M40 6v36M8 22h32M8 34h32M12 22V10h7v12M24 22V12M28 22V9M22 34v-8h6v8"/>',
    'clock': '<circle cx="24" cy="26" r="15" fill="#F7C51E" stroke="none"/><circle cx="24" cy="26" r="15"/><path d="M24 17v9l6 4M19 6h10"/>',
    'tool': '<circle cx="31" cy="15" r="7" fill="#F7C51E" stroke="none"/><path d="M30 6a9 9 0 00-8 12L8 32l8 8 14-14a9 9 0 0012-8l-6 3-6-6z"/>',
    'code': '<rect x="6" y="10" width="36" height="28" rx="3" fill="#F7C51E" stroke="none" opacity=".35"/><path d="M17 16l-8 8 8 8M31 16l8 8-8 8M27 13l-6 22"/>',
    'globe': '<circle cx="24" cy="24" r="17" fill="#F7C51E" stroke="none" opacity=".5"/><circle cx="24" cy="24" r="17"/><path d="M7 24h34M24 7c6 6 6 28 0 34M24 7c-6 6-6 28 0 34"/>',
    'house': '<rect x="17" y="27" width="14" height="15" fill="#F7C51E" stroke="none"/><path d="M6 42V20L24 8l18 12v22M17 42V27h14v15"/>',
    'shield': '<path d="M24 5l15 6v11c0 10-7 17-15 20C16 39 9 32 9 22V11z" fill="#F7C51E" stroke="none" opacity=".6"/><path d="M24 5l15 6v11c0 10-7 17-15 20C16 39 9 32 9 22V11z"/><path d="M17 23l5 5 9-10"/>',
    'tag': '<path d="M6 24V7h17l19 19-17 17z" fill="#F7C51E" stroke="none" opacity=".6"/><path d="M6 24V7h17l19 19-17 17z"/><circle cx="15" cy="16" r="3"/>',
    'alarm': '<path d="M14 34V22a10 10 0 0120 0v12z" fill="#F7C51E" stroke="none"/><path d="M14 34V22a10 10 0 0120 0v12M10 34h28M21 39a3 3 0 006 0M24 7v4M9 15l3 2M39 15l-3 2"/>',
    'fog': '<path d="M14 30a8 8 0 01-1-16 11 11 0 0121-3 8 8 0 012 19z" fill="#F7C51E" stroke="none" opacity=".75"/><path d="M14 30a8 8 0 01-1-16 11 11 0 0121-3 8 8 0 012 19zM10 37h22M17 43h22"/>',
    'camera': '<path d="M7 13l26 8-3 10L4 23z" fill="#F7C51E" stroke="none"/><path d="M7 13l26 8-3 10L4 23zM33 21l7-2 2 8-9 3M19 28l-2 8H8M8 31v10"/>',
    'fire': '<path d="M24 43c-8 0-13-6-13-13 0-8 7-12 8-20 4 3 6 7 6 11 2-2 3-4 3-6 5 4 9 9 9 15 0 7-5 13-13 13z" fill="#F7C51E" stroke="none" opacity=".8"/><path d="M24 43c-8 0-13-6-13-13 0-8 7-12 8-20 4 3 6 7 6 11 2-2 3-4 3-6 5 4 9 9 9 15 0 7-5 13-13 13z"/>',
    'scan': '<rect x="9" y="13" width="30" height="22" fill="#F7C51E" stroke="none" opacity=".5"/><path d="M6 14V7h8M34 7h8v7M42 34v7h-8M14 41H6v-7M14 16v16M19 16v16M23 16v16M28 16v16M34 16v16"/>',
    'lock': '<rect x="10" y="21" width="28" height="21" rx="3" fill="#F7C51E" stroke="none"/><rect x="10" y="21" width="28" height="21" rx="3"/><path d="M16 21v-6a8 8 0 0116 0v6M24 29v6"/>',
    'eye': '<path d="M4 24s7-12 20-12 20 12 20 12-7 12-20 12S4 24 4 24z" fill="#F7C51E" stroke="none" opacity=".55"/><path d="M4 24s7-12 20-12 20 12 20 12-7 12-20 12S4 24 4 24z"/><circle cx="24" cy="24" r="6"/>',
    'check': '<rect x="10" y="9" width="28" height="33" rx="3" fill="#F7C51E" stroke="none" opacity=".5"/><rect x="10" y="9" width="28" height="33" rx="3"/><path d="M18 6h12v6H18zM17 27l5 5 9-10"/>',
    'hanger': '<path d="M6 38l18-12 18 12z" fill="#F7C51E" stroke="none" opacity=".85"/><path d="M20 14a4 4 0 118 0c0 3-4 4-4 7v5M24 26L6 38h36z"/>',
    'chip': '<rect x="13" y="13" width="22" height="22" rx="2" fill="#F7C51E" stroke="none"/><rect x="13" y="13" width="22" height="22" rx="2"/><rect x="19" y="19" width="10" height="10"/><path d="M19 13V7M24 13V7M29 13V7M19 41v-6M24 41v-6M29 41v-6M13 19H7M13 24H7M13 29H7M41 19h-6M41 24h-6M41 29h-6"/>',
    'gem': '<path d="M8 18l8-9h16l8 9-16 21z" fill="#F7C51E" stroke="none" opacity=".8"/><path d="M8 18l8-9h16l8 9-16 21zM8 18h32M18 9l-3 9 9 21 9-21-3-9"/>',
    'compass': '<path d="M31 17l-5 11-9 3 5-11z" fill="#F7C51E" stroke="none"/><circle cx="24" cy="24" r="17"/><path d="M31 17l-5 11-9 3 5-11zM24 4v4M24 40v4M4 24h4M40 24h4"/>',
    'people': '<circle cx="17" cy="16" r="6" fill="#F7C51E" stroke="none"/><circle cx="17" cy="16" r="6"/><circle cx="32" cy="18" r="5"/><path d="M6 40c0-7 5-12 11-12s11 5 11 12M27 31c1-2 3-3 5-3 5 0 9 4 9 10"/>',
}


def icon(name, ink='#15202B'):
    return (f'<svg viewBox="0 0 48 48" fill="none" stroke="{ink}" stroke-width="2.2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


def route_art():
    """Stepped route on a faint grid: goods in, stored, picked and packed, delivered.
    It climbs left to right like the arrow in the logo."""
    steps = [(30, 400, 'Goods in'), (200, 300, 'Stored securely'), (370, 200, 'Picked & packed'), (540, 100, 'Delivered')]
    chips = ''
    for i, (x, y, label) in enumerate(steps):
        w = round(len(label) * 8.4 + 28)
        chips += (f'<rect x="{x + 8}" y="{y - 52}" width="{w}" height="32" rx="4" fill="#22313F" stroke="#2F4050"/>'
                  f'<text x="{x + 22}" y="{y - 31}" fill="#FFFFFF" font-family="Barlow, Arial, sans-serif" font-size="15" font-weight="600">{label}</text>')
    nodes = ''.join(
        f'<circle cx="{x}" cy="{y}" r="10" fill="{"#F7C51E" if i == 3 else "#15202B"}" stroke="#F7C51E" stroke-width="4"/>'
        for i, (x, y, _) in enumerate(steps))
    return (
        '<svg class="route-art" viewBox="0 0 660 440" role="img" aria-label="Goods in, stored securely, picked and packed, delivered">'
        '<defs><pattern id="grid" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M34 0H0V34" fill="none" stroke="#A9CCDA" stroke-opacity=".10"/></pattern>'
        '<radialGradient id="fade" cx="55%" cy="55%" r="60%"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
        '<mask id="gm"><rect width="660" height="440" fill="url(#fade)"/></mask></defs>'
        '<rect width="660" height="440" fill="url(#grid)" mask="url(#gm)"/>'
        '<path d="M30 400H200V300H370V200H540V100H660V440H30Z" fill="#22313F" opacity=".45"/>'
        '<path class="route" d="M30 400H200V300H370V200H540V100H628" fill="none" stroke="#F7C51E" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 13"/>'
        '<path d="M626 86L652 100L626 114Z" fill="#F7C51E"/>'
        f'{nodes}{chips}</svg>')


def sector_icon(name):
    return icon(name, '#A9CCDA').replace('<svg ', '<svg class="mini" ', 1)


SECTOR_PAGES = ('fashion.html', 'electronics.html', 'jewellery.html', 'sports-outdoor.html')


def nav_html(active):
    if active in SECTOR_PAGES:
        active = 'sectors.html'
    cur = ' aria-current="page"'
    links = ''.join(
        f'<li><a href="{href}"{cur if href == active else ""}>{label}</a></li>' for href, label in NAV)
    return f'''<header class="nav">
  <div class="wrap">
    <a class="logo" href="./" aria-label="Summit Logistics home"><img src="assets/img/summit-wordmark-white.png" alt="Summit Logistics" width="230" height="38"></a>
    <button class="menu" type="button" aria-expanded="false" aria-label="Open menu"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>Menu</button>
    <ul>{links}</ul>
    <a class="btn btn-y" href="contact.html">Get a quote</a>
  </div>
</header>'''


FOOTER = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <a class="logo" href="./"><img src="assets/img/summit-wordmark-white.png" alt="Summit Logistics" width="205" height="34"></a>
        <p>Secure UK 3PL and e-commerce fulfilment for growing brands, from fashion to electronics and jewellery. Serving London and the South East and delivering across the UK.</p>
      </div>
      <div><h3>Services</h3><ul>
        <li><a href="services.html#ecommerce">E-commerce fulfilment</a></li>
        <li><a href="services.html#wholesale">Wholesale and B2B</a></li>
        <li><a href="services.html#storage">Storage and goods in</a></li>
        <li><a href="services.html#returns">Returns</a></li>
        <li><a href="overseas.html">Overseas brands</a></li>
      </ul></div>
      <div><h3>Sectors</h3><ul>
        <li><a href="fashion.html">Fashion and apparel</a></li>
        <li><a href="electronics.html">Electronics and tech</a></li>
        <li><a href="jewellery.html">Jewellery and accessories</a></li>
        <li><a href="sports-outdoor.html">Sports and outdoor</a></li>
      </ul></div>
      <div><h3>Summit</h3><ul>
        <li><a href="warehouse.html">Our warehouse</a></li>
        <li><a href="security.html">Security</a></li>
        <li><a href="how-it-works.html">How it works</a></li>
        <li><a href="faqs.html">FAQs</a></li>
      </ul></div>
      <div><h3>Contact</h3>
        <address><p>{ADDRESS.replace(", Watford", "<br>Watford")}</p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p></address>
      </div>
    </div>
    <div class="legal">
      <p>Summit Logistics is a trading name of The Boarding Company Limited, registered in England and Wales, company number 05409600. Registered office: Base Camp, 1 Rhodes Way, Watford, WD24 4YW.</p>
      <p class="secure-line">{icon('lock', '#C9D6DE')}Grade 4 monitored alarm &middot; Smoke security &middot; Monitored fire protection &middot; CCTV</p>
      <p>&copy; <span id="yr">2026</span> Summit Logistics</p>
    </div>
  </div>
</footer>'''


def cta(title='Tell us what you sell', text="Share a few numbers and we'll send you a tailored rate card. Estimates are fine."):
    return f'''<section class="band cta">
  <div class="wrap">
    <div><h2>{title}</h2><p>{text}</p></div>
    <div class="btns"><a class="btn btn-g" href="contact.html">Get a quote {ARROW}</a><a class="btn btn-o" href="mailto:{EMAIL}">Email us</a></div>
  </div>
</section>'''


def page_hero(title, intro, crumb):
    return f'''<section class="page-hero">
  <div class="txt"><div class="wrap">
    <p class="crumbs"><a href="./">Home</a> / {crumb}</p>
    <h1>{title}</h1>
    <p>{intro}</p>
  </div></div>
</section>'''


BUSINESS = {
    "@type": "LocalBusiness",
    "@id": URL + "#business",
    "name": "Summit Logistics",
    "url": URL,
    "logo": URL + "assets/img/summit-wordmark-granite.png",
    "image": [URL + "assets/img/base-camp.jpg", URL + "assets/img/og-image.jpg"],
    "description": "Secure UK third-party logistics (3PL) and e-commerce fulfilment for fashion, electronics, jewellery and sports brands, from a fulfilment centre in Watford, Hertfordshire, serving London and the South East.",
    "email": EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "Base Camp, 1 Rhodes Way", "addressLocality": "Watford",
                "addressRegion": "Hertfordshire", "postalCode": "WD24 4YW", "addressCountry": "GB"},
    "areaServed": [{"@type": "City", "name": "London"}, {"@type": "AdministrativeArea", "name": "Hertfordshire"},
                   {"@type": "AdministrativeArea", "name": "South East England"}, {"@type": "Country", "name": "United Kingdom"}],
    "knowsAbout": ["Third-party logistics", "3PL", "E-commerce fulfilment", "Fashion fulfilment", "Apparel fulfilment",
                   "Pick and pack", "Secure warehousing", "Returns management", "Cross-docking", "Electronics fulfilment", "Jewellery fulfilment", "Sports and outdoor fulfilment"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "3PL services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s, "serviceType": "Third-party logistics",
                                           "provider": {"@id": URL + "#business"}, "areaServed": "United Kingdom"}}
        for s in ["E-commerce fulfilment", "Fashion and clothing fulfilment", "Pick and pack", "Warehousing and storage",
                  "Wholesale distribution and cross-docking", "Returns management", "UK next-day and 48-hour delivery",
                  "Electronics fulfilment", "Jewellery and accessories fulfilment", "Sports and outdoor fulfilment", "Secure storage for high-value stock", "Import support for overseas brands", "Showroom and office hire"]]},
}


def render(slug, title, desc, body, jsonld=None, og_title=None):
    canon = URL if slug == 'index.html' else URL + slug
    ld = ''
    if jsonld:
        ld = '<script type="application/ld+json">\n' + json.dumps({"@context": "https://schema.org", "@graph": jsonld}, indent=1, ensure_ascii=False).replace('</', '<\\/') + '\n</script>\n'
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#15202B">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_GB">
<meta property="og:site_name" content="Summit Logistics">
<meta property="og:title" content="{html.escape(og_title or title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{URL}assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico?v=3" sizes="48x48">
<link rel="icon" href="favicon.svg?v=3" type="image/svg+xml">
<link rel="icon" href="favicon-32.png?v=3" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png?v=3">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="assets/css/site.css">
<script>if('IntersectionObserver'in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){{document.documentElement.classList.add('rv');setTimeout(function(){{if(!window.__rv)document.documentElement.classList.remove('rv')}},2500)}}</script>
{ld}</head>
<body>
{nav_html(slug)}
<main>
{body}
</main>
{FOOTER}
<script src="assets/js/site.js"></script>
</body>
</html>
'''


# ---------------------------------------------------------------- pages
PAGES = {}

PAGES['index.html'] = dict(
    title='Secure 3PL & E-commerce Fulfilment, South East | Summit Logistics',
    og='Summit Logistics | Your route to UK customers',
    desc='Secure UK 3PL in Watford for fashion, electronics, jewellery and sports brands. Storage, pick and pack, next-day delivery and returns, serving London and the South East.',
    ld=[BUSINESS, {"@type": "WebSite", "@id": URL + "#website", "url": URL, "name": "Summit Logistics", "inLanguage": "en-GB", "publisher": {"@id": URL + "#business"}}],
    body=f'''<section class="hero">
  <div class="wrap hero-grid">
    <div class="copy">
    <h1>Your route to UK customers<span class="sub">Secure fulfilment for growing brands, from fashion to electronics and jewellery. In Watford, serving London and the South East.</span></h1>
    <p>We look after your stock, pick, pack and deliver your orders and handle your returns, so you can get on with designing and selling.</p>
    <div class="btns"><a class="btn btn-y" href="contact.html">Get a quote {ARROW}</a><a class="btn btn-o" href="services.html">Our services</a></div>
    </div>
    <div class="art">{route_art()}</div>
  </div>
</section>

<section class="band">
  <div class="wrap post-wrap">
    <div>
      <h2>Built for brands that care how it arrives</h2>
      <p class="lede" style="margin-top:16px">Clothing in every size, high-value electronics and jewellery, bulky sports kit. We store it securely, pick it accurately and deliver it the way your customers expect.</p>
      <a class="more" href="services.html">See what we do</a>
    </div>
    <div class="post" aria-label="Summit Logistics at a glance">
      <div class="board">Next-day UK delivery<small>or 48-hour, to the whole UK</small></div>
      <div class="board l">Returns handled here<small>checked and back on sale fast</small></div>
      <div class="board">Watford, M1 and M25<small>easy to reach from London</small></div>
      <div class="board l">Your packaging<small>every parcel in your brand</small></div>
    </div>
  </div>
</section>

<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>What we do</h2><a class="more" href="services.html">All services</a></div>
    <div class="grid g4">
      <a class="tile" href="services.html#ecommerce">{icon('box')}<h3>E-commerce fulfilment</h3><p>Orders picked, packed and shipped in your branding.</p><span class="go">Find out more</span></a>
      <a class="tile" href="services.html#wholesale">{icon('truck')}<h3>Wholesale and B2B</h3><p>Shop replenishment, pre-book deliveries and cross-docking.</p><span class="go">Find out more</span></a>
      <a class="tile" href="services.html#returns">{icon('return')}<h3>Returns</h3><p>Checked, repacked and back on sale, here in the UK.</p><span class="go">Find out more</span></a>
      <a class="tile" href="services.html#storage">{icon('rack')}<h3>Storage and goods in</h3><p>Containers, pallets and cartons, on racking for every size.</p><span class="go">Find out more</span></a>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="head"><div><p class="kicker">Security</p><h2>Trusted with high-value stock</h2></div><p>Brands hand us the stock their year depends on. We protect it, check it and account for every unit.</p></div>
    <div class="grid g4 sec">
      <div>{icon('alarm', '#FFFFFF')}<h3>Grade 4 monitored alarm</h3><p>The highest grade of intruder alarm, backed by a smoke security system.</p></div>
      <div>{icon('camera', '#FFFFFF')}<h3>CCTV and fire protection</h3><p>Cameras on site and monitored fire protection.</p></div>
      <div>{icon('scan', '#FFFFFF')}<h3>Every unit scanned</h3><p>Checked on arrival, then scanned in and scanned out.</p></div>
      <div>{icon('eye', '#FFFFFF')}<h3>Always visible</h3><p>Your own area, a named supervisor and access to your stock levels.</p></div>
    </div>
    <p style="margin:34px 0 0"><a class="more" href="security.html">How we protect your stock</a></p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="head"><h2>Who we work with</h2><a class="more" href="sectors.html">All sectors</a></div>
    <div class="grid g4">
      <a class="sector" href="fashion.html"><div><h3>Fashion and apparel</h3><p>Size-accurate picking, fast returns and parcels that feel like your brand.</p></div><span class="go">Fashion &rarr;</span>{sector_icon('hanger')}</a>
      <a class="sector" href="electronics.html"><div><h3>Electronics and tech</h3><p>High-value stock kept secure, scanned and delivered tracked.</p></div><span class="go">Electronics &rarr;</span>{sector_icon('chip')}</a>
      <a class="sector" href="jewellery.html"><div><h3>Jewellery and accessories</h3><p>Small, valuable pieces packed beautifully and signed for.</p></div><span class="go">Jewellery &rarr;</span>{sector_icon('gem')}</a>
      <a class="sector" href="sports-outdoor.html"><div><h3>Sports and outdoor</h3><p>Long, bulky and seasonal kit, stored properly.</p></div><span class="go">Sports and outdoor &rarr;</span>{sector_icon('compass')}</a>
    </div>
  </div>
</section>

<section class="band soft">
  <div class="wrap split">
    <figure class="photo"><img src="assets/img/base-camp.jpg" width="1800" height="566" alt="Aerial view of Base Camp, the Summit Logistics fulfilment centre in Watford, Hertfordshire"><figcaption>Base Camp, Watford</figcaption></figure>
    <div>
      <h2>Our Watford warehouse</h2>
      <p class="lede" style="margin:16px 0">On the M1 and M25 corridor, close enough to London that you can come and see your stock.</p>
      <ul class="ticks" style="margin-bottom:22px">
        <li>Pick bins, racking and pallet space for every size of product</li>
        <li>Grade 4 monitored alarm, smoke security and CCTV</li>
        <li>Your stock held in its own dedicated area</li>
        <li>Showroom and office space on site</li>
      </ul>
      <a class="more" href="warehouse.html">Visit Base Camp</a>
    </div>
  </div>
</section>

<section class="band dark">
  <div class="wrap">
    <div class="head"><h2>Up and running in four steps</h2><a class="more" href="how-it-works.html" style="color:#fff">How it works</a></div>
    <ol class="steps">
      <li><h3>Intro call</h3><p>Tell us what you sell and your rough volumes.</p></li>
      <li><h3>Your rate card</h3><p>A clear, itemised quote and simple terms.</p></li>
      <li><h3>Connect and ship in</h3><p>We link your shop and receive your stock.</p></li>
      <li><h3>Go live</h3><p>Orders flow out in your branding.</p></li>
    </ol>
  </div>
</section>

{cta()}''')

PAGES['services.html'] = dict(
    title='3PL Services: Fulfilment, Storage & Returns | Summit Logistics',
    desc='E-commerce fulfilment, wholesale and B2B distribution, storage, next-day UK delivery and returns from our Watford fulfilment centre.',
    body=page_hero('3PL services', 'Everything between your factory and your customer. Pick what you need now and add more as you grow.', 'Services') + f'''
<section class="band">
  <div class="wrap svc">
    <article id="ecommerce">{icon('box')}<div><h2>E-commerce fulfilment</h2><p>Your D2C orders picked, packed and dispatched under your brand.</p></div>
      <ul class="ticks"><li>White-label parcels with your packaging and inserts</li><li>Orders by CSV file or API</li><li>Live stock and order status in our warehouse system</li></ul></article>
    <article id="wholesale">{icon('truck')}<div><h2>Wholesale and B2B</h2><p>Keep your stockists supplied from the same stock as your website.</p></div>
      <ul class="ticks"><li>In-season replenishment to shops</li><li>Pre-book deliveries</li><li>Cross-docking of palletised orders</li></ul></article>
    <article id="storage">{icon('rack')}<div><h2>Storage and goods in</h2><p>Your stock in its own area, from small, high-value items to oversize boxes.</p></div>
      <ul class="ticks"><li>Containers, pallets and cartons received and checked</li><li>Pick bins, long-item racking and pallet locations</li><li>Grade 4 monitored alarm, smoke security and CCTV</li></ul></article>
    <article id="delivery">{icon('clock')}<div><h2>UK delivery</h2><p>Fast delivery to customers anywhere in the UK.</p></div>
      <ul class="ticks"><li>Next-day and 48-hour services</li><li>Oversize boxes and pallets</li><li>Rates linked to our carriers</li></ul></article>
    <article id="returns">{icon('return')}<div><h2>Returns and warranty</h2><p>Returns come back to a UK address and go back on sale quickly.</p></div>
      <ul class="ticks"><li>Quality check, repack and restock</li><li>Faulty items set aside for your review</li><li>Returns-only service for overseas brands</li></ul></article>
    <article id="extras">{icon('tool')}<div><h2>Specialist extras</h2><p>The things a general warehouse can't offer.</p></div>
      <ul class="ticks"><li>On-site workshop for product preparation</li><li>Showroom and office space to hire</li><li>Introductions to UK freight forwarders and agents</li></ul></article>
  </div>
</section>

<section class="band soft">
  <div class="wrap split top">
    <div><h2>How pricing works</h2><p class="lede" style="margin-top:16px">Every account gets an itemised rate card, so you know exactly what you pay for. We keep setup costs low and invoice monthly.</p><a class="more" href="how-it-works.html#pricing">See what a rate card covers</a></div>
    <ul class="points" style="grid-template-columns:1fr 1fr">
      <li><b>Storage</b><span>Per bin or pallet, per week</span></li>
      <li><b>Pick and pack</b><span>Per order and per extra item</span></li>
      <li><b>Delivery</b><span>Passed on at carrier-linked rates</span></li>
      <li><b>Returns</b><span>Per item, checked and restocked</span></li>
    </ul>
  </div>
</section>

{cta()}''')

PAGES['fashion.html'] = dict(
    title='Fashion & Clothing Fulfilment, South East UK | Summit Logistics',
    desc='3PL for fashion and clothing brands: size-accurate pick and pack, fast UK returns, branded parcels and stockist replenishment from Watford, near London.',
    body=page_hero('Fashion and clothing fulfilment', 'The right size to the right customer, returns turned round fast, and every parcel in your brand.', '<a href="sectors.html">Sectors</a> / Fashion') + f'''
<section class="band">
  <div class="wrap">
    <ul class="points">
      <li><b>Every size, every colourway</b><span>Each variant has its own pick location, so customers get exactly what they ordered.</span></li>
      <li><b>Returns back on sale fast</b><span>Checked, repacked and restocked here in the UK. Anything faulty is set aside for you.</span></li>
      <li><b>Your unboxing</b><span>Your packaging, inserts and thank-you cards, packed the way you specify.</span></li>
      <li><b>Ready for drops</b><span>Extra hands planned around launches, sale periods and the run-up to Christmas.</span></li>
      <li><b>Stockists too</b><span>Replenish shops and stockists from the same stock as your website.</span></li>
      <li><b>Close to London</b><span>Visit your stock, or host buyers in our showroom.</span></li>
    </ul>
  </div>
</section>

<section class="band soft">
  <div class="wrap split">
    <div><h2>Who it's for</h2><p class="lede" style="margin-top:16px">Streetwear, outerwear, knitwear, base layers, footwear and accessories. From start-ups sending their first hundred orders to established labels.</p></div>
    <div class="panel"><h3 style="margin-bottom:10px">Already with a 3PL?</h3><p style="margin:0 0 16px;color:var(--slate)">Send us your current volumes and we'll show you what moving would look like, before you commit to anything.</p><a class="btn btn-y" href="contact.html">Compare a quote {ARROW}</a></div>
  </div>
</section>

{cta('Let\'s talk about your range')}''')

PAGES['sectors.html'] = dict(
    title='Sectors We Work With | Summit Logistics 3PL',
    desc='Summit Logistics fulfils for fashion and apparel, electronics and tech, jewellery and accessories, and sports and outdoor brands, from a secure warehouse in Watford.',
    body=page_hero('Who we work with', 'From clothing in every size to small, high-value electronics and jewellery. If it sells online, talk to us.', 'Sectors') + f'''
<section class="band">
  <div class="wrap">
    <div class="grid g2">
      <a class="sector" href="fashion.html"><div><h3>Fashion and apparel</h3><p>Every size and colourway in its own location, returns back on sale fast and parcels in your brand.</p></div><span class="go">Fashion fulfilment &rarr;</span>{sector_icon('hanger')}</a>
      <a class="sector" href="electronics.html"><div><h3>Electronics and tech</h3><p>Secure storage, every unit scanned in and out, tracked delivery and warranty returns handled.</p></div><span class="go">Electronics fulfilment &rarr;</span>{sector_icon('chip')}</a>
      <a class="sector" href="jewellery.html"><div><h3>Jewellery and accessories</h3><p>Small, valuable pieces kept secure, packed the way you specify and delivered signed for.</p></div><span class="go">Jewellery fulfilment &rarr;</span>{sector_icon('gem')}</a>
      <a class="sector" href="sports-outdoor.html"><div><h3>Sports and outdoor</h3><p>Racking for long and oversize products, an on-site workshop and planning for seasonal peaks.</p></div><span class="go">Sports and outdoor fulfilment &rarr;</span>{sector_icon('compass')}</a>
    </div>
  </div>
</section>

<section class="band soft">
  <div class="wrap split">
    <div><h2>Selling something else?</h2><p class="lede" style="margin-top:16px">Homeware, beauty, gifts or something we haven't thought of. Tell us what you sell and we'll tell you honestly whether we're the right fit.</p></div>
    <div><a class="btn btn-y" href="contact.html">Get in touch {ARROW}</a></div>
  </div>
</section>

{cta()}''')

PAGES['electronics.html'] = dict(
    title='Electronics Fulfilment & Secure 3PL, South East | Summit Logistics',
    desc='Secure 3PL for electronics and tech brands in Watford: monitored Grade 4 alarm, every unit scanned, tracked and signed-for delivery, and UK returns and warranty handling.',
    body=page_hero('Electronics and tech fulfilment', 'High-value stock kept secure, scanned at every step and delivered tracked.', '<a href="sectors.html">Sectors</a> / Electronics') + f'''
<section class="band">
  <div class="wrap">
    <ul class="points">
      <li><b>A secure site</b><span>Monitored Grade 4 intruder alarm, smoke security, monitored fire protection and CCTV.</span></li>
      <li><b>Scanned at every step</b><span>Checked on arrival, recorded to a location, then scanned in and scanned out.</span></li>
      <li><b>Tracked and signed for</b><span>Delivery options for high-value orders, next-day or 48-hour across the UK.</span></li>
      <li><b>Returns and warranty</b><span>Returns checked before restock. Faulty items set aside for your review.</span></li>
      <li><b>Your packaging</b><span>Your boxes and inserts, packed the way you specify.</span></li>
      <li><b>Ready for launches</b><span>Extra hands planned around launches, sales and the run-up to Christmas.</span></li>
    </ul>
  </div>
</section>

<section class="band soft">
  <div class="wrap split">
    <div><h2>Who it's for</h2><p class="lede" style="margin-top:16px">Consumer electronics, audio, phone and computer accessories, smart home kit and gadgets. From first production runs to established brands.</p></div>
    <div class="panel"><h3 style="margin-bottom:10px">Already with a 3PL?</h3><p style="margin:0 0 16px;color:var(--slate)">Send us your current volumes and we'll show you what moving would look like, before you commit to anything.</p><a class="btn btn-y" href="contact.html">Compare a quote {ARROW}</a></div>
  </div>
</section>

{cta('Tell us about your products')}''')

PAGES['jewellery.html'] = dict(
    title='Jewellery & Accessories Fulfilment UK | Summit Logistics',
    desc='Secure fulfilment near London for jewellery, watch and accessories brands: monitored Grade 4 alarm, every piece scanned, packed your way and delivered tracked and signed for.',
    body=page_hero('Jewellery and accessories fulfilment', 'Small, valuable pieces kept secure, packed beautifully and delivered tracked.', '<a href="sectors.html">Sectors</a> / Jewellery') + f'''
<section class="band">
  <div class="wrap">
    <ul class="points">
      <li><b>A secure site</b><span>Monitored Grade 4 intruder alarm, smoke security, monitored fire protection and CCTV.</span></li>
      <li><b>Every piece accounted for</b><span>Checked on arrival and scanned in and out, with every piece recorded to a location.</span></li>
      <li><b>Made for small items</b><span>Pick bins sized for small pieces, each product in its own location.</span></li>
      <li><b>Your unboxing</b><span>Your boxes, pouches and cards, packed the way you specify.</span></li>
      <li><b>Tracked and signed for</b><span>Delivery options for high-value orders, next-day or 48-hour across the UK.</span></li>
      <li><b>Returns inspected</b><span>Every return checked before it goes back on sale.</span></li>
    </ul>
  </div>
</section>

<section class="band soft">
  <div class="wrap split">
    <div><h2>Who it's for</h2><p class="lede" style="margin-top:16px">Fine and fashion jewellery, watches, sunglasses, bags and small leather goods.</p></div>
    <div class="panel"><h3 style="margin-bottom:10px">Come and see it</h3><p style="margin:0 0 16px;color:var(--slate)">We're a short trip from London. Visit the warehouse and see exactly where your stock would be kept.</p><a class="btn btn-y" href="contact.html">Book a visit {ARROW}</a></div>
  </div>
</section>

{cta('Tell us about your range')}''')

PAGES['sports-outdoor.html'] = dict(
    title='Sports & Outdoor Fulfilment UK | Summit Logistics',
    desc='3PL for sports and outdoor brands: racking for long and oversize products, an on-site workshop, seasonal peak planning, oversize delivery and UK returns from Watford.',
    body=page_hero('Sports and outdoor fulfilment', 'Long, bulky and seasonal products, stored properly and delivered across the UK.', '<a href="sectors.html">Sectors</a> / Sports and outdoor') + f'''
<section class="band">
  <div class="wrap">
    <ul class="points">
      <li><b>Racking for long items</b><span>Skis, snowboards and other long or oversize products stored properly, not squeezed in.</span></li>
      <li><b>Workshop on site</b><span>Product preparation, including ski and snowboard binding mounting.</span></li>
      <li><b>Built for seasonal peaks</b><span>Staffing planned around your busiest months.</span></li>
      <li><b>Oversize delivery</b><span>Large boxes and pallets delivered across the UK.</span></li>
      <li><b>Kit and clothing</b><span>Footwear, packs, tents and technical clothing in every size.</span></li>
      <li><b>Warranty and returns together</b><span>Damaged goods, warranty claims and returns handled in one place.</span></li>
    </ul>
  </div>
</section>

<section class="band dark">
  <div class="wrap split">
    <div><h2>Brands without UK distribution</h2><p class="lede" style="margin-top:16px">Many sports brands sell into the UK from European warehouses. Hold stock with us and your UK customers get local delivery and returns, while your shops get faster replenishment.</p></div>
    <div><a class="btn btn-y" href="overseas.html">Selling into the UK {ARROW}</a></div>
  </div>
</section>

{cta('Ready for your next season?')}''')

PAGES['overseas.html'] = dict(
    title='UK Fulfilment for European Brands | Summit Logistics',
    desc='Selling into the UK from Europe? Import in bulk, clear customs once and sell to UK customers with domestic delivery and local returns from Watford.',
    body=page_hero('Selling into the UK from Europe', 'Import in bulk once, then sell to UK customers as a domestic brand.', 'Overseas brands') + f'''
<section class="band">
  <div class="wrap split top">
    <div><h2>The problem</h2><p class="lede" style="margin-top:16px">Since Brexit, shipping single parcels from Europe means duties, delays and unhappy customers. Returns are slow and expensive.</p></div>
    <div><h2>The fix</h2><p class="lede" style="margin-top:16px">Hold stock in the UK. Your customers get next-day delivery and a UK returns address, and your stock stays yours until it sells.</p></div>
  </div>
</section>

<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>How it works</h2></div>
    <ol class="steps">
      <li><h3>Ship in bulk</h3><p>Send stock to Base Camp by container, pallet or carton.</p></li>
      <li><h3>Clear customs once</h3><p>We introduce you to a trusted UK freight forwarder.</p></li>
      <li><h3>Store with us</h3><p>Held in your own area, still owned by you.</p></li>
      <li><h3>Deliver and return locally</h3><p>Next-day UK delivery and UK returns.</p></li>
    </ol>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <ul class="points">
      <li><b>Keep your distributors</b><span>Replenish UK shops from the same stock and keep existing partners as they are.</span></li>
      <li><b>UK introductions</b><span>Need a wholesale agent or distribution partner? We can introduce you.</span></li>
      <li><b>Returns-only option</b><span>Not ready to move stock? We can receive and process your UK returns.</span></li>
    </ul>
  </div>
</section>

{cta('Bring your brand to the UK')}''')

PAGES['warehouse.html'] = dict(
    title='Our Watford Fulfilment Centre | Summit Logistics',
    desc='Base Camp, our fulfilment centre in Watford, Hertfordshire: specialist racking, workshop, monitored security and showroom space on the M1 and M25 corridor.',
    body=page_hero('Base Camp, Watford', 'Our fulfilment centre on the M1 and M25 corridor, serving London and the South East.', 'Our warehouse') + f'''
<section class="band">
  <div class="wrap split top">
    <figure class="photo"><img src="assets/img/base-camp.jpg" width="1800" height="566" alt="Aerial view of the Base Camp fulfilment centre in Watford"><figcaption>{ADDRESS}</figcaption></figure>
    <dl class="facts">
      <div><dt>Location</dt><dd>Watford, Hertfordshire. Easy links to the M1, M25 and major airports.</dd></div>
      <div><dt>Storage</dt><dd>Pick bins for small items, multi-size pick faces, long-item racking and pallet locations.</dd></div>
      <div><dt>Your area</dt><dd>Your stock held in its own dedicated area.</dd></div>
      <div><dt>Handling</dt><dd>Containers, pallets and cartons in. Parcels, oversize boxes and pallets out.</dd></div>
      <div><dt>Systems</dt><dd>Warehouse system with an open API, CSV options and read-only client access.</dd></div>
      <div><dt>Workshop</dt><dd>On-site workshop for product preparation.</dd></div>
      <div><dt>Security</dt><dd>Monitored Grade 4 intruder alarm, smoke security system, monitored fire protection and CCTV. <a href="security.html">How we protect your stock</a></dd></div>
    </dl>
  </div>
</section>

<section class="band soft">
  <div class="wrap split">
    <div><h2>A showroom under the same roof</h2><p class="lede" style="margin-top:16px">2,648 sq ft (246 sqm) of showroom and office space, a few steps from your stock.</p></div>
    <ul class="ticks">
      <li>Bright open-plan showroom</li>
      <li>Eight separate rooms for meetings and storage</li>
      <li>Kitchenette and bar</li>
      <li>Private parking, Wi-Fi, heating and air conditioning</li>
      <li>Hire full time, share it, or book it for sales days</li>
    </ul>
  </div>
</section>

{cta('Come and see Base Camp', 'Book a visit and see where your stock would live.')}''')

PAGES['security.html'] = dict(
    title='Secure 3PL Warehousing in Watford | Summit Logistics',
    desc='How Summit Logistics protects your stock: monitored Grade 4 intruder alarm, smoke security, monitored fire protection, CCTV and every unit checked and scanned.',
    body=page_hero('Your stock, under lock and key', 'Brands trust us with their most valuable stock. Here is how we protect it and account for every unit.', 'Security') + f'''
<section class="band">
  <div class="wrap">
    <div class="head"><h2>A secure site, day and night</h2><p>Base Camp is protected to the standard expected of high-value stock.</p></div>
    <div class="grid g4">
      <div class="tile">{icon('alarm')}<h3>Grade 4 intruder alarm</h3><p>Monitored, and the highest grade of intruder alarm there is.</p></div>
      <div class="tile">{icon('fog')}<h3>Smoke security</h3><p>Fills the building with dense, harmless smoke in seconds, so an intruder can't see what to take.</p></div>
      <div class="tile">{icon('camera')}<h3>CCTV</h3><p>Cameras watching over the site.</p></div>
      <div class="tile">{icon('fire')}<h3>Monitored fire protection</h3><p>Fire detection that is monitored, protecting stock as well as people.</p></div>
    </div>
  </div>
</section>

<section class="band soft">
  <div class="wrap">
    <div class="head"><h2>Every unit accounted for</h2><p>From the moment your delivery arrives to the moment a parcel leaves.</p></div>
    <ol class="steps" style="--n:5">
      <li><h3>Booked in</h3><p>Deliveries are booked ahead, so we know what's coming and when.</p></li>
      <li><h3>Checked on arrival</h3><p>Cartons and pallets checked against your paperwork. Any difference is reported to you.</p></li>
      <li><h3>Scanned to a location</h3><p>Every product recorded to a location in our warehouse system.</p></li>
      <li><h3>Scanned out</h3><p>Orders picked and packed by scan, so the right item goes in the right box.</p></li>
      <li><h3>Tracked delivery</h3><p>Tracked and signed-for services for your high-value orders.</p></li>
    </ol>
  </div>
</section>

<section class="band">
  <div class="wrap split">
    <div>
      <h2>You always know where your stock is</h2>
      <p class="lede" style="margin-top:16px">How much there is, where it sits and who is looking after it.</p>
    </div>
    <ul class="ticks">
      <li>Your stock held in its own dedicated area</li>
      <li>A named supervisor who knows your account</li>
      <li>Read-only access to your stock in our warehouse system</li>
      <li>Returns quality-checked before they go back on sale</li>
      <li>Insurance cover available as part of your agreement</li>
    </ul>
  </div>
</section>

{cta('See it for yourself', 'Book a visit to Base Camp and meet the team who would look after your stock.')}''')

PAGES['how-it-works.html'] = dict(
    title='How It Works: Moving Your Stock to Summit | Summit Logistics',
    desc='How moving to Summit Logistics works, from first call to first order, and what a Summit 3PL rate card covers.',
    body=page_hero('How it works', 'From first call to first order. We do the heavy lifting on setup so your team doesn\'t have to.', 'How it works') + f'''
<section class="band">
  <div class="wrap">
    <ol class="steps" style="--n:5">
      <li><h3>Intro call</h3><p>Tell us what you sell and roughly how much.</p></li>
      <li><h3>Your rate card</h3><p>A clear, itemised quote and simple heads of terms.</p></li>
      <li><h3>Connect</h3><p>We link your shop by CSV or API and set up your packaging.</p></li>
      <li><h3>Ship in</h3><p>We check, count and put away your stock.</p></li>
      <li><h3>Go live</h3><p>Orders go out in your branding. Returns come back to us.</p></li>
    </ol>
  </div>
</section>

<section class="band soft">
  <div class="wrap split top">
    <div><h2>What we'll ask you</h2><p class="lede" style="margin-top:16px">Rough numbers are fine. They help us plan space and staff around your season.</p></div>
    <ul class="ticks">
      <li>What you sell, and the sizes and colourways</li>
      <li>Parcels a year, and how they fall across the season</li>
      <li>How much stock you'd hold with us</li>
      <li>Your typical returns rate</li>
      <li>Delivery options and any special packaging</li>
    </ul>
  </div>
</section>

<section class="band" id="pricing">
  <div class="wrap split top">
    <div><h2>What a rate card covers</h2><p class="lede" style="margin-top:16px">Benchmarked against the UK 3PL market, itemised line by line and invoiced monthly.</p></div>
    <div class="rc" role="table" aria-label="What a Summit Logistics rate card covers">
      <div class="hd" role="row"><img src="assets/img/summit-wordmark-white.png" width="109" height="18" alt="Summit Logistics"><span style="color:#C9D6DE">Rate card</span></div>
      <div role="row"><b>Storage</b><span>Per pick bin or pallet location, per week</span></div>
      <div role="row"><b>Pick and pack</b><span>Per order, plus a small charge per extra item</span></div>
      <div role="row"><b>Delivery</b><span>48-hour and next-day, oversize boxes and pallets</span></div>
      <div role="row"><b>Goods in</b><span>Per pallet or carton, checked and put away</span></div>
      <div role="row"><b>Returns</b><span>Per item, including quality check and restock</span></div>
      <div role="row"><b>Specialist work</b><span>Hourly, for complex intake or bespoke jobs</span></div>
      <div role="row"><b>Setup</b><span>Integration and onboarding, kept to a minimum</span></div>
    </div>
  </div>
</section>

{cta()}''')

FAQ = [
    ("What is a 3PL?", "A third-party logistics (3PL) provider stores your stock and runs fulfilment for you: receiving deliveries, picking and packing orders, shipping them and handling returns. Your stock stays yours."),
    ("What kinds of products do you handle?", "Fashion and apparel, electronics and tech, jewellery and accessories, and sports and outdoor kit. We have pick bins for small, high-value items, racking for long and oversize products and pallet locations. Selling something else? Ask us."),
    ("Do you work with fashion and clothing brands?", "Yes. We fulfil apparel, outerwear, footwear and accessories, with a pick location for every size and colourway, UK returns and your own packaging."),
    ("How secure is my stock?", "Base Camp has a monitored Grade 4 intruder alarm, a smoke security system, monitored fire protection and CCTV. Your stock is held in its own area, checked on arrival and scanned in and out."),
    ("Is my stock insured?", "Insurance cover can be added to your agreement. We'll talk through the level of cover you need when we prepare your rate card."),
    ("Where is your warehouse?", "Base Camp, 1 Rhodes Way, Watford, Hertfordshire, WD24 4YW. It's on the M1 and M25 corridor, easy to reach from London and the South East, and we deliver across the UK."),
    ("Which e-commerce platforms can you work with?", "If your platform can export orders as a CSV file, we can work with it, and that includes Shopify and most other platforms. For higher volumes we connect through our warehouse system's API."),
    ("How do you handle returns?", "Customers send returns to our UK address. We check, repack and restock each item, and set aside anything faulty for your review. Overseas brands can use a returns-only service."),
    ("Can you help us import stock into the UK?", "Yes. You ship in bulk and we introduce you to a trusted UK freight forwarder to clear customs and pay duties. Once it arrives, your customers get UK delivery and returns."),
    ("How much does a 3PL cost?", "It depends on your volumes, product sizes and the services you need. You'll get an itemised rate card covering storage, pick and pack, delivery, goods in and returns, invoiced monthly."),
]
faq_html = '\n'.join(f'      <div><h2>{html.escape(q)}</h2><p>{html.escape(a)}</p></div>' for q, a in FAQ)
PAGES['faqs.html'] = dict(
    title='3PL FAQs | Summit Logistics',
    desc='Answers to common questions about Summit Logistics: what we handle, security, our Watford warehouse, platforms, returns, imports and pricing.',
    ld=[{"@type": "FAQPage", "@id": URL + "faqs.html#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}],
    body=page_hero('Questions, answered', 'The things brands usually ask before they move their stock.', 'FAQs') + f'''
<section class="band">
  <div class="wrap faq">
{faq_html}
  </div>
</section>

{cta('Something we haven\'t covered?', 'Call or send us a message and we\'ll get back to you.')}''')

PAGES['contact.html'] = dict(
    title='Contact & Quotes | Summit Logistics',
    desc='Get a 3PL quote from Summit Logistics. Tell us what you sell and your rough volumes, or email hello@summitlogistics.co.uk.',
    ld=[BUSINESS],
    body=page_hero('Get a quote', "Share a few numbers and we'll send a tailored rate card. Estimates are fine.", 'Contact') + f'''
<section class="band">
  <div class="wrap split top" style="grid-template-columns:minmax(0,4fr) minmax(0,7fr)">
    <div>
      <address class="card">
        <p class="nm">Summit Logistics</p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p style="margin-top:14px">{ADDRESS.replace(", Watford", "<br>Watford")}</p>
      </address>
      <p class="hint" style="margin-top:20px">Want to see the warehouse first? Ask for a visit.</p>
    </div>
    <form id="quote" data-to="{EMAIL}" novalidate>
      <div><label for="q-name">Your name</label><input id="q-name" autocomplete="name" required></div>
      <div><label for="q-company">Brand or company</label><input id="q-company" autocomplete="organization" required></div>
      <div><label for="q-email">Email</label><input id="q-email" type="email" autocomplete="email" required></div>
      <div><label for="q-phone">Phone</label><input id="q-phone" type="tel" autocomplete="tel"></div>
      <div class="full"><label for="q-web">Website</label><input id="q-web" type="url" placeholder="https://"></div>
      <fieldset class="full"><legend>What do you sell?</legend><div class="chips" id="q-products">
        <label><input type="checkbox" value="Fashion and clothing">Fashion and clothing</label>
        <label><input type="checkbox" value="Electronics and tech">Electronics and tech</label>
        <label><input type="checkbox" value="Jewellery and accessories">Jewellery and accessories</label>
        <label><input type="checkbox" value="Sports and outdoor">Sports and outdoor</label>
        <label><input type="checkbox" value="Footwear">Footwear</label>
        <label><input type="checkbox" value="Something else">Something else</label>
      </div></fieldset>
      <fieldset class="full"><legend>Services you need</legend><div class="chips" id="q-services">
        <label><input type="checkbox" value="E-commerce fulfilment">E-commerce fulfilment</label>
        <label><input type="checkbox" value="Wholesale and B2B">Wholesale and B2B</label>
        <label><input type="checkbox" value="Returns">Returns</label>
        <label><input type="checkbox" value="Import support">Import support</label>
        <label><input type="checkbox" value="Showroom">Showroom</label>
      </div></fieldset>
      <div><label for="q-parcels">Parcels a year (estimate)</label><select id="q-parcels"><option value="">Choose</option><option>Under 1,000</option><option>1,000 to 5,000</option><option>5,000 to 20,000</option><option>20,000 to 50,000</option><option>50,000+</option></select></div>
      <div><label for="q-stock">Stock to hold in the UK</label><input id="q-stock" placeholder="e.g. 6,500 units or 20 pallets"></div>
      <div><label for="q-peak">Busiest months</label><input id="q-peak" placeholder="e.g. October to January"></div>
      <div><label for="q-returns">Typical returns rate</label><input id="q-returns" placeholder="e.g. 12%"></div>
      <div class="full"><label for="q-msg">Anything else?</label><textarea id="q-msg" placeholder="Start date, packaging, how stock arrives, where you sell now"></textarea></div>
      <div class="full btns" style="align-items:center"><button class="btn btn-y" type="submit">Prepare my enquiry</button><p class="hint" id="q-err" aria-live="polite">Estimates are fine at this stage.</p></div>
      <div class="done" id="q-done" aria-live="polite">
        <b>Your enquiry is ready to send.</b>
        <p class="hint" style="margin:4px 0 10px">Open it in your email app, or copy it and send it to {EMAIL}.</p>
        <pre id="q-text"></pre>
        <div class="btns"><a class="btn btn-y" id="q-mail" href="mailto:{EMAIL}">Open in email</a><button class="btn btn-o" type="button" id="q-copy" style="color:var(--granite)">Copy enquiry</button></div>
      </div>
    </form>
  </div>
</section>''')

NOT_FOUND = dict(
    title='Page not found | Summit Logistics',
    desc='This page could not be found.',
    body=page_hero('Off the map', "We couldn't find that page. Try the home page or get in touch.", 'Not found') + f'''
<section class="band"><div class="wrap btns"><a class="btn btn-y" href="./">Back to home {ARROW}</a><a class="btn btn-o" href="contact.html" style="color:var(--granite)">Contact us</a></div></section>''')


def main():
    for slug, p in PAGES.items():
        (ROOT / slug).write_text(render(slug, p['title'], p['desc'], p['body'], p.get('ld'), p.get('og')))
    nf = render('404.html', NOT_FOUND['title'], NOT_FOUND['desc'], NOT_FOUND['body']).replace(
        '<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    # 404 pages are served from any path, so make its links absolute
    nf = nf.replace('href="assets/', 'href="/assets/').replace('src="assets/', 'src="/assets/').replace('href="./"', 'href="/"')
    for slug, _ in NAV + [('contact.html', ''), ('faqs.html', ''), ('services.html', '')]:
        nf = nf.replace(f'href="{slug}', f'href="/{slug}')
    nf = nf.replace('href="favicon', 'href="/favicon').replace('href="apple-touch', 'href="/apple-touch')
    (ROOT / '404.html').write_text(nf)
    (ROOT / 'snowsports.html').write_text(
        '<!DOCTYPE html><html lang="en-GB"><head><meta charset="utf-8"><title>Sports and outdoor fulfilment | Summit Logistics</title>'
        f'<link rel="canonical" href="{URL}sports-outdoor.html"><meta name="robots" content="noindex">'
        '<meta http-equiv="refresh" content="0; url=sports-outdoor.html"></head>'
        '<body><p><a href="sports-outdoor.html">Sports and outdoor fulfilment</a></p></body></html>\n')
    today = datetime.date.today().isoformat()
    urls = ''.join(f'  <url><loc>{URL if s == "index.html" else URL + s}</loc><lastmod>{today}</lastmod></url>\n' for s in PAGES)
    (ROOT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    (ROOT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n')
    print('built', len(PAGES) + 1, 'pages')


if __name__ == '__main__':
    main()
