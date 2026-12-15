# -*- coding: utf-8 -*-
"""Builds the Nexaflow pages (English and Nepali) from one set of templates.
Run from the site folder:  python site-src/build.py
Words live in words.py and industry.json, looks in site.css, behaviour in site.js. The output is plain static files."""
import hashlib, io, json, os, re, subprocess, sys
from html import escape as esc, unescape
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from words import EN, NE, KEYS, FEATURED, WHATSAPP, PHONE
from icons import ICONS
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BASE = 'https://nexaflownp.com'
CSP = ("default-src 'none'; script-src 'self'; style-src 'self' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; "
       "img-src 'self' data:; media-src 'self'; connect-src 'self' https://svjglbxmeodcfiodupvf.supabase.co; base-uri 'none'; form-action 'none'; object-src 'none'")


def read(p): return io.open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
def write(p, s):
    if os.path.dirname(p): os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8', newline='\n').write(s); print('wrote', p)
def minify(src, out):
    subprocess.run(['node', 'hero-react/node_modules/esbuild/bin/esbuild', src, '--minify', '--legal-comments=none', '--charset=utf8', '--log-level=warning', '--allow-overwrite', '--outfile=' + out], check=True)


minify('site-src/site.css', 'site.css'); minify('site-src/site.js', 'site.js')
V = hashlib.sha1(b''.join(open(f, 'rb').read() for f in ('site.css', 'site.js'))).hexdigest()[:8]  # changes only when the files do
LAZY = ' loading="lazy" decoding="async"'

ORG = {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "Nexaflow", "url": BASE + "/", "logo": BASE + "/images/logo-n-mark.webp", "image": BASE + "/images/og-image.jpg",
       "description": EN['home_desc'], "areaServed": "Nepal", "address": {"@type": "PostalAddress", "addressLocality": "Bhaktapur", "addressCountry": "NP"},
       "knowsLanguage": ["en", "ne"], "founder": [{"@type": "Person", "name": "Rejin Karki"}, {"@type": "Person", "name": "Nimesh Pokherel"}]}


# ---------------------------------------------------------------- small parts
UP = '<svg width="10" height="10" viewBox="0 0 11 11" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M1.5 9.5 9 2M3 1.8h6.2V8"/></svg>'
MARK = '<svg width="25" height="22" viewBox="0 0 25 22" fill="currentColor" aria-hidden="true"><path d="M0 22 8.6 1l3 .2 5.2 10.4L23 0h2l-1 8.6-6.6 11.2-3-.6L9.6 8.4Z"/></svg>'
def url(L, p): return p[1:] if p.startswith('@') else L['root'] + p
def book(L, key=None): return L['root'] + ('?service=' + key if key else '') + '#contact'
def btn(href, text, kind=''): return f'<a class="btn{" btn--" + kind if kind else ""}" href="{href}">{text}{UP}</a>'
def go(href, text): return f'<a class="go" href="{href}">{text}{UP}</a>'
def eyebrow(t, n=None, L=EN): return f'<p class="eyebrow">{num(L, n) + " &nbsp;/&nbsp; " if n else ""}{t}</p>'
def num(L, n): return f'{n:02d}' if L['lang'] == 'en' else f'{n:02d}'.translate({48 + i: c for i, c in enumerate('०१२३४५६७८९')})
def section(inner, kind='paper', id_=''): return f'<section class="section {kind}"{f" id={chr(34)}{id_}{chr(34)}" if id_ else ""}>\n<div class="wrap">{inner}</div>\n</section>'
def head(e, h, p='', side=''): return f'<div class="head"><div>{e}<h2>{h}</h2>{f"<p class={chr(34)}text{chr(34)}>{p}</p>" if p else ""}</div>{side}</div>'
def tile(k): return f'<span class="tile"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true">{ICONS[k]}</svg></span>'

def top(e, h1, side, cls=''): return f'<section class="top ink {cls}">\n<div class="wrap"><div>{e}<h1>{h1}</h1></div><div>{side}</div></div>\n</section>'
def cards(items): return '<div class="cards">' + ''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in items) + '</div>'
def works(L, items, h='h3'):
    return '<div class="cards cards--2">' + ''.join(f'<a class="work" href="{u}" target="_blank" rel="noopener"><span class="shot"><img src="/images/project-{k}.webp" alt="{alt}" width="960" height="600"{LAZY}></span><span class="say"><{h}>{t}</{h}><span>{d}</span><span class="go">{L["visit"]}{UP}</span></span></a>' for k, t, d, u, alt in items) + '</div>'
