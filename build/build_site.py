#!/usr/bin/env python3
"""Builds the Beacon Web Studio pages from shared parts. Output: static HTML in the repo root.
Run: python3 build/build_site.py  (edit copy here, not in the generated .html files)."""
import pathlib, urllib.parse, json, time
V = str(int(time.time()))

ROOT = pathlib.Path(__file__).resolve().parent.parent
YEAR = 2026
PHONE_TEL = '+919891958552'
PHONE_TXT = '+91 98919 58552'

def wa(text):
    return 'https://wa.me/919891958552?text=' + urllib.parse.quote(text)

CALL_LINK = wa("Hi Utkarsh, I'd like to book a discovery call about a website.")
TRIAL_LINK = wa("Hi Utkarsh, I'd like to start the free 14 day trial of the AI receptionist.")
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'
CHEV = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 4.5l3 3 3-3" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
CHECK = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="M5 10.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/></svg>'
LOGO = ('<svg class="logo-mark" viewBox="0 0 40 40" aria-hidden="true"><defs><clipPath id="lc{n}"><rect width="40" height="40" rx="11"/></clipPath></defs>'
        '<rect width="40" height="40" rx="11" fill="#0b3b3c"/><path clip-path="url(#lc{n})" d="M13 20 42 9v22z" fill="#f4a622" opacity=".5"/>'
        '<circle cx="13" cy="20" r="8" fill="none" stroke="#f4a622" stroke-width="1.5" opacity=".35"/><circle cx="13" cy="20" r="5" fill="#f4a622"/></svg>')
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3CclipPath id='c'%3E%3Crect width='40' height='40' rx='11'/%3E%3C/clipPath%3E"
           "%3Crect width='40' height='40' rx='11' fill='%230b3b3c'/%3E%3Cpath clip-path='url(%23c)' d='M13 20 42 9v22z' fill='%23f4a622' opacity='.5'/%3E"
           "%3Ccircle cx='13' cy='20' r='5' fill='%23f4a622'/%3E%3C/svg%3E")
WA_ICON = '<img src="assets/icons/whatsapp.svg" alt="" width="24" height="24">'
_LU = '<svg class="lu" viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
CHECK_IC = _LU.format('<path d="M20 6 9 17l-5-5"/>')
SEARCH_IC = _LU.format('<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>')
PIN_IC = _LU.format('<path d="M20 10c0 5-5.5 10.2-7.4 11.8a1 1 0 0 1-1.2 0C9.5 20.2 4 15 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/>')
GLOBE_IC = _LU.format('<circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20 14.5 14.5 0 0 0 0-20"/><path d="M2 12h20"/>')
PHONE_IC = _LU.format('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.9.6 2.8.7a2 2 0 0 1 1.7 2z"/>')

DEAL = {
  'index.html': 'hero split; pairing bricolage (client brand); palette: client colours via start.mjs brand; nav-mega; footer-dark (footer-visit dealt, re-dealt: no door to visit); close-type; rhythm space; buttons solid; mark: client logo; moments photo-chapters + word-highlight',
}

def head(title, desc, page, moments=False):
    mo = "<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>\n" if moments else ''
    return f'''<!doctype html>
<html lang="en" data-type="service" data-radius="soft" data-buttons="solid" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Beacon">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://utkarshkalra02.github.io/web-packages/{'' if page=='index.html' else page}">
<meta property="og:image" content="https://utkarshkalra02.github.io/web-packages/share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="https://utkarshkalra02.github.io/web-packages/{'' if page=='index.html' else page}">
<link rel="icon" href="{FAVICON}">
<meta name="theme-color" content="#f2f5f2">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Funnel+Display:wght@400..700&family=Funnel+Sans:wght@400..600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/system.css">
<link rel="stylesheet" href="assets/ui/cards.css">
<link rel="stylesheet" href="assets/motion/motion.css">
<link rel="stylesheet" href="assets/layout/layout.css">
<link rel="stylesheet" href="assets/icons/icon.css">
<style>
:root {{
  --p-bg: #f2f5f2; --p-surface: #e5eeea; --p-ink: #0c2a2b; --p-muted: #53686a;
  --p-accent: #115052; --p-accent-ink: #f2f5f2; --p-action: #115052; --p-action-ink: #f2f5f2;
  --p-inv-bg: #0c2a2b; --p-inv-surface: #1b3637; --p-inv-ink: #f2f5f2; --p-inv-muted: #94a2a0;
  --p-inv-accent: #f2f5f2; --p-inv-accent-ink: #0c2a2b; --p-inv-action: #f2f5f2; --p-inv-action-ink: #0c2a2b;
  --font-display: "Funnel Display", system-ui, sans-serif;
  --font-text: "Funnel Sans", system-ui, sans-serif;
  --display-weight: 400;
  --display-tracking: -0.03em;
  --display-tracking-xl: -0.04em;
  --ly-scale: 0.98;
}}
</style>
<link rel="stylesheet" href="site.css?v={V}">
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
{mo}</head>
<body>
<!-- kind: service (site-kind other). Deal: {DEAL['index.html']} -->
'''

def nav(page, action_label, action_href):
    def cur(p): return ' aria-current="page"' if p == page else ''
    return f'''<header class="nav">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">Skip to content</a>
    <a class="nav__logo" href="index.html">{LOGO.format(n=1)}<span class="logo-word">Beacon</span></a>
    <nav class="nav__links" aria-label="Main">
      <div class="nav__item">
        <a class="nav__link" href="websites.html"{cur('websites.html')}>Websites {CHEV}</a>
        <div class="nav__menu">
          <div class="wrap grid">
            <div class="menu-col span-3">
              <p class="t-label">Packages</p>
              <ul>
                <li><a href="websites.html#packages">Starter<span class="t-small muted">Five pages, ₹21,000</span></a></li>
                <li><a href="websites.html#packages">Growth<span class="t-small muted">Ten pages, ₹35,000</span></a></li>
                <li><a href="websites.html#packages">Premium<span class="t-small muted">Twenty pages, ₹55,000</span></a></li>
              </ul>
            </div>
            <div class="menu-col span-3">
              <p class="t-label">After launch</p>
              <ul>
                <li><a href="websites.html#compare">Compare packages<span class="t-small muted">Every feature side by side</span></a></li>
                <li><a href="websites.html#monthly">Monthly plans<span class="t-small muted">SEO and maintenance</span></a></li>
                <li><a href="websites.html#process">How a project runs<span class="t-small muted">Four steps, 50% to start</span></a></li>
              </ul>
            </div>
            <a class="menu-card span-3 start-10" href="ai-receptionist.html">
              <div class="panel menu-wa">{WA_ICON}<span>New booking: Ritika, teeth cleaning, Thursday 11:30 AM</span></div>
              <span class="t-card">AI receptionist</span>
              <span class="t-small muted">Answers the calls you miss</span>
            </a>
          </div>
        </div>
      </div>
      <div class="nav__item"><a class="nav__link" href="ai-receptionist.html"{cur('ai-receptionist.html')}>Receptionist</a></div>
      <div class="nav__item"><a class="nav__link" href="index.html#work">Work</a></div>
      <div class="nav__item"><a class="nav__link" href="about.html"{cur('about.html')}>About</a></div>
    </nav>
    <div class="nav__actions">
      <a class="btn btn--primary" href="{action_href}" target="_blank" rel="noopener">{action_label}</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>
'''

