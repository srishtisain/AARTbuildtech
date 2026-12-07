#!/usr/bin/env python3
"""Builds the AART Valley static site: shared header/footer/forms + every page."""
import json, html, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
from PIL import Image
GAL = []
for _x in json.load(open('/mnt/user-data/uploads/c91f59bf-gallery.json'))['images']:
    _k = re.findall(r'\d+', os.path.basename(_x['source']))[-1]
    _src = f"images/slide{_x['slide']:02d}_image{_k}.webp"
    _w, _h = Image.open(os.path.join(ROOT, _src)).size
    _label = _x['label'] or ('Real temple photography' if _x['slide'] == 28 else 'Location reference')
    GAL.append({'id': _x['id'], 'slide': _x['slide'], 'src': _src, 'category': _x['category'],
                'title': _x['title'], 'label': _label, 'alt': _x['title'] + ' - ' + _label, 'width': _w, 'height': _h})

def gal(slide=None, cat=None):
    out = []
    for g in GAL:
        if slide is not None and g['slide'] not in (slide if isinstance(slide, (list, tuple)) else [slide]):
            continue
        if cat is not None and g['category'] != cat:
            continue
        out.append(g)
    return out

PILLAR_IMGS = ['images/slide03_image4.webp','images/slide05_image8.webp','images/slide10_image18.webp','images/slide11_image20.webp','images/slide20_image28.webp']
PILLAR_ICONS = [
    '<svg viewBox="0 0 24 24"><path d="M12 21s-6-5.2-6-10a6 6 0 1 1 12 0c0 4.8-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>',
    '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M5 19c0-8 5-13 15-14-1 10-6 15-14 15z"/><path d="M5 19l7-7"/></svg>',
]
DAY_ICONS = [
    '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/></svg>',
    '<svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.4"/><path d="M16 14.2c2.8-.3 5 1.7 5 4.8"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M3 21h18M5 21V10l7-6 7 6v11M9 21v-6h6v6"/></svg>',
    '<svg viewBox="0 0 24 24"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>',
]

def esc(s):
    return html.escape(s, quote=True)

# ---------------------------------------------------------------- shared parts
NAV = [('top', 'Home', '#top'), ('about', 'About', '#about'), ('services', 'Services', '#services'),
       ('gallery', 'Gallery', '#gallery'), ('project-details', 'Project Details', '#project-details'),
       ('location', 'Location', '#location'), ('community', 'Community', '#community'), ('directors', 'Directors', '#directors')]

def header(base):
    links = ''.join(f'<li><a href="{base}{href}" data-nav="{key}">{label}</a></li>' for key, label, href in NAV)
    links += f'<li><a href="{base}#contact" class="cta" data-nav="contact"><span>Contact Us</span></a></li>'
    return f'''<header class="site-header">
  <div class="container nav">
    <a class="brand" href="{base}#top" aria-label="AART Group home"><img class="logo" src="images/brand/aart-logo.png" alt="AART" width="700" height="536"></a>
    <button class="nav-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="menu"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
    <nav aria-label="Main"><ul class="menu" id="menu">{links}</ul></nav>
  </div>
</header>'''

def footer(base):
    return f'''<footer>
  <div class="container">
    <div class="foot-grid">
      <div>
        <img class="logo" src="images/brand/aart-logo-full.png" alt="AART: Developing A Brighter Tomorrow" width="1200" height="511">
        <p>Developing A Brighter Tomorrow.</p>
        <p style="margin-top:14px">Developed by AART Buildtech Pvt. Ltd.</p>
      </div>
      <div>
        <h4>Explore</h4>
        <ul>
          <li><a href="{base}#about">About</a></li>
          <li><a href="{base}#services">Services</a></li>
          <li><a href="{base}#gallery">Gallery</a></li>
          <li><a href="{base}#project-details">Project Details</a></li>
        </ul>
      </div>
      <div>
        <h4>Project</h4>
        <ul>
          <li><a href="{base}#location">Location</a></li>
          <li><a href="community.html">Community</a></li>
          <li><a href="privacy-policy.html">Privacy Policy</a></li>
          <li><a href="{base}#contact">Contact Us</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:+918796404635">+91 8796404635</a></li>
          <li><a href="https://wa.me/918796404635?text=Hello%2C%20I%27d%20like%20to%20know%20more%20about%20AART%20Valley">WhatsApp</a></li>
          <li><a href="mailto:info@aartgroup.in">info@aartgroup.in</a></li>
          <li><a href="https://www.aartgroup.in">www.aartgroup.in</a></li>
        </ul>
      </div>
    </div>
    <div class="disclaimer">
      AART Valley is at the pre-launch stage. The layout, plans, facilities and specifications shown are conceptual and subject to final planning, design and applicable approvals. Images are labelled as actual site photography, real temple photography, artist’s impressions, conceptual designs or illustrative home concepts; artist’s impressions and concepts are for illustration only and do not form part of any offer or contract. AART Valley offers plots only; homes shown are illustrative. Plot areas are approximate; the actual area will be as stated in the agreement for sale and the sale deed. Distances and travel times are approximate. Shakumbhari Devi and Bhuradev temples are independent religious sites and are not part of the project. Information on public infrastructure is drawn from published sources and is outside the developer’s control. This brochure contains no pricing; pricing and availability are communicated separately.
    </div>
    <div class="copy">
      <span>© <span id="year">2026</span> AART Buildtech Pvt. Ltd. All rights reserved.</span>
      <span>Registered office: A-119, Sector 63, Noida, Gautam Budh Nagar, UP 201301</span>
    </div>
  </div>
</footer>'''

OVERLAYS = '''
<div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Image viewer">
  <button class="lb-btn lb-close" id="lbClose" aria-label="Close"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  <button class="lb-btn lb-prev" id="lbPrev" aria-label="Previous image"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15 5l-7 7 7 7"/></svg></button>
  <div class="lb-stage"><img src="" alt=""></div>
  <button class="lb-btn lb-next" id="lbNext" aria-label="Next image"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 5l7 7-7 7"/></svg></button>
  <button class="lb-btn lb-zoom" id="lbZoom" aria-label="Zoom in or out">2×</button>
  <p id="lbCap"></p>
</div>
<div class="modal" id="videoModal" role="dialog" aria-modal="true" aria-label="AART Valley walkthrough">
  <div class="modal-box">
    <div class="bar"><span>AART Valley · Visual walkthrough</span><button class="x" data-close-video aria-label="Close"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
    <video controls playsinline preload="metadata" src="videos/aart-valley-walkthrough.mp4"></video>
  </div>
</div>
<div class="modal" id="talkModal" role="dialog" aria-modal="true" aria-label="Talk to us">
  <div class="modal-box form">
    <div class="bar"><span></span><button class="x" data-close aria-label="Close"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
    <h3>Talk to us</h3>
    <p class="small" style="margin-bottom:18px">Tell us what you are looking for and our team will get back to you.</p>
    {FORM_TALK}
  </div>
</div>'''

