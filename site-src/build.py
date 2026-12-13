# -*- coding: utf-8 -*-
"""Builds the NEXAFLOW pages (English and Nepali) from one set of templates.
Run from the site folder:  python site-src/build.py
Words live in words.py, looks in site.css, behaviour in site.js. The output is plain static files."""
import hashlib, io, json, os, re, subprocess, sys
from html import escape as esc
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from words import EN, NE, KEYS, FOR_LINES
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'https://nexaflownp.com'
CSP = ("default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; media-src 'self'; "
       "img-src 'self' data:; connect-src 'self' https://svjglbxmeodcfiodupvf.supabase.co; base-uri 'none'; form-action 'none'; object-src 'none'")


def read(p): return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
def write(p, s):
    if os.path.dirname(p): os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s); print('wrote', p)
def minify(src, out):
    subprocess.run(['node', 'hero-react/node_modules/esbuild/bin/esbuild', src, '--minify', '--legal-comments=none', '--charset=utf8', '--log-level=warning', '--allow-overwrite', '--outfile=' + out], check=True)


minify('site-src/site.css', 'site.css'); minify('site-src/site.js', 'site.js')
V = hashlib.sha1(b"".join(open(f, "rb").read() for f in ("site.css", "site.js", "styles.css", "tokens.css", "unslop.css"))).hexdigest()[:8]  # changes only when the files do
IMG = '?v=1'
LAZY = ' loading="lazy" decoding="async"'

ORG = {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "NEXAFLOW", "url": BASE + "/", "logo": BASE + "/images/logo-n-lockup.webp", "image": BASE + "/images/og-image.jpg",
       "description": EN['home_desc'].replace(' Book a free call.', ''), "areaServed": "Nepal", "address": {"@type": "PostalAddress", "addressLocality": "Bhaktapur", "addressCountry": "NP"},
       "knowsLanguage": ["en", "ne"], "founder": [{"@type": "Person", "name": "Rejin Karki"}, {"@type": "Person", "name": "Nimesh Pokherel"}]}


# ---------------------------------------------------------------- shell
def url(L, p): return p[1:] if p.startswith('@') else L['root'] + p
def book_url(L, key=None): return L['root'] + ('?service=' + key if key else '') + '#contact'
def links(L, items, here=''):
    out = ''
    for text, p in items:
        u = url(L, p); cur = ' aria-current="page"' if here and u.endswith(here) else ''
        out += f'<a href="{u}"{cur}>{text}</a>'
    return out

def bar(L, other_page, here=''):
    return f'''<header class="nx-bar">
  <div class="nx-wrap">
    <a class="nx-logo" href="{L['root']}"><img src="/images/logo-n-full.webp?v=blue" alt="NEXAFLOW" width="241" height="40"></a>
    <nav class="nx-links" id="links" aria-label="{L['foot_nav']}">{links(L, L['nav'], here)}<a href="{other_page}" hreflang="{L['other_lang']}" lang="{L['other_lang']}">{L['other_label']}</a></nav>
    <a class="nx-btn nx-btn--bar" href="{book_url(L)}">{L['book_short']}</a>
    <button class="nx-menu" type="button" aria-expanded="false" aria-controls="links">{L['menu']}</button>
  </div>
</header>'''

def foot(L):
    return f'''<footer class="nx-foot">
  <div class="nx-wrap">
    <div class="nx-brand"><a class="nx-logo" href="{L['root']}"><img src="/images/logo-n-full.webp?v=blue" alt="NEXAFLOW" width="241" height="40" loading="lazy"></a><p>{L['foot']}</p></div>
    <nav aria-label="{L['foot_nav']}">{links(L, L['nav'])}<a href="{book_url(L)}">{L['contact']}</a><a href="/privacy/">{L['privacy']}</a></nav>
    <nav aria-label="{L['foot_ai']}">{links(L, L['for_'])}</nav>
    <small>&copy; <span data-year>2026</span> NEXAFLOW</small>
  </div>
</footer>'''