def closing(h2, lead, action_label, action_href):
    return f'''<footer class="footer closing footer--dark ground-inverse" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--type">
      <div class="section-head"><h2 id="close-h">{h2}</h2><p class="t-lead">{lead}</p></div>
      <a class="btn btn--primary" href="{action_href}" target="_blank" rel="noopener">{action_label}{ARROW}</a>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-4 stack-4">
          <a class="nav__logo" href="index.html">{LOGO.format(n=2)}Beacon</a>
          <p class="footer__lede">Websites and AI receptionists for businesses in New Delhi, built by Utkarsh.</p>
        </div>
        <div class="span-2 footer__col"><h3>Services</h3><ul><li><a href="websites.html">Websites</a></li><li><a href="websites.html#packages">Packages</a></li><li><a href="ai-receptionist.html">AI receptionist</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Studio</h3><ul><li><a href="index.html#work">Work</a></li><li><a href="about.html">About</a></li><li><a href="terms.html">Terms</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Contact</h3><ul><li><a href="{CALL_LINK}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="tel:{PHONE_TEL}">{PHONE_TXT}</a></li></ul></div>
        <div class="span-2 footer__col"><h3>Where</h3><ul><li>New Delhi</li><li>Prices in ₹</li></ul></div>
      </div>
      <div class="footer__legal">
        <span>© {YEAR} Beacon Web Studio. Product names and logos are trademarks of their owners.</span>
      </div>
    </div>
  </div>
</footer>
'''

SCRIPTS = '''<script type="module" src="assets/system.js"></script>
<script type="module" src="assets/motion/motion.js"></script>
<script type="module" src="assets/layout/layout.js"></script>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.13.0/dist/gsap.min.js" defer></script>
<script src="anim.js?v=''' + V + '''" defer></script>
'''

def chat(lines):
    return '<ol class="chat">' + ''.join(f'<li class="msg{" msg--caller" if r=="c" else ""}"><small>{"Caller" if r=="c" else "Receptionist"}</small>{t}</li>' for r, t in lines) + '</ol>'

def wa_note(title, text):
    return f'<div class="wa">{WA_ICON}<b>{title}</b><p>{text}</p></div>'

def call_inner(who, when, lines, wa_title=None, wa_text=None, top_left='Answered by your receptionist', top_right='00:48'):
    return (f'<div class="call__top"><span class="call__live">{top_left}</span><span>{top_right}</span></div>'
            f'<div class="call__who"><b>{who}</b><span>{when}</span></div>' + chat(lines) + (wa_note(wa_title, wa_text) if wa_title else ''))

# Stand-in photographs from Wikimedia Commons (credits.html). Replace with the client's own when they exist.
def _photo_files(pid):
    from PIL import Image
    out = []
    for f in sorted((ROOT / 'img').glob(f'photo-{pid}-*.webp'), key=lambda f: int(f.stem.rsplit('-', 1)[1])):
        w, h = Image.open(f).size
        out.append((f'img/{f.name}', w, h))
    return out

def photo(pid, alt, cls='frame__img', pos=None, hero=False, sizes=None):
    # a frame crops a landscape photograph into a tall box, so it is drawn wider than the frame itself
    sizes = sizes or ('(max-width: 1023px) 100vw, 75vw' if hero else '(max-width: 639px) 360vw, (max-width: 1023px) 95vw, 75vw')
    files = _photo_files(pid)
    src, w, h = files[-1]
    style = ''
    if pos:
        style = f' style="--ly-pos: {pos}"' if hero else f' style="object-position: {pos}"'
    load = ' fetchpriority="high"' if hero else ' loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    srcset = ', '.join(f'{f} {fw}w' for f, fw, _ in files)
    return (f'<img{c} src="{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" '
            f'alt="{alt}"{style}{load} decoding="async" data-source="stand-in" data-subject="stand-in">')

def serp(query, name, line, hours, url=None, title=None, snippet=None, tag='div', cls='', label=''):
    res = (f'<div class="serp__result"><small>{url}</small><b>{title}</b><p>{snippet}</p></div>' if url else '')
    return (f'<{tag} class="{cls} serp" data-ui aria-label="{label}">'
            f'<div class="serp__bar">{SEARCH_IC}<span>{query}</span></div>'
            f'<div class="serp__place"><div class="serp__pin">{PIN_IC}</div><div class="serp__body"><b>{name}</b><span>{line}</span><span><em>Open</em> · {hours}</span>'
            f'<div class="serp__acts"><span>{GLOBE_IC}Website</span><span>{PIN_IC}Directions</span><span>{PHONE_IC}Call</span></div></div></div>'
            f'{res}</{tag}>')

def write(name, html):
    (ROOT / name).write_text(html, encoding='utf-8')
    print('wrote', name, len(html))

# ---------------------------------------------------------------- HOME
home = head('Beacon Web Studio: websites and AI receptionists in New Delhi',
            'Fast websites that come up in Google search, and an AI receptionist that answers the calls you miss. Website packages from ₹21,000.',
            'index.html', moments=True)