def form(fid, title, sub, topic_default='Plot enquiry', compact=False, extra=''):
    topics = ['Plot enquiry', 'Villa enquiry', 'Site visit', 'Partnership', 'Investment', 'Other']
    opts = ''.join(f'<option{" selected" if t == topic_default else ""}>{t}</option>' for t in topics)
    head = f'<h3>{title}</h3><p class="muted" style="margin-bottom:24px">{sub}</p>' if title else ''
    return f'''<form class="contact-form" data-form data-topic="{esc(topic_default)}" id="{fid}" novalidate>
  {head}
  <div class="form-row">
    <div class="field"><label for="{fid}-name">Full name *</label><input id="{fid}-name" name="name" autocomplete="name" required><span class="err"></span></div>
    <div class="field"><label for="{fid}-phone">Phone *</label><input id="{fid}-phone" name="phone" type="tel" autocomplete="tel" placeholder="+91" required><span class="err"></span></div>
  </div>
  <div class="field"><label for="{fid}-email">Email *</label><input id="{fid}-email" name="email" type="email" autocomplete="email" required><span class="err"></span></div>
  <div class="field"><label for="{fid}-topic">Topic</label><select id="{fid}-topic" name="topic">{opts}</select></div>
  {extra}
  <div class="field"><label for="{fid}-msg">Message</label><textarea id="{fid}-msg" name="message" rows="{3 if compact else 4}" maxlength="1000"></textarea><span class="err"></span></div>
  <label class="check"><input type="checkbox" name="consent"> <span>I agree to the privacy notice and to being contacted about my enquiry. *</span></label>
  <div class="consent-err err" style="margin-bottom:10px;color:#b3261e;font-size:.8rem;min-height:1em"></div>
  <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn btn-primary" type="submit">Send enquiry <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></button>
  <p class="form-note">Our team responds on working days. Your details are used only to answer this enquiry.</p>
  <p class="form-status" role="status" aria-live="polite"></p>
</form>'''

FORM_TALK = form('talk', '', '', topic_default='Partnership', compact=True)