def steps(L, e, h, items, n=None): return section(head(eyebrow(e, n, L), h) + '<ol class="steps">' + ''.join(f'<li><h3>{t}</h3><p>{d}</p></li>' for t, d in items) + '</ol>')
def band(L, key=None, e=None, h=None, p=None, b=None, extra=''):
    return f'<section class="section sand band"><div class="wrap"><div>{eyebrow(e or L["cta_e"])}<h2>{h or L["cta_h"]}</h2><p class="text">{p or L["cta_p"]}</p>{extra}</div>{btn(book(L, key), b or L["cta_b"], "ink")}</div></section>'

def contact(L, n):
    f = L['f']
    opts = f'<option data-key="" value="{f["unsure"]}">{f["unsure"]}</option>' + ''.join(f'<option data-key="{k}" value="{L["serv"][k][0]}">{L["serv"][k][0]}</option>' for k in KEYS)
    more = (f'<a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">WhatsApp</a>' if WHATSAPP else '') + (f'<a href="tel:+{PHONE}">+{PHONE}</a>' if PHONE else '')
    return f'''<section class="section ink" id="contact" aria-labelledby="talk-h"><div class="wrap two talk">
<div>{eyebrow(L['form_e'], n, L)}<h2 id="talk-h">{L['form_h']}</h2><p class="text">{L['form_p']}</p><address><a data-mail="" href="#booking">Email</a>{more}<span class="eyebrow">{L['place']}</span></address></div>
<form id="booking" novalidate>
  <div><label for="person">{f['person']}</label><input id="person" name="person" placeholder="{f['person_ph']}" autocomplete="name" maxlength="120" required aria-describedby="person-err"><p class="err" id="person-err"></p></div>
  <div><label for="reach">{f['reach']}</label><input id="reach" name="reach" placeholder="{f['reach_ph']}" autocomplete="email" maxlength="160" required aria-describedby="reach-err"><p class="err" id="reach-err"></p></div>
  <div><label for="service">{f['service']}</label><select id="service" name="service">{opts}</select></div>
  <div><label for="day">{f['day']}</label><input id="day" name="day" type="date"></div>
  <div class="full"><label for="note">{f['note']}</label><textarea id="note" name="note" placeholder="{f['note_ph']}" rows="3" maxlength="1700"></textarea></div>
  <div class="hp" aria-hidden="true"><label for="website">{f['trap']}</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>
  <button class="btn" type="submit"><span>{f['send']}</span>{UP}</button>
  <p class="state full" role="status" aria-live="polite"></p>
</form></div>
<script type="application/json" id="booking-text">{json.dumps(L['t'], ensure_ascii=False)}</script>
</section>'''


# ---------------------------------------------------------------- page shell
def bar(L, other_page, path):
    out = ''.join(f'<a href="{url(L, p)}"{" aria-current=" + chr(34) + "page" + chr(34) if url(L, p) == path else ""}>{t}</a>' for t, p in L['nav'])
    tongue = f'<a class="tongue" href="{other_page}" hreflang="{L["other_lang"]}" lang="{L["other_lang"]}">{L["other_label"]}</a>'
    return f'''<header class="bar ink"><div class="wrap">
<a class="logo" href="{L['root']}" aria-label="Nexaflow">{MARK}nexaflow</a>
<nav class="links" id="links" aria-label="{L['nav_label']}">{out}{tongue}</nav>
<div class="side">{tongue}{btn(book(L), L['talk'], 'line')}<button class="burger" type="button" aria-expanded="false" aria-controls="links">{L['menu']}</button></div>
</div></header>'''