home += nav('index.html', 'Book a discovery call', CALL_LINK)
home += f'''<main id="top">
  <section class="hero hero--split" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <h1 id="hero-h">Websites and AI receptionists in New Delhi</h1>
        <p class="hero__lead">I build fast websites that come up when customers search for what you sell, and set up an AI receptionist that answers the calls you miss. Website packages start at ₹21,000.</p>
        <div class="btn-row"><a class="btn btn--primary" href="{CALL_LINK}" target="_blank" rel="noopener">Book a discovery call{ARROW}</a><a class="btn btn--secondary" href="websites.html#packages">See website packages</a></div>
      </div>
      <div class="hero__media hero__media--ui stage flow span-6 start-7" data-ui data-flow aria-label="A Google search for a bakery near Lajpat Nagar leads to a call, which the receptionist answers and sends to WhatsApp">
        <div class="stage__in">
        <div class="flow__card flow__search">{SEARCH_IC}<span class="flow__q">bakery near lajpat nagar</span></div>
        <div class="flow__card flow__hit"><span class="flow__ic">{PIN_IC}</span><div class="flow__txt"><b>Your business</b><span>Bakery · Lajpat Nagar · Open till 9 PM</span></div><span class="flow__chip">{PHONE_IC}Call</span></div>
        <div class="flow__card flow__ring"><span class="flow__ic flow__dot">{PHONE_IC}</span><div class="flow__txt"><b>Incoming call</b><span>From Google Maps · 1:52 PM</span></div><span class="flow__tag">Answered</span></div>
        <div class="flow__card flow__msg"><small>Receptionist</small>Namaste! Cake kitne kilo ka chahiye, aur pickup kab hai?</div>
        <div class="flow__card flow__wa">{WA_ICON}<div class="flow__txt"><b>New order on WhatsApp</b><span>Riya, 2 kg chocolate cake, Saturday 5 PM</span></div></div>
        </div>
      </div>
    </div></div>
  </section>

  <section class="section" id="services" aria-labelledby="services-h">
    <div class="wrap">
      <div class="section-head">
        <h2 id="services-h" data-split>Two services from one studio. <span class="muted">Take one, or both.</span></h2>
      </div>
      <div class="grid" style="--p-h: 240px">
        <a class="card card--row card--open span-6" href="websites.html">
          <h3 class="t-card">Websites that bring in enquiries</h3>
          <p>Three fixed packages from ₹21,000, with keyword research and a Google Business Profile.</p>
          {serp('bakery near lajpat nagar', 'Your business', 'Bakery · Lajpat Nagar, New Delhi', 'Closes 9 PM', cls='panel', label='A Google search for a bakery near Lajpat Nagar, with the business listed and its Website, Directions and Call buttons')}
        </a>
        <a class="card card--row card--open span-6" href="ai-receptionist.html">
          <h3 class="t-card">AI receptionist for missed calls</h3>
          <p>Answers in Hindi or English and sends each caller’s details to your WhatsApp. Free for 14 days.</p>
          <div class="panel call" data-ui>{chat([('c','Teeth cleaning karwani hai. Thursday ho jayega?')])}{wa_note('Sent to the doctor on WhatsApp', 'New booking: Ritika Sharma, teeth cleaning, Thursday 11:30 AM.')}</div>
        </a>
      </div>
    </div>
  </section>

  <section class="section statement ground-inverse" id="why" data-moment="word-highlight" aria-label="Why it matters">
    <div class="wrap">
      <div class="grid fill statement__grid">
        <div class="span-6 statement__text">
          <p class="mo-wh__text">Your customers already search Google for what you sell, and call the first business that looks right. Beacon makes sure they find you, and that <strong>someone picks up</strong> when they call.</p>
        </div>
        <div class="pack span-6 start-7" data-ui data-pack aria-label="Three bakeries in a Google Maps search. Only one has a website and a Call button">
          <div class="pack__head">{SEARCH_IC}<span>bakeries near lajpat nagar</span></div>
          <div class="pack__row"><span class="pack__ic">{PIN_IC}</span><div class="pack__txt"><b>Bakery on Ring Road</b><span>No website · Closes 8 PM</span></div></div>
          <div class="pack__row pack__row--you"><span class="pack__ic">{PIN_IC}</span><div class="pack__txt"><b>Your business</b><span>Open · Closes 9 PM</span><div class="pack__acts"><span>{GLOBE_IC}Website</span><span class="pack__call">{PHONE_IC}Call</span></div></div></div>
          <div class="pack__row"><span class="pack__ic">{PIN_IC}</span><div class="pack__txt"><b>Bakery near the metro</b><span>No website · Hours not listed</span></div></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="work" data-moment="photo-chapters" aria-labelledby="work-h">
    <div class="wrap mo-ph">
      <div class="mo-ph__head"><h2 id="work-h">Recent websites</h2><p>Three sites that are live. Two of them are businesses I run myself, so I see what a website brings in.</p><p><a class="link" href="websites.html#packages">See website packages</a></p></div>
      <ol class="mo-ph__list">
        <li class="mo-ph__ch">
          <figure class="mo-ph__pic"><img src="img/shot-noore.webp" alt="Homepage of the Nooré Beauty store with three spray skincare bottles" width="1440" height="900"></figure>
          <h3>Nooré Beauty, skincare store</h3>
          <p>Online store for a New Delhi spray skincare brand I founded, with Cash on Delivery and WhatsApp support built in.</p>
        </li>
        <li class="mo-ph__ch">
          <figure class="mo-ph__pic"><img src="img/shot-zyviro.webp" alt="Homepage of the Zyviro store with a rhinestone bag, tumbler and cap" width="1440" height="900"></figure>
          <h3>Zyviro, accessories store</h3>
          <p>Online store for rhinestone bags, drinkware and accessories, organised by category so shoppers find things fast.</p>
        </li>
        <li class="mo-ph__ch">
          <figure class="mo-ph__pic"><img src="img/shot-jss.webp" alt="Homepage of the JSS The Print Zone website, a packaging manufacturer in Okhla" width="1440" height="900"></figure>
          <h3>JSS The Print Zone, packaging maker</h3>
          <p>My family's ISO 9001 packaging business in Okhla, with pages built around quote requests from FMCG, cosmetic and D2C brands.</p>
        </li>
      </ol>
    </div>
  </section>

</main>
'''
home += closing('Book a discovery call', 'A short call about your business and your customers. A written proposal follows.', 'Book a discovery call', CALL_LINK)
home += SCRIPTS + '</body>\n</html>\n'
write('index.html', home)


# ---------------------------------------------------------------- shared bits for subpages
def faq(items):
    return '<div class="faq">' + ''.join(f'<div class="faq__item"><h3>{q}</h3><p>{a}</p></div>' for q, a in items) + '</div>'

def faq_ld(items):
    import html, re
    def plain(t): return html.unescape(re.sub('<[^>]+>', '', t))
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in items]}, ensure_ascii=False) + '</script>\n'

def faq_cols(items):
    h = (len(items) + 1) // 2
    return f'<div class="grid grid--top"><div class="span-6">{faq(items[:h])}</div><div class="span-6 start-7">{faq(items[h:])}</div></div>'

def checks(lines):
    return '<ul class="checks">' + ''.join(f'<li><span>{l}</span></li>' for l in lines) + '</ul>'

