# -*- coding: utf-8 -*-
"""Builds the Nexaflow pages (English and Nepali) from one set of templates.
Run from the site folder:  python site-src/build.py
Words live in words.py and industry.json, looks in site.css, behaviour in site.js, the 3D piece in sculpture.js.
sculpture.js bundles three.js; run `npm i` once inside hero-react before changing it."""
import hashlib, io, json, os, re, subprocess, sys
from html import escape as esc
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from words import EN, NE, KEYS, FEATURED, WHATSAPP, PHONE
from icons import ICONS
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'https://nexaflownp.com'
CSP = ("default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
       "img-src 'self' data:; connect-src 'self' https://svjglbxmeodcfiodupvf.supabase.co; base-uri 'none'; form-action 'none'; object-src 'none'")


def read(p): return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
def write(p, s):
    if os.path.dirname(p): os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s); print('wrote', p)
def esbuild(src, out, *more):
    subprocess.run(['node', 'hero-react/node_modules/esbuild/bin/esbuild', src, '--minify', '--legal-comments=none', '--charset=utf8', '--log-level=warning', '--allow-overwrite', '--outfile=' + out, *more],
                   check=True, env=dict(os.environ, NODE_PATH=os.path.abspath('hero-react/node_modules')))


esbuild('site-src/site.css', 'site.css'); esbuild('site-src/site.js', 'site.js')
esbuild('site-src/sculpture.js', 'sculpture.js', '--bundle', '--format=esm')
V = hashlib.sha1(b''.join(open(f, 'rb').read() for f in ('site.css', 'site.js', 'sculpture.js'))).hexdigest()[:8]  # changes only when the files do
LAZY = ' loading="lazy" decoding="async"'

ORG = {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "Nexaflow", "url": BASE + "/", "logo": BASE + "/images/logo-n-mark.webp", "image": BASE + "/images/og-image.jpg",
       "description": EN['home_desc'], "areaServed": "Nepal", "address": {"@type": "PostalAddress", "addressLocality": "Bhaktapur", "addressCountry": "NP"},
       "knowsLanguage": ["en", "ne"], "founder": [{"@type": "Person", "name": "Rejin Karki"}, {"@type": "Person", "name": "Nimesh Pokherel"}]}


# ---------------------------------------------------------------- small parts
def icon(paths, size, width=2, cls=''): return f'<svg{" class=" + chr(34) + cls + chr(34) if cls else ""} width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{width}" aria-hidden="true">{paths}</svg>'
ARROW = '<path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path>'
UP = '<path d="M7 7h10v10"></path><path d="M7 17 17 7"></path>'
PIN = '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"></path><circle cx="12" cy="10" r="3"></circle>'
CHANNEL = dict(whatsapp='<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"></path>',
               phone='<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path>',
               email='<rect width="20" height="16" x="2" y="4" rx="2"></rect><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>')


def url(L, p): return p[1:] if p.startswith('@') else L['root'] + p
def book_url(L, key=None): return L['root'] + ('?service=' + key if key else '') + '#contact'
def cta(L, key=None, text=None): return f'<a href="{book_url(L, key)}" class="btn-primary"><span>{text or L["cta"]}</span>{icon(ARROW, 18)}</a>'
def section(inner, surface=False, id_=''): return f'<section{" id=" + chr(34) + id_ + chr(34) if id_ else ""} class="section{" section--surface" if surface else ""}">\n  <div class="container">{inner}</div>\n</section>'
def head(h, p='', link=''): return f'<div class="section-header"><div><h2 class="section-title">{h}</h2>{"<p class=" + chr(34) + "section-subtitle" + chr(34) + ">" + p + "</p>" if p else ""}</div>{link}</div>'
def more(href, text): return f'<a href="{href}" class="section-link"><span>{text}</span>{icon(ARROW, 17)}</a>'
def metrics(L): return '<div class="metrics-grid">' + ''.join(f'<div class="metric-card"><div class="metric-value">{n}</div><div class="metric-label">{t}</div></div>' for n, t in L['nums']) + '</div>'