def page(L, path, title, desc, main, alt=None, ld=None, head='', here='', robots='index, follow, max-image-preview:large', out=None):
    """alt: path of the same page in the other language, or None when there is none."""
    u = BASE + path
    fam = 'family=Wix+Madefor+Display:wght@600;700&family=Wix+Madefor+Text:wght@400;500;600' + ('&family=Noto+Sans+Devanagari:wght@400;500;600;700' if L['lang'] == 'ne' else '')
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
<meta name="theme-color" content="#080E19">
<meta name="color-scheme" content="dark">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NEXAFLOW">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:locale" content="{'en_US' if L['lang'] == 'en' else 'ne_NP'}">
<meta property="og:image" content="{BASE}/images/og-image.jpg?v=3">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The NEXAFLOW letter N in ice-blue glass beside the words: Big technology decisions, made simple.">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.png" type="image/png" sizes="96x96">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{fam}&display=swap">
<link rel="stylesheet" href="/site.css?v={V}">{head}
<script src="/site.js?v={V}" defer></script>
<script type="application/ld+json">{data}</script>
</head>
<body class="nx">
<a class="skip" href="#main">{L['skip']}</a>
{bar(L, alt or L['other'], here)}
<main id="main">
{main}
</main>
{foot(L)}
</body>
</html>
''')


# ---------------------------------------------------------------- pieces
def obj(k, lazy=True): return f'<img src="/media/ice/{k}.webp{IMG}" alt="" width="560" height="560"{LAZY if lazy else ""}>'
def ticks(items): return '<ul class="gets">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def top(L, h1, line): return f'<div class="top"><h1>{h1}</h1><p class="lead">{line}</p><a class="nx-btn" href="{book_url(L)}">{L["book"]}</a></div>'
def wrap(x): return f'<div class="nx-wrap">{x}</div>'
def figures(L): return '<dl class="figures">' + ''.join(f'<div><dt>{t}</dt><dd>{n}</dd></div>' for n, t in L['nums']) + '</dl>'
def works(L, items, big=False):
    h = 'h2' if big else 'h3'
    return f'<div class="works{" works--page" if big else ""}">' + ''.join(
        f'<a class="work" href="{u}" target="_blank" rel="noopener"><div class="shot"><img src="/images/project-{k}.webp" alt="{alt}" width="960" height="600"{LAZY}></div><div><{h}>{t}</{h}><p>{d}</p><span class="more">{L["visit"]}</span></div></a>'
        for k, t, d, u, alt in items) + '</div>'
def steps(L): return f'<section class="nx-wrap"><h2>{L["steps_h"]}</h2><ol class="steps">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in L['steps']) + '</ol></section>'

def booking(L):
    f = L['f']
    opts = f'<option data-key="" value="{f["unsure"]}">{f["unsure"]}</option>' + ''.join(f'<option data-key="{k}" value="{L["serv"][k][0]}">{L["serv"][k][0]}</option>' for k in KEYS)
    return f'''<section class="nx-wrap" id="contact" aria-labelledby="book-h"><div class="book">
  <div><h2 id="book-h">{L['form_h']}</h2><p class="lead">{L['form_p']}</p><address><a data-email href="#booking">Email</a><span>{L['place']}</span></address></div>
  <form id="booking" novalidate>
    <div class="full"><label for="service">{f['service']}</label><select id="service" name="service">{opts}</select></div>
    <div><label for="person">{f['person']}</label><input id="person" name="person" autocomplete="name" maxlength="120" required aria-describedby="person-err"><p class="err" id="person-err"></p></div>
    <div><label for="reach">{f['reach']}</label><input id="reach" name="reach" autocomplete="email" maxlength="160" required aria-describedby="reach-err"><p class="err" id="reach-err"></p></div>
    <div><label for="day">{f['day']}</label><input id="day" name="day" type="date"></div>
    <div><label for="time">{f['time']}</label><select id="time" name="time">{''.join(f'<option>{t}</option>' for t in f['times'])}</select></div>
    <div class="full"><label for="note">{f['note']}</label><textarea id="note" name="note" rows="3" maxlength="1700"></textarea></div>
    <div class="hp" aria-hidden="true"><label for="website">{f['trap']}</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
    <button class="nx-btn full" type="submit">{f['send']}</button>
    <p class="state full" role="status" aria-live="polite"></p>
  </form></div>
  <script type="application/json" id="booking-text">{json.dumps(L['t'], ensure_ascii=False)}</script>