# ---------------------------------------------------------------- WEBSITES
W_FAQ = [
  ('How long does a website take?', 'Starter takes 14 days, Growth 21 days and Premium 30 days. The clock starts once I have your logo, photographs and business details.'),
  ('Is a first page ranking guaranteed for my website?', 'No. Rankings depend on your competition and on Google, so anyone who promises a position is guessing. You get the work rankings depend on: keyword research, on page SEO, a fast site, local listings and a complete Google Business Profile.'),
  ('How is a website project paid for?', '50% to start and 50% before the website goes live. Prices are quoted before applicable taxes.'),
  ('Does the website price include domain and hosting?', 'Hosting is included for the first year and renews at actual cost from the second year. The domain is separate: you pay for it yourself, in the first year and at each renewal.'),
  ('What support comes after the website launches?', 'Free support for 1 month on Starter, 3 months on Growth and 6 months on Premium. After that you can add Maintenance or SEO Growth.'),
  ('Does Beacon handle social media or paid ads?', 'No. Beacon builds websites and Google search visibility. For missed calls there is a separate <a class="link" href="ai-receptionist.html">AI receptionist</a>.'),
  ('What do you need from me for the website?', 'Your logo, photographs and business details such as services, address and timings. Copywriting beyond the pages in your package is quoted separately.'),
]
def pkg_link(name): return wa(f"Hi Utkarsh, I'd like to talk about the {name} website package.")
web = head('Beacon Web Studio: website packages for Delhi businesses',
           'Three fixed website packages from ₹21,000, with first year hosting, keyword research and Google Business Profile setup. Delivery in 14 to 30 days.',
           'websites.html')