def hero(L, h1, line, variant='', side='', key=None, btn=None):
    """One headline, one line, one button. variant: which 3D piece; side: other content for the right half."""
    layer = f'<div class="hero-canvas-layer" data-sculpture="{variant}" data-src="/sculpture.js?v={V}" aria-hidden="true"></div>' if variant else ''
    text = f'<div class="hero-text-block"><h1 class="hero-headline">{h1}</h1><p class="hero-subline">{line}</p>{cta(L, key, btn)}</div>'
    return f'''<section class="hero-section{'' if variant == 'sculpture' else ' hero-section--compact'}">
  {layer}
  <div class="hero-content-layer"><div class="container{' hero-split' if side else ''}">{text}{side}</div></div>
</section>'''

def card(L, k, full=False, h='h3'):
    t, s, gets = L['serv'][k]
    lst = '<ul class="service-deliverables">' + ''.join(f'<li>{esc(g)}</li>' for g in gets) + '</ul>' if full else ''
    wa = f'<a data-whatsapp="{esc(t)}" href="#contact" class="btn-secondary"><span>{L["ch"]["whatsapp"][0]}</span>{icon(UP, 16)}</a>' if WHATSAPP else f'<a href="{book_url(L, k)}" class="btn-secondary"><span>{L["card_book"]}</span>{icon(ARROW, 16)}</a>'
    return f'''<article class="service-card"{f' id="{k}"' if full else ''}>
  <div><div class="service-card-icon" aria-hidden="true">{icon(ICONS[k], 21, 1.75)}</div><{h} class="service-card-title">{t}</{h}><p class="service-card-summary">{esc(s)}</p>{lst}</div>
  <div class="service-card-actions">{wa}<a data-mail="{esc(t)}" href="{book_url(L, k)}" class="card-book-link"><span>{L['card_mail']}</span>{icon(UP, 15)}</a></div>
</article>'''

def plain(items, h='h3'): return '<div class="services-grid">' + ''.join(f'<div class="service-card"><div><{h} class="service-card-title">{t}</{h}><p class="service-card-summary">{d}</p></div></div>' for t, d in items) + '</div>'
def works(L, items, h='h3'):
    return '<div class="listings-grid">' + ''.join(f'<a class="work-card" href="{u}" target="_blank" rel="noopener noreferrer"><span class="work-shot"><img src="/images/project-{k}.webp" alt="{alt}" width="960" height="600"{LAZY}></span><span class="work-text"><{h} class="service-card-title">{t}</{h}><span class="service-card-summary">{d}</span><span class="section-link"><span>{L["visit"]}</span>{icon(UP, 16)}</span></span></a>'
                                                   .replace(f'<{h} ', f'<{h} ') for k, t, d, u, alt in items) + '</div>'