</section>'''


# ---------------------------------------------------------------- pages
for L in (EN, NE):
    R, O = L['root'], L['other']

    tiles = ''
    for i, (k, t, d) in enumerate(L['tiles']):
        pic = f'<div class="pair">{obj("shop")}{obj("seen")}</div>' if k == 'shop' else obj(k)
        tiles += f'<a class="tile tile--{"l" if i in (0, 3) else "s"}" href="{R}services/#{k}"><div class="say"><h3>{t}</h3><p>{d}</p></div>{pic}</a>'
    home = f'''<section class="nx-wrap welcome">
  {top(L, L['h1'], L['line'])}
  <video class="ice" src="/media/ice/n.mp4{IMG}" poster="/media/ice/n.webp{IMG}" width="900" height="900" muted loop playsinline preload="metadata" aria-label="{L['ice_alt']}"></video>
</section>
<section class="nx-wrap" aria-labelledby="feat-h"><div class="head"><h2 id="feat-h">{L['feat']}</h2><a class="more" href="{R}services/">{L['all']}</a></div><div class="tiles">{tiles}</div></section>
<section class="nx-wrap" id="work" aria-labelledby="work-h"><div class="head"><h2 id="work-h">{L['work']}</h2></div>{works(L, L['works'])}</section>
<section class="nx-wrap" id="about"><div class="about"><h2>{L['about_h']}</h2><div><p class="lead">{L['about_p']}</p><a class="more" href="{R}about/">{L['about_more']}</a></div></div>{figures(L)}</section>
{booking(L)}'''
    org = dict(ORG, hasOfferCatalog={"@type": "OfferCatalog", "name": "Services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": L['serv'][k][0], "description": L['serv'][k][1]}} for k in KEYS]})
    page(L, R, L['home_title'], L['home_desc'], home, O, [org, {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "NEXAFLOW", "inLanguage": ["en", "ne"]}],
         head=f'\n<link rel="preload" as="image" href="/media/ice/n.webp{IMG}" fetchpriority="high">')

    rows = ''
    for n, k in enumerate(KEYS):
        t, d, gets = L['serv'][k]
        num = lambda i: '१२३४५'[i] if L['lang'] == 'ne' else i + 1
        lst = '<ol class="flow">' + ''.join(f'<li><b>{num(i)}</b><span>{g}</span></li>' for i, g in enumerate(gets)) + '</ol>' if k == 'ai' else ticks(gets)
        rows += f'<li id="{k}">{obj(k, n > 0)}<div class="say"><h2>{t}</h2><p>{d}</p><a class="more" href="{book_url(L, k)}">{L["serv_book"]}</a></div>{lst}</li>'
    items = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": L['serv'][k][0], "description": L['serv'][k][1], "url": f"{BASE}{R}services/#{k}", "provider": {"@id": BASE + "/#org"}, "areaServed": "Nepal"}} for i, k in enumerate(KEYS)]
    page(L, R + 'services/', L['serv_title'], L['serv_desc'], f'''{wrap(top(L, L['serv_h1'], L['serv_line']))}
<section class="nx-wrap"><ul class="list">{rows}</ul></section>
{steps(L)}
<section class="nx-wrap"><div class="close"><h2>{L['close']}</h2><a class="nx-btn" href="{book_url(L)}">{L['book']}</a></div></section>''',
         O + 'services/', [ORG, {"@type": "ItemList", "name": "NEXAFLOW services", "itemListElement": items}], here='services/')

    page(L, R + 'about/', L['ab_title'], L['ab_desc'], f'''<section class="nx-wrap"><div class="about about--top"><h1>{L['about_h']}</h1><div><p class="lead">{L['about_p']}</p><a class="nx-btn" href="{book_url(L)}">{L['book']}</a></div></div></section>