web = web.replace('</head>', faq_ld(W_FAQ) + '</head>')
web += nav('websites.html', 'Book a discovery call', CALL_LINK)
web += f'''<main id="top">
  <section class="hero hero--split" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <h1 id="hero-h">Website packages for Delhi businesses</h1>
        <p class="hero__lead">Fixed prices from ₹21,000, with hosting for the first year, keyword research and a Google Business Profile in every package. The domain is paid for separately. Delivered in 14 to 30 days.</p>
        <div class="btn-row"><a class="btn btn--primary" href="{CALL_LINK}" target="_blank" rel="noopener">Book a discovery call{ARROW}</a><a class="btn btn--secondary" href="#packages">Compare the packages</a></div>
      </div>
      <div class="hero__media hero__media--ui stage build span-6 start-7" data-ui data-build aria-label="A bakery website on a phone, with Call and WhatsApp buttons and an enquiry form, and a new enquiry arriving on WhatsApp">
        <div class="stage__in">
        <div class="build__phone">
          <div class="build__block build__bar"><b>Your business</b><span class="build__menu" aria-hidden="true"></span></div>
          <div class="build__block build__hero"><b>Fresh cakes in Lajpat Nagar</b><span>Order by 2 PM for same-day pickup</span></div>
          <div class="build__block build__acts"><span class="build__call">{PHONE_IC}Call now</span><span class="build__wa">{WA_ICON}WhatsApp</span></div>
          <ul class="build__block build__list"><li>Birthday cakes</li><li>Eggless range</li><li>Bulk orders</li></ul>
          <div class="build__block build__form"><span>Your name</span><span>Phone number</span><span class="build__send">Send enquiry</span></div>
        </div>
        <div class="build__toast">{WA_ICON}<div class="flow__txt"><b>New enquiry</b><span>Eggless cake for 20 people, Sunday?</span></div></div>
        </div>
      </div>
    </div></div>
  </section>

  <section class="section" id="includes" aria-labelledby="includes-h" style="--hm: 2">
    <div class="wrap">
      <div class="grid grid--top fill">
        <div class="span-5 stack-4">
          <h2 id="includes-h" data-split>What every website includes</h2>
          <ul class="rows">
            <li><span class="rows__name">Pages that show up in search</span><p>Built around the words customers type, like “packaging supplier in Okhla”, not only your company name.</p></li>
            <li><span class="rows__name">A place on Google Maps</span><p>A complete Google Business Profile with your hours, photographs and reviews.</p></li>
            <li><span class="rows__name">Fast on a phone</span><p>Designed for phone screens first and kept light, so pages open quickly on mobile data.</p></li>
            <li><span class="rows__name">Enquiries in one tap</span><p>WhatsApp, call and form buttons on every page.</p></li>
          </ul>
          <p class="tools"><img class="ic ic-40" src="assets/icons/google-search-console.svg" alt="Google Search Console" width="40" height="36"> <img class="ic ic-40" src="assets/icons/google-analytics.svg" alt="Google Analytics" width="36" height="40"> <img class="ic ic-40 ic-tall" src="assets/icons/google-maps.svg" alt="Google Maps" width="28" height="40"> <img class="ic ic-40" src="assets/icons/whatsapp.svg" alt="WhatsApp" width="40" height="40"></p>
        </div>
        <div class="frame frame--fill serp span-6 start-7" data-ui data-type-on-view aria-label="A Google search for a packaging supplier in Okhla, showing the business on the map and its website in the results">
          <div class="serp__bar">{SEARCH_IC}<span>packaging supplier in okhla</span></div>
          <div class="serp__place">
            <div class="serp__pin">{PIN_IC}</div>
            <div class="serp__body">
              <b>Your business</b>
              <span>Packaging supplier · Okhla Phase 2, New Delhi</span>
              <span><em>Open</em> · Closes 7 PM</span>
              <div class="serp__acts"><span>{GLOBE_IC}Website</span><span>{PIN_IC}Directions</span><span>{PHONE_IC}Call</span></div>
            </div>
          </div>
          <div class="serp__result">
            <small>yourbusiness.in › packaging-boxes</small>
            <b>Packaging supplier in Okhla, New Delhi</b>
            <p>Corrugated boxes and printed cartons made in Okhla. Send your size and quantity on WhatsApp for a quote.</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="packages" aria-labelledby="packages-h">
    <div class="wrap">
        <div class="section-head"><h2 id="packages-h" data-split>Packages and prices. <span class="muted">One project fee, no monthly charge.</span></h2></div>
        <div class="grid" data-stagger>
          <article class="card card--plan span-4">
            <h3>Starter website</h3>
            <p>For service businesses that need a credible, searchable site.</p>
            <p class="price"><span class="t-stat">₹21,000</span></p>
            <a class="btn btn--secondary" href="{pkg_link('Starter')}" target="_blank" rel="noopener">Request Starter</a>
            {checks(['Up to 5 pages', 'Keyword research for 10 keywords', 'Basic Google Business Profile setup', '5 local directory listings', '14 days delivery, 1 month support'])}
          </article>
          <article class="card card--plan is-featured span-4">
            <h3>Growth website</h3>
            <p>Recommended for businesses that want a steady flow of leads from Google.</p>
            <p class="price"><span class="t-stat">₹35,000</span></p>
            <a class="btn btn--primary" href="{pkg_link('Growth')}" target="_blank" rel="noopener">Request Growth</a>
            {checks(['Up to 10 pages', 'Keyword research for 25 keywords', 'Full Google Business Profile setup', '3 SEO blog posts and 3 location pages', '21 days delivery, 3 months support'])}
          </article>
          <article class="card card--plan span-4">
            <h3>Premium website</h3>
            <p>For large catalogues, many locations or crowded markets.</p>
            <p class="price"><span class="t-stat">₹55,000</span></p>
            <a class="btn btn--secondary" href="{pkg_link('Premium')}" target="_blank" rel="noopener">Request Premium</a>
            {checks(['Up to 20 pages and a catalogue', '50 keywords with competitor analysis', 'Leads logged to a Google Sheet', '6 SEO blog posts and 8 location pages', '30 days delivery, 6 months support'])}
          </article>
        </div>
    </div>
  </section>

  <section class="section" id="compare" aria-labelledby="compare-h">
    <div class="wrap">
        <div class="section-head"><h2 id="compare-h" data-split>Package prices compared</h2></div>
        <div class="compare" role="table" aria-label="The three packages compared">
          <div class="compare__row compare__row--head" role="row"><span role="columnheader">Every package includes on page SEO, a phone first build and enquiry capture.</span><span role="columnheader">Starter</span><span role="columnheader">Growth</span><span role="columnheader">Premium</span></div>
          <div class="compare__row" role="row"><span role="rowheader">Pages</span><span role="cell">Up to 5</span><span role="cell">Up to 10</span><span role="cell">20 + catalogue</span></div>
          <div class="compare__row" role="row"><span role="rowheader"><img class="ic" src="assets/icons/google-search-console.svg" alt="" width="24" height="24">Keyword research</span><span role="cell">10 keywords</span><span role="cell">25 keywords</span><span role="cell">50 + competitors</span></div>
          <div class="compare__row" role="row"><span role="rowheader"><img class="ic" src="assets/icons/google-maps.svg" alt="" width="24" height="24">Google Business Profile</span><span role="cell">Basic setup</span><span role="cell">Full setup</span><span role="cell">Full setup</span></div>
          <div class="compare__row" role="row"><span role="rowheader">SEO blog posts at launch</span><span role="cell">None</span><span role="cell">3</span><span role="cell">6</span></div>
          <div class="compare__row" role="row"><span role="rowheader">Location pages</span><span role="cell">None</span><span role="cell">Up to 3</span><span role="cell">Up to 8</span></div>
          <div class="compare__row" role="row"><span role="rowheader">Directory listings with backlinks</span><span role="cell">5</span><span role="cell">10</span><span role="cell">20</span></div>
          <div class="compare__row" role="row"><span role="rowheader"><img class="ic" src="assets/icons/google-analytics.svg" alt="" width="24" height="24">Reporting</span><span role="cell">Search Console</span><span role="cell">Search Console</span><span role="cell">Monthly, 3 months</span></div>
          <div class="compare__row" role="row"><span role="rowheader">Revision rounds</span><span role="cell">2</span><span role="cell">3</span><span role="cell">5</span></div>
          <div class="compare__row" role="row"><span role="rowheader">Delivery</span><span role="cell">14 days</span><span role="cell">21 days</span><span role="cell">30 days</span></div>
          <div class="compare__row" role="row"><span role="rowheader">Free support after launch</span><span role="cell">1 month</span><span role="cell">3 months</span><span role="cell">6 months</span></div>
        </div>
    </div>
  </section>

  <section class="section ground-surface" id="monthly" aria-labelledby="monthly-h">
    <div class="wrap">
      <div class="section-head">
        <h2 id="monthly-h" data-split>Monthly plans after launch</h2>
        <p>A website keeps its place in search only when someone looks after it. Add either plan once your site is live, and stop with a month's notice.</p>
      </div>
      <div class="grid" data-stagger>
        <article class="card card--plan span-6">
          <h3>SEO Growth plan</h3>
          <p>Climb for more searches, month after month. Reports from Google Search Console and Google Analytics.</p>
          <p class="price"><span class="t-stat">₹10,000</span><span class="muted">a month</span></p>
          <p class="tools"><img class="ic ic-40" src="assets/icons/google-search-console.svg" alt="Google Search Console" width="40" height="36"> <img class="ic ic-40" src="assets/icons/google-analytics.svg" alt="Google Analytics" width="36" height="40"></p>
          {checks(['4 SEO blog posts every month', 'Backlink outreach to relevant sites', 'Weekly Google Business Profile posts', 'Monthly ranking and enquiry report'])}
        </article>
        <article class="card card--plan span-6">
          <h3>Maintenance plan</h3>
          <p>Keep the site safe, backed up and current.</p>
          <p class="price"><span class="t-stat">₹2,500</span><span class="muted">a month</span></p>
          {checks(['Software and plugin updates', 'Regular backups', 'Uptime monitoring', 'Small content changes'])}
        </article>
      </div>
    </div>
  </section>

  <section class="section" id="process" aria-labelledby="process-h">
    <div class="wrap">
      <div class="grid grid--top fill">
        <div class="span-5 stack-4">
          <h2 id="process-h" data-split>A website project in 4 steps</h2>
          <ul class="rows">
            <li><span class="rows__name">1. Discovery call</span><p>A short call about your business, your customers and the searches that matter.</p></li>
            <li><span class="rows__name">2. Proposal and advance</span><p>A written proposal. You confirm the package and pay 50% to begin.</p></li>
            <li><span class="rows__name">3. Build and review</span><p>Design, content and SEO setup, with the revision rounds your package includes.</p></li>
            <li><span class="rows__name">4. Launch</span><p>The final 50% before go live. Search Console, Analytics and enquiry capture are switched on.</p></li>
          </ul>
        </div>
        <div class="frame frame--fill track span-6 start-7" data-ui data-track aria-label="A website project tracker on day 9 of 21">
          <div class="track__top"><b>Your website project</b><span>Day 9 of 21</span></div>
          <div class="track__bar"><span class="track__fill"></span></div>
          <ul class="track__list">
            <li class="track__row is-done"><span class="track__ic">{CHECK_IC}</span><div><b>Keyword list approved</b><span>The searches your pages are built around</span></div></li>
            <li class="track__row is-done"><span class="track__ic">{CHECK_IC}</span><div><b>Google Business Profile verified</b><span>Hours, photographs and services added</span></div></li>
            <li class="track__row is-now"><span class="track__ic"></span><div><b>Homepage design sent for your review</b><span>Revision round 1 of 2</span></div></li>
            <li class="track__row"><span class="track__ic"></span><div><b>Launch</b><span>Planned for day 21, after the final 50%</span></div></li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="section-head"><h2 id="faq-h" data-split>Questions about websites</h2><p class="ask"><a class="link" href="{CALL_LINK}" target="_blank" rel="noopener">{WA_ICON}Ask on WhatsApp</a> <a class="link" href="terms.html">Read the terms</a></p></div>
      {faq_cols(W_FAQ)}
    </div>
  </section>
</main>
'''
web += closing('Book a discovery call', 'Tell me about your business. A written proposal with the right package follows.', 'Book a discovery call', CALL_LINK)
web += SCRIPTS + '</body>\n</html>\n'
write('websites.html', web)