def foot(L):
    a = lambda items: ''.join(f'<a href="{url(L, p)}">{t}</a>' for t, p in items)
    return f'''<footer class="foot ink"><div class="wrap">
<a class="logo" href="{L['root']}">nexaflow</a><p>{L['foot']}</p>
<nav aria-label="{L['nav_label']}">{a(L['nav'])}<a href="{book(L)}">{L['contact']}</a></nav>
<nav class="more" aria-label="{L['for_label']}"><span>{L['for_label']}</span>{a(L['for_'])}<a href="/privacy/">{L['privacy']}</a></nav>
</div></footer>'''

def page(L, path, title, desc, main, alt=None, ld=None, robots='index, follow, max-image-preview:large', out=None):
    """alt: path of the same page in the other language, or None when there is none."""
    u = BASE + path
    fam = 'family=Inter:wght@400;500;600&family=Playfair+Display:ital,wght@1,400' + ('&family=Noto+Sans+Devanagari:wght@400;500;600&family=Noto+Serif+Devanagari:wght@400' if L['lang'] == 'ne' else '')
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
<meta name="theme-color" content="#161615">
<meta name="color-scheme" content="light">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nexaflow">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{u}">
<meta property="og:locale" content="{'en_US' if L['lang'] == 'en' else 'ne_NP'}">
<meta property="og:image" content="{BASE}/images/og-image.jpg?v=6">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Nexaflow. Make what’s next flow.">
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

    # sharp pictures: the -2x files have twice the pixels, the browser takes them on sharp screens; sizes says how wide each is drawn
    SZ = dict(laptop='(min-width: 941px) min(675px, 49vw), min(90vw, 470px)', phone='(min-width: 941px) min(283px, 20vw), min(37vw, 197px)', wave='(min-width: 941px) min(470px, 34vw), min(63vw, 330px)')
    SZ.update(atomy=SZ['wave'], end=SZ['wave'])
    pic = lambda n, w, h, c='': f'<img{c} src="/media/hero/{n}.webp"' + (f' srcset="/media/hero/{n}.webp {w}w, /media/hero/{n}-2x.webp {w * 2}w" sizes="{SZ[n]}"' if n in SZ else '') + f' width="{w}" height="{h}" alt="" decoding="async" fetchpriority="low">'
    chat = L['chat']
    show = f'''<div class="show" data-show aria-hidden="true"><div class="show__stage">
<div class="lap"><div class="lap__lid">{pic('lid', 9720, 456)}</div>{pic('laptop', 900, 760, ' class="lap__open"')}<div class="lap__screen">{pic('end', 800, 500, ' class="clip"')}<div class="sites">{pic('wave', 640, 780, ' class="site-a"')}{pic('atomy', 640, 1020, ' class="site-b"')}</div></div></div>
<div class="tel">{pic('phone', 460, 860)}<div class="tel__screen"><p class="tel__top"><b>{chat[0]}</b><span>{chat[1]}</span></p>{''.join(f'<p class="say say--{i + 1}">{t}</p>' for i, t in enumerate(chat[2:]))}</div></div>
{pic('bubble', 420, 420, ' class="pop pop--ask"')}{pic('badge', 360, 360, ' class="pop pop--done"')}
</div></div>'''
    intro = f'''<div class="intro" data-intro><div class="intro__dark"></div><div class="intro__box" aria-hidden="true"><video muted playsinline disablepictureinpicture preload="none" tabindex="-1"></video></div></div>'''
    hero = f'''{intro}<section class="hero ink">
<div class="field" data-field aria-hidden="true" lang="en"></div>
{show}
<div class="wrap"><div>{eyebrow(L['eyebrow'])}<h1>{L['h1']}</h1><p class="text">{L['line']}</p><div class="btns">{btn(R + 'services/', L['explore'])}{btn(book(L), L['talk_us'], 'line')}</div></div>
<p class="stamp" aria-hidden="true" lang="en"><span>{L['art'][2]}</span><span>{L['art'][3]}</span></p></div>
<button class="hold" type="button" data-hold aria-label="{L['pause']}" data-play="{L['play']}" data-pause="{L['pause']}" hidden><svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true"><path class="hold__pause" d="M5 3v10M11 3v10"/><path class="hold__play" d="M5 3l8 5-8 5z"/></svg></button>
</section>'''
    feat = '<div class="cards">' + ''.join(f'<a class="card" href="{R}services/#{k}">{tile(k)}<span class="no">{num(L, i + 1)}</span><h3>{L["serv"][k][0]}</h3><p>{L["serv"][k][1]}</p></a>' for i, k in enumerate(FEATURED)) + '</div>'
    about = f'''<div class="two"><div>{eyebrow(L['about_e'], 3, L)}<h2>{L['about_h']}</h2><p class="text">{L['about_p']}</p>{go(R + 'about/', L['about_more'])}</div>
<div class="nums">{''.join(f'<div><b>{n}</b><p><strong>{t}</strong><span>{d}</span></p></div>' for n, t, d in L['nums'])}</div></div>'''
    org = dict(ORG, hasOfferCatalog={"@type": "OfferCatalog", "name": "Services", "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": L['serv'][k][0], "description": L['serv'][k][1]}} for k in KEYS]})
    page(L, R, L['home_title'], L['home_desc'], '\n'.join([
        hero,
        section(head(eyebrow(L['feat_e'], 1, L), L['feat'], '', btn(R + 'services/', L['all'], 'line')) + feat),
        section(head(eyebrow(L['work_e'], 2, L), L['work'], '', btn('/portfolio/', L['work_all'], 'line') if lang == 'en' else '') + works(L, L['works']), 'paper', 'work'),
        section(about, 'sand', 'about'), contact(L, 4)]),
        O, [org, {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "Nexaflow", "inLanguage": ["en", "ne"]}])

    rows = ''.join(f'<li class="row" id="{k}"><span class="no">{num(L, i + 1)}</span><div class="name">{tile(k)}<h2>{L["serv"][k][0]}</h2></div><div class="scope"><p>{L["serv"][k][1]}</p><small>{" &nbsp;/&nbsp; ".join(L["serv"][k][2])}</small></div><a class="go" href="{book(L, k)}" aria-label="{L["ask"]}: {L["serv"][k][0]}">{L["ask"]}{UP}</a></li>' for i, k in enumerate(KEYS))
    items = [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": L['serv'][k][0], "description": L['serv'][k][1], "url": f"{BASE}{R}services/#{k}", "provider": {"@id": BASE + "/#org"}, "areaServed": "Nepal"}} for i, k in enumerate(KEYS)]
    flow = '<ol class="flow">' + ''.join(f'<li><b>{"१२३४५"[i] if lang == "ne" else i + 1}</b><span>{x}</span></li>' for i, x in enumerate(L['flow'])) + '</ol>'
    page(L, R + 'services/', L['serv_title'], L['serv_desc'], '\n'.join([
        top(eyebrow(L['serv_e']), L['serv_h1'], eyebrow(L['serv_e2']) + f'<p class="text">{L["serv_line"]}</p>'),
        f'<section class="paper table"><div class="wrap"><div class="thead eyebrow" aria-hidden="true">{"".join(f"<span>{x}</span>" for x in L["th"])}</div><ul>{rows}</ul></div></section>',
        section(f'<div class="two"><div>{eyebrow(L["flow_e"])}<h2>{L["flow_h"]}</h2><p class="text">{L["flow_p"]}</p></div>{flow}</div>', 'ink'),
        steps(L, L['steps_e'], L['steps_h'], L['steps']), band(L)]),
        O + 'services/', [ORG, {"@type": "ItemList", "name": "Nexaflow services", "itemListElement": items}])

    page(L, R + 'about/', L['ab_title'], L['ab_desc'], '\n'.join([
        top(eyebrow(L['ab_e']), L['ab_h1'], f'<p class="text">{L["ab_line"]}</p>{btn(book(L), L["talk"])}'),
        section(head(eyebrow(L['people_e']), L['people_h']) + '<div class="cards cards--2">' + ''.join(f'<div class="card"><h3>{n}</h3><p>{r}</p></div>' for n, r in L['people']) + '</div>'),
        section('<div class="cards cards--2">' + ''.join(f'<div class="card"><h3>{h}</h3><ul>{"".join(f"<li>{x}</li>" for x in xs)}</ul></div>' for h, xs in L['vows']) + '</div>', 'sand'),
        steps(L, L['steps_e'], L['steps_h'], L['steps']), band(L)]),
        O + 'about/', [ORG])

    for t, p in L['for_']:
        k = p.strip('@/').split('/')[-1]; d = IND[f'{lang}/{k}']; path = p[1:]
        chat = (f'<div class="chat" role="img" aria-label="{d["who"]}"><div class="who"><strong>{d["who"]}</strong><span class="eyebrow">WhatsApp</span></div>' + ''.join(f'<p class="msg msg--{c}">{m}</p>' for c, m in d['chat']) + f'<small>{d["note"].lstrip("* ")}</small></div>')
        top_ = f'<section class="top top--chat ink">\n<div class="wrap"><div>{eyebrow(L["for_label"] + " &nbsp;/&nbsp; " + t)}<h1>{d["h1"]}</h1><p class="text">{d["line"]}</p>{btn(book(L, "ai"), d["btn"])}</div>{chat}</div>\n</section>'
        others = '<div>' + ''.join(go(url(L, q), x) for x, q in L['for_'] if q != p) + '</div>'
        page(L, path, d['title'].replace('NEXAFLOW', 'Nexaflow'), d['desc'].replace('NEXAFLOW', 'Nexaflow'), '\n'.join([
            top_,
            section(f'<div class="head"><div><h2>{d["questions"][0]}</h2><p class="text">{d["questions"][1]}</p></div></div>' + cards(d['questions'][2])),
            section(f'<div class="head"><div><h2>{d["build"][0]}</h2><p class="text">{d["build"][1]}</p></div></div>' + cards(d['build'][2]), 'sand'),
            section(f'<div class="head"><div><h2>{d["how"][0]}</h2><p class="text">{d["how"][1]}</p></div></div><ol class="steps">' + ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in d['how'][2]) + '</ol>'),
            section(f'<div class="head"><h2>{d["promises"][0]}</h2></div>' + cards(d['promises'][2]).replace('class="cards"', 'class="cards cards--2"'), 'sand'),
            section(f'<div class="head"><h2>{d["faq"][0]}</h2></div><div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in d['faq'][1]) + '</div>'),
            band(L, 'ai', L['cta_e'], d['start'][0], d['start'][1], d['btn'], others)]),
            f'{O}for/{k}/', [ORG] + [{a: b for a, b in x.items() if a != '@context'} for x in d['ld']])

w = EN['works']
page(EN, '/portfolio/', 'Work | Websites by Nexaflow, Bhaktapur', 'Two live websites built by Nexaflow: Wave Fitness, a gym in Bhaktapur, and Atomy Essence Nepal, an online store. Open both and see.', '\n'.join([
    top(eyebrow('Live work'), 'Open it <em>today.</em>', f'<p class="text">Two websites we built, both online now.</p>{btn(book(EN), EN["talk"])}'),
    section(works(EN, [
        (w[0][0], w[0][1], 'A gym website with coaching, membership plans in rupees, opening hours and a plan cart.', w[0][3], w[0][4]),
        (w[1][0], w[1][1], 'A skin care store in English and Nepali, with a cart and ordering on WhatsApp. It is an independent store; Atomy is a trademark of Atomy Co., Ltd.', w[1][3], w[1][4])], 'h2')), band(EN)]))

page(EN, '/privacy/', 'Privacy Policy | Nexaflow', 'What the Nexaflow website collects, why, and the choices you have. Short and in plain words.',
     top('', 'Privacy <em>policy.</em>', '<p class="text">What we collect, why, and your choices. Last updated 13 December 2026.</p>') + '\n' + section('<div class="prose">' + read('site-src/privacy.html').replace('NEXAFLOW', 'Nexaflow') + '</div>'))

page(EN, '/404.html', 'Page not found | Nexaflow', 'This page could not be found. Return to the home page.',
     top('', 'That page <em>moved on.</em>', f'<p class="text">The link may be old or mistyped.</p>{btn("/", "Back to the home page")}'), robots='noindex', out='404.html')

urls = ['/', '/services/', '/portfolio/', '/about/', '/privacy/', '/ne/', '/ne/services/', '/ne/about/'] + [p[1:] for L in (EN, NE) for _, p in L['for_']]
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>2026-12-13</lastmod></url>\n' for u in urls) + '</urlset>\n')