<section class="nx-wrap">{figures(L)}</section>
<section class="nx-wrap"><div class="head"><h2>{L['people_h']}</h2></div><ul class="people">{''.join(f'<li><h3>{n}</h3><p>{r}</p></li>' for n, r in L['people'])}</ul></section>
<section class="nx-wrap vows">{''.join(f'<div><h2>{h}</h2>{ticks(xs)}</div>' for h, xs in L['vows'])}</section>
{steps(L)}''', O + 'about/', [ORG], here='about/')

w = EN['works']
page(EN, '/portfolio/', 'Work | Websites by NEXAFLOW, Bhaktapur', 'Two live websites built by NEXAFLOW: Wave Fitness, a gym in Bhaktapur, and Atomy Essence Nepal, an online store. Open both and see.',
     wrap(top(EN, 'Live work you can open today.', 'Two websites, both online now.')) + '\n<section class="nx-wrap">' + works(EN, [
         (w[0][0], w[0][1], 'A gym website with coaching, membership plans in rupees, opening hours and a plan cart.', w[0][3], w[0][4]),
         (w[1][0], w[1][1], 'A skin care store in English and Nepali, with a cart and ordering on WhatsApp. It is an independent store; Atomy is a trademark of Atomy Co., Ltd.', w[1][3], w[1][4])], True) + '</section>', here='portfolio/')

page(EN, '/privacy/', 'Privacy Policy | NEXAFLOW', 'What the NEXAFLOW website collects, why, and the choices you have. Short and in plain words.',
     wrap('<div class="top"><h1>Privacy policy</h1><p class="lead">What we collect, why, and your choices. Last updated 13 December 2026.</p></div><div class="prose">' + read('site-src/privacy.html') + '</div>'))


page(EN, '/404.html', 'Page not found | NEXAFLOW', 'This page could not be found. Return to the home page.',
     wrap('<div class="top"><h1>That page does not exist.</h1><p class="lead">The link may be old or mistyped.</p><a class="nx-btn" href="/">Back to the home page</a></div>'), robots='noindex', out='404.html')


# ---------------------------------------------------------------- older /for/ pages: same bar, footer and palette, their own content
KINDS = ('bakeries', 'cafes', 'restaurants', 'hotels')
for L in (EN, NE):
    for k in KINDS:
        f = f"{L['root']}for/{k}/index.html".lstrip('/'); s = read(f)
        s = re.sub(r'<header class="(?:nav|nx-bar).*?</header>', lambda m: bar(L, f"{L['other']}for/{k}/"), s, count=1, flags=re.S)
        s = re.sub(r'<footer class="(?:ft|nx-foot).*?</footer>', lambda m: foot(L), s, count=1, flags=re.S)
        s = re.sub(r'<link rel="stylesheet" href="/site\.css[^>]*>\n|<script src="/(?:site|theme)\.js[^>]*></script>\n', '', s)
        s = s.replace('</head>', f'<link rel="stylesheet" href="/site.css?v={V}">\n<script src="/site.js?v={V}" defer></script>\n</head>', 1)
        s = re.sub(r'<html lang="(\w+)"[^>]*>', r'<html lang="\1" data-theme="dark">', s, count=1)
        s = re.sub(r'(<meta name="theme-color" content=")[^"]*', r'\g<1>#080E19', s).replace('content="dark light"', 'content="dark"')
        s = re.sub(r'(<meta http-equiv="Content-Security-Policy" content=")[^"]*', lambda m: m.group(1) + CSP, s)
        # one headline, one line, one button: no breadcrumb trail, second link or small note at the top
        s = re.sub(r'\s*<nav class="crumbs".*?</nav>', '', s, flags=re.S)
        s = re.sub(r'(<div class="hero__actions">\s*<a class="btn"[^>]*>[^<]*</a>)\s*<a class="link"[^>]*>[^<]*</a>', r'\1', s, count=1)
        s = re.sub(r'(</h1>\s*<p class="lead">).*?</p>', lambda m: m.group(1) + FOR_LINES[L['lang']][k] + '</p>', s, count=1, flags=re.S)
        s = re.sub(r'(<a class="btn"[^>]*href=")[^"]*#contact"', lambda m: m.group(1) + book_url(L, 'ai') + '"', s)  # the form opens with AI automation chosen
        s = re.sub(r'\s*<p class="note portfolio__honest">.*?</p>', '', s, flags=re.S)
        s = re.sub(r'<link[^>]*Bricolage[^>]*>\n?', '', s).replace('Display:wght@400;500;600&', 'Display:wght@500;600;700&')
        s = re.sub(r'((?:styles|footer|unslop)\.css\?v=)\w+', r'\g<1>' + V, s)
        write(f, s)

urls = ['/', '/services/', '/portfolio/', '/about/', '/privacy/', '/ne/', '/ne/services/', '/ne/about/'] + [f'{r}for/{k}/' for r in ('/', '/ne/') for k in KINDS]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-13</lastmod></url>\n' for u in urls) + '</urlset>\n')