# ---------------------------------------------------------------- AI RECEPTIONIST
R_FAQ = [
  ('Will callers know the receptionist is an AI?', 'Yes. It introduces itself as your business’s virtual assistant. Anyone who wants a person can leave a message, and you get it on WhatsApp.'),
  ('Does the receptionist need a new phone number?', 'Usually not. The plan is to forward only the calls you don’t pick up from your current number. We confirm the setup with you before the trial starts, including whether a separate number is needed.'),
  ('Which languages does the receptionist speak?', 'Hindi, English and a mix of the two. It replies in the language the caller uses.'),
  ('What does the receptionist know about my business?', 'What you tell it during setup: services, timings, fees, address and the questions callers ask most. You can change any of it later.'),
  ('What if the receptionist doesn’t know an answer?', 'It doesn’t guess. It takes the caller’s name, number and question and sends them to you on WhatsApp.'),
  ('Can the receptionist book appointments?', 'Yes. It offers the slots you set and sends each booking to you. If you prefer to confirm every booking yourself, it takes the request and tells the caller you will confirm.'),
  ('What does the receptionist cost after the trial?', 'It depends on how many calls you get. You receive a written monthly price before the 14 days end, and nothing is charged for the trial.'),
  ('How do I stop the receptionist?', 'Tell us and we switch it off. If your calls are forwarded to it, turning off forwarding on your phone stops it at once.'),
]
rec = head('Beacon Web Studio: AI receptionist for Delhi clinics and shops',
           'An AI receptionist that answers missed calls in Hindi or English, books the slot or takes details, and sends them to your WhatsApp. Free for 14 days.',
           'ai-receptionist.html', moments=True)
rec = rec.replace('</head>', faq_ld(R_FAQ) + '</head>')
rec += nav('ai-receptionist.html', 'Start a free trial', TRIAL_LINK)
SAMPLES = [
  ('CA office', 'Sunday, 11:05 AM, office closed', [('c','Hi, I need help filing GST returns for my shop.'),('a','The office opens on Monday at 10. Can I take your name and business so the team calls you first thing?'),('c','Amit Bansal, a hardware shop in Malviya Nagar. Two months are pending.')], 'WhatsApp to the office', 'Callback: Amit Bansal, hardware shop, Malviya Nagar. GST returns, two months pending. Call Monday morning.'),
  ('Salon', 'Friday, 7:40 PM, line busy', [('c','Kal shaam haircut aur hair spa ka slot milega?'),('a','Ji, kal 6:30 baje Meenal ke saath slot khaali hai. Book kar doon?'),('c','Haan, kar do. Naam Sana hai.')], 'WhatsApp to the salon', 'New booking: Sana, haircut and hair spa, Saturday 6:30 PM with Meenal.'),
  ('Carpenter', 'Wednesday, 10:20 AM, on a job site', [('c','Modular kitchen ke liye measurement karwana hai. Kab aa sakte ho?'),('a','Rawat ji abhi site par hain. Address aur time bata dijiye, woh call karke confirm karenge.'),('c','C block, Saket. Saturday subah, kitchen ten by eight feet hai.')], 'WhatsApp to Rawat ji', 'Site visit: C block, Saket. Modular kitchen, about 10 by 8 ft. Prefers Saturday morning.'),
  ('Physiotherapy clinic', 'Monday, 5:10 PM, doctor with a patient', [('c','Kya main machine se baat kar raha hoon? Mujhe doctor se hi baat karni hai.'),('a','Ji, main clinic ki virtual assistant hoon. Doctor abhi patient ke saath hain. Naam aur number de dijiye, woh khud call karenge.'),('c','Rohit Verma. Aur kya doctor ghar aa kar dekh sakte hain?'),('a','Yeh doctor hi bata payenge. Aapka sawaal bhi unhe bhej deti hoon.')], 'WhatsApp to the doctor', 'Callback: Rohit Verma wants to speak to you directly. Also asked if you do home visits.'),
]
DUR = ['00:52', '00:41', '00:47', '00:49']
def sample_card(s):
    title, when, lines, wt, wx = s
    return f'<article class="call span-6" data-ui>{call_inner(title if title!="Dental clinic" else "Neelgiri Dental Studio", when, lines, wt, wx, top_right=DUR[SAMPLES.index(s)])}</article>'