def page(title, desc, body, base='index.html', extra_head=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="index, follow">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="images/brand/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="images/brand/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="images/brand/favicon-180.png">
<meta name="theme-color" content="#FFD500">
<link rel="stylesheet" href="assets/site.css?v=10">
{extra_head}
</head>
<body id="top">
{header(base)}
<main>
{body}
</main>
{footer(base)}
{OVERLAYS.replace('{FORM_TALK}', FORM_TALK)}
<script src="assets/site.js?v=4" defer></script>
<a class="wa" href="https://wa.me/918796404635?text=Hello%2C%20I%27d%20like%20to%20know%20more%20about%20AART%20Valley" target="_blank" rel="noopener" aria-label="Chat on WhatsApp"><svg width="28" height="28" viewBox="0 0 24 24" fill="#fff"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/></svg></a>
<div class="mbar"><a href="tel:+918796404635">Call</a><a href="https://wa.me/918796404635" target="_blank" rel="noopener">WhatsApp</a><a href="#contact">Enquire</a></div>
</body>
</html>
'''

def fig(g, cat_attr=True, grp=True):
    alt = esc(g['alt']); lab = esc(g['label']); t = esc(g['title'])
    return (f'<figure data-cat="{esc(g["category"])}" data-label="{lab}" data-lb>'
            f'<img loading="lazy" src="{g["src"].lstrip("/")}" alt="{alt}" width="{g["width"]}" height="{g["height"]}">'
            f'<figcaption><b>{t}</b>{lab}</figcaption></figure>')

def strip(slides, limit=3):
    items = []
    for s in slides:
        items += gal(s)
    items = items[:limit]
    return '<div class="gallery-strip">' + ''.join(fig(g) for g in items) + '</div>'

def phero(img, crumbs, h1, lead):
    cr = ' <span>/</span> '.join(
        (f'<a href="{href}">{label}</a>' if href else label) for label, href in crumbs)
    return f'''<section class="phero" style="padding-top:170px">
  <img class="bg" src="{img}" alt="" aria-hidden="true">
  <div class="container reveal">
    <p class="crumbs">{cr}</p>
    <h1>{h1}</h1>
    <p class="lead">{lead}</p>
  </div>
</section>'''

def pic(src, alt, tall=False, tag=True, w=None, h=None):
    t = '<span class="tag-ai">Artist’s Impression Only</span>' if tag else ''
    wh = f' width="{w}" height="{h}"' if w and h else ''
    return f'<div class="pic{" tall" if tall else ""}"><img loading="lazy" src="{src}" alt="{esc(alt)}"{wh}>{t}</div>'

def faq_block(items):
    rows = ''.join(f'<details><summary><span>{q}</span><span class="pm">+</span></summary><div class="ans">{a}</div></details>' for q, a in items)
    return f'<div class="faq">{rows}</div>'

# ---------------------------------------------------------------- pages
def build_index():
    slides = [
        ('images/slide11_image20.webp', 'Aerial view of AART Valley, surrounded by the Shivalik hills'),
        ('images/slide06_image9.webp', 'Infinity pool at AART Valley, Artist’s Impression Only'),
        ('images/slide13_image21.webp', 'Intimate Retreat villa concept, Artist’s Impression Only'),
        ('images/slide26_image55.webp', 'Proposed 20,000 sq. ft. clubhouse, Artist’s Impression Only'),
        ('images/slide22_image31.webp', 'Landscape park layout at AART Valley'),
    ]
    slide_html = ''.join(f'<div class="slide{" on" if i == 0 else ""}"><img src="{s}" alt="{esc(a)}"></div>' for i, (s, a) in enumerate(slides))
    dots = ''.join(f'<button aria-label="Slide {i+1}" aria-selected="{"true" if i == 0 else "false"}"></button>' for i in range(len(slides)))

    hero = f'''<section id="top-hero" class="hero hero-split" aria-labelledby="hero-title">
  <div class="hero-copy">
    <span class="eyebrow">AART / Real estate development</span>
    <h1 id="hero-title">Developing A<br>Brighter<br>Tomorrow.</h1>
    <p>We shape places with purpose, combining thoughtful design with disciplined development.</p>
    <a class="btn btn-primary" href="#project-details">Explore our developments <svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 17L17 7M8 7h9v9"/></svg></a>
  </div>
  <div class="art" role="img" aria-label="Abstract architectural composition"><svg viewBox="0 0 600 650" preserveAspectRatio="xMidYMid slice"><rect width="600" height="650" fill="#dedbd3"/><path d="M0 650V280L320 100V650" fill="#b6b3aa"/><path d="M320 100L600 250V650H320" fill="#efede7"/><path d="M70 650L430 0H540L180 650Z" fill="#FFD500"/><path d="M320 100V650M380 132V650M440 164V650M500 196V650M560 228V650" stroke="#a7a49b" stroke-width="2"/><path d="M0 530L320 350L600 500M0 420L320 240L600 390" fill="none" stroke="#77766f" stroke-width="2"/></svg></div>
</section>'''

    counter = '''<section class="counter" aria-label="Project highlights">
  <div class="container counter-grid">
    <div class="stat reveal"><strong data-count="86">86</strong><span>Bigha</span></div>
    <div class="stat reveal d1"><strong data-count="89">89</strong><span>Plots &amp; Villas</span></div>
    <div class="stat reveal d2"><strong>250 &amp; 500</strong><span>sq. yd. plots</span></div>
    <div class="stat reveal d1"><strong data-count="11000" data-suffix="+">11,000+</strong><span>sq. yd. green spaces</span></div>
    <div class="stat reveal d2"><strong data-count="20000">20,000</strong><span>sq. ft. clubhouse (proposed)</span></div>
    <div class="stat reveal d3"><strong>~2.3 km</strong><span>to Shakumbhari Devi</span></div>
  </div>
</section>'''

    about = '''<section id="about" aria-labelledby="about-title">
  <div class="container split">
    <div class="about-visual reveal">
      <button class="play" data-open-video aria-label="Play AART Valley visual walkthrough" style="grid-row:1/3">
        <img loading="lazy" src="images/slide05_image8.webp" alt="Township layout at AART Valley, Artist’s Impression Only">
        <span class="icon" aria-hidden="true"></span>
        <span class="cap"><svg class="i" viewBox="0 0 24 24" aria-hidden="true" style="fill:currentColor;stroke:none"><path d="M7 4l13 8-13 8z"/></svg> Watch the walkthrough</span>
      </button>
      <figure class="zoomable" data-lb data-label="The Intimate Retreat villa concept, Artist’s Impression Only"><img loading="lazy" src="images/slide13_image21.webp" alt="Intimate Retreat villa concept, Artist’s Impression Only"><span class="zi" aria-hidden="true">+</span></figure>
      <figure class="zoomable" data-lb data-label="Clubhouse concept, Artist’s Impression Only"><img loading="lazy" src="images/slide26_image55.webp" alt="Clubhouse concept, Artist’s Impression Only"><span class="zi" aria-hidden="true">+</span></figure>
    </div>
    <div class="reveal d1">
      <span class="eyebrow">01 / About AART Group</span>
      <h2 id="about-title">Every detail has a purpose. Every space has a meaning.</h2>
      <p class="lead">At AART Valley, thoughtful planning goes beyond creating residential plots and villas. It is about designing a harmonious community where nature, modern infrastructure and everyday comfort come together seamlessly.</p>
      <p class="lead">Developed by AART Buildtech Pvt. Ltd., the township is a master-planned development with premium plots, proposed villas, organised roads, landscaped greens and lifestyle amenities.</p>
      <p class="small" style="margin-top:20px">Credentials and company profile: <em>to be confirmed by the client before publishing.</em></p>
      <a href="#contact" class="text-link">Talk to our team <span aria-hidden="true"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
    </div>
  </div>
</section>'''

    pillars = [
        ('01', 'Strategic Location &amp; Government Focus', 'The region is receiving government attention for pilgrimage tourism and infrastructure development.', 'An emerging destination of opportunity'),
        ('02', 'Transparency &amp; Buyer Confidence', 'A commitment to transparent documentation, clear purchase terms and informed decision-making.', 'Clarity before commitment'),
        ('03', 'Thoughtfully Planned Township', 'Premium plots, proposed villas, organised roads, landscaped greens and lifestyle amenities.', 'Designed today. Envisioned for tomorrow.'),
        ('04', 'Long-Term Commitment &amp; Customer Trust', 'A buyer-focused approach built around clear communication, responsible development and continued customer support.', 'Relationships beyond the sale'),
        ('05', 'Nature-Led Luxury &amp; Wellness', 'An exceptional setting in the Shivalik foothills, with natural surroundings, open spaces, wellness and recreation.', 'Where every day feels like a retreat'),
    ]
    pill_html = ''.join(
        f'''<article class="icard"><div class="ci"><img loading="lazy" src="{PILLAR_IMGS[i]}" alt=""></div><span class="num">{n}</span><h3>{t}</h3><p>{d}</p><em>{e}</em></article>'''
        for i, (n, t, d, e) in enumerate(pillars))
    why = '''<section id="philosophy" class="alt" aria-labelledby="phil-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">02 / Our philosophy</span>
      <h2 id="phil-title">Built with purpose.</h2>
      <p class="lead">Land is more than a canvas. It is an opportunity to create meaningful places that elevate everyday life and respect their surroundings.</p>
      <p style="margin-top:14px">Our purpose is to shape land with imagination, responsibility and architectural intent, combining thoughtful design with disciplined development.</p>
    </div>
    <div class="values grid-4">
      <article class="reveal"><span class="num">01</span><h3>Design with intent</h3><p>Every place begins with a clear idea.</p></article>
      <article class="reveal d1"><span class="num">02</span><h3>Build with discipline</h3><p>Translate vision into practical planning and accountable delivery.</p></article>
      <article class="reveal d2"><span class="num">03</span><h3>Respect the setting</h3><p>Respond to the landscape, climate and local context.</p></article>
      <article class="reveal d3"><span class="num">04</span><h3>Earn trust</h3><p>Communicate facts, milestones and commitments clearly.</p></article>
    </div>
  </div>
</section>''' + f'''<section aria-labelledby="pillars-title">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">03 / Why AART Valley</span>
      <h2 id="pillars-title">Rooted in nature. Guided by trust. Designed for life.</h2>
    </div>
    <div class="car" data-carousel>
      <div class="car-viewport"><div class="car-track">{pill_html}</div></div>
      <div class="car-ctrl">
        <button type="button" data-prev aria-label="Previous"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M15 5l-7 7 7 7"/></svg></button>
        <div class="car-dots" data-dots></div>
        <button type="button" data-next aria-label="Next"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 5l7 7-7 7"/></svg></button>
      </div>
    </div>
  </div>
</section>'''

    band = '''<section class="band" aria-labelledby="band-title">
  <video class="band-video" autoplay muted loop playsinline preload="auto" poster="images/slide06_image9.webp" aria-hidden="true"><source src="videos/clubhouse-loop.mp4" type="video/mp4"></video>
  <div class="container reveal">
    <span class="eyebrow" style="color:#d6d6d6">Clubhouse &amp; leisure</span>
    <h2 id="band-title">Endless waters. Timeless views.</h2>
    <p>The infinity pool opens towards scenic views of the Shivalik Hills, where the water’s edge appears to merge with the distant landscape. A serene retreat for leisurely swims and poolside relaxation.</p>
    <p class="small" style="color:#d6d6d6;margin-top:18px">Artist’s Impression Only. T&amp;Cs Apply.</p>
    <div style="margin-top:30px"><a href="community.html" class="btn btn-ghost">Explore Community <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a></div>
  </div>
</section>'''

    services = [
        ('residential.html', 'Residential Plots &amp; Villas', 'images/slide13_image21.webp', 'Available · Pre-launch', 'tag', 'Premium residential plots of 250 and 500 sq. yd. in a master-planned township, with proposed villas.', True),
        ('industrial.html', 'Industrial', 'images/slide21_image29.webp', 'Coming soon', 'tag soon', 'Planned industrial destinations across Uttar Pradesh and the NCR. Details to be shared once confirmed.', False),
        ('partnerships.html', 'Partnerships', 'images/slide11_image20.webp', 'Coming soon', 'tag soon', 'Collaboration opportunities for partners. Details to be shared once confirmed.', False),
        ('investors.html', 'Investors', 'images/slide27_image56.webp', 'Coming soon', 'tag soon', 'Information for investors on AART Valley. Details to be shared once confirmed.', False),
    ]
    svc_cards = ''
    for i, (href, t, img, tagtxt, tagcls, d, plot) in enumerate(services):
        btns = (f'<a class="btn btn-primary btn-sm" href="residential.html">View plot details <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>' if plot
                else f'<button class="btn btn-outline btn-sm" data-modal="talkModal" type="button">Talk to us <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></button>')
        svc_cards += f'''<article class="card svc reveal d{i%2}"><div class="pic"><img loading="lazy" src="{img}" alt="{esc(t.replace('&amp;','&'))}"></div>
      <div class="body"><span class="{tagcls}">{tagtxt}</span><h3 style="margin-top:14px"><a href="{href}">{t}</a></h3><p>{d}</p>
      <div class="btns">{btns}</div></div></article>'''
    services_html = f'''<section id="services" class="alt" aria-labelledby="services-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">04 / What we offer</span>
      <h2 id="services-title">Plots, villas and partnerships, built around nature</h2>
      <p class="lead">From planned residential plots and villas to partnerships and investment, AART Group works with buyers, partners and investors at every stage.</p>
    </div>
    <div class="grid-4">{svc_cards}</div>
  </div>
</section>'''

    filt = ''.join(
        f'<button class="filter" aria-pressed="{str(c == "Villas").lower()}" data-filter="{c}">{l}</button>'
        for c, l in [('Villas', 'Villas'), ('Amenities', 'Amenities'), ('Landscape', 'Landscape'), ('Township', 'Township'), ('Lifestyle', 'Lifestyle'), ('Site Layout', 'Site Layout'), ('Location', 'Location')])
    gallery_html = f'''<section id="gallery" aria-labelledby="gallery-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">05 / Gallery</span>
      <h2 id="gallery-title">Every visual, with its label</h2>
      <p class="lead">Each image shows what it is: an artist’s impression, real temple photography or a map. Hover to zoom, click to view.</p>
    </div>
    <div class="filters reveal" role="group" aria-label="Filter gallery">{filt}</div>
    <div class="gallery" id="galleryGrid">{''.join(fig(g) for g in GAL)}</div>
  </div>
</section>'''

    def plot_card(href, img, alt, eyebrow, size, dims, area, plots, desc, d):
        return f'''<article class="plot-card reveal d{d}">
      {pic(img, alt, w=None, h=None)}
      <div class="body">
        <span class="eyebrow">{eyebrow}</span>
        <div class="size-big">{size}<span>sq. yd.</span></div>
        <div class="facts"><div><small>Plot size</small><b>{dims}</b></div><div><small>Area</small><b>{area}</b></div><div><small>Plots</small><b>{plots}</b></div></div>
        <p class="muted">{desc}</p>
        <a class="text-link" href="{href}">View full details <span aria-hidden="true"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      </div>
    </article>'''

    plots_html = f'''<section id="project-details" class="alt" aria-labelledby="pd-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">06 / Project details</span>
      <h2 id="pd-title">Which plot fits your story?</h2>
      <p class="lead">Standard plot dimensions as per the architect’s plot-size drawing. Corner and edge plots vary; each plot’s exact area will be stated in its agreement. Road-facing, park-facing and hill-view plots are planned.</p>
    </div>
    <div class="plots-grid">
      {plot_card('plot-intimate.html', 'images/slide13_image21.webp', 'The Intimate Retreat villa concept, Artist’s Impression Only', 'The Intimate Retreat', '250', '9.14 × 22.86 m', '2,250 sq. ft.', '54', 'A weekend retreat, a family getaway or a compact second home.', 0)}
      {plot_card('plot-expansive.html', 'images/slide16_image24.webp', 'The Expansive Retreat villa concept, Artist’s Impression Only', 'The Expansive Retreat', '500', '15.24 × 27.43 m', '4,500 sq. ft.', '35', 'A private retreat with room for a larger family and generous outdoor living.', 1)}
    </div>
    <div class="split reveal" style="margin-top:80px;align-items:center">
      <div class="play" style="cursor:default;aspect-ratio:4/3;box-shadow:var(--shadow);border-radius:var(--radius)"><img loading="lazy" src="images/slide10_image18.webp" alt="Site layout Phase 1, 86 Bigha and 89 plots, conceptual"></div>
      <div>
        <span class="eyebrow">Site layout · Phase 1</span>
        <h3>86 Bigha, 89 plots and villas</h3>
        <p class="lead" style="margin-top:10px">Presentation layout by the project architect. Conceptual and subject to final planning and approvals.</p>
        <div class="facts f4" style="margin-top:24px"><div><small>Total area</small><b>86 Bigha</b></div><div><small>Plots / villas</small><b>89</b></div><div><small>Green spaces</small><b>11,000+ sq. yd.</b></div><div><small>Central spine road</small><b>18 m</b></div></div>
        <p class="small">Pricing and availability are communicated separately.</p>
        <a href="#contact" class="btn btn-primary" style="margin-top:20px">Request availability <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      </div>
    </div>
    <div class="section-head center reveal" style="margin:90px auto 36px">
      <span class="eyebrow">Questions</span>
      <h2>Frequently asked</h2>
    </div>
    {faq_block([
        ('Is AART Valley open for sale now?', 'AART Valley is at the pre-launch stage. The layout, plans, facilities and specifications shown are conceptual and subject to final planning, design and applicable approvals.'),
        ('What are the plot sizes?', 'The Intimate Retreat is 250 sq. yd. (9.14 m × 22.86 m) and The Expansive Retreat is 500 sq. yd. (15.24 m × 27.43 m). Each plot’s exact area will be stated in its agreement for sale and sale deed.'),
        ('Are the homes in the images included?', 'AART Valley offers plots only. Homes shown are illustrative and do not form part of any offer or contract.'),
        ('How do I get pricing?', 'This brochure contains no pricing. Pricing and availability are communicated separately. Use the contact form to request them.'),
    ])}
  </div>
</section>'''

    loc = '''<section id="location" class="dark" aria-labelledby="loc-title">
  <div class="container">
    <div>
      <div class="reveal loc-head">
        <span class="eyebrow">07 / Location</span>
        <h2 id="loc-title">About 2.3 km from Shakumbhari Devi. Just over 3 hours from Delhi.</h2>
        <p class="lead">Aerial (straight-line) distances from the site. Road distances are longer.</p>
      </div>
    </div>
    <div class="loc-grid reveal" style="margin-top:44px">
      <figure class="loc-img">
        <img loading="lazy" src="images/location/location-map.webp" alt="AART Estate location and connectivity map, as shown in the brochure" width="1290" height="799">
        <figcaption>AART Estate · Location &amp; connectivity, as shown in the brochure. Public infrastructure is outside the developer’s control.</figcaption>
      </figure>
      <aside class="loc-facts">
        <div><b>2.3 km</b><span>Shakumbhari Devi</span></div>
        <div><b>13 km</b><span>Behat</span></div>
        <div><b>~3 hrs</b><span>Delhi drive (approx.)</span></div>
        <p class="src">Site: 30°14′50.9″N 77°43′17.0″E.</p>
      </aside>
    </div>
    <div class="section-head reveal" style="margin:96px 0 0">
      <span class="eyebrow">The region is evolving</span>
      <h3>Public infrastructure around the township</h3>
      <p style="margin-top:10px">Status is taken from the published sources cited. Scope and timelines may change.</p>
    </div>
    <div class="timeline-h">
      <div class="phase reveal"><span class="dot"></span><span class="tag">Existing</span><h3>Delhi–Dehradun Expressway</h3><p>A 210+ km, six-lane, access-controlled corridor. Delhi to Dehradun in about 2.5 hours.</p></div>
      <div class="phase soon reveal d1"><span class="dot"></span><span class="tag soon">Under development</span><h3>Temple approach &amp; tourism works</h3><p>₹46.78 crore for two bridges and an all-weather road between Bhuradev and Shakumbhari Devi. Tourism corridor works reviewed in March 2026.</p><p class="src">Sources: News18 Hindi (Oct 2025); The Week / PTI (15 Mar 2026)</p></div>
      <div class="phase plan reveal d2"><span class="dot"></span><span class="tag">Proposed / planned</span><h3>Railway survey &amp; airport</h3><p>Survey sanctioned for an 81 km Saharanpur–Dehradun line via Shakumbhari Devi, at survey stage only. Sarsawa airport: status to be confirmed.</p><p class="src">Source: PIB (25 Jul 2025)</p></div>
    </div>
  </div>
</section>'''

    community = f'''<section id="community" aria-labelledby="comm-title">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">08 / Community &amp; amenities</span>
      <h2 id="comm-title">Wellness for the body. Serenity for the mind.</h2>
      <p class="lead" style="margin:0 auto">Spaces for every generation: clubhouse leisure, wellness, parks and everyday community life.</p>
    </div>
    <div class="grid-4">
      <a class="tile reveal" href="clubhouse.html"><img loading="lazy" src="images/slide26_image55.webp" alt="20,000 sq. ft. proposed clubhouse, Artist’s Impression Only"><div class="label"><h3>Clubhouse &amp; Leisure</h3><ul><li>20,000 sq. ft. clubhouse (proposed)</li><li>Infinity pool with hill views</li><li>Sky bar, café and restaurant</li><li>Multipurpose hall</li></ul></div></a>
      <a class="tile reveal d1" href="wellness.html"><img loading="lazy" src="images/slide08_image16.webp" alt="Wellness and fitness render, Artist’s Impression Only"><div class="label"><h3>Wellness &amp; Fitness</h3><ul><li>Spa and massage</li><li>Fully equipped gym and salon</li><li>Yoga and meditation spaces</li><li>Walking pathways</li></ul></div></a>
      <a class="tile reveal d2" href="nature.html"><img loading="lazy" src="images/slide24_image53.webp" alt="Children’s play area, Artist’s Impression Only"><div class="label"><h3>Nature &amp; Outdoors</h3><ul><li>11,000+ sq. yd. green spaces</li><li>Landscaped parks and gardens</li><li>Jogger’s track and fishing deck</li><li>Butterfly park</li></ul></div></a>
      <a class="tile reveal d3" href="community-recreation.html"><img loading="lazy" src="images/slide07_image15.webp" alt="Community and recreation amenities"><div class="label"><h3>Community &amp; Recreation</h3><ul><li>Indoor games and library</li><li>Senior citizen lounge</li><li>Children’s play areas</li><li>Community temple site</li></ul></div></a>
    </div>
    <div class="center reveal" style="margin-top:44px"><a class="btn btn-primary" href="community.html">Explore Community <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a></div>
  </div>
</section>'''

    closing = '''<section id="directors" class="alt" aria-labelledby="dir-title">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">09 / Our directors</span>
      <h2 id="dir-title">Our Directors</h2>
      <p class="lead">The people behind AART Group, guiding every development with vision, discipline and a commitment to trust.</p>
    </div>
    <div class="grid-3 dir-grid"><article class="dir-card reveal"><div class="dir-photo"><svg viewBox="0 0 200 250" aria-hidden="true"><rect width="200" height="250" fill="#E4E2DB"/><circle cx="100" cy="92" r="38" fill="#B9B6AB"/><path d="M28 250c0-52 32-86 72-86s72 34 72 86z" fill="#B9B6AB"/></svg></div><h3>Director name</h3><p class="dir-role">Managing Director</p><p>Short profile of the director: experience, role at AART Group and focus areas.</p></article><article class="dir-card reveal d1"><div class="dir-photo"><svg viewBox="0 0 200 250" aria-hidden="true"><rect width="200" height="250" fill="#E4E2DB"/><circle cx="100" cy="92" r="38" fill="#B9B6AB"/><path d="M28 250c0-52 32-86 72-86s72 34 72 86z" fill="#B9B6AB"/></svg></div><h3>Director name</h3><p class="dir-role">Director</p><p>Short profile of the director: experience, role at AART Group and focus areas.</p></article><article class="dir-card reveal d2"><div class="dir-photo"><svg viewBox="0 0 200 250" aria-hidden="true"><rect width="200" height="250" fill="#E4E2DB"/><circle cx="100" cy="92" r="38" fill="#B9B6AB"/><path d="M28 250c0-52 32-86 72-86s72 34 72 86z" fill="#B9B6AB"/></svg></div><h3>Director name</h3><p class="dir-role">Director</p><p>Short profile of the director: experience, role at AART Group and focus areas.</p></article></div>
    <div class="center reveal" style="margin-top:48px"><a class="btn btn-primary" href="#contact">Talk to our team <svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a></div>
  </div>
</section>'''

    contact = f'''<section class="cta-band" aria-label="Book a site visit">
  <div><h2>See the hills for yourself.</h2></div>
  <div>
    <p>Walk the land, meet our team and find the plot that fits your story.</p>
    <div class="ctas">
      <a class="btn btn-dark" href="#contact">Book a Site Visit <svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
      <a class="btn btn-outline" href="https://wa.me/918796404635?text=Hello%2C%20I%27d%20like%20to%20know%20more%20about%20AART%20Valley" target="_blank" rel="noopener">WhatsApp us</a>
    </div>
  </div>
</section><section id="contact" class="alt" aria-labelledby="contact-title">
  <div class="container">
    <div class="section-head center reveal">
      <span class="eyebrow">10 / Contact us</span>
      <h2 id="contact-title">Book a site visit</h2>
      <p class="lead" style="margin:0 auto">Pricing and availability are communicated separately. Share your details and our team will get back to you.</p>
    </div>
    <div class="contact-wrap reveal">
      <div class="contact-side">
        <h2>AART Group</h2>
        <p class="lead">Visit the site, or write to us and we will arrange your visit.</p>
        <ul class="info">
          <li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><small>Phone</small><a href="tel:+918796404635">+91 8796404635</a></div></li>
          <li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M3 21l1.6-4.7A8.5 8.5 0 1 1 8 19.5L3 21z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1-1.5-2-1-1 .8a4 4 0 0 1-1.8-1.8l.8-1-1-2L9 9.5z"/></svg></span><div><small>WhatsApp</small><a href="https://wa.me/918796404635?text=Hello%2C%20I%27d%20like%20to%20know%20more%20about%20AART%20Valley">+91 8796404635</a></div></li>
          <li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="0"/><path d="M3 6l9 7 9-7"/></svg></span><div><small>Email</small><a href="mailto:info@aartgroup.in">info@aartgroup.in</a></div></li>
          <li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/></svg></span><div><small>Site office</small><span>Khasra No. 148, 1/1, Village Inderpur Talda / Bhawan, Tehsil Behat, Distt. Saharanpur, UP 247121</span></div></li>
          <li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 21V4h10v17M14 9h6v12M2 21h20M8 8h2M8 12h2M8 16h2"/></svg></span><div><small>Head office</small><span>1111, 11th Floor, Tower A, Anthurium, Sector 73, Noida, UP 201307</span></div></li>
        </ul>
      </div>
      {form('contact-form-main', 'Send an enquiry', 'Fill in the form and we will call you back.', topic_default='Site visit')}
    </div>
    <p class="privacy small" id="privacy" style="margin-top:28px;text-align:center"><strong>Privacy notice:</strong> the full privacy notice text is pending from the client. Enquiry details are used only to respond to your request. <a href="privacy-policy.html" style="color:var(--forest);text-decoration:underline">Read more</a></p>
  </div>
</section>'''

    body = hero + counter + about + why + band + services_html + gallery_html + plots_html + loc + community + closing + contact
    return page('AART Valley | Nature-led Township in Shivalik Foothills | AART Buildtech',
                'AART Valley: a thoughtfully planned nature-inspired township with premium residential plots and villas in the Shivalik foothills near Shakumbhari Devi, Saharanpur. Pre-launch.',
                body, base='')

def build_community():
    crumbs = [('Home', 'index.html'), ('Community', None)]
    head = phero('images/slide23_image52.webp', crumbs, 'Community &amp; Amenities',
                 'Every amenity is thoughtfully envisioned to bring comfort, recreation and community together, in a lifestyle where nature and modern conveniences exist in harmony.')
    day = [('01', 'Mornings', 'A walk along the greens before the day begins.'),
           ('02', 'Weekends', 'Children outdoors. Parents at ease. Nowhere to rush to.'),
           ('03', 'Together', 'Time with your parents, and gatherings that bring the community out.'),
           ('04', 'Darshan', 'A short drive to Shakumbhari Devi, whenever the heart calls.'),
           ('05', 'Evenings', 'Quiet hours as the hills turn blue.')]
    day_html = ''.join(f'<div class="reveal d{i%3}"><span class="ico">{DAY_ICONS[i]}</span><b>{t}</b><span>{d}</span></div>' for i, (n, t, d) in enumerate(day))
    rows = [
        ('Wellness &amp; Fitness', 'images/slide08_image16.webp', 'Spa and massage facilities, a fully equipped gym, a salon, and yoga and meditation spaces for body and mind.', ['Spa and massage facilities', 'Fully equipped gym', 'Salon', 'Yoga and meditation spaces', 'Walking pathways'], 'wellness.html'),
        ('Clubhouse &amp; Leisure', 'images/slide26_image55.webp', 'A proposed 20,000 sq. ft. clubhouse with morning laps, evening get-togethers and weekends with family and friends.', ['20,000 sq. ft. proposed clubhouse', 'Infinity pool', 'Sky bar and lounge', 'Café and restaurant with live kitchen', 'Multipurpose hall'], 'clubhouse.html'),
        ('Nature &amp; Outdoor Living', 'images/slide22_image31.webp', 'Over 11,000 sq. yd. of planned green spaces, with landscaped parks, gardens and pedestrian-friendly paths.', ['Over 11,000 sq. yd. of planned green spaces', 'Landscaped parks and gardens', 'Tree-lined internal roads', 'Pedestrian-friendly pathways', 'Jogger’s track, fishing deck and butterfly park'], 'nature.html'),
        ('Township Infrastructure', 'images/slide05_image8.webp', 'An 18-metre central spine road, organised residential clusters and planned street lighting.', ['18-metre-wide central spine road', 'Planned internal residential streets', 'Organised residential clusters', 'Landscaped road junctions', 'Planned street lighting'], None),
        ('Community &amp; Recreation', 'images/slide23_image52.webp', 'Indoor games, a senior citizen lounge, a library and reading space, and a community temple.', ['Indoor games', 'Senior citizen lounge', 'Library and reading space', 'Community temple, on its own 258.30 sq. yd. site', 'Social gathering spaces'], 'community-recreation.html'),
        ('Lifestyle', 'images/slide25_image54.webp', 'Everyday life that lets children play, parents relax and neighbours gather under open skies.', ['Children’s play areas', 'Walking, yoga and jogging routes', 'Outdoor gym', 'Herbal garden', 'Social gathering spaces'], None),
    ]
    feats = ''
    for i, (t, img, d, items, link) in enumerate(rows):
        lis = ''.join(f'<li>{x}</li>' for x in items)
        btn = f'<a class="btn btn-primary" href="{link}" style="margin-top:22px">Explore {t.replace("&amp;","&")} <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>' if link else ''
        feats += f'''<div class="feature reveal{' flip' if i%2 else ''}">
      <div class="fp"><img loading="lazy" src="{img}" alt="{esc(t.replace('&amp;','&'))}, Artist’s Impression Only"></div>
      <div><span class="eyebrow">{t}</span><h2>{t}</h2><p class="lead">{d}</p><ul>{lis}</ul>{btn}</div>
    </div>'''
    body = head + f'''
<section>
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">A day at AART Valley</span><h2>Mornings, weekends and evenings, shaped by nature</h2></div>
    <div class="day">{day_html}</div>
  </div>
</section>
<section class="alt">
  <div class="container">{feats}</div>
</section>
<section id="enquire">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Enquire</span><h2>Ask us about community living</h2></div>
    <div class="contact-wrap reveal">
      <div class="contact-side" style="padding:44px 36px">
        <h3 style="color:#fff">Visit the township</h3>
        <p class="lead">Our team can walk you through the amenities and the layout on a site visit.</p>
        <ul class="info"><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><small>Phone</small><a href="tel:+918796404635">+91 8796404635</a></div></li><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="0"/><path d="M3 6l9 7 9-7"/></svg></span><div><small>Email</small><a href="mailto:info@aartgroup.in">info@aartgroup.in</a></div></li></ul>
      </div>
      {form('community-form', 'Community query', 'Tell us what you would like to know about the amenities.', topic_default='Site visit', compact=True)}
    </div>
  </div>
</section>'''
    return page('Community &amp; Amenities | AART Valley', 'Wellness, clubhouse, parks, township infrastructure and community life at AART Valley, Saharanpur.', body)

def amenity_page(slug, img, title, lead, facts, bullets, slides, intro_html, topic='Site visit', crumbs_extra=None):
    cr = [('Home', 'index.html'), ('Community', 'community.html'), (title, None)]
    head = phero(img, cr, title, lead)
    b = ''.join(f'<li>{x}</li>' for x in bullets)
    fact_html = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in facts)
    body = head + f'''
<section>
  <div class="container two-col">
    <div class="reveal">
      <span class="eyebrow">Overview</span>
      <h2>{title}</h2>
      {intro_html}
      <ul class="bullets">{b}</ul>
      <a href="#enquire" class="btn btn-primary" style="margin-top:14px">Enquire about {title.replace("&amp;","&")} <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
    </div>
    <aside class="aside reveal d1"><h3>At a glance</h3><div class="facts">{fact_html}</div><p class="small" style="margin-top:16px">Artist’s impressions are for illustration only and do not form part of any offer or contract.</p></aside>
  </div>
</section>
<section class="alt">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">Gallery</span><h2>Views of {title.replace("&amp;","&")}</h2></div>
    {strip(slides, limit=3)}
  </div>
</section>
<section id="enquire">
  <div class="container">
    <div class="contact-wrap reveal">
      <div class="contact-side" style="padding:44px 36px">
        <h3 style="color:#fff">Have a question?</h3>
        <p class="lead">Send your query and our team will reply with the details you need.</p>
        <ul class="info"><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><small>Phone</small><a href="tel:+918796404635">+91 8796404635</a></div></li><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="0"/><path d="M3 6l9 7 9-7"/></svg></span><div><small>Email</small><a href="mailto:info@aartgroup.in">info@aartgroup.in</a></div></li></ul>
      </div>
      {form(slug + '-form', f'{title.replace("&amp;","&")} query', 'Ask about this amenity, the layout or a site visit.', topic_default=topic, compact=True)}
    </div>
  </div>
</section>'''
    return page(f'{title.replace("&amp;","&")} | AART Valley', f'{title.replace("&amp;","&")} at AART Valley, a nature-led township in Saharanpur.', body)

def plot_page(slug, img, title, size, dims, area, plots, lead, slides, notes, back):
    cr = [('Home', 'index.html'), ('Project Details', 'index.html#project-details'), (title, None)]
    head = phero(img, cr, title, lead)
    facts = [('Plot size', f'{size} sq. yd.'), ('Dimensions', dims), ('Area', area), ('Total plots', plots)]
    fact_html = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in facts)
    nb = ''.join(f'<li>{x}</li>' for x in notes)
    body = head + f'''
<section>
  <div class="container two-col">
    <div class="reveal">
      <span class="eyebrow">Plot details</span>
      <h2>{title}</h2>
      <p class="lead">{lead}</p>
      <ul class="bullets">{nb}</ul>
      <p class="small" style="margin-top:18px">Standard plot dimensions as per the architect’s plot-size drawing. The exact area of each plot will be stated in its agreement for sale.</p>
    </div>
    <aside class="aside reveal d1"><h3>Key details</h3><div class="facts">{fact_html}</div>
      <a href="#enquire" class="btn btn-primary" style="margin-top:22px;width:100%">Enquire about this plot <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a>
      <a class="text-link" href="{back}">Back to Project Details</a></aside>
  </div>
</section>
<section class="alt">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">Gallery</span><h2>Concept views</h2><p class="ai-note">Artist’s impression and concepts are for illustration only. Homes shown are illustrative; AART Valley offers plots only.</p></div>
    {strip(slides, limit=3)}
  </div>
</section>
<section id="enquire">
  <div class="container">
    <div class="contact-wrap reveal">
      <div class="contact-side" style="padding:44px 36px">
        <h3 style="color:#fff">Enquire about {title}</h3>
        <p class="lead">Tell us about your plans and we will share availability and the next steps.</p>
        <ul class="info"><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><small>Phone</small><a href="tel:+918796404635">+91 8796404635</a></div></li><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="0"/><path d="M3 6l9 7 9-7"/></svg></span><div><small>Email</small><a href="mailto:info@aartgroup.in">info@aartgroup.in</a></div></li></ul>
      </div>
      {form(slug + '-form', 'Plot query', 'Pricing and availability are communicated separately.', topic_default='Plot enquiry', compact=True)}
    </div>
  </div>
</section>'''
    return page(f'{title} | AART Valley', lead, body)

def services_page(slug, title, lead, body_text, img, topic):
    cr = [('Home', 'index.html'), ('Services', 'index.html#services'), (title, None)]
    head = phero(img, cr, title, lead)
    body = head + f'''
<section>
  <div class="container two-col">
    <div class="reveal"><span class="tag soon">Coming soon</span><h2 style="margin-top:16px">{title}</h2><p class="lead">{body_text}</p>
      <a href="#enquire" class="btn btn-primary" style="margin-top:14px">Talk to us <span class="arrow"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a></div>
    <aside class="aside reveal d1"><h3>Next steps</h3><ul class="bullets"><li>Share your interest through the form.</li><li>Our team will confirm details once they are final.</li><li>Pricing and availability are communicated separately.</li></ul></aside>
  </div>
</section>
<section id="enquire" class="alt">
  <div class="container">
    <div class="contact-wrap reveal">
      <div class="contact-side" style="padding:44px 36px"><h3 style="color:#fff">Talk to us about {title.lower()}</h3><p class="lead">We will respond with the details as they are confirmed.</p>
        <ul class="info"><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><small>Phone</small><a href="tel:+918796404635">+91 8796404635</a></div></li><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><rect x="3" y="5" width="18" height="14" rx="0"/><path d="M3 6l9 7 9-7"/></svg></span><div><small>Email</small><a href="mailto:info@aartgroup.in">info@aartgroup.in</a></div></li></ul></div>
      {form(slug + '-form', f'{title} enquiry', 'Tell us a little about yourself and your interest.', topic_default=topic, compact=True)}
    </div>
  </div>
</section>'''
    return page(f'{title} | AART Group', lead, body)

def residential_page():
    cr = [('Home', 'index.html'), ('Services', 'index.html#services'), ('Residential Plots &amp; Villas', None)]
    head = phero('images/slide13_image21.webp', cr, 'Residential Plots &amp; Villas',
                 'Two plot sizes in a master-planned, nature-led township in the Shivalik foothills. Plots only; villas shown are illustrative.')
    cards = ''
    for href, t, lead, facts, img in [
        ('plot-intimate.html', 'The Intimate Retreat', 'A weekend retreat, a family getaway or a compact second home.', [('Size', '250 sq. yd.'), ('Plots', '54'), ('Area', '2,250 sq. ft.')], 'images/slide13_image21.webp'),
        ('plot-expansive.html', 'The Expansive Retreat', 'A private retreat with room for a larger family and generous outdoor living.', [('Size', '500 sq. yd.'), ('Plots', '35'), ('Area', '4,500 sq. ft.')], 'images/slide16_image24.webp'),
    ]:
        fh = ''.join(f'<div><small>{k}</small><b>{v}</b></div>' for k, v in facts)
        cards += f'''<article class="plot-card reveal">{pic(img, t + ' concept, Artist’s Impression Only')}
      <div class="body"><span class="eyebrow">{t}</span><p class="muted">{lead}</p><div class="facts">{fh}</div><a class="text-link" href="{href}">View full details <span aria-hidden="true"><svg class="i ar" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 12h14M13 6l6 6-6 6"/></svg></span></a></div></article>'''
    body = head + f'''
<section>
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">Plot options</span><h2>Choose the plot that fits your family</h2>
      <p class="lead">Corner and edge plots vary; each plot’s exact area will be stated in its agreement. Road-facing, park-facing and hill-view plots are planned.</p></div>
    <div class="plots-grid">{cards}</div>
  </div>
</section>
<section class="alt">
  <div class="container two-col">
    <div class="reveal"><span class="eyebrow">Site layout · Phase 1</span><h2>86 Bigha, 89 plots and villas</h2><p class="lead">Presentation layout by the project architect. Conceptual and subject to final planning and approvals.</p></div>
    <figure class="loc-map reveal d1" style="background:#fff"><img loading="lazy" src="images/slide10_image18.webp" alt="Site layout Phase 1, conceptual"><figcaption style="color:var(--muted)">Conceptual site layout, Phase 1. Pricing and availability are communicated separately.</figcaption></figure>
  </div>
</section>
<section id="enquire">
  <div class="container">
    <div class="contact-wrap reveal">
      <div class="contact-side" style="padding:44px 36px"><h3 style="color:#fff">Book a site visit</h3><p class="lead">See the plot sizes and layout on the ground.</p>
        <ul class="info"><li><span class="ic"><svg class="i " viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg></span><div><small>Phone</small><a href="tel:+918796404635">+91 8796404635</a></div></li></ul></div>
      {form('residential-form', 'Plot enquiry', 'Pricing and availability are communicated separately.', topic_default='Site visit', compact=True)}
    </div>
  </div>
</section>'''
    return page('Residential Plots &amp; Villas | AART Valley', 'Residential plots of 250 and 500 sq. yd. at AART Valley, Saharanpur.', body)

def privacy_page():
    body = phero('images/slide11_image20.webp', [('Home', 'index.html'), ('Privacy Policy', None)], 'Privacy Policy', 'Placeholder. The full text is pending from the client and will be published here before launch.') + '''
<section><div class="container" style="max-width:820px">
  <h2>How we use your details</h2>
  <p class="lead">When you send an enquiry, we use your name, phone number, email and message only to respond to that enquiry.</p>
  <h3 style="margin-top:36px">Your choices</h3>
  <p class="lead">You can ask us to stop contacting you or to delete your enquiry at any time by writing to info@aartgroup.in.</p>
  <p class="small" style="margin-top:36px"><em>Final legal text to be provided and approved by AART Buildtech Pvt. Ltd. before publishing.</em></p>
</div></section>'''
    return page('Privacy Policy | AART Valley', 'Privacy notice for enquiries made through the AART Valley website.', body)

PAGES = {
    'index.html': build_index,
    'community.html': build_community,
    'residential.html': residential_page,
    'privacy-policy.html': privacy_page,
}

def amenity_builders():
    return {
        'clubhouse.html': lambda: amenity_page('clubhouse', 'images/slide26_image55.webp', 'Clubhouse &amp; Leisure',
            'A proposed 20,000 sq. ft. clubhouse, planned on its own landscaped island at the entrance circle.',
            [('Area', '20,000 sq. ft.'), ('Status', 'Proposed'), ('Parking', 'Dedicated')],
            ['Swimming pool with sun deck', 'Infinity pool facing the Shivalik Hills', 'Sky bar and lounge', 'Café and restaurant with live kitchen', 'Multipurpose hall', 'Landscaped gardens and dedicated car parking'],
            [26, 6, 8], '<p class="lead">Morning laps, evening get-togethers, and weekends with family and friends. The clubhouse is the heart of the community.</p>', 'Site visit'),
        'wellness.html': lambda: amenity_page('wellness', 'images/slide08_image16.webp', 'Wellness &amp; Fitness',
            'Rejuvenating wellness experiences, set among tranquil green spaces.',
            [('Spa', 'Yes'), ('Gym', 'Fully equipped'), ('Yoga', 'Dedicated spaces')],
            ['Spa and massage facilities', 'Fully equipped gym', 'Salon', 'Yoga and meditation spaces', 'Walking pathways'],
            [8, 9, 7], '<p class="lead">Wellness for the body, serenity for the mind, and spaces for every generation. Everything is designed to keep you active and calm.</p>', 'Site visit'),
        'nature.html': lambda: amenity_page('nature', 'images/slide22_image31.webp', 'Nature &amp; Outdoor Living',
            'Over 11,000 sq. yd. of planned green spaces, with parks, ponds, gardens and paths.',
            [('Green spaces', '11,000+ sq. yd.'), ('Parks', 'Landscaped'), ('Paths', 'Jogger’s track')],
            ['Entry to park and sculpture fountain', 'Kids’ play area and senior citizens’ park', 'Outdoor gym and jogger’s track', 'Ecological pond, rain garden and natural waterfall', 'Fishing deck, bridges and timber gazebo', 'Herbal garden, butterfly park and hedges maze'],
            [22, 24, 25], '<p class="lead">Planned greens, landscaped parks and gardens, and tree-lined roads let you walk, play and breathe in the hills.</p>', 'Site visit'),
        'community-recreation.html': lambda: amenity_page('community-recreation', 'images/slide23_image52.webp', 'Community &amp; Recreation',
            'Indoor games, a library, a senior citizen lounge and a community temple, all close to home.',
            [('Temple site', '258.30 sq. yd.'), ('Indoor games', 'Yes'), ('Library', 'Yes')],
            ['Indoor games', 'Senior citizen lounge', 'Library and reading space', 'Community temple on its own 258.30 sq. yd. site', 'Social gathering spaces'],
            [23, 28, 4], '<p class="lead">Recreation and community spaces bring neighbours together, for children, parents and grandparents alike. The temple is an independent religious site.</p>', 'Site visit'),
    }

def plot_builders():
    return {
        'plot-intimate.html': lambda: plot_page('plot-intimate', 'images/slide13_image21.webp', 'The Intimate Retreat', '250', '9.14 m × 22.86 m (30 ft × 75 ft)', '2,250 sq. ft.', '54',
            'A weekend retreat, a family getaway or a compact second home, set in the Shivalik foothills.', [13, 14, 15],
            ['A weekend retreat, a family getaway or a compact second home.', 'Road-facing, park-facing and hill-view plots are planned.', 'Exact area stated in the agreement for sale and sale deed.'],
            'project-details.html' if False else 'index.html#project-details'),
        'plot-expansive.html': lambda: plot_page('plot-expansive', 'images/slide16_image24.webp', 'The Expansive Retreat', '500', '15.24 m × 27.43 m (50 ft × 90 ft)', '4,500 sq. ft.', '35',
            'A private retreat with room for a larger family and generous outdoor living.', [16, 17, 15],
            ['A private retreat with room for a larger family and generous outdoor living.', 'Corner and edge plots vary; exact area is stated in the agreement.', 'Road-facing, park-facing and hill-view plots are planned.'],
            'index.html#project-details'),
    }

def service_builders():
    return {
        'industrial.html': lambda: services_page('industrial', 'Industrial', 'Planned industrial destinations across Uttar Pradesh and the NCR. Details to be shared once confirmed.',
            'Industrial opportunities will be shared here once the details are confirmed. Contact our team to be notified.', 'images/slide21_image29.webp', 'Investment'),
        'partnerships.html': lambda: services_page('partnerships', 'Partnerships', 'Collaboration opportunities for partners. Details to be shared once confirmed.',
            'Partnership details will be published here once confirmed. Get in touch to discuss how you could work with AART Group.', 'images/slide11_image20.webp', 'Partnership'),
        'investors.html': lambda: services_page('investors', 'Investors', 'Information for investors on AART Valley. Details to be shared once confirmed.',
            'Investor information will be published here once confirmed. Get in touch to discuss your interest in AART Valley.', 'images/slide27_image56.webp', 'Investment'),
    }

if __name__ == '__main__':
    out = {}
    for name, fn in PAGES.items(): out[name] = fn()
    for name, fn in {**amenity_builders(), **plot_builders(), **service_builders()}.items(): out[name] = fn()
    for name, text in out.items():
        open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(text)
    print('built', len(out), 'pages:', ', '.join(sorted(out)))