def steps(h, p, items): return section(head(h, p) + '<ol class="steps">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in items) + '</ol>')
def ticks(xs): return '<ul class="service-deliverables">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'

def booking(L):
    f = L['f']
    opts = f'<option data-key="" value="{f["unsure"]}">{f["unsure"]}</option>' + ''.join(f'<option data-key="{k}" value="{L["serv"][k][0]}">{L["serv"][k][0]}</option>' for k in KEYS)
    ch = ''
    for k, on in (('whatsapp', WHATSAPP), ('phone', PHONE), ('email', True)):
        if not on: continue
        t, d = L['ch'][k]
        attr = {'whatsapp': f'data-whatsapp="" data-number="{WHATSAPP}" target="_blank" rel="noopener noreferrer" href="https://wa.me/{WHATSAPP}"', 'phone': f'href="tel:+{PHONE}"', 'email': 'data-mail="" href="#booking"'}[k]
        ch += f'<a {attr} class="channel-card"><span class="channel-card-left"><span class="channel-icon">{icon(CHANNEL[k], 19)}</span><span><span class="channel-title">{t}</span><span class="channel-detail"{" data-email-text" if k == "email" else ""}>{d or ("+" + PHONE if k == "phone" else "Email")}</span></span></span>{icon(UP, 19, 2, "channel-arrow")}</a>'
    return f'''<section id="contact" class="section">
  <div class="container contact-layout">
    <div><h2 class="section-title">{L['form_h']}</h2><p class="section-subtitle">{L['form_p']}</p>
      <div class="location-block"><div class="location-line">{icon(PIN, 17)}<span>{L['place']}</span></div></div>
      <div class="booking-channels">{ch}</div></div>
    <form id="booking" class="contact-panel" novalidate>
      <div class="full"><label for="service">{f['service']}</label><select id="service" name="service">{opts}</select></div>
      <div><label for="person">{f['person']}</label><input id="person" name="person" autocomplete="name" maxlength="120" required aria-describedby="person-err"><p class="err" id="person-err"></p></div>
      <div><label for="reach">{f['reach']}</label><input id="reach" name="reach" autocomplete="email" maxlength="160" required aria-describedby="reach-err"><p class="err" id="reach-err"></p></div>
      <div><label for="day">{f['day']}</label><input id="day" name="day" type="date"></div>
      <div><label for="time">{f['time']}</label><select id="time" name="time">{''.join(f'<option>{t}</option>' for t in f['times'])}</select></div>
      <div class="full"><label for="note">{f['note']}</label><textarea id="note" name="note" rows="3" maxlength="1700"></textarea></div>
      <div class="hp" aria-hidden="true"><label for="website">{f['trap']}</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
      <button class="btn-primary full" type="submit">{f['send']}</button>
      <p class="state full" role="status" aria-live="polite"></p>
    </form>
  </div>
  <script type="application/json" id="booking-text">{json.dumps(L['t'], ensure_ascii=False)}</script>
</section>'''


# ---------------------------------------------------------------- page shell
def brand(L): return f'<a href="{L["root"]}" class="brand-mark"><img src="/images/logo-n-mark.webp" alt="" width="38" height="36"><span>Nexaflow</span></a>'
def bar(L, other_page, path):
    out = ''
    for text, p in L['nav']:
        u = url(L, p); on = u == path
        out += f'<a href="{u}" class="nav-link{" active" if on else ""}"{" aria-current=" + chr(34) + "page" + chr(34) if on else ""}>{text}</a>'
    return f'''<header class="site-header"><div class="container header-inner">
  {brand(L)}
  <nav class="nav-links" id="nav-links" aria-label="{L['nav_label']}">{out}<a href="{other_page}" class="nav-link" hreflang="{L['other_lang']}" lang="{L['other_lang']}">{L['other_label']}</a><a href="{book_url(L)}" class="nav-cta">{L['book']}</a></nav>
  <button type="button" class="mobile-menu-btn" id="mobile-menu-btn" aria-label="{L['menu']}" aria-expanded="false" aria-controls="nav-links">{icon('<line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="18" x2="21" y2="18"></line>', 24)}</button>
</div></header>'''

def foot(L):
    a = lambda items: ''.join(f'<a href="{url(L, p)}">{t}</a>' for t, p in items)
    return f'''<footer class="site-footer"><div class="container footer-inner">
  <p class="footer-meta">{L['foot']}</p>
  <div class="footer-links">{a(L['nav'][1:])}<a href="{book_url(L)}">{L['book']}</a><a href="/privacy/">{L['privacy']}</a></div>
  <div class="footer-links footer-links--for"><span>{L['for_label']}</span>{a(L['for_'])}</div>
</div></footer>'''

def page(L, path, title, desc, main, alt=None, ld=None, robots='index, follow, max-image-preview:large', out=None):
    """alt: path of the same page in the other language, or None when there is none."""
    u = BASE + path
    fam = 'family=Inter:wght@400;500;600&family=Plus+Jakarta+Sans:wght@500;600;700' + ('&family=Noto+Sans+Devanagari:wght@400;500;600;700' if L['lang'] == 'ne' else '')
    langs = ''
    if alt:
        en, ne = (path, alt) if L['lang'] == 'en' else (alt, path)
        langs = ''.join(f'\n<link rel="alternate" hreflang="{h}" href="{BASE}{p}">' for h, p in (('en', en), ('ne', ne), ('x-default', en)))
    data = json.dumps({"@context": "https://schema.org", "@graph": ld or [ORG]}, ensure_ascii=False, separators=(',', ':')).replace('</', '<' + chr(92) + '/')
    write(out or (path.strip('/') + '/index.html').lstrip('/'), f'''<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{u}">{langs}
<meta name="theme-color" content="#FCFCFD">
<meta name="color-scheme" content="light">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nexaflow">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:locale" content="{'en_US' if L['lang'] == 'en' else 'ne_NP'}">
<meta property="og:image" content="{BASE}/images/og-image.jpg?v=4">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Nexaflow. Calm, expert engineering for big decisions.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png" sizes="96x96">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fam}&display=swap">
<link rel="stylesheet" href="/site.css?v={V}">
<script src="/site.js?v={V}" defer></script>
<script type="application/ld+json">{data}</script>
</head>
<body>
<a class="skip" href="#main">{L['skip']}</a>
{bar(L, alt or L['other'], path)}
<main id="main">
{main}
</main>
{foot(L)}
</body>
</html>
''')


# ---------------------------------------------------------------- pages
IND = json.loads(read('site-src/industry.json'))
for L in (EN, NE):
    R, O, lang = L['root'], L['other'], L['lang']
    work_link = more('/portfolio/', L['work_all']) if lang == 'en' else ''

    org = dict(ORG, hasOfferCatalog={"@type": "OfferCatalog", "name": "Services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": L['serv'][k][0], "description": L['serv'][k][1]}} for k in KEYS]})
    page(L, R, L['home_title'], L['home_desc'], '\n'.join([
        hero(L, L['h1'], L['line'], 'sculpture'),
        section(head(L['feat'], L['feat_line'], more(R + 'services/', L['all'])) + '<div class="services-grid">' + ''.join(card(L, k) for k in FEATURED) + '</div>'),
        section(head(L['work'], L['work_line'], work_link) + works(L, L['works']), True, 'work'),
        f'''<section id="about" class="section"><div class="container about-layout"><div><h2 class="section-title">{L['home_about_h']}</h2><p class="section-subtitle">{L['home_about_p']}</p>{more(R + 'about/', L['about_more'])}</div>{metrics(L)}</div></section>''',
        booking(L).replace('class="section"', 'class="section section--surface"', 1)]),
        O, [org, {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Nexaflow", "inLanguage": ["en", "ne"]}])

    items = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": L['serv'][k][0], "description": L['serv'][k][1], "url": f"{BASE}{R}services/#{k}", "provider": {"@id": BASE + "/#org"}, "areaServed": "Nepal"}} for i, k in enumerate(KEYS)]
    flow = '<ol class="flow">' + ''.join(f'<li><b>{"१२३४५"[i] if lang == "ne" else i + 1}</b><span>{x}</span></li>' for i, x in enumerate(L['flow'])) + '</ol>'
    page(L, R + 'services/', L['serv_title'], L['serv_desc'], '\n'.join([
        hero(L, L['serv_h1'], L['serv_line'], 'lattice'),
        section('<div class="listings-grid">' + ''.join(card(L, k, True, 'h2') for k in KEYS) + '</div>'),
        f'<section class="section section--surface"><div class="container about-layout"><div><h2 class="section-title">{L["flow_h"]}</h2><p class="section-subtitle">{L["flow_p"]}</p></div>{flow}</div></section>',
        steps(L['steps_h'], '', L['steps']), booking(L).replace('class="section"', 'class="section section--surface"', 1)]),
        O + 'services/', [ORG, {"@type": "ItemList", "name": "Nexaflow services", "itemListElement": items}])

    page(L, R + 'about/', L['ab_title'], L['ab_desc'], '\n'.join([
        f'<section class="hero-section hero-section--compact"><div class="hero-content-layer"><div class="container about-top"><h1 class="hero-headline">{L["ab_h1"]}</h1><div><p class="hero-subline">{L["ab_line"]}</p>{cta(L)}</div></div></div></section>',
        section(head(L['people_h']) + '<div class="listings-grid">' + ''.join(f'<div class="service-card"><div><h3 class="service-card-title">{n}</h3><p class="service-card-summary">{r}</p></div></div>' for n, r in L['people']) + '</div>' + metrics(L)),
        section('<div class="listings-grid">' + ''.join(f'<div class="service-card"><div><h2 class="service-card-title">{h}</h2>{ticks(xs)}</div></div>' for h, xs in L['vows']) + '</div>', True),
        steps(L['steps_h'], '', L['steps']), booking(L).replace('class="section"', 'class="section section--surface"', 1)]),
        O + 'about/', [ORG])

    for t, p in L['for_']:
        k = p.strip('@/').split('/')[-1]; d = IND[f'{lang}/{k}']; path = p[1:]
        chat = (f'<div class="chat" role="img" aria-label="{d["who"]}"><div class="chat-head"><span class="chat-face">{d["who"][0]}</span><strong>{d["who"]}</strong></div>'
                + ''.join(f'<p class="msg msg--{c}">{m}</p>' for c, m in d['chat']) + f'<small>{d["note"].lstrip("* ")}</small></div>')
        others = ''.join(more(url(L, q), x) for x, q in L['for_'] if q != p)
        page(L, path, d['title'].replace('NEXAFLOW', 'Nexaflow'), d['desc'].replace('NEXAFLOW', 'Nexaflow'), '\n'.join([
            hero(L, d['h1'], d['line'], '', chat, 'ai', d['btn']),
            section(head(d['questions'][0], d['questions'][1]) + plain(d['questions'][2])),
            section(head(d['build'][0], d['build'][1]) + plain(d['build'][2]), True),
            steps(d['how'][0], d['how'][1], d['how'][2]),
            section(head(d['promises'][0], d['promises'][1]) + '<div class="listings-grid">' + plain(d['promises'][2])[len('<div class="services-grid">'):], True),
            section(head(d['faq'][0]) + '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'][1]) + '</div>'),
            section(f'<div class="close"><div><h2 class="section-title">{d["start"][0]}</h2><p class="section-subtitle">{d["start"][1]}</p><p class="also">{others}</p></div>{cta(L, "ai", d["btn"])}</div>', True)]),
            f'{O}for/{k}/', [ORG] + [{a: b for a, b in x.items() if a != '@context'} for x in d['ld']])

w = EN['works']
page(EN, '/portfolio/', 'Work | Websites by Nexaflow, Bhaktapur', 'Two live websites built by Nexaflow: Wave Fitness, a gym in Bhaktapur, and Atomy Essence Nepal, an online store. Open both and see.', '\n'.join([
    hero(EN, 'Live work you can <span class="accent">open today.</span>', 'Two websites, both online now.', 'lattice'),
    section(works(EN, [
        (w[0][0], w[0][1], 'A gym website with coaching, membership plans in rupees, opening hours and a plan cart.', w[0][3], w[0][4]),
        (w[1][0], w[1][1], 'A skin care store in English and Nepali, with a cart and ordering on WhatsApp. It is an independent store; Atomy is a trademark of Atomy Co., Ltd.', w[1][3], w[1][4])], 'h2'))]))

page(EN, '/privacy/', 'Privacy Policy | Nexaflow', 'What the Nexaflow website collects, why, and the choices you have. Short and in plain words.',
     '<section class="section"><div class="container prose"><h1 class="hero-headline">Privacy policy</h1><p class="hero-subline">What we collect, why, and your choices. Last updated 13 December 2026.</p>' + read('site-src/privacy.html').replace('NEXAFLOW', 'Nexaflow') + '</div></section>')

page(EN, '/404.html', 'Page not found | Nexaflow', 'This page could not be found. Return to the home page.',
     '<section class="section"><div class="container"><h1 class="hero-headline">That page does not exist.</h1><p class="hero-subline">The link may be old or mistyped.</p><a class="btn-primary" href="/">Back to the home page</a></div></section>', robots='noindex', out='404.html')

urls = ['/', '/services/', '/portfolio/', '/about/', '/privacy/', '/ne/', '/ne/services/', '/ne/about/'] + [p[1:] for L in (EN, NE) for _, p in L['for_']]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-13</lastmod></url>\n' for u in urls) + '</urlset>\n')