rec += f'''<main id="top">
  <section class="hero hero--split" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text grid hero__grid">
      <div class="hero__text span-5">
        <h1 id="hero-h">AI receptionist for Delhi clinics and shops</h1>
        <p class="hero__lead">It answers the calls you miss in Hindi or English, books the slot or takes the caller’s details, and sends them to your WhatsApp. Free for 14 days.</p>
        <div class="btn-row"><a class="btn btn--primary" href="{TRIAL_LINK}" target="_blank" rel="noopener">Start a free trial{ARROW}</a><a class="btn btn--secondary" href="#sample">Read sample calls</a></div>
      </div>
      <div class="hero__media hero__media--ui call span-6 start-7" data-ui aria-label="A missed call to a dental clinic at lunch, answered by the receptionist and sent to the doctor on WhatsApp">
        {call_inner('Neelgiri Dental Studio', 'Tuesday, 2:14 PM, closed for lunch', [('a','Namaste, Neelgiri Dental Studio. Doctor abhi lunch par hain. Main appointment book kar sakti hoon.'),('c','Teeth cleaning karwani hai. Is week ho jayega?'),('a','Ji, Thursday ko 11:30 ka slot khaali hai. Book kar doon?'),('c','Haan, kar dijiye. Ritika Sharma.')], 'Sent to the doctor on WhatsApp', 'New booking: Ritika Sharma, teeth cleaning, Thursday 11:30 AM. Called at 2:14 PM during lunch.')}
      </div>
    </div></div>
  </section>

  <section class="section g2" id="sample" aria-labelledby="sample-h">
    <div class="wrap">
      <div class="group">
        <div class="section-head"><h2 id="sample-h" data-split>Calls the receptionist handles</h2><p>Four kinds of business. Yours is set up with your own services, timings and fees.</p></div>
        <div class="grid" data-stagger>{sample_card(SAMPLES[0])}{sample_card(SAMPLES[1])}</div>
      </div>
      <div class="group">
        <div class="grid" data-stagger>{sample_card(SAMPLES[2])}{sample_card(SAMPLES[3])}</div>
      </div>
    </div>
  </section>

  <section class="section statement ground-inverse" id="why" data-moment="word-highlight" aria-label="Why it matters">
    <div class="wrap">
      <div class="grid fill statement__grid">
        <div class="span-6 statement__text">
          <p class="mo-wh__text">A call that rings out at lunch can be a patient who books with the next clinic on Google. Your receptionist answers it, and <strong>you get the details</strong> on WhatsApp.</p>
        </div>
        <div class="day span-6 start-7" data-ui data-day aria-label="A dental clinic's calls for one day: two answered by the staff, three by the receptionist">
          <div class="day__top"><b>Neelgiri Dental Studio</b><span>Today’s calls</span></div>
          <ol class="day__list"><span class="day__line" aria-hidden="true"></span><li class="day__row"><time>10:12 AM</time><div class="day__txt"><b>You answered</b><span>Root canal follow-up</span></div></li><li class="day__row day__row--ai"><time>1:47 PM</time><div class="day__txt"><b>Receptionist answered at lunch</b><span>Teeth cleaning booked for Thursday</span></div></li><li class="day__row"><time>4:05 PM</time><div class="day__txt"><b>You answered</b><span>Fees for braces</span></div></li><li class="day__row day__row--ai"><time>6:30 PM</time><div class="day__txt"><b>Line busy, receptionist answered</b><span>Asked about Saturday timings</span></div></li><li class="day__row day__row--ai"><time>8:40 PM</time><div class="day__txt"><b>After hours, receptionist answered</b><span>Callback request sent to WhatsApp</span></div></li></ol>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="cost" aria-labelledby="cost-h" style="--hm: 2">
    <div class="wrap">
      <div class="section-head"><h2 id="cost-h" data-split>What missed calls cost you</h2><p>Move the sliders to match your business. The estimate uses only your numbers.</p></div>
      <div class="grid fill">
        <form class="calc span-6" id="calc" data-ui onsubmit="return false">
          <div class="calc__field"><label for="c-missed">Missed calls on a normal day <output id="o-missed" for="c-missed">4</output></label><input type="range" id="c-missed" min="0" max="30" step="1" value="4"></div>
          <div class="calc__field"><label for="c-ratio">How many of those would book <output id="o-ratio" for="c-ratio">1 in 4</output></label><input type="range" id="c-ratio" min="2" max="10" step="1" value="4"></div>
          <div class="calc__field"><label for="c-value">What one booking is worth <output id="o-value" for="c-value">₹2,000</output></label><input type="range" id="c-value" min="500" max="20000" step="500" value="2000"></div>
          <div class="calc__field"><label for="c-days">Days open in a month <output id="o-days" for="c-days">26</output></label><input type="range" id="c-days" min="15" max="31" step="1" value="26"></div>
        </form>
        <div class="calc__result span-6 start-7" data-ui aria-live="polite">
          <div><p class="t-label muted">Estimated bookings missed</p><p class="t-stat"><span id="r-money">₹52,000</span></p><p class="muted">a month</p></div>
          <p>About <b id="r-bookings">26</b> bookings a month from calls nobody answered. The 14 day trial counts your real missed calls, so you can check this number.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="how" aria-labelledby="how-h" style="--hm: 2">
    <div class="wrap">
      <div class="grid grid--top fill">
        <div class="span-5 stack-4">
          <h2 id="how-h" data-split>Set up in 3 steps</h2>
          <ul class="rows">
            <li><span class="rows__name">1. Tell us about your business</span><p>Services, timings, fees, address and the questions callers ask most.</p></li>
            <li><span class="rows__name">2. Connect your missed calls</span><p>We agree with you how calls you can’t pick up reach the receptionist, usually by forwarding.</p></li>
            <li><span class="rows__name">3. Get every call on WhatsApp</span><p>A short summary after each call, so you can confirm or call back.</p></li>
          </ul>
        </div>
        <div class="frame frame--fill call span-6 start-7" data-ui aria-label="Two call summaries from the receptionist on WhatsApp">
          <div class="call__top"><span class="call__live">Missed calls today</span><span>2</span></div>
          <div class="call__who"><b>Neelgiri Dental Studio</b><span>Mon to Sat, 10 AM to 1:30 PM and 4 to 8 PM</span></div>
          {wa_note('New booking', 'Ritika Sharma, teeth cleaning, Thursday 11:30 AM. Called at 2:14 PM during lunch.')}
          {wa_note('Callback', 'Rakesh Gupta, asked about braces fees. Call back after 4 PM.')}
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="faq" aria-labelledby="faq-h">
    <div class="wrap">
      <div class="section-head"><h2 id="faq-h" data-split>Questions about the receptionist</h2><p class="ask"><a class="link" href="{TRIAL_LINK}" target="_blank" rel="noopener">{WA_ICON}Ask on WhatsApp before the trial</a></p></div>
      {faq_cols(R_FAQ)}
    </div>
  </section>
</main>
'''
rec += closing('Start a free trial', '14 days, nothing charged. You get a written monthly price before the trial ends.', 'Start a free trial', TRIAL_LINK)
rec += SCRIPTS + '<script src="site.js?v='+V+'" defer></script>\n</body>\n</html>\n'
write('ai-receptionist.html', rec)

# ---------------------------------------------------------------- ABOUT
ab = head('Beacon Web Studio: about Utkarsh, web developer in New Delhi',
          'Beacon is run by Utkarsh, a software developer in New Delhi who also runs Nooré Beauty and works in his family’s packaging business.',
          'about.html')
ab += nav('about.html', 'Book a discovery call', CALL_LINK)
ab += f'''<main id="top">
  <section class="hero hero--word" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <h1 id="hero-h">Websites by Utkarsh, a developer in New Delhi</h1>
      <div class="grid hero__foot">
        <div class="span-6">
          <p class="hero__lead">I’m a software developer and entrepreneur. I build websites for local businesses, from ₹21,000, and run two businesses of my own, so I know what a website has to bring in.</p>
          <div class="btn-row"><a class="btn btn--primary" href="{CALL_LINK}" target="_blank" rel="noopener">Book a discovery call{ARROW}</a><a class="btn btn--secondary" href="index.html#work">See recent work</a></div>
        </div>
        <div class="about__side span-6 start-7">
        <img class="portrait" src="img/utkarsh.webp" alt="Illustrated portrait of Utkarsh behind his laptop" width="200" height="200" fetchpriority="high" data-source="client">
        <dl class="hero__facts hero__facts--col">
          <div><dt>Based in</dt><dd>New Delhi</dd></div>
          <div><dt>Builds</dt><dd>Websites and AI receptionists</dd></div>
          <div><dt>Works with</dt><dd>Shops, brands and manufacturers</dd></div>
          <div><dt>Contact</dt><dd>WhatsApp or a call</dd></div>
        </dl>
        </div>
      </div>
    </div></div>
  </section>

  <section class="section" id="story" aria-labelledby="story-h">
    <div class="wrap">
      <div class="grid grid--top fill">
        <div class="span-5 stack-4">
          <h2 id="story-h" data-split>Software work before Beacon</h2>
          <p>I worked as a software developer on an ESG analytics platform. Now I run two businesses alongside client work, so every Beacon site is judged by the enquiries it brings in.</p>
          <ul class="rows">
            <li><span class="rows__name">Degree</span><p>B.Tech, Information Technology, Manipal University Jaipur</p></li>
            <li><span class="rows__name">Certification</span><p>AWS Certified Cloud Practitioner</p></li>
            <li><span class="rows__name">Founder</span><p>Nooré Beauty, a D2C spray skincare brand</p></li>
            <li><span class="rows__name">Family business</span><p>JSS The Print Zone in Okhla. I rebuilt its order tracking, and delivery time came down from 14 days to 9.</p></li>
          </ul>
        </div>
        <div class="frame frame--fill tools-grid span-6 start-7" data-ui data-tools aria-label="The tools Utkarsh builds with">
          <p class="t-label">What I build with</p>
          <ul><li class="tool"><img src="assets/icons/nextjs.svg" alt="" width="40" height="40"><span>Next.js</span></li><li class="tool"><img src="assets/icons/react.svg" alt="" width="40" height="36"><span>React</span></li><li class="tool"><img src="assets/icons/tailwindcss.svg" alt="" width="40" height="24"><span>Tailwind CSS</span></li><li class="tool"><img src="assets/icons/shopify.svg" alt="" width="35" height="40"><span>Shopify</span></li><li class="tool"><img src="assets/icons/wordpress.svg" alt="" width="40" height="40"><span>WordPress</span></li><li class="tool"><img src="assets/icons/python.svg" alt="" width="40" height="40"><span>Python</span></li><li class="tool"><img src="assets/icons/aws.svg" alt="" width="40" height="24"><span>AWS</span></li><li class="tool"><img src="assets/icons/figma.svg" alt="" width="27" height="40"><span>Figma</span></li><li class="tool"><img src="assets/icons/google-search-console.svg" alt="" width="40" height="36"><span>Search Console</span></li><li class="tool"><img src="assets/icons/google-analytics.svg" alt="" width="36" height="40"><span>Analytics</span></li></ul>
        </div>
      </div>
    </div>
  </section>
</main>
'''
ab += closing('Book a discovery call', 'A short call about your business. A written proposal follows.', 'Book a discovery call', CALL_LINK)
ab += SCRIPTS + '</body>\n</html>\n'
write('about.html', ab)

# ---------------------------------------------------------------- TERMS
tm = head('Beacon Web Studio: terms for website projects', 'Payment, delivery, hosting and search terms for Beacon Web Studio website projects in New Delhi.', 'terms.html')
tm += nav('terms.html', 'Book a discovery call', CALL_LINK)
tm += f'''<main id="top">
  <section class="hero hero--word" data-enter aria-labelledby="hero-h">
    <div class="wrap"><div class="hero-text hero__in">
      <h1 id="hero-h">Terms for website projects in New Delhi</h1>
      <div class="grid hero__foot">
        <div class="span-6">
          <p class="hero__lead">The terms behind every Beacon website package, in plain words. Ask about anything not covered here before you start.</p>
          <div class="btn-row"><a class="btn btn--primary" href="{CALL_LINK}" target="_blank" rel="noopener">Book a discovery call{ARROW}</a><a class="btn btn--secondary" href="websites.html#packages">See website packages</a></div>
        </div>
        <dl class="hero__facts hero__facts--col span-6 start-7">
          <div><dt>Payment</dt><dd>50% to start, 50% before launch</dd></div>
          <div><dt>Hosting</dt><dd>First year included</dd></div>
          <div><dt>Domain</dt><dd>Paid by you</dd></div>
          <div><dt>Delivery</dt><dd>14 to 30 days</dd></div>
          <div><dt>Free support</dt><dd>1 to 6 months</dd></div>
        </dl>
      </div>
    </div></div>
  </section>

  <section class="section" id="legal" aria-labelledby="legal-h">
    <div class="wrap">
      <div class="grid grid--top">
        <div class="span-5 stack-4"><h2 id="legal-h" data-split>The terms in full</h2><p class="ask"><a class="link" href="{CALL_LINK}" target="_blank" rel="noopener">{WA_ICON}Ask on WhatsApp</a></p></div>
        <ul class="rows span-6 start-7">
          <li><span class="rows__name">Payment</span><p>50% in advance and 50% before the website goes live. Prices are quoted before applicable taxes.</p></li>
          <li><span class="rows__name">Content</span><p>You provide the logo, photographs and business details. Delivery timelines start when these arrive.</p></li>
          <li><span class="rows__name">Hosting</span><p>Included for the first year, renewed at actual cost from the second year.</p></li>
          <li><span class="rows__name">Domain</span><p>Not included in the package price. You pay for the domain yourself, in the first year and at each renewal.</p></li>
          <li><span class="rows__name">Quoted separately</span><p>Paid advertising, professional photography and copywriting beyond the listed pages.</p></li>
          <li><span class="rows__name">Search results</span><p>Rankings depend on competition and on Google, so specific rankings or lead numbers are not guaranteed.</p></li>
          <li><span class="rows__name">Backlinks</span><p>Built through directory listings and outreach to real sites. Paid link schemes are not used: they breach Google’s spam policies.</p></li>
        </ul>
      </div>
    </div>
  </section>
</main>
'''
tm += closing('Book a discovery call', 'A short call about your business. A written proposal follows.', 'Book a discovery call', CALL_LINK)
tm += SCRIPTS + '</body>\n</html>\n'
write('terms.html', tm)
