#!/usr/bin/env python3
"""Builds the Kuraoka Clinic renewal site (static HTML) from the data below.
Run after images are in ./img (see fetch_images.sh). Image sizes are read from the files."""
import os, json, html
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "倉岡クリニック"
ORIG = "https://kuraokaclinic.com"
UP = ORIG + "/wp-content/uploads/"

# ---------- images ----------
FALLBACK = {  # w,h of the originals (used only if ./img is missing)
 'logo':(230,100),'favicon':(270,270),'hero-flu':(1920,715),'hero-dock':(1920,715),'hero-family':(1920,715),'hero-tele':(1920,715),
 'dock':(850,567),'hair':(850,567),'spa':(850,567),'pain':(850,567),'uric':(850,567),'pylori':(850,567),'kinen':(850,567),'matsuki-feature':(850,567),
 'staff-atlanta':(600,400),'staff-dallas':(1200,800),'staff-ohio':(1000,667),
 'dr-kuraoka':(808,1000),'dr-rheaume':(808,1000),'pa-moon':(808,1000),'dr-miyazaki':(808,1000),'dr-omonishi':(808,1000),'dr-matsuki':(808,1000),
 'abim-badge':(153,137),'il-naika':(420,329),'il-heart':(400,358),'il-vaccine':(400,388),'il-pain':(400,395),'il-kinen':(250,255),'il-stress':(400,357),
 'il-tele1':(420,300),'il-tele2':(555,198),'tele-how':(1024,355),'pkg-fujinka-atl':(595,156),'pkg-fujinka-ohio':(650,190),'pkg-shonika':(800,331),
 'il-kodomo':(450,402),'report':(850,425),'book-omonishi':(175,257),'report-omonishi':(160,198),'en-counselling':(370,155),'il-fujinka':(450,400),'il-hoken':(450,400)}
MODES = {}; SRC = {}
WPMODE = os.environ.get('WP') == '1'
REMOTE = os.environ.get('REMOTE') == '1' or WPMODE   # preview build: load images straight from kuraokaclinic.com
OUT = Path(os.environ.get('OUT', ROOT))
for line in (ROOT/'images.txt').read_text(encoding='utf-8').splitlines():
    if line and not line.startswith('#'):
        n, p, mw, m = line.split('|'); MODES[n] = m; SRC[n] = p

def ifile(n):
    if n in ('il-fujinka', 'il-hoken'):
        import base64
        return 'data:image/svg+xml;base64,' + base64.b64encode((ROOT/'assets'/f'{n}.svg').read_bytes()).decode()
    if WPMODE: return '/wp-content/uploads/' + SRC[n]
    if REMOTE: return 'https://kuraokaclinic.com/wp-content/uploads/' + SRC[n]
    return f"img/{n}.png" if MODES.get(n) == 'keep' else f"img/{n}.webp"
def isize(n):
    f = ROOT/ifile(n)
    if not REMOTE and f.exists():
        try:
            from PIL import Image
            with Image.open(f) as im: return im.size
        except Exception: pass
    return FALLBACK[n]
def img(n, alt, cls='', lazy=True, pre=''):
    w, h = isize(n)
    return (f'<img src="{pre}{ifile(n)}" alt="{html.escape(alt)}" width="{w}" height="{h}"'
            f'{" loading=\"lazy\"" if lazy else " fetchpriority=\"high\""} decoding="async"{f" class={cls}" if cls else ""}>')

E = html.escape
import hashlib
VER = hashlib.md5(b''.join((ROOT/'assets'/f).read_bytes() for f in ('style.css','app.js'))).hexdigest()[:8]

LANG = ['ja']
def GO(): return 'More information' if LANG[0] == 'en' else '詳しく見る'
def CREDIT(url):
    return (f'<span class="credit">Website designed by <a href="{url}" target="_blank" rel="noopener">'
            f'<span class="nobr">Silver Fox Production ATL, Inc.</span></a></span>')
STATE_D = {"ga": "M8.7,2.4 L52.4,2.0 L48.7,6.3 L58.6,11.9 L67.9,27.7 L75.4,38.0 L83.5,52.5 L91.3,63.4 L87.0,70.1 L81.2,90.8 L76.6,90.8 L71.1,98.0 L68.1,93.7 L21.8,90.8 L19.3,84.8 L17.4,79.0 L18.5,64.1 L21.3,58.7 L16.2,46.5Z", "tx": "M28.3,4.7 L50.6,4.7 L50.6,21.2 L56.5,24.1 L64.5,24.8 L73.2,26.3 L81.7,26.9 L91.0,29.0 L94.3,29.8 L94.3,43.0 L98.0,49.9 L96.5,59.4 L95.7,62.6 L89.6,64.3 L83.6,69.7 L76.6,74.0 L69.9,82.2 L69.6,90.6 L71.5,94.4 L68.7,95.3 L63.5,93.4 L57.2,90.3 L54.1,81.2 L49.8,76.0 L43.6,65.2 L38.4,61.8 L32.4,62.0 L27.8,68.7 L21.7,66.2 L17.9,63.6 L16.1,58.9 L13.7,54.2 L5.6,48.0 L2.7,44.8 L2.0,43.0 L28.2,42.9Z", "oh": "M5.4,9.6 L33.8,8.8 L41.7,12.5 L49.6,16.3 L70.1,15.0 L79.6,8.2 L94.6,2.0 L94.6,38.2 L91.4,39.9 L92.9,47.4 L87.9,63.7 L79.6,72.3 L70.5,75.3 L68.0,80.4 L63.1,83.1 L59.3,93.7 L51.5,98.0 L46.9,94.2 L37.2,92.6 L29.1,92.9 L21.4,88.8 L15.8,82.0 L5.4,79.6Z"}
def state_svg(k, label=''):
    return (f'<svg class="st" viewBox="0 0 100 100" role="img" aria-label="{E(label)}"><path d="{STATE_D[k]}"/></svg>')

# ---------- clinics ----------
CLINICS = [
 dict(id='atlanta', name='アトランタ医院', en='Atlanta', tel='770-980-0000', fax='770.217.4164', mail='info@kuraokaclinic.com',
      addr='1640 Powers Ferry Road SE • Bldg. 30, Suite 100<br>Marietta, GA 30067', street='1640 Powers Ferry Road SE, Bldg. 30, Suite 100', city='Marietta', region='GA', zip='30067',
      hours=[('月曜日','08:30 - 16:30'),('火曜日','08:30 - 16:30'),('水曜日','休診'),('木曜日','08:30 - 16:30'),('金曜日','08:30 - 16:30'),('土曜日','08:30 - 12:00'),('日曜日','休診')],
      short='月・火・木・金 8:30–16:30／土 8:30–12:00', fb='https://www.facebook.com/KuraokaClinic', img='staff-atlanta', st='ga', state_en='Georgia',
      map='kuraoka%20clinic%20atlanta', note='', state='ジョージア州'),
 dict(id='dallas', name='ダラス医院', en='Dallas', tel='972-306-0808', fax='678.890.8291', mail='dallas@kuraokaclinic.com',
      addr='3012 E. Hebron Pkwy. • Suite 104<br>Carrollton, TX 75010', street='3012 E. Hebron Pkwy., Suite 104', city='Carrollton', region='TX', zip='75010',
      hours=[('月曜日','09:00 - 17:00'),('火曜日','09:00 - 17:00'),('水曜日','09:00 - 17:00'),('木曜日','09:00 - 17:00'),('金曜日','09:00 - 17:00'),('土曜日','休診'),('日曜日','休診')],
      short='月〜金 9:00–17:00', fb='https://www.facebook.com/profile.php?id=100063895420030', img='staff-dallas', st='tx', state_en='Texas',
      map='kuraoka%20clinic%20dallas', note='', state='テキサス州'),
 dict(id='ohio', name='オハイオ医院', en='Ohio', tel='614-766-5500', fax='614-489-6391', mail='ohio@kuraokaclinic.com',
      addr='1151 Bethel Road • Suite 101<br>Columbus, OH 43220', street='1151 Bethel Road, Suite 101', city='Columbus', region='OH', zip='43220',
      hours=[('月曜日','08:30 - 16:30'),('火曜日','08:30 - 16:30'),('水曜日','08:30 - 16:30'),('木曜日','休診'),('金曜日','08:30 - 16:30'),('土曜日','08:30 - 12:00'),('日曜日','休診')],
      short='月・火・水・金 8:30–16:30／土 8:30–12:00', fb='https://www.facebook.com/profile.php?id=100065647113148', img='staff-ohio', st='oh', state_en='Ohio',
      map='kuraoka%20clinic%20ohio', note='上記新住所で診療を行なっております。＊道路側にある正面玄関右側のドアから入り、エレベーターで１階に降りて、右に進んでください。', state='オハイオ州'),
]
HOLIDAY = 'アメリカの主な祝日は休診になります。'
def telhref(t): return 'tel:+1' + t.replace('-', '').replace('.', '')

FORMS = {
 'atlanta': [('患者様登録用紙','初診の方、個人情報に変更がある方のみ','2026/08/Registration-Form-ATL-Rev08-25-26.pdf'),('問診票','','2024/08/All-monshinhyo-202408.pdf'),('人間ドック申し込み用紙','','2026/07/Kuraoka_Atlanta-Ningendoc_From-202607.pdf')],
 'dallas': [('患者様登録用紙','初診の方、個人情報に変更がある方のみ','2026/08/Registration-Form-Dallas-Rev08-25-26.pdf'),('問診票','','2024/08/All-monshinhyo-202408.pdf'),('人間ドック申し込み用紙','','2026/04/Dallas-ningendoc-info-application-form-v202601.pdf')],
 'ohio': [('患者様登録用紙','初診の方、個人情報に変更がある方のみ','2026/10/Registration-Form-Ohio-Rev10-21-26.pdf'),('問診票','','2024/08/All-monshinhyo-202408.pdf'),('人間ドック申し込み用紙','','2026/02/PHY_APPLICATION_FORM_OHIO-fillable-v20250813.pdf')],
}
DOCK_PDF = {k: v[2][2] for k, v in FORMS.items()}
SPA = 'https://advancedmdaesthetics.com/'
EN = '/home-en/' if os.environ.get('WP') == '1' else ORIG + '/home-en/'

# ---------- icons ----------
def ic(p): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
I = {
 'steth': ic('<path d="M6 3v5a4 4 0 0 0 8 0V3"/><path d="M10 12v3a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>'),
 'dock': ic('<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V3h6v1"/><path d="M8.5 12.5l2.2 2.2 4.8-4.8"/>'),
 'fem': ic('<circle cx="12" cy="9" r="5"/><path d="M12 14v7M9 18h6"/>'),
 'kid': ic('<circle cx="12" cy="12" r="8"/><path d="M9 10h.01M15 10h.01"/><path d="M9.5 14.5a3.5 3.5 0 0 0 5 0"/><path d="M12 4c-1.5 1-1.5 2.5 0 3"/>'),
 'vac': ic('<path d="M17 3l4 4M19 5l-9.5 9.5M14 4l6 6M7 12l5 5M4.5 19.5L8 16"/><path d="M8.5 13.5l2 2"/>'),
 'pain': ic('<path d="M12 3v18"/><path d="M8 5h8M7.5 9h9M8 13h8M8.5 17h7"/>'),
 'nosmoke': ic('<rect x="3" y="13" width="14" height="4" rx="1"/><path d="M20 13v4M17 8c0-2 3-2 3-4M3 3l18 18"/>'),
 'chat': ic('<path d="M4 5h11a2 2 0 0 1 2 2v6a2 2 0 0 1-2 2H9l-4 3v-3H4a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2z"/><path d="M19 9h1a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1v2l-3-2h-3"/>'),
 'video': ic('<rect x="2" y="6" width="14" height="12" rx="2"/><path d="M16 10l6-3v10l-6-3"/>'),
 'mind': ic('<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.5-7 10-7 10z"/>'),
 'spark': ic('<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z"/>'),
 'shield': ic('<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M9 12l2 2 4-4"/>'),
 'doc': ic('<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M8 13h8M8 17h5"/>'),
}
PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>'
EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'

def ext(href, text, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a href="{href}" target="_blank" rel="noopener"{c}>{text}</a>'

# ---------- card helpers ----------
def det_attrs(im=None, fig='', href=None, label=None, alt=None):
    a = ''
    if im:
        w, h = isize(im); a += f' data-img="{ifile(im)}" data-w="{w}" data-h="{h}"'
        if fig: a += f' data-fig="{fig}"'
        if alt: a += f' data-alt="{E(alt)}"'
    if href: a += f' data-href="{href}"'
    if label: a += f' data-label="{E(label)}"'
    return a

def card_sm(group, icon, title, ds, detail, href=None, im=None, label=None):
    return (f'<article class="card sm rv" data-group="{group}" tabindex="0" role="button" aria-haspopup="dialog">'
            f'<span class="ic">{I[icon]}</span><h3>{title}</h3><p class="ds">{ds}</p>'
            f'<div class="det"{det_attrs(im, "fit" if im and im.startswith("il-") else "", href, label)}>{detail}</div></article>')

def card_ph(group, im, title, ds, detail, ey='', href=None, label=None, portrait=False, alt=None, fig='', badge='', contain=False, glass=True):
    eyh = f'<p class="ey">{ey}</p>' if ey else ''
    if portrait or not glass:  # photo + text below (C02)
        media = f'<div class="ci{" portrait" if portrait else ""}{" fit" if contain else ""}">{img(im, alt or title)}</div>'
        body = f'<div class="cb">{eyh}<h3>{title}</h3><p class="ds">{ds}</p><span class="go">{GO()}</span></div>'
    else:
        media = (f'<div class="ci{" fit" if contain else ""}">{img(im, alt or title)}'
                 f'<div class="glass">{badge}<div class="gt">{eyh}<h3>{title}</h3></div></div></div>')
        body = f'<div class="cb"><p class="ds">{ds}</p><span class="go">{GO()}</span></div>'
    cls = 'card rv' if (portrait or not glass) else 'card ph-card rv'
    return (f'<article class="{cls}" data-group="{group}" tabindex="0" role="button" aria-haspopup="dialog">{media}{body}'
            f'<div class="det"{det_attrs(im, fig or ("portrait" if portrait else "fit" if contain else ""), href, label, alt)}>{detail}</div></article>')

def card_tx(group, num, title, ds, detail, href=None, label=None):
    return (f'<article class="card tx rv" data-group="{group}" tabindex="0" role="button" aria-haspopup="dialog">'
            f'<div class="cb"><p class="ey">{num}</p><h3>{title}</h3><p class="ds">{ds}</p><span class="go">{GO()}</span></div>'
            f'<div class="det"{det_attrs(None, "", href, label)}>{detail}</div></article>')

def hours_table(c):
    return '<table class="hours"><tbody>' + ''.join(
        f'<tr{" class=off" if v=="休診" else ""}><td>{d}</td><td>{"休診" if v=="休診" else v}</td></tr>' for d, v in c['hours']) + '</tbody></table>'

def clinic_detail(c, with_map=False):
    s = (f'<p class="stline">{state_svg(c["st"], c["state"])}<span>{c["state"]}（{c["state_en"]}）</span></p><p class="kv">{c["addr"]}</p>'
         f'<p class="kv">電話 <a href="{telhref(c["tel"])}">{c["tel"]}</a>　FAX {c["fax"]}<br>Email <a href="mailto:{c["mail"]}">{c["mail"]}</a></p>'
         f'<h3 style="font-size:15px;margin:14px 0 0">診察時間</h3>{hours_table(c)}<p class="kv" style="margin-top:8px">{HOLIDAY}</p>')
    if c['note']: s += f'<p class="kv">{c["note"]}</p>'
    if c['id'] == 'ohio': s += '<p class="kv">オハイオ医院ではスタッフ募集中です。（<a href="careers.html">詳細はこちら</a>）</p>'
    s += (f'<p class="kv" style="margin-top:12px">{ext("https://www.google.com/maps/search/?api=1&query=" + c["map"], "Googleマップで開く")}　'
          f'{ext(c["fb"], "Facebook")}</p>')
    return s

def clinic_cards(group='clinic'):
    out = []
    for c in CLINICS:
        out.append(card_ph(group, c['img'], c['name'], f'{c["city"]}, {c["region"]}<br>{c["short"]}', clinic_detail(c),
                           ey=c['state'], href=f'location.html#{c["id"]}', label='ロケーションページへ', alt=f'{c["name"]}のスタッフ', badge=state_svg(c['st'], c['state'])))
    return ''.join(out)

def cta_band():
    tels = ''.join(f'<a href="{telhref(c["tel"])}"><small>{c["name"]}</small>{c["tel"]}</a>' for c in CLINICS)
    return (f'<section class="sec" aria-labelledby="cta-h"><div class="wrap"><div class="band-cta rv">'
            f'<div><h2 id="cta-h">ご予約・お問い合わせ</h2><p>ご予約はお電話で承っております。日本語でお気軽にご相談ください。'
            f'オンライン診療も完全予約制です。</p></div><div class="tels">{tels}</div></div></div></section>')


# ---------- WordPress export (existing URLs kept) ----------
import re
WP_PATH = {'index':'/','services':'/services/','naika':'/services/naika-shonika/','ningendoc':'/services/ningendoc/',
 'fujinka':'/services/ningendoc/ningendoc-fujinka/','shonika':'/services/ningendoc/ningendoc-shonika/','yobosesshu':'/services/yobosesshu/',
 'pain':'/services/pain-clinic/','kinen':'/services/kinen-gairai/','counselling':'/services/counselling/',
 'stress':'/services/counselling/counselling-stress/','psychologist':'/services/counselling/counselling-psychologist/',
 'report':'/ningendoc-recommended-hirosato/','telemedicine':'/services/tele-medicine/','forms':'/services/forms/',
 'hoken':'/hoken/','location':'/location/','staff':'/staff/','careers':'/careers/','en':'/home-en/'}
WP_PAGES = {}
WP_LANG = {}
def wplinks(h):
    return re.sub(r'(["\'])([a-z]+)\.html(#[\w-]+)?\1', lambda m: m.group(1) + WP_PATH[m.group(2)] + (m.group(3) or '') + m.group(1), h)

INTRO = lambda: (f'<div class="intro" id="intro" aria-hidden="true"><img src="{ifile("logo")}" alt="" width="230" height="100"></div>'
    "<script>try{if(sessionStorage.getItem('krIntro'))document.getElementById('intro').remove();else sessionStorage.setItem('krIntro','1')}catch(e){}</script>")

# ---------- layout ----------
NAV = [('services.html','診療科目','services'),('ningendoc.html','人間ドック','ningendoc'),('telemedicine.html','オンライン診療','telemedicine'),
       ('hoken.html','保険','hoken'),('staff.html','当院について','staff'),('location.html','ロケーション','location'),('forms.html','各種書類','forms')]

def callpop():
    rows = ''.join(f'<div class="cp-row"><b>{c["name"]}</b><small>{c["short"]}</small><a class="tel" href="{telhref(c["tel"])}">{PHONE}{c["tel"]}</a></div>' for c in CLINICS)
    return (f'<div class="callpop" id="callpop" role="dialog" aria-label="ご予約・お問い合わせ"><h3>お電話でご予約ください</h3>{rows}'
            f'<p class="cp-note">{HOLIDAY}<br>メール：<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>（アトランタ）／'
            f'<a href="mailto:dallas@kuraokaclinic.com">dallas@</a>／<a href="mailto:ohio@kuraokaclinic.com">ohio@</a><br>'
            f'<a href="telemedicine.html">オンライン診療について</a>・<a href="forms.html">各種書類</a></p></div>')

def header(cur):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV)
    nav += '<a class="lang" href="en.html" lang="en">English</a>'
    sheet = ''.join(f'<a class="m" href="{h}">{t}</a>' for h, t, k in NAV)
    sheet += ('<h4>そのほか</h4>' + f'<a class="m" href="careers.html">求人情報</a>' + ext(SPA, 'メディカルスパ（美容診療）↗', 'm') + '<a class="m" href="en.html" lang="en">English</a>')
    return (f'<header class="hd"><div class="hd-in"><a class="logo" href="index.html" aria-label="{SITE} トップページ">{img("logo", "Kuraoka Clinic 倉岡クリニック", lazy=False)}</a>'
            f'<nav class="nav" aria-label="メインメニュー">{nav}</nav>'
            f'<button class="cta" type="button" data-call aria-expanded="false" aria-controls="callpop">{PHONE}<span>予約・お問い合わせ</span></button>'
            f'<button class="menu-btn" type="button" aria-label="メニュー" aria-expanded="false" aria-controls="sheet">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            f'</div></header><nav class="sheet" id="sheet" aria-label="モバイルメニュー">{sheet}</nav>{callpop()}')

def footer():
    cl = ''.join(f'<div><h4>{c["name"]}</h4><ul><li><a href="{telhref(c["tel"])}">{c["tel"]}</a></li><li><a href="mailto:{c["mail"]}">{c["mail"]}</a></li>'
                 f'<li>{ext(c["fb"], "Facebook")}</li></ul></div>' for c in CLINICS)
    svc = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in [('naika.html','一般内科・小児科'),('ningendoc.html','人間ドック（成人）'),('fujinka.html','婦人科検診'),
        ('shonika.html','小児科検診'),('yobosesshu.html','予防接種'),('pain.html','ペイン・クリニック'),('kinen.html','禁煙外来'),('counselling.html','カウンセリング'),('telemedicine.html','オンライン診療')])
    return (f'<footer class="ft"><div class="ft-grid"><div class="fl">{img("logo", "Kuraoka Clinic")}'
            f'<p>倉岡クリニックは、ジョージア州とテキサス州、オハイオ州やその近隣州にお住まいの日本人の方々に、一般内科と小児科の診察と治療、人間ドックや各種検診、ペインクリニック、禁煙外来などを提供しております。日本人医師とスタッフが、日本語で丁寧にご説明しますので、安心です。</p>'
            f'<p>日本の旅行者保険をお持ちの方は、キャッシュレスでご利用いただけます。オンラインで行う便利な遠隔診療もおこなっております。</p></div>'
            f'{cl}<div><h4>診療科目</h4><ul>{svc}</ul></div></div>'
            f'<div class="ft-grid" style="margin-top:24px"><div class="fl"></div><div><h4>当医院について</h4><ul><li><a href="staff.html">医師・スタッフ</a></li><li><a href="hoken.html">保険の取り扱いについて</a></li><li><a href="location.html">ロケーション</a></li><li><a href="careers.html">求人情報</a></li></ul></div>'
            f'<div><h4>各種書類</h4><ul><li><a href="forms.html">各種書類のダウンロード</a></li></ul></div>'
            f'<div><h4>メディカルスパ</h4><ul><li>{ext(SPA, "AdvancedMD Aesthetics of Atlanta")}</li></ul></div>'
            f'<div><h4>Language</h4><ul><li><a href="en.html" lang="en">English</a></li></ul></div></div>'
            f'<div class="cr"><span>Copyright © 2026 Kuraoka Clinic – All Rights Reserved</span>{CREDIT("https://silverfoxpro.com/jap/")}</div></footer>')

def page(slug, title, desc, body, cur='', extra_head=''):
    t = title if LANG[0] == 'en' else f'{title}｜{SITE}' if slug != 'index' else f'{SITE}｜バイリンガルの最先端医療サービス（アトランタ・ダラス・オハイオ）'
    doc = f'''<!DOCTYPE html>
<html lang="{LANG[0]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(t)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{ifile("hero-family")}"><meta name="theme-color" content="#ffffff">
<link rel="icon" href="{ifile("favicon")}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap">
<link rel="stylesheet" href="assets/style.css?v={VER}">
{extra_head}</head>
<body>
{INTRO() if slug in ('index','en') else ''}
<a class="sr" href="#main">{"Skip to content" if LANG[0]=="en" else "本文へスキップ"}</a>
{header_en() if LANG[0]=="en" else header(cur)}
<main id="main">
{body}
</main>
{footer_en() if LANG[0]=="en" else footer()}
<script src="assets/app.js?v={VER}"></script>
</body>
</html>
'''
    if WPMODE:
        en = LANG[0] == 'en'
        b = (INTRO() if slug in ('index', 'en') else '') + f'<a class="sr" href="#main">{"Skip to content" if en else "本文へスキップ"}</a>\n{header_en() if en else header(cur)}\n<main id="main">\n{body}\n</main>\n{footer_en() if en else footer()}'
        if en: WP_LANG[WP_PATH[slug]] = 'en'
        WP_PAGES[WP_PATH[slug]] = wplinks(b)
        return
    (OUT/f'{slug}.html').write_text(doc, encoding='utf-8')

def ph(title, lead='', crumb=True, im=None, alt='', ar=None, cls=''):
    c = f'<p class="crumb"><a href="index.html">ホーム</a> › {title}</p>' if crumb else ''
    pic = ''
    if im:
        w, h = isize(im)
        pic = f'<div class="ph-img" style="--ar:{ar or f"{w}/{h}"}">{img(im, alt or title, lazy=False)}</div>'
    side = bool(im) and isize(im)[0] / isize(im)[1] < 2
    if side:
        return f'<section class="ph side {cls}"><div>{c}<h1>{title}</h1>{f"<p>{lead}</p>" if lead else ""}</div>{pic}</section>'
    return f'<section class="ph {cls}">{c}<h1>{title}</h1>{f"<p>{lead}</p>" if lead else ""}{pic}</section>'

def aside_call(extra=''):
    tels = ''.join(f'<p class="kv"><b>{c["name"]}</b><br><a href="{telhref(c["tel"])}">{c["tel"]}</a>　<a href="mailto:{c["mail"]}">{c["mail"]}</a></p>' for c in CLINICS)
    return f'<aside class="aside"><h3>ご予約・ご相談</h3>{tels}{extra}<button class="btn btn-p" type="button" data-call>{PHONE}電話で予約する</button></aside>'

def pdf_links(kind='dock'):
    lab = {'atlanta':'アトランタ医院で受診の方','dallas':'ダラス医院で受診の方','ohio':'オハイオ医院で受診の方'}
    return '<div class="dl">' + ''.join(
        f'<a href="{UP}{DOCK_PDF[k]}" target="_blank" rel="noopener"><span>{lab[k]}<small>パッケージ詳細・価格・お申込書（PDF）</small></span>{DL}</a>' for k in ['atlanta','dallas','ohio']) + '</div>'

# =====================================================================
# INDEX
# =====================================================================
HERO = [
 ('hero-flu','Flu Shot','インフルエンザ<wbr>ワクチン<wbr>入荷しました','インフルエンザの流行に備えて、早めの接種をお勧めします','<button class="btn btn-w" type="button" data-call>お電話でご予約ください</button>','インフルエンザワクチン入荷しました'),
 ('hero-dock','Annual Checkup','人間ドック','１年に１回人間ドックを受けましょう','<a class="btn btn-w" href="ningendoc.html">詳細はこちらから</a>','人間ドック'),
 ('hero-family','Bilingual services','日本語で<wbr>安心です','','<a class="btn btn-w" href="#services">診療科目をチェック</a>','日本語で安心です'),
 ('hero-tele','Tele-Medicine','オンライン診療も<wbr>行っています','クリニックまで来れない時にとても便利です。','<a class="btn btn-w" href="telemedicine.html">詳細はこちらから</a>','オンライン診療も行っています'),
]
def hero():
    sl = ''.join(f'<div class="slide" role="group" aria-roledescription="スライド" aria-label="{i+1} / {len(HERO)}">{img(im, alt, lazy=i>0)}'
                 f'<div class="slide-tx"><p class="k" lang="en">{k}</p><h2>{h}</h2>{f'<p>{p}</p>' if p else '<p></p>'}{b}</div></div>' for i, (im, k, h, p, b, alt) in enumerate(HERO))
    dots = ''.join(f'<button type="button" aria-label="スライド{i+1}"{" aria-current=true" if i==0 else " aria-current=false"}></button>' for i in range(len(HERO)))
    arr = '<button class="h-arrow p" type="button" aria-label="前のスライド"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M12.5 4l-6 6 6 6"/></svg></button><button class="h-arrow n" type="button" aria-label="次のスライド"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M7.5 4l6 6-6 6"/></svg></button>'
    return f'<section class="hero" aria-roledescription="カルーセル" aria-label="お知らせ"><div class="hero-track">{sl}</div>{arr}<div class="dots">{dots}</div></section>'

WELCOME = '倉岡クリニックは、一般内科と小児科の診察と治療、人間ドックや小児科健診、婦人科検診、禁煙外来、ペイン・クリニック、カウンセリングを、日本語と英語で行う最先端医療サービスです。現在ジョージア州とオハイオ州、テキサス州にクリニックがあり、アメリカにお住いの日本人の皆様の健康管理をお手伝いしております。'

def services_cards(group='svc'):
    S = [
     ('steth','一般内科・小児科','風邪から生活習慣病、お子様の診療まで',
      '<p>風邪や体調不良、生活習慣病（高血圧、糖尿病、高脂血症など）、アレルギー症状、胃の不快感など、迷わずご相談ください。お子様の病気・怪我など、健康に関するトラブルやご相談にも、どんなことでも対応いたします。</p>','naika.html','hero-family'),
     ('dock','人間ドック','1年に1回、人間ドックを受けましょう',
      '<p>人間ドックは、自覚症状のない病気や将来の病気のリスクを早期に発見するための総合的な健康診断です。健康診断よりも検査項目が多く、より詳細な検査を受けることができます。</p>','ningendoc.html','dock'),
     ('fem','婦人科検診','年に一度は婦人科検診を',
      '<p>病気の早期発見や不調解消のために、年に一度は婦人科健診を受けましょう。婦人科パッケージは成人人間ドックのいずれかのパッケージに追加することができます。乳腺外来も行っています。</p>','fujinka.html','il-fujinka'),
     ('kid','小児科検診','新学期前の健診はお早めに',
      '<p>現地校が新学期になる前に、小児科健診を済ませておきましょう。倉岡クリニックでは、お子さま専用のコーナーをご用意しております。</p>','shonika.html','il-kodomo'),
     ('vac','予防接種','アメリカでの予防接種とインフルエンザ',
      '<p>アメリカの予防接種は日本のものと種類や回数で違いがあります。ジョージア州公立校に入学する際に必要な証明書（FORM 3231・3300）も発行しております。アトランタ院では、今シーズンのインフルエンザ予防接種を行なっています。</p>','yobosesshu.html','hero-flu'),
     ('pain','ペイン・クリニック','「痛み」の専門治療',
      '<p>ぎっくり腰、五十肩、首の痛み、慢性腰痛、関節痛、ゴルフ・テニス肘、その他痛みでお悩みの方は、一度ご相談ください。「神経ブロック」を始めとする手術以外の方法で、痛みの治療をします。</p>','pain.html','pain'),
     ('nosmoke','禁煙外来','止めたいのに止められない方へ',
      '<p>喫煙はただの嗜好ではなく、たばこに含まれるニコチンによるニコチン依存症という病気です。医師の指導のもと、禁煙補助薬を上手に使用して治療を受け、禁煙を成功させましょう。</p>','kinen.html','kinen'),
     ('chat','カウンセリング','心の悩みを日本語で',
      '<p>個人やカップル、家族のカウンセリングや、お子さんの知能テスト、学習障害、ADHD等の診断を日本語で行っています。（＊お子様の知能テスト、学習障害、ADHDのアセスメントと診断は、現在オハイオ州のみで行っています）</p>','counselling.html','il-stress'),
     ('video','オンライン診療','ビデオ通話で受診できます',
      '<p>パソコン・スマートフォン・タブレット等のビデオ通話機能を用いてオンラインで行う診察です。完全予約制です。必ずお電話でご予約ください。</p>','telemedicine.html','hero-tele'),
     ('mind','精神科・心療内科','提携医による遠隔診療',
      '<p>テキサス州、ジョージア州、アラバマ州で、ニューヨーク在住の精神科/心療内科専門の松木隆志先生による遠隔診察での精神科・心療内科診療、お薬の処方、心理療法（サイコセラピー、カウンセリング）を日本語で行っています。</p>','staff.html#matsuki','matsuki-feature'),
     ('spark','美容診療','アトランタ院3階・メディカルスパ',
      '<p>アトランタ院の３階では、様々な医療レーザ機器を使って、シミなどのお肌のお悩みから、たるみ改善やリフトアップ、脱毛、刺青の除去など、さまざまな美容診療を行っております。ボトックスやヒアルロン酸の注射治療も行っています。</p><p class="kv">メディカルスパ：AdvancedMD Aesthetics of Atlanta（別サイト）</p>',SPA,'spa'),
     ('shield','保険の取り扱い','旅行者保険はキャッシュレス',
      '<p>日本で購入された海外旅行者保険はキャッシュレスでご利用いただけます（代理請求サービス）。＊健診、予防接種、持病は対象外となります。アメリカの保険の取り扱いは医院ごとに異なります。</p>','hoken.html','il-hoken'),
    ]
    return ''.join(card_sm(group, icn, t, ds, dt, href, im, '外部サイトを見る ↗' if href == SPA else None) for icn, t, ds, dt, href, im in S)

TOPICS = [
 ('dock','人間ドック','一年に一度人間ドックを受けましょう！','人間ドックは、自覚症状のない病気や将来の病気のリスクを早期に発見するための総合的な健康診断です。',
  '<p>人間ドックは、自覚症状のない病気や将来の病気のリスクを早期に発見するための総合的な健康診断です。健康診断よりも検査項目が多く、より詳細な検査を受けることができます。</p>','ningendoc.html',None),
 ('hair','美容診療','ヘア・トランスプラント開始！','薄毛や生え際の後退、脱毛症でお悩みの方はご相談ください。',
  '<p>美容診療部門でヘア・トランスプラントを提供します。薄毛や生え際の後退、脱毛症でお悩みの方はご相談ください。</p>','https://advancedmdaesthetics.com/hair-loss/','ヘア・トランスプラントについて ↗'),
 ('spa','美容診療','３階で美容診療も行っています','シミ、たるみ改善やリフトアップ、脱毛、刺青の除去など。',
  '<p>アトランタ院の３階では、様々な医療レーザ機器を使って、シミなどのお肌のお悩みから、たるみ改善やリフトアップ、脱毛、刺青の除去など、さまざまな美容診療を行っております。ボトックスやヒアルロン酸の注射治療も行っています。</p>',SPA,'メディカルスパのサイトへ ↗'),
 ('pain','ペイン・クリニック','腰痛等で悩んでいませんか？','『痛み』の専門治療 (Pain Clinic) も行います。',
  '<p>『痛み』の専門治療 (Pain Clinic) も行います。ぎっくり腰、五十肩、首の痛み、慢性腰痛、関節痛、ゴルフ・テニス肘、その他痛みでお悩みの方は、一度ご相談ください。倉岡クリニック内にての治療が可能です。</p>','pain.html',None),
 ('uric','一般内科','『尿酸値』、気になりますか？','検査をして正しい治療を受けましょう。',
  '<p>尿酸は体内でできる老廃物の一つです。血液中の尿酸の濃度が高い状態が続くと、体内に尿酸の結晶が蓄積して痛風を起こしたり、生活習慣病を悪化させたりします。検査をして正しい治療を受けましょう。</p>','naika.html',None),
 ('pylori','一般内科','胃に炎症を起こす『ピロリ菌』','まずは検査をしましょう。',
  '<p>胃潰瘍や十二指腸潰瘍の人の多くがピロリ菌に感染しており、潰瘍発症の大きな原因と考えられています。検査をして、陽性の場合はしっかりと除菌をしておきましょう。</p>','naika.html',None),
 ('kinen','禁煙外来','止めたいのに止められない方、ご相談ください','医師の指導のもとで行う禁煙治療です。',
  '<p>タバコが健康に悪いのはわかっているし、家族からも禁煙を勧められている。吸える場所も少なくなり肩身が狭いのにやめられない。そんな方の禁煙治療を行っています。</p>','kinen.html',None),
 ('matsuki-feature','精神科・心療内科','精神科・心療内科医と提携','日本語での遠隔診察・処方・心理療法。',
  '<p>テキサス州、ジョージア州、アラバマ州で、ニューヨーク在住の精神科/心療内科専門の松木隆志先生による遠隔診察での精神科・心療内科診療、お薬の処方、心理療法（サイコセラピー、カウンセリング）を日本語で行っています。</p>','staff.html#matsuki','松木先生のプロフィール'),
]

DOCTORS = [
 ('kuraoka','dr-kuraoka','倉岡 真紀','MAKI KURAOKA, M.D.','内科専門認定医',
  ['大阪出身、兵庫医科大学卒業','Atlanta Medical Center内科レジデンシー卒','アメリカ内科専門認定医（The American Board of Internal Medicine certified）','アメリカと日本医師免許保有',
   '日本語で丁寧に、子供から大人まで一般的に幅広く診察、治療を行っている','ジョージア日本語学校校医、アトランタ医療従事者会幹事','Who’s Who in Asian American Communities 2006に選ばれる','読売テレビ『ぐっと！地球便』出演','TBS『日本人妻はみた！』に出演'],
  '日本語、英語＆スペイン語',''),
 ('rheaume','dr-rheaume','レオム マーク','MARK RHEAUME, M.D.','放射線科・ペインクリニック',
  ['アトランタ出身、テネシー大学医学部卒業','フルブライト奨学生として1997年大阪大学医学部に在籍','Emory大学病院放射線科レジデンシー卒','インターベンショナルレディオロジーのフェローシップ卒','アメリカ放射線専門認定医','アメリカインターベンショナルレディオロジー専門認定医','倉岡真紀先生の夫で、２児の父','倉岡クリニックにてペインクリニック、胃バリウム、レントゲン、超音波等の診断を担当'],
  '英語＆日本語',''),
 ('moon','pa-moon','ムーン・ステファニー','STEPHANIE MOON, PA-C','アトランタ医院',
  ['長崎生まれ。父親はアメリカ人、母親は日本人。4歳で渡米。','ジョージア日本語学校に6年生まで在学、日本語堪能。','UGA大学微生物学学士号、韓国語副専攻、マグナ・クム・ラウデ最優秀成績で卒業。','サウスアフリカにて医療ボランティア活動に参加。その後皮膚科で勤務経験あり。','マーサー大学 Physician Assistant (PA) 修士号取得','倉岡クリニック アトランタ医院勤務'],
  '日本語＆英語',''),
 ('miyazaki','dr-miyazaki','宮崎 郁','KAORU MIYAZAKI, M.D.','オハイオ医院・内科／小児科',
  ['栃木県出身、ケースウエスタンリザーブ大学卒業','Ohio州立大学大学院医学部卒業','Riverside Methodist病院でファミリー内科レジデンシー卒','予防医学、栄養学、ファミリー内科専門','American Medical Association 会員','American Academy of Family Physicians 会員','ダブリン、オハイオ州の倉岡クリニックで内科、小児科の診療を行っている'],
  '日本語＆英語',''),
 ('omonishi','dr-omonishi','表西 恵','MEGUMI OMONISHI, Ph.D.','カウンセリング（オハイオ）',
  ['大阪出身、関西大学卒業、サザンアーカンソー州立大学卒業','Central Arkansas大学大学院カウンセリング心理学科卒業','Georgia州立大学にて同科博士号取得','Tennessee大学 Health Science Centerにてインターンシップ 修了','オハイオ州、ニューヨーク州、ニュージャージー州認定サイコロジスト','毎月、倉岡クリニックオハイオにてカウンセリングを担当'],
  '日本語＆英語',
  '<p>著書：『アメリカ人は気軽に精神科医に行く』ワニブックス　' + ext('https://www.kinokuniya.co.jp/f/dsg-01-9784847065637','本を購入') + '　' + ext('https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224','電子版') + '</p>'),
 ('matsuki','dr-matsuki','松木 隆志','TAKASHI MATSUKI, M.D.','精神科（倉岡クリニック提携医師）',
  ['東京医科歯科大学医学部医学科卒業。横須賀米海軍病院、横須賀市立うわまち病院救急総合診療部にて研修修了','ニューヨーク市内のマウントサイナイ医科大学ベスイスラエル病院 精神科にて精神科専門医研修を修了','米国精神科専門医資格を取得','マウントサイナイ医科大学精神科助教授および同医科大学セントルークス・ウェスト病院精神科救急部の指導医','テキサス州とジョージア州、アラバマ州全域を対象に遠隔診療も提供。(倉岡クリニック提携医師)','薬を用いた治療だけでなく、サイコセラピー (精神療法・カウンセリング) も積極的に行っている。'],
  '日本語＆英語',
  '<p>' + ext('https://georgia.takashimatsukimd.com/','ジョージア州の詳細') + '　' + ext('https://texas.takashimatsukimd.com/','テキサス州の詳細') + '</p>'),
]
def doctor_cards(group='staff', only=None):
    out = []
    for did, im, ja, en, role, lines, lang, extra in DOCTORS:
        if only and did not in only: continue
        detail = f'<p class="kv" lang="en"><b>{en}</b></p><ul>' + ''.join(f'<li>{l}</li>' for l in lines) + f'</ul><p class="kv">言語：{lang}</p>{extra}'
        c = card_ph(group, im, ja, f'<span lang="en">{en}</span>', detail, ey=role, portrait=True, alt=f'{ja}（{en}）')
        out.append(c.replace('<article ', f'<article id="{did}" ', 1) if group == 'staff' else c)
    return ''.join(out)

ld = {"@context":"https://schema.org","@graph":[{"@type":"MedicalClinic","name":f"Kuraoka Clinic {c['name']}","telephone":"+1-"+c['tel'],"email":c['mail'],
       "address":{"@type":"PostalAddress","streetAddress":c['street'],"addressLocality":c['city'],"addressRegion":c['region'],"postalCode":c['zip'],"addressCountry":"US"},
       "availableLanguage":["Japanese","English"],"url":ORIG} for c in CLINICS]}

index_body = f'''{hero()}
<section class="sec" aria-labelledby="welcome-h"><div class="wrap">
 <h1 id="welcome-h" class="rv" style="font-size:clamp(26px,3.6vw,40px);margin-bottom:16px">倉岡クリニック<br><span style="font-size:.6em;color:var(--ink2);font-weight:500">日本語と英語で行う、バイリンガルの最先端医療サービス</span></h1>
 <p class="lead rv">{WELCOME}</p>
</div></section>
<section class="sec alt" id="services" aria-labelledby="svc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="svc-h">診療科目</h2><p>カードをタップすると概要が開きます。左右のスワイプで切り替えられます。</p></div></div>
 <div class="grid g-s">{services_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="topics-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="topics-h">特集・お知らせ</h2></div></div>
 <div class="grid g-l g-4">{''.join(card_ph('topics', im, t, ds, dt, ey=ey, href=href, label=lab, glass=False) for im, ey, t, ds, dt, href, lab in TOPICS)}</div>
</div></section>
<section class="sec alt" aria-labelledby="loc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="loc-h">3つの医院</h2><p>{HOLIDAY}</p></div><a class="more" href="location.html">ロケーション詳細 ›</a></div>
 <div class="grid g-l">{clinic_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="staff-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="staff-h">医師・スタッフ</h2><p>日本人医師とスタッフが、日本語で丁寧にご説明しますので、安心です。</p></div><a class="more" href="staff.html">当院について ›</a></div>
 <div class="grid g-p">{doctor_cards('staff-top')}</div>
</div></section>
<section class="sec alt" aria-labelledby="first-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="first-h">ご来院の前に</h2></div></div>
 <div class="grid g-l">
  {card_tx('before','保険','保険の取り扱いについて','日本の海外旅行者保険はキャッシュレスでご利用いただけます。','<p>日本で購入された海外旅行者保険はキャッシュレスでご利用いただけます（代理請求サービス）。＊健診、予防接種、持病は対象外となります。</p><p>アメリカの保険は、医院ごとにネットワーク内の保険が異なります。その他の保険については、お電話やEメールでお問い合せください。</p>','hoken.html','保険の詳細を見る')}
  {card_tx('before','書類','各種書類のダウンロード','新患登録票・問診票・人間ドック申込書（PDF）','<p>それぞれの書類をクリックしてPDFファイルをダウンロードしてください。ディバイス上で記入してプリントするか、プリントをしてご記入の上お持ちください。または、各医院のメールアドレスまでお送りください。</p>','forms.html','書類ページへ')}
  {card_tx('before','オンライン','オンライン診療（Tele-Medicine）','完全予約制。まずはお電話ください。','<p>『Doxy.me』という診療サイトのシステムを利用しての遠隔診察です。カメラとマイク付きのパソコン、スマートフォン、またはタブレットがあれば、簡単に受診いただけます。完全予約制（予約なしでの診察はできません。必ずお電話でご予約ください）</p>','telemedicine.html','オンライン診療の詳細')}
 </div>
</div></section>
{cta_band()}'''
page('index', '', '倉岡クリニックは、ジョージア州（アトランタ）、テキサス州（ダラス）、オハイオ州で、一般内科・小児科、人間ドック、婦人科・小児科検診、予防接種、ペイン・クリニック、禁煙外来、カウンセリング、オンライン診療を日本語と英語で行うクリニックです。',
     index_body, extra_head=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')

# =====================================================================
# SUBPAGES
# =====================================================================
def sub(slug, title, desc, inner, cur='', lead='', im=None, alt='', ar=None, aside=True, aside_extra=''):
    body = ph(title, lead, im=im, alt=alt, ar=ar)
    if aside:
        body += f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">{inner}</div>{aside_call(aside_extra)}</div></section>'
    else:
        body += inner
    body += cta_band()
    page(slug, title, desc, body, cur)

# --- 一般内科・小児科
NAIKA = ['風邪や体調不良のとき','メタボリックシンドロームかな？と思われるとき','生活習慣病（高血圧、糖尿病、高脂血症など）が気になる','蕁麻疹、ぜんそくなどアレルギーと思われる症状がある',
         '胃や下腹部の痛み・不快感があるとき','ピロリ菌の検査を受けたい','むねやけ、げっぷがひどいとき','咳が止まらないとき','尿酸値が気になる','生活習慣病予防の相談がしたい','病気というほどでもないが、健康に不安がある']
sub('naika','一般内科・小児科','倉岡クリニックの一般内科・小児科。風邪や生活習慣病、アレルギー、ピロリ菌検査、尿酸値から、お子様の病気・怪我、小児科健診、予防接種証明の母子手帳への日本語記入まで対応します。',
 '<h2>一般内科</h2><p>以下の項目に一つでも当てはまる場合は、迷わずご相談ください。</p><ul>' + ''.join(f'<li>{x}</li>' for x in NAIKA) + '</ul>'
 '<p><a href="ningendoc.html">人間ドックのパッケージ詳細 ›</a></p>'
 '<h2>小児科</h2><p>また、お子様の病気・怪我など、健康に関するトラブルやご相談には、どんなことでも対応いたします。お子様の症状で、「どこの科で診てもらったら良いのだろう？」とお悩みの際は、まず当クリニックへお越しください。</p>'
 '<p>現地校が新学期になる前に、小児科健診を済ませておきましょう。アメリカでは、新しく学校に入る際には予防接種の記録の提出が必要ですし、スポーツを始める場合も健康診断書の提出を求められ事が多いのですが、間際に健診の予約を取ろうとしてもすぐには取れない場合も有ります。余裕を持って夏休みの間に準備しておくことをお勧めします。</p>'
 '<div class="note"><p>＊ 子どもの予防接種証明を、日本の母子手帳に日本語で記入いたします。</p><p style="margin:0">＊ 他のクリニックから倉岡クリニックにMedical Recordを取り寄せた場合でも、そのクリニックに行けなくなるということはありませんので、ご安心ください。</p></div>'
 '<p style="margin-top:1.2em"><a href="shonika.html">小児科検診パッケージ ›</a>　<a href="yobosesshu.html">予防接種 ›</a></p>'
 f'<figure>{img("il-naika","一般内科のイメージイラスト")}</figure>',
 cur='services', lead='日本語で、子供から大人まで。迷ったら、まずご相談ください。', im='hero-family', alt='日本語で安心です')

# --- 人間ドック
DOCKF = ['レントゲン、超音波、胃のバリウムも当医院内にて実施','米放射線専門認定医による放射線(X線など)や他の画像技術(超音波や核磁気共鳴画像法等)の読影','土曜日に人間ドック受診可能','全て電子カルテ','人間ドック患者専用待合室','予約から診察まで全て日本語','検査結果とその詳細は日本語で送付']
dock_inner = ('<h2>成人パッケージ</h2><p><b>毎年人間ドックを受けて、生活習慣病の予防をしましょう！</b></p>'
 '<p>日本人の死因を見ると、3人に2人が「がん」「心臓病」「脳卒中」などの生活習慣病で亡くなっています。生活習慣病の多くは、長い年月をかけて徐々に進行します。偏った食生活、運動不足、過度の飲酒、喫煙、不規則な生活など、日々の生活習慣の積み重ねが、命に関わる病気を引き起こす原因となるのです。</p>'
 '<p>では、生活習慣病を予防するためには、どうすればよいのでしょうか。もちろん、自分自身の生活を見直し、健康的な生活習慣を身につけること（一次予防）は非常に大切です。しかし、それだけでは十分とはいえません。なぜなら、生活習慣病の多くは、自覚症状が現れた時には、すでに病気がかなり進行している可能性が高いからです。</p>'
 '<p>そこで重要になるのが、人間ドックによる早期発見（二次予防）です。自覚症状のない段階で異常を見つけ、早期に治療につなげることが、生活習慣病の予防・重症化防止に非常に効果的です。</p>'
 '<h2>倉岡クリニックの人間ドック・成人パッケージ</h2><ul>' + ''.join(f'<li>{x}</li>' for x in DOCKF) + '</ul>'
 '<h2>パッケージ詳細・価格・お申込書</h2><p>それぞれの医院のパッケージ詳細と価格、お申込書はこちらからダウンロードしてください。</p>' + pdf_links() +
 '<p style="margin-top:1em" class="kv">各医院の申込書が異なります。ご利用の医院を選び、PDFファイルをダウンロードして記入の後、ファックスかスキャンしたものをメールでお送りください。</p>'
 f'<figure>{img("il-heart","生活習慣病予防のイメージイラスト")}</figure>')
dock_cards = (f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>人間ドックのパッケージ</h2></div></div><div class="grid g-l g-4">'
 + card_ph('pkg','dock','成人パッケージ','レントゲン・超音波・胃のバリウムまで院内で実施。','<p>レントゲン、超音波、胃のバリウムも当医院内にて実施。土曜日の受診も可能です。検査結果とその詳細は日本語で送付します。パッケージ詳細と価格は各医院のPDFをご覧ください。</p>',ey='人間ドック',href='#pdf',label='お申込書を見る')
 + card_ph('pkg','il-fujinka','婦人科パッケージ','成人人間ドックに追加できます。乳腺外来も。','<p>年に一度は婦人科検診を受けましょう。上記の婦人科検診パッケージは成人人間ドックのいずれかのパッケージに追加することができます。婦人科検診のみをご希望の方は、別途診察料がかかります。</p>',ey='婦人科',href='fujinka.html',label='婦人科パッケージを見る',alt='婦人科検診のイラスト',contain=True)
 + card_ph('pkg','il-kodomo','小児科検診パッケージ','お子さま専用のコーナーもご用意しています。','<p>現地校の新学期前に小児科健診を済ませておきましょう。倉岡クリニックでは、お子さま専用のコーナーをご用意しております。</p>',ey='小児科',href='shonika.html',label='小児科パッケージを見る',alt='小児科検診（視力検査）のイラスト',contain=True)
 + card_ph('pkg','report','人間ドック体験レポート','倉岡クリニックで人間ドックを受けた方の体験談です。','<p>病院嫌いの筆者が、倉岡クリニックで胃カメラ（経鼻）や腹部超音波を含む人間ドックを受けた体験をレポートしています。</p>',ey='体験談',href='report.html',label='レポートを読む')
 + '</div></div></section>')
body = ph('人間ドック','１年に１回人間ドックを受けましょう。自覚症状のない病気や将来の病気のリスクを、早期に発見するための総合的な健康診断です。', im='dock', alt='人間ドック', cls='ph-jitter')
body += dock_cards
body += f'<section class="sec" id="pdf"><div class="wrap split"><div class="prose">{dock_inner}</div>{aside_call()}</div></section>' + cta_band()
page('ningendoc','人間ドック','倉岡クリニックの人間ドック（成人・婦人科・小児科パッケージ）。レントゲン・超音波・胃のバリウムを院内で実施、米放射線専門認定医が読影。土曜受診可、予約から結果まで日本語。アトランタ・ダラス・オハイオ。', body, 'ningendoc')

# --- 婦人科
sub('fujinka','婦人科パッケージ','倉岡クリニックの婦人科検診パッケージ。成人人間ドックに追加可能。アトランタ・ダラス・オハイオ各医院の検査項目、乳腺外来のご案内。',
 '<p><b>年に一度は婦人科検診を受けましょう！</b></p><p>年齢を重ねるにつれて、背負うリスクも増えていく女性のカラダ。子宮のトラブルや乳がんなどの病気は、決して人ごとではありません。病気の早期発見や不調解消のために、年に一度は婦人科健診を受けましょう。</p>'
 '<p>婦人科の病気は、｢生理以外に出血がある｣「帯下（オリモノ）がいつもと違う」など、体のサインが出ることで発見されることもありますが、何も症状がなく自分でも気付かないうちに進行していることもあります。妊娠のために産婦人科を受診し、その時たまたま検査をしたことによって、子宮癌が発見されるということも珍しくありません。婦人科検診は、女性にとって病気の早期発見にとても大切なのです。</p>'
 f'<h2>婦人科パッケージの検査項目（アトランタ医院＆ダラス医院）</h2><figure>{img("pkg-fujinka-atl","婦人科パッケージの検査項目（アトランタ医院・ダラス医院）")}</figure>'
 '<p>上記の婦人科検診パッケージは成人人間ドックのいずれかのパッケージに追加することができます。婦人科検診のみをご希望の方は、別途診察料がかかります旨、ご了承ください。</p>'
 '<div class="note"><p>* W2・W3・W4 を選択された方は、乳房超音波による乳がん検診となります。（通常40歳未満の方には、乳房超音波をお勧めしております。）</p><p style="margin:0">＊マモグラムをご希望の方は、別の機関で受けていただきます。ご予約は当院で承りますが、お支払いに関しましては、パッケージには含まれておりませんので必ず保険証をご予約のある医療機関にご提示ください。</p></div>'
 f'<h2>婦人科パッケージの検査項目（オハイオ医院）</h2><figure>{img("pkg-fujinka-ohio","婦人科パッケージの検査項目（オハイオ医院）")}</figure>'
 '<p>上記の婦人科検診パッケージは成人人間ドックのいずれかのパッケージに追加することができます。婦人科検診のみをご希望の方は、別途診察料がかかります旨、ご了承ください。（●印はお手持ちの健康保険への請求となります）</p>'
 '<div class="note"><p>* オハイオ州の法律上、子宮頸がん検査は保険を通さなければいけません。</p><p>** 通常40歳未満の方には、乳房超音波をお勧めしております。（保険適用40歳以上）</p><p style="margin:0">*** マモグラムをご希望の方は、別の機関で受けていただきます。ご予約は当院で承りますが、お支払いに関しましては、パッケージには含まれておりませんので必ず保険証をご予約のある医療機関にご提示ください。</p></div>'
 '<h2>詳細とお申込書</h2><p>人間ドック、小児科検診、婦人科検診の詳細とお申込書：各医院の申込書が異なります。ご利用の医院を下のリンクから選び、PDFファイルをダウンロードして記入の後、ファックスかスキャンしたものをメールでお送りください。</p>' + pdf_links() +
 '<h2>乳腺外来も行っています</h2><p>乳がんの早期発見・診断に特化した乳腺の専門外来です。乳がん検診などで、要精査、経過観察と診断された方や、しこり・腫れや赤みの伴う痛み・乳頭分泌物など、気になる症状のある方はお気軽にお問い合わせください。診断によっては、上記乳房超音などの検査が必要になります。（この場合、診察料と検査費がかかります）</p>',
 cur='ningendoc', lead='年に一度は婦人科検診を。成人人間ドックのいずれかのパッケージに追加できます。')

# --- 小児科検診
sub('shonika','小児科検診パッケージ','倉岡クリニックの小児科検診パッケージ。お子さま専用コーナーあり。各医院のお申込書（PDF）をダウンロードできます。',
 f'<figure>{img("pkg-shonika","小児科検診パッケージの検査項目")}</figure>'
 '<div class="note"><p style="margin:0">＊ K3パッケージの場合、寄生虫卵便検査キットをご受診前に郵送いたしますので、採取の上当日ご持参ください。</p></div>'
 '<p style="margin-top:1.2em">倉岡クリニックでは、お子さま専用のコーナーをご用意しております。ご来院の際はご自由にご利用ください。</p>'
 '<h2>詳細とお申込書</h2><p>人間ドック、小児科検診、婦人科検診の詳細とお申込書：各医院の申込書が異なります。ご利用の医院を下のリンクから選び、PDFファイルをダウンロードして記入の後、ファックスかスキャンしたものをメールでお送りください。</p>' + pdf_links() +
 f'<figure>{img("il-kodomo","小児科検診のイメージイラスト")}</figure>',
 cur='ningendoc', lead='現地校の新学期前に、余裕を持って小児科健診の準備を。')

# --- 予防接種
STEPS = [
 ('STEP 1','母子手帳のコピーを送付','母子手帳の表紙と予防接種記の全てのページのコピーを info@kuraokaclinic.com 宛に送付。','<p>母子手帳の表紙と予防接種記の全てのページのコピーを<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>宛に送付。その他英文記録等があれば併せて送付。</p>'),
 ('STEP 2','GRITSへの入力・診察のご予約','当院がジョージア州の予防接種システムに情報を入力後、診察をご予約。','<p>当院がジョージア州の予防接種システム（Georgia Registry of Immunization Transactions &amp; Services、以下GRITS）に情報を入力後、当院での診察のご予約。</p>'),
 ('STEP 3','診察・証明書の受領','診察、視力・聴力検査、追加の予防注射の後、証明書を受領。','<p>当院で診察、視力検査、聴力検査、及び追加で必要な予防注射の接種後、証明書（3300, 3231）の受領。</p>'),
]
YNOTE = ['母子手帳のコピーは文字が判読出来るようにあまり縮小しないでご送付ください。','お子様が複数いらっしゃる場合は、どちらのお子様のコピーか分かるようにしてください。','入力に少なくとも１週間程要しますので、早めにご送付ください。',
         'FORM 3300の歯科検査の部分は歯科医にて受診をお願い致します。','先に歯科検査を受けられた場合は、歯科検査部分が記入された証明書を当院での検診の際にご持参ください。',
         'GRITSシステム登録と証明書発行は当院にて予防注射、診察を受けて頂く事が条件ですので、当院で受診されない場合は、GRITSシステム登録料として＄50/各１人を頂きます。']
CDC = 'https://www.cdc.gov/vaccines/parents/records/keeping-track.html'
y_body = ph('予防接種','アメリカでの子供の予防接種、ジョージア州公立校の入学書類、インフルエンザ予防接種のご案内です。', im='hero-flu', alt='インフルエンザワクチン入荷しました')
y_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>アメリカでの子供の予防接種</h2><p>アメリカの予防接種は日本のものと種類や回数で違いがあります。1年以上の滞在を予定しているなら、やはりアメリカのやり方にあわせた方がよいでしょう。特に、小学校や幼稚園の入学の際には一定の予防接種が済んでいることを証明する必要があります。１年未満の滞在であれば、日本の予防接種に合った形で予防接種をお願いすることもできます。</p>'
 '<p>また、アメリカでは、一度に複数の注射を行うことが一般的です。アメリカでの予防接種は AAP（アメリカ小児科学会・American Academy of Pediatrics）および CDC（Centers for Disease Control and Prevention，疾病管理予防センター）の勧告に基づいて行われています。</p>'
 f'<p>{ext(CDC,"CDCのWEBサイトを見る（英語のみ）")}　{ext(CDC,"AAPのWEBサイトを見る（英語のみ）")}</p>'
 '<h2>インフルエンザ予防接種</h2><p>アトランタ院では、今シーズンのインフルエンザ予防接種を行なっています。インフルエンザの流行に備えて、ご自身やご家族の健康を守るためにも、早めの接種をご検討ください。</p>'
 '<p>対象：生後6か月以上～64歳以下の方<br>※ ダラス院・オハイオ院でのインフルエンザ予防接種については、各院へ直接お問い合わせください。</p>'
 '<p><button class="btn btn-p" type="button" data-call>お電話でご予約ください</button></p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>ジョージア州公立校に入学する際に必要な書類</h2><p>1. FORM 3231（予防接種証明書）　2. FORM 3300（視力・聴力・歯科検査証明書）<br>倉岡クリニックでは、１＆２の両方の証明書を発行しております。</p></div></div>'
 '<div class="grid g-l">' + ''.join(card_tx('ysteps', n, t, ds, dt) for n, t, ds, dt in STEPS) + '</div>'
 '<div class="prose" style="margin-top:28px"><h3>【注意】</h3><ul>' + ''.join(f'<li>{x}</li>' for x in YNOTE) + '</ul>'
 '<p>ご予約、ご質問等ございましたら、E-mail (<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>) もしくはお電話 (<a href="tel:+17709800000">770-980-0000</a>) にてお問い合わせください。</p>'
 f'<figure style="max-width:320px">{img("il-vaccine","予防接種のイメージイラスト")}</figure></div></div></section>')
y_body += cta_band()
page('yobosesshu','予防接種','アメリカでの子供の予防接種、ジョージア州公立校入学に必要なFORM 3231・FORM 3300の発行、インフルエンザ予防接種（アトランタ院）のご案内。', y_body, 'services')

# --- ペイン
PAIN = ['帯状疱疹（ヘルペス）による痛み、帯状疱疹後神経痛（肋間神経痛など）','頭痛（片頭痛、群発頭痛、緊張型頭痛、その他の頭痛）',
 '後頚部から肩、手にかけての痛み（外傷性頚部症候群、頚椎症、頚椎骨軟骨症、頚椎椎間板ヘルニア、胸郭出口症候群、肩甲肋骨症候群、肩こりなど）','肩関節の痛み（四十肩、五十肩、腱板断裂）',
 '肘関節の痛み（テニス肘、野球肘）、腱鞘炎、手根管症候群','腰から下肢の痛み（いわゆる腰痛症、ぎっくり腰、腰椎椎間関節症、腰椎椎間板ヘルニア、腰椎分離すべり症、脊柱管狭窄症、腰の手術後に再発する痛みなど）',
 '各種疾患による股関節、膝関節の痛み','手術創の痛み、不快感（瘢痕性痛症候群）','手足の切断後の痛み（断端痛、幻肢痛）','複合性局所痛症候群（カウザルギー）、求心路遮断性痛、肩手症候群（脳卒中後の痛み）、視床痛',
 '閉塞性動脈硬化症、閉塞性血栓性血管炎（バージャー病）、レイノー症候群','その他（関節リウマチ、膠原病、痛風、糖尿病、悪性腫瘍などによる痛み）']
sub('pain','ペイン・クリニック','倉岡クリニックのペイン・クリニック。神経ブロックなど手術以外の方法で、腰痛・肩の痛み・頭痛・帯状疱疹後神経痛などの痛みを治療します。',
 '<p>ペインとは、日本語で「痛み」のことで、主に「痛み」を専門に扱う科のことです。「痛みの外来」などと呼ばれることもあります。治療は、「神経ブロック」を始めとする『手術以外の方法』で、痛みの治療をします。</p>'
 '<p>「神経ブロック」とは、痛みの原因の神経に局所麻酔薬と、少量の抗炎症剤やホルモン剤（炎症や腫れをひかせる薬） などを注射する方法です。この注射により、痛みを感じている場所の血液の循環が良くなり、その場所の筋肉の緊張がゆるみます。筋肉の緊張が緩むと、その場所にたまっている痛みの原因物質（発痛物質）が、血液の循環で流され腫れ（はれ）がひきます。</p>'
 '<p>１回の薬の効果時間は短い（せいぜい数時間）のに、次第に痛みは軽くなり、すっかり治ってしまうケースも珍しくありません。</p>'
 '<p><a href="report.html">患者さんによる体験談 ›</a></p>'
 '<h2>主な適応疾患</h2><ul>' + ''.join(f'<li>{x}</li>' for x in PAIN) + '</ul><p><b>『痛み』でお悩みの方は、今すぐご相談ください。</b></p>'
 f'<p><a class="btn btn-p" href="location.html">ご相談はこちらから</a></p><figure style="max-width:300px">{img("il-pain","腰の痛みのイメージイラスト")}</figure>',
 cur='services', lead='「痛み」を専門に扱う科です。手術以外の方法で、痛みの治療をします。', im='pain', alt='腰痛等で悩んでいませんか？')

# --- 禁煙
KSTEPS = [('1','ニコチン依存度の判定','問診等を行い、ニコチンへの依存度を調べます。','<p>問診等を行い、ニコチンへの依存度を調べます。施設によっては尿検査を行い、ニコチン代謝物の量を計測します。</p>'),
 ('2','呼気一酸化炭素濃度測定','息がどの程度たばこで汚れているか調べます。','<p>息がどの程度たばこで汚れているか調べます。</p>'),
 ('3','禁煙補助薬の処方','ニコチン依存度に合わせ、貼り薬や飲み薬を使用します。','<p>ニコチン依存度に合わせた禁煙補助薬の処方。貼り薬や飲み薬を使用します。</p>'),
 ('4','禁煙に対するアドバイス','離脱症状への対応やストレス解消法をアドバイスします。','<p>医師や看護師から禁煙を成功できるように離脱症状に対応するための生活の仕方やストレスの解消法のアドバイスを受けたり、不安な気持ちなどを相談できます。</p>')]
k_body = ph('禁煙外来','止めたいのに止められない喫煙は、もはや嗜好ではなく病気です。', im='kinen', alt='禁煙外来')
k_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<p>喫煙はただの嗜好ではなく、たばこに含まれるニコチンによるニコチン依存症という病気です。病気に対して治療を行うという考えのもと、外来で禁煙治療を行う禁煙外来を行っています。医師の指導のもと治療が行えるため、自分ひとりで禁煙を行うより成功しやすいといわれています。</p>'
 '<p>では、禁煙外来ではどのような治療が行われるのでしょうか？禁煙治療が開始されると、ニコチン依存度等のたばこによる身体への影響を調べた上で、治療計画が決められます。</p>'
 '<p>止めたいのに止められない喫煙は、もはや嗜好ではなく病気です。医師の指導のもと、禁煙補助薬を上手に使用して治療を受け、禁煙を成功させましょう。まずは、ご相談ください。</p>'
 f'<p><a class="btn btn-p" href="location.html">ご相談はこちらから</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>禁煙外来の流れ</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('ksteps', n, t, ds, dt) for n, t, ds, dt in KSTEPS) + '</div></div></section>' + cta_band())
page('kinen','禁煙外来','倉岡クリニックの禁煙外来。ニコチン依存度の判定、呼気一酸化炭素濃度測定、禁煙補助薬の処方、禁煙のアドバイスまで、医師の指導のもとで禁煙をサポートします。', k_body, 'services')

# --- カウンセリング
DEP = ['以前楽しいと思っていたことが全く楽しく感じられなくなった','何か悪いことがあると、きまって自分を責めてしまう','あまりにもそわそわ、あるいは動揺していて常に動いているか、何かしていなくてはならない','自分には存在価値が全く無い気がする',
       '物事をするエネルギーが全くない','常にイライラしている','睡眠時間が極端に減った（または増えた）','体重が極端に減った（または増えた）','機会があれば自殺したいと思う']
c_body = ph('カウンセリング','個人やカップル、家族のカウンセリングや、お子さんの知能テスト、学習障害、ADHD等の診断を日本語で行っています。')
c_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<p>倉岡クリニックでは個人やカップル、家族のカウンセリングや、お子さんの知能テスト、学習障害、ADHD等の診断を日本語で行っています。ぜひ一度専門家にご相談ください。</p>'
 '<div class="note"><p style="margin:0">＊お子様の知能テスト、学習障害、ADHDのアセスメントと診断は、現在オハイオ州のみで行っています</p></div>'
 '<h3>相談内容例</h3><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['仕事上の悩み','家族問題','対人関係','性格の悩み','うつ病','躁うつ病','ストレス','不安','トラウマ','虐待','PTSD（心的外傷後ストレス障害）','パニック障害','依存症','ドメスティック・バイオレンス（DV、家庭内暴力）']) + '</ul><p>等</p>'
 '<h2>何かとストレスの多いアメリカ生活、一人で悩みごとを抱えてませんか？</h2><p>心も身体と同じように疲れて、具合が悪くなることがあります。実際にそうなった時にどうしたらいいのでしょうか？ 信頼できる友人や家族に相談するのもよいでしょう。また、もっと気軽に知識や技術をもつ心理セラピストに相談できれば、どれほど力強く、また安心できることでしょうか。American Psychological Association (APA; 米国心理学協会)より、ストレスの特徴とその対処法が提案されています。</p>'
 f'<p><a href="stress.html">ストレスについてもっと詳しく読む ›</a></p><figure style="max-width:300px">{img("il-stress","ストレスのイメージイラスト")}</figure>'
 '<h2>下記のような症状で苦しんでいませんか？</h2><p>これらはうつ病の症状かもしれません。気になる方はご相談ください。</p><ul>' + ''.join(f'<li>{x}</li>' for x in DEP) + '</ul>'
 '<p><a class="btn btn-p" href="location.html">ご相談はこちらから</a></p>'
 '<h2>サイコロジスト（Psychologist）とは「心理学者」のことではありません</h2><p>心の専門家、「サイコロジスト」という職業をご紹介したいと思います。日本では馴染みの薄い職業ですが、アメリカでは一般的に心の悩み、心の病気を扱う専門家のことをいいます。この国でサイコロジストとして患者さんを診るには、日本でいう国家資格が必要です。</p>'
 f'<p><a href="psychologist.html">サイコロジストについて続きを読む ›</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>担当の専門家</h2></div><a class="more" href="staff.html">医師・スタッフ一覧 ›</a></div><div class="grid g-l">'
 + doctor_cards('counsel-staff', ['omonishi','matsuki']) + '</div></div></section>' + cta_band())
page('counselling','カウンセリング','倉岡クリニックのカウンセリング。個人・カップル・家族のカウンセリング、お子さんの知能テスト・学習障害・ADHDの診断（オハイオ州）を日本語で。サイコロジストと提携精神科医が対応します。', c_body, 'services')

# --- stress article
STRESS = [
 ('', '何かとストレスの多いアメリカ生活、ひとりで悩みごとを抱えてませんか？心も身体と同じように疲れて、具合が悪くなることがあります。実際にそうなった時にどうしたらいいのでしょうか？ 信頼できる友人や家族に相談するのもよいでしょう。また、もっと気軽に知識や技術をもつ心理セラピストに相談できれば、どれほど力強く、また安心できることでしょうか。American Psychological Association (APA; 米国心理学協会)よりストレスの特徴とその対処法が提案されています。ご参考にしてください。'),
 ('心身の健康：ストレス', 'ストレスは誰しもいつでも感じ得るものです。交通渋滞に巻き込まれるなどの状況的ストレス、または、人間関係のもつれ、家族の病気、配偶者の死など、継続的かつ複雑な問題がもたらすストレスもあります。逆にストレスのなかには、特定の課題を達成するときなどに、やる気を引き出す効果もあります。'),
 ('危険性のあるストレス', '強いストレスを感じ日常生活を送ることが困難になることがあります。こういった状況が長く続く場合に感じるストレスは危険性の高いものと考えられます。原因が比較的軽微であっても、 “制御不能”と感じ、どう対処すべきか見当がつかないものもあります。その結果、継続的な疲労、集中力低下、リラックスできない、などの症状が現れます。長期的に感じるストレスは過去の心的外傷体験（トラウマ）が関係している場合も多く、自覚せぬうちに自殺願望を高める可能性もあるので特に注意を要します。'),
 ('自然な反応', 'ストレス反応は人間の体に備わった自然な機能で、時に身体反応として現れます。例えば会社の重要な会議で発表することを考えると手に汗をかいたり、怖い映画を観ると心臓がどきどきしたりすることなどがその例です。これらの反応は、我々の祖先達が大昔の危険と隣り合わせだった環境に対処するためにホルモンが分泌されることによって引き起こされるものと科学的に考えられています。ストレスの原因が一時的な場合は、通常、身体的なストレス反応は通常短期間で終わります。'
  '<br><br>ある研究では、睡眠時間や食事の質に関係なく、大学生達が感じる試験のプレッシャーとニキビの増加とその重症化が関係あると報告されています。逆に試験が終わるとニキビが減少したとも報告されています。腹痛や便秘も状況的ストレスに関係しているとされています。困難な状況が過ぎ去り、あなたの心はもはやストレスを感じなくなっていても、身体的にはストレスを感じ続けて、身体反応が継続的に現れる場合があります。これは、より深刻な健康問題につながることがあります。'),
 ('身体的摩滅', 'Stress ‘Ages’ A Person ということわざにもあるようにストレスと加齢の関連性が最近研究されています。重病を患った家族や障害をもつ子供の世話を長年続けてきた女性達を対象にした研究によると、彼女達の体は、もはや完全に血液細胞を再生することが出来ておらず、実年齢よりも身体的に１０歳年をとってしまっていることが証明されています。身体的摩滅は免疫システムを変化させ、身体機能の低下、心血管疾患、骨粗しょう症、炎症性関節炎、2型糖尿病、ある種の癌のような “高齢化”に関連があるともされています。研究はまた、ストレスは特定の毒素や潜在的に有害な分子をブロックする脳の能力を損なうことも示唆しています。こういった状況はまた、アルツハイマー病を患っている患者に共通したものです。'),
 ('病気との関連性', 'これまでの研究によると、それまで健康であっても突然の心理的ストレスとそれによってもたらされる重篤な心機能不全が関連付けられています。ただし、慢性的なストレスのみで心血管疾患になるかはまだ解明されていません。はっきりと言えることは、過剰なストレスは、高血圧や高脂血症など既存の危険要因を悪化させ、また怒りっぽく、頻繁に敵意を示す（ストレス時の挙動）人々には心臓病のリスクの増加が伴うということです。ストレスに伴う絶望的な感情は慢性的鬱病へと悪化することがあります。慢性的鬱病は健康的な食生活や活動習慣をおろそかさせる可能性があります。これは、結果的には心臓病、肥満、腎機能障害のリスクが高めることになるでしょう。'
  '<br><br>ストレスはまた、深刻な病気からの回復機能を低下させます。スウェーデンの研究によると、心臓発作に苦しんでいる患者のうち、配偶者の不倫、アルコール乱用や肉体的または精神的暴力などの夫婦間の過度なストレスなどを経験している場合は予後が思わしくない傾向にあることが報告されています。逆に、ストレスマネジメントトレーニングを受けることが心臓発作からの回復を手助けすることが出来ることも実証済みです。'),
 ('いまからでも出来ることは沢山あります！', '自身でどんなストレスにも困難にも対処できると確信されている場合でも、将来の未知なるストレスに対処しうる効果的な対処法を今から積極的に学ばれることをお勧めします。最も一般的な長期的ストレス（例えば家族の病気、怪我からの回復の多くは、仕事に関するストレス）は、しばし何の前触れも無く、そして複数重なって発生することがあります。家族病歴に高血圧や心臓疾患がある場合、ストレスマネージメントは特に重要でしょう。'),
]
STIPS = [('原因を探る','意外にもストレスは些細な理由から発生するものかもしれません。心理セラピストとともにこれらのストレス要因を見つけだし、分析し、それらに対処するためのアクションプラン策定をしませんか？'),
 ('気分の起伏を書き留める','ストレスを感じた場合、そのストレスに至った要因や、その時の自分の気持ちや考え方を簡単に書き留めておくことをお勧めします。繰り返しになりますが、原因はあなたが最初に考えていたほど深刻なことではなく、ほんの些細なものかもしれません。'),
 ('ゆったりした時間を少なくとも週に2～3回時間をもつ','ゆったりした時間を最低でも毎日10分もつことで気分をリフレッシュでき、ストレス身体反応を緩めることができます。携帯電話の電源を切り、部屋で一人だけでゆっくりと時間を過ごしたり、瞑想したり、お気に入りの音楽を聴いたりと自分にとって最も過ごしやすい方法で心と体を休めて下さい。'),
 ('１０まで数える','怒りの感情に即反応するのではなく１０まで数えることによって、精神的落ち着きを取り戻してください。そして再度、状況を確認してみましょう。またウォーキングや軽い運動は心を落ち着けるのに役立ちます。'),
 ('スケジュール分析','物事の優先順位を決め、順位の低いタスクは他に任せましょう（例えば、忙しかった日の夕食はテークアウトで済ませるなど）。コツは”Should”と”Must”を見分けることです。つまり「しなければならない」タスクを実行し、「したほうがよい」タスクを排除するのです。'),
 ('ほどほどに','他人にも自身にも完璧を期待しないようにしましょう。')]
BOOK = (f'<h2>表西恵先生が本を出版しました</h2><figure style="max-width:180px;border:0">{img("book-omonishi","『アメリカ人は気軽に精神科医に行く』表紙")}</figure>'
 '<p>アメリカよりも、家庭や職場で心の悩みやストレスに苦しんでいる人がたくさんおり、自殺者も多いとされる日本。そんな日本でなぜ「心の病」はタブー視されるのか？ アメリカで患者の心理援助にあたる“サイコロジスト”が、＜1＞日米の「心の病」への向き合い方の差異＜2＞日本における社会偏見＜3＞アメリカの革新的な心理アセスメント＜4＞「心の病」のシグナルの見抜き方や、シグナルが出た時はどうするべきか？……など、対処法から問題を未然に防ぐ実践法まで、幅広く綴ります。</p>'
 '<p>さらには、うつ病、不安症、出社・登校拒否、対人恐怖症、PTSD、パニック障害、自殺願望、飛行機恐怖症、人間関係の悩み、子育ての悩み、自身の性格の悩みまで、心の悩みや心の病気に応じて、さまざまな科学的研究に基づいた治療法も提案します。</p>'
 f'<p>{ext("https://www.kinokuniya.co.jp/f/dsg-01-9784847065637","本を購入","btn btn-g")}　{ext("https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224","電子版を購入","btn btn-g")}</p>'
 f'<figure style="max-width:170px;border:0">{img("report-omonishi","表西恵先生が執筆を担当した出版物")}</figure>'
 '<p class="kv">その他の出版物：表西恵先生はこの中の『特集　I．各国の精神科医療事情: 米国の精神科医療事情－アメリカ社会におけるサイコロジスト』を担当、執筆しました。</p>')
sub('stress','ストレスについて','米国心理学協会（APA）によるストレスの特徴と対処法を、サイコロジスト表西恵 Ph.D.が日本語で紹介します。',
 ''.join((f'<h2>{h}</h2>' if h else '') + f'<p>{p}</p>' for h, p in STRESS)
 + '<ul>' + ''.join(f'<li><b>{h}：</b>{p}</li>' for h, p in STIPS) + '</ul>'
 + f'<p class="kv">文責：ＡＰＡアメリカ心理学協会、訳：表西 恵<br>表西 恵 Ph.D.（カウンセリング心理学博士；おもにしめぐみ）<br>参考：{ext("http://www.apa.org/helpcenter/stress.aspx","http://www.apa.org/helpcenter/stress.aspx")}</p>' + BOOK,
 cur='services', lead='カウンセリング › 心身の健康とストレスの特徴、その対処法。')

PSY = ('<p><b>サイコロジスト（Psychologist）とは「心理学者」のことではありません</b></p>'
 '<p>心の専門家、「サイコロジスト」という職業をご紹介したいと思います。日本では馴染みの薄い職業ですが、アメリカでは一般的に心の悩み、心の病気を扱う専門家のことをいいます。この国でサイコロジストとして患者さんを診るには、日本でいう国家資格が必要です。この免許を取得するのは結構大変で、大学で心理学部または関連学部を卒業した後、大学院に進み博士号まで取ることが条件となっています。その間インターンなど各種の実習経験をつんで、卒業後にも更に一年間の臨床経験を経て、ようやく資格試験を受ける権利を手に入れます。ここまでで大学卒業後7年近くの年月を費やすことになります。各州が定める資格試験に合格すると、晴れてサイコロジストになります。</p>'
 '<p>アメリカはこの分野に大変重きを置いており、ゆえにサイコロジストになるためのハードルを大変高く設定しています。学校や企業が契約しているサイコロジストや、様々な悩みに個別に対応できるような専門分野を持つサイコロジストが存在します。アメリカよりも自殺者が圧倒的に多く、心の悩みやストレスなどに苦しんでいるひとがより沢山いると言われている日本が、この分野でアメリカよりも遥かに立ち遅れているという実態は理解に苦しみます（日本で心理療法を行う公認心理師は国家資格として認可されていますが、健康保険の適用にはまだまだ色々な制約があるようです。トレーニング内容も、それに要する時間も米国のサイコロジストほど厳しくはありません）。こういった制度面の遅れが日本で心理セラピーや心理アセスメントを馴染みの薄いものにしている原因なのかもしれません。</p>'
 '<p>一般的にサイコロジストの仕事内容は大きく二つに分かれます。心理セラピーと心理査定（アセスメント）です。アメリカではこれらは医療行為としてみなされており、ゆえに健康保険の利用も可能です。これらの業務内容をもう少し詳しくご説明したいと思います。</p>'
 '<h2>心理セラピーとは</h2><p>心理セラピーは、「問題を抱え生き辛さを感じている人の認知と行動に働きかけ、そこに望ましい変容をもたらすことを目指します」＊。ちょっと難しい表現ですが、つまり患者さんの心の悩み、心の病気に応じて、様々な科学的研究に基づいた治療方法を用いて患者さんの心理援助にあたる、サイコロジストのもっとも中核的な治療行為です。セラピストは患者さんが自らの物事の考え方、捉え方や行動を分析してより深く理解することを支援し、それに「自ら対処」できるようサポートします。</p>'
 '<p>心理セラピーはセラピストと患者さんの１対１形式で行われるのが一般的ですが、治療内容によってはカップル、家族、また同じ悩みを抱える人々があつまるグループ形式をとることもあります。対象となる問題は多岐にわたっており、例えば：</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['うつ病','不安症','出社・登校拒否','対人恐怖症','様々な要因によるPTSD(心的外傷後ストレス障害)','パニック障害','自殺願望','性格のお悩み','人間関係のお悩み','子育てのお悩み','夫婦関係に関するお悩み','その他様々なお悩み']) + '</ul>'
 '<p>サイコロジストは厳しい守秘義務を遵守しており、その為の規定の契約を結んだ上で各種治療行為を行いますので、相談内容が外に漏れることはありません。日本ではいまだに上記のような問題に対する社会偏見がありますが、日本の現状にかんがみるに、急速に変わっていかねばならないと強く感じています。アメリカでは皆さん気軽にサイコロジストや精神科医を訪れており、それが問題を未然に防いでいると言っても過言ではありません。</p>'
 '<h2>心理査定（アセスメント）とは</h2><p>「心理アセスメントとは種々の心理検査や心理・観察面接を通じて、個人の独自性や個別性の特徴や問題点の所在を明らかにする試みであり、そこで得られた所見は時には他の専門家ととも検討を行い、より望ましい援助の方法を探る材料とします」＊ 。これもまた難しい表現ですが、要するに心理査定は通常の面接では中々得られない潜在情報を各種テストによりできる限り収集し、診断とその後の治療に役立てます。アセスメントの対象は一般的に以下のような分野ですが、そのほかの問題であってもお気軽にご相談下さい。よい治療方法が見つかるかも知れません。</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['性格','知能','大脳機能','心理機能','職業適性','精神障害','注意欠陥多動障害（ＡＤＨＤ）','記憶、学習障害（ＬＤ）','心理発達障害、など']) + '</ul>'
 '<h2>サイコロジストの活動場所</h2><p>サイコロジストは専門性の高い職業でありながら、社会の様々な分野に浸透しています。例えば学校の相談室、病院、診療所、拘置所、少年院、刑務所、ナーシングホーム、企業など活動場所は多岐にわたります。</p>'
 '<h2>サイコロジストと精神科医（Psychiatrist, サイカイアトリスト）</h2><p>サイコロジストは精神科医とよく混同されます。この二つの職業の大きな違いは学位と心の病気へのアプローチの仕方にあります。上記のようにサイコロジストは博士号（Ph.D. かPsy.D.）を取得するのが条件ですが、精神科医は医師の資格(M.D., D.O.)が必要です。精神科医は一般的に心の病気に薬を用いて治療にあたりますが、サイコロジストは心理セラピーでアプローチします。症状の程度にもよりますが、セラピーと薬を両方合わせた治療法がより効果的だと現在では考えられています。サイコロジストと精神科医は時に同じ病院や診療所に所属しお互い協力して治療にあたることもあります。</p>'
 '<p class="kv">＊参考文献：日本臨床心理士資格認定協会ウェブサイト<br>表西 恵 Ph.D.（カウンセリング心理学博士；おもにしめぐみ）</p>' + BOOK)
sub('psychologist','サイコロジストとは','アメリカの心の専門家「サイコロジスト」の仕事（心理セラピー・心理アセスメント）と精神科医との違いを、表西恵 Ph.D.が解説します。', PSY, cur='services', lead='カウンセリング › アメリカの心の専門家「サイコロジスト」について。')

REPORT = ['人間ドックとは、生活習慣病の予防やがんの早期発見などを目的とした、総合的な健康診断です。人間ドックに含まれる検査の内容は施設によってさまざまですが、日本人に多い主要ながんや、動脈硬化由来の疾患の検診を、一般的な健康診断と組み合わせているところが多いようです。',
 'がん経験者のなかには、進行がんがみつかってから「毎年健診を受けていたのに…」と驚く人が多いのですが、通常の毎年実施される健康診断に、がん検診がほとんど含まれていません。がんは進行すると、肉体的にも精神的にも金銭的にも大変負担の大きな病気です。その為にも、毎年人間ドックを受けて、自覚症状が出る前に、早期発見・早期治療を心がけましょう。今回は、倉岡クリニックでの人間ドック体験レポートをお伝えしましょう。',
 '病院、殆どの人は嫌いです…よね？　なんとなく暗くて寒い、病人がいっぱいいて元気な自分まで病気になってしまいそう。先生も無愛想で一瞬しか相手にしてくれない。病院なんて痛い、臭い、汚いなんて思っているのは私だけでしょうか。',
 '今回は1年以上続く、喉周辺の痛みを見てもらいたく、胃カメラ（経鼻）で検査をして頂こうと、思い切って、新しく開業した倉岡クリニックに予約を入れさせて頂きました。ですが、病院嫌いの私は予約を入れた2週間ぐらい前から緊張が途切れませんでした。なんせ病院は嫌いですから。',
 '当日、倉岡クリニックに到着し、中に入ると受付のスタッフに暖かく迎えられた。あー、日本人は日本人のクリニックがアットホームって感じでいいですね。待合室も日本語のDVDが流れていてうれしい限りです。子連れの方には子供用の待合セクションもあり、塗り絵ができたり、遊べるスペースがあります。',
 'ここまでの私の個人的な第一印象＝綺麗、明るい、清潔！ということで、安心感をもって名前を呼ばれるまで待てました。名前を呼ばれるととても綺麗な着替え室に案内され、人間ドックの準備に備える。しかも人間ドックを受ける人専用のラウンジは景色も良く、日本語番組も見れて、検査の後ようだと思うのですが、コーヒーやチョコなどのお菓子も置いてあります。まるで空港のビジネスクラスラウンジみたいな感じです。',
 '一番の恐怖の胃カメラも、検査前にレオム先生が親切にこれから行われる段取りを細かく説明して下さいました。それにより、私の胃カメラに対する恐怖はかなり薄れました。だって、鼻から通す「胃カメラ」って聞くと、「えっ？」と思いませんか？しか、喉を通すよりはるかに楽だということが実体験から分かりました。この胃カメラ（経鼻）はまだアトランタには数件しかないそうです。最新技術を取り入れ、患者がいかに苦しまず、リラックスして検査を受けられるかは写真を見て頂ければすぐに分かるかと思います。アメリカでは全身麻酔をして喉から通すのが主流です。倉岡クリニック、苦しまないで検査してくれてありがとうございます！',
 '無知な私は、胃カメラだけかと思っていたら腹部超音波（肝、胆、膵、腎、脾）検査までして頂けました。人間ドックのパッケージD以上に含まれています。妊婦にしか使わないと思っていた超音波検査、色々な内臓が見えました。癌でも腫瘍でも全部見えてしまうそうです。なにかしこりや痛みを感じている方は是非見てもらうと良いかと思います。',
 'その他にも倉岡先生による問診、診察はもちろん、定番の体重、身長、血圧、体脂肪測定、視力、聴力検査もして頂きました。また胸部Ｘ線、心電図、潜血便検査、尿検査、血液検査などなど至れり尽くせりのコースでした。これだけ見て頂ければしばらく安心して人生を楽しめそうです。',
 '自分で想像する人間ドックとははるかに違う人間ドックでした。最新技術をとにかく取り入れ、いかに快適に検査が受けられるか、それが倉岡クリニックでした。',
 'しこりを見つけたり、痛みが発生してから病院に行くより、定期的に検診を受けて早期発見をすれば殆どの病気は完治します。皆さんも是非、３０代になったら検診をしてみたらいかがでしょうか？',
 '最後に、人間ドックでお世話になった倉岡先生、レオム先生、また教育の行き届いたスタッフ全員が、とても愛想良く、親切でした。病院嫌いの私も、ここだったら是非今後もお世話になりたいと思いました。お世辞抜きです。倉岡クリニックのスタッフの皆様、どうもありがとうございました。']
sub('report','人間ドックの勧め・体験レポート','倉岡クリニックで人間ドックを受けた方による体験レポート。胃カメラ（経鼻）、腹部超音波、問診・各種検査の様子をご紹介します。',
 ''.join(f'<p>{p}</p>' for p in REPORT) + '<p style="text-align:right">（佐藤弘康）</p><p><a href="ningendoc.html">人間ドックのパッケージを見る ›</a></p>',
 cur='ningendoc', lead='倉岡クリニックで人間ドック体験レポート', im='report', alt='人間ドック体験レポート')

# --- オンライン診療
TSTEP = [('当日 1','5分前にサインイン','予約時間5分前までに doxy.me にサインインして待機。','<p>予約時間5分前までに下記の方法で doxy.me にサインインして待機してください。</p>'),
 ('当日 2','Room URL を入力','各院のURLをアドレスバーに入力します。','<p>倉岡クリニックの Room URL をアドレスバーに入力（予約なしでの診察はできません。予約時間外でのURL使用はご遠慮ください。）</p><ul><li>アトランタ医院：https://doxy.me/kuraoka</li><li>オハイオ医院：https://doxy.me/miyazaki（カウンセリング：https://doxy.me/omonishi）</li><li>ダラス医院：https://doxy.me/kuraoka</li></ul>'),
 ('当日 3','カメラとマイクをオン','図に沿ってカメラとマイクをオンにします。','<p>図に沿ってカメラとマイクをオンにしてください。</p>'),
 ('当日 4','名前を入力して Check In','ローマ字でフルネームを入力し、Check In をクリック／タップ。','<p>ローマ字でフルネームを入力 → Check In をクリック／タップしてください。</p>')]
t_body = ph('オンライン診療（Tele-Medicine）','パソコン・スマートフォン・タブレット等のビデオ通話機能を用いてオンラインで行う診察です。', im='hero-tele', alt='オンライン診療も行っています')
t_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>オンライン診療（Tele-Medicine）とは？</h2><p>パソコン・スマートフォン・タブレット等のビデオ通話機能を用いてオンラインで行う診察です。『Doxy.me』という診療サイトのシステムを利用しての遠隔診察なので、以下の端末とそれに応じた動作環境を整えていただければ、簡単に受診いただけます。</p>'
 '<ul><li>完全予約制（予約なしでの診察はできません。必ずお電話でご予約ください）</li><li>カメラとマイク付きのパソコン、スマートフォン、またはタブレット</li></ul>'
 '<h2>予約方法（完全予約制）</h2><h3>当院で診察を受けたことがない方</h3><ol><li>当院までお電話ください。仮予約としてまず予約日を確保します。</li><li>「新患登録書」、「問診表」を<a href="forms.html">ダウンロード</a>、記入していただき、Emailで各医院まで送付していただきます。<br>'
 '書類送付先　アトランタ医院：<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>　オハイオ医院：<a href="mailto:ohio@kuraokaclinic.com">ohio@kuraokaclinic.com</a>　ダラス医院：<a href="mailto:dallas@kuraokaclinic.com">dallas@kuraokaclinic.com</a></li>'
 '<li>ご登録いただいたEmail Addressに当院から遠隔診察説明書が届きましたら、予約完了となります。</li></ol><h3>当院ですでに診察を受けたことがある方</h3><p>当院までお電話ください。</p>'
 '<h2>こういう場合にオススメ！</h2><ul><li>日本語で診察を受けたいけど近くに日本語で受診できる機関がない！</li><li>忙しくて通院する時間がないけど調子が悪い！</li><li>子供が小さくてゆっくり診察時間が取れない！</li><li>運転に自信がない！</li></ul>'
 '<h2>診察料</h2><p>通常の来院時の診察と同様、診察費がかかります。遠隔診療の保険適用の可否は、保険会社、保険のプランにより異なりますので、直接保険会社へお問い合わせください。保険をお持ちでない方は、お問い合わせください。</p>'
 '<h2>＊注意書き</h2><p>症状によっては、遠隔診察が不可能な場合があります。血液検査やレントゲン等の検査が必要であれば、ご自宅近くの検査機関に行ってもらうことも可能です。お薬が処方された場合は、患者様が指定いただいた薬局に処方せんを電子送信します。</p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>診察当日の流れ</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('tsteps', n, t, ds, dt) for n, t, ds, dt in TSTEP) +
 f'</div><figure style="margin:28px 0 0;background:#fff;border-radius:var(--r);overflow:hidden">{img("tele-how","doxy.me のチェックイン手順（カメラとマイクをオンにし、ローマ字でフルネームを入力してCheck In）")}</figure></div></section>' + cta_band())
page('telemedicine','オンライン診療','倉岡クリニックのオンライン診療（Tele-Medicine）。Doxy.meを使ったビデオ通話での診察。完全予約制、予約方法・当日の流れ・診察料・注意事項のご案内。', t_body, 'telemedicine')

# --- 書類
f_cards = ''
for c in CLINICS:
    links = ''.join(f'<a href="{UP}{p}" target="_blank" rel="noopener"><span>{t}{f"<small>{s}</small>" if s else ""}</span>{DL}</a>' for t, s, p in FORMS[c['id']])
    f_cards += f'<div class="rv"><h2 style="font-size:20px;margin:0 0 12px">{c["name"]}</h2><div class="dl">{links}</div><p class="kv" style="margin-top:10px">＊Eメールでの書類の送付先：<a href="mailto:{c["mail"]}">{c["mail"]}</a></p></div>'
sub('forms','各種書類','倉岡クリニック各医院（アトランタ・ダラス・オハイオ）の患者様登録用紙、問診票、人間ドック申し込み用紙（PDF）のダウンロード。',
 f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-l">{f_cards}</div>'
 '<p class="kv" style="margin-top:24px">＊もしPDFファイルが表示またはダウンロードされない場合は、このページ画面をリロード（リフレッシュ）してください。</p></div></section>',
 cur='forms', lead='それぞれの書類をクリックしてPDFファイルをダウンロードしてください。ディバイス上で記入してプリントするか、プリントをしてご記入の上お持ちください。または、下記メールアドレスまでお送りください。', aside=False)

# --- 保険
TRAVEL = ['AIU','東京海上日動火災保険','三井住友保険','損保日本興亜','JI','アイオイ','プレステージ']
ATL_INS = ['Blue Cross Blue Shield (PPO, POSのみ　※HMOはネットワーク外扱い)','Cigna','Aetna','Humana','Ambetter','First Health']
OH_INS = ['UHC','UMR','Surest']
h_body = ph('保険の取り扱いについて','倉岡クリニックでは、下記の健康保険をご利用頂けます。')
h_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap">'
 '<div class="note prose rv" style="background:var(--brand-l);color:#11506f;border-radius:var(--r-s);padding:16px 20px;max-width:none">[お知らせ] 当院は今までのネットワーク保険に加えて昨年12月５日より新しくCigna、Aetna、UHCと医療保険の契約を結び、In Networkとなりました。(アトランタ医院のみ)</div>'
 '<div class="grid g-2" style="margin-top:24px">'
 + card_tx('ins','日本の保険','日本の海外旅行者保険','日本で購入された海外旅行者保険はキャッシュレスでご利用いただけます。',
   '<p>下記の日本で購入された海外旅行者保険はキャッシュレスでご利用いただけます。（代理請求サービス）</p><ul>' + ''.join(f'<li>{x}</li>' for x in TRAVEL) + '</ul><p><b>＊健診、予防接種、持病は対象外となります。</b></p>')
 + card_tx('ins','アメリカの保険','ネットワーク内・外について','当院と保険会社との間に契約があれば「ネットワーク内」になります。',
   '<p>当院と保険会社との間に契約があれば「ネットワーク内」になり、契約のないその他の保険会社は「ネットワーク外」になります。</p><p>＊ネットワーク外の保険をお持ちの方でも加入されているプランにより保険会社より支払いがある場合もあります。</p><p>＊その他の保険に付いては、お電話やEメールでお問い合せください。</p>')
 + card_tx('ins','アトランタ医院','ネットワーク内の保険','Blue Cross Blue Shield (PPO, POS)、Cigna、Aetna、Humana、Ambetter、First Health',
   '<ul>' + ''.join(f'<li>{x}</li>' for x in ATL_INS) + '</ul><p>＊その他の保険に付いては、お電話やEメールでお問い合せください。</p><p>＊ネットワーク外の保険をお持ちの方でも加入されているプランにより保険会社より支払いがある場合もあります。</p><p class="kv">770-980-0000／info@kuraokaclinic.com</p>')
 + card_tx('ins','オハイオ医院','ネットワーク内の保険','UHC、UMR、Surest',
   '<ul>' + ''.join(f'<li>{x}</li>' for x in OH_INS) + '</ul><p>＊その他の保険に付いては、お電話やEメールでお問い合せください。</p><p class="kv">614-766-5500／ohio@kuraokaclinic.com</p>')
 + card_tx('ins','ダラス医院','保険について','お電話又はEメールにてお問合せください。','<p>お電話又はEメールにてお問合せください。</p><p class="kv">972-306-0808／dallas@kuraokaclinic.com</p>')
 + '</div><div class="prose" style="margin-top:32px"><h2>日本の海外旅行者保険（キャッシュレス対象）</h2><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in TRAVEL) + '</ul><p>＊健診、予防接種、持病は対象外となります。</p></div></div></section>' + cta_band())
page('hoken','保険の取り扱いについて','倉岡クリニックの保険の取り扱い。日本の海外旅行者保険はキャッシュレスで利用可能。アトランタ医院・オハイオ医院のネットワーク内保険のご案内。', h_body, 'hoken')

# --- ロケーション
l_sec = ''
for c in CLINICS:
    w, h = isize(c['img'])
    l_sec += (f'<section class="sec{" alt" if c["id"]=="dallas" else ""}" id="{c["id"]}"><div class="wrap split"><div class="rv">'
              f'<h2 style="font-size:clamp(22px,3vw,32px);margin-bottom:12px">{c["name"]}</h2>{clinic_detail(c)}'
              f'<p style="margin-top:16px"><a class="btn btn-p" href="{telhref(c["tel"])}">{PHONE}{c["tel"]}</a></p></div>'
              f'<div class="rv"><div style="border-radius:var(--r);overflow:hidden;margin-bottom:14px">{img(c["img"], c["name"] + "のスタッフ")}</div>'
              f'<iframe class="map" title="{c["name"]}の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={c["map"]}&t=m&z=12&output=embed&iwloc=near"></iframe></div></div></section>')
jump = '<div class="wrap" style="padding-bottom:8px"><div class="chips" style="margin:0">' + ''.join(f'<a class="btn btn-g" href="#{c["id"]}">{c["name"]}</a>' for c in CLINICS) + '</div></div>'
page('location','ロケーション','倉岡クリニック アトランタ医院（Marietta, GA）、ダラス医院（Carrollton, TX）、オハイオ医院（Columbus, OH）の住所・電話・診察時間・地図。',
     ph('ロケーション', HOLIDAY) + jump + l_sec + cta_band(), 'location')

# --- 当院について / スタッフ
s_body = ph('当院について','日本人医師とスタッフが、日本語で丁寧にご説明しますので、安心です。', im='staff-atlanta', alt='倉岡クリニック アトランタ医院のスタッフ')
s_body += (f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap"><p class="lead rv">倉岡クリニックは、ジョージア州とテキサス州、オハイオ州やその近隣州にお住まいの日本人の方々に、一般内科と小児科の診察と治療、人間ドックや各種検診、ペインクリニック、禁煙外来などを提供しております。日本人医師とスタッフが、日本語で丁寧にご説明しますので、安心です。日本の旅行者保険をお持ちの方は、キャッシュレスでご利用いただけます。オンラインで行う便利な遠隔診療もおこなっております。</p></div></section>'
 f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>医師・スタッフ</h2><p>カードを開くと経歴をご覧いただけます。</p></div></div><div class="grid g-p">{doctor_cards()}</div>'
 f'<div style="display:flex;align-items:center;gap:14px;margin-top:24px">{img("abim-badge","American Board of Internal Medicine 認定バッジ")}<p class="kv" style="margin:0">倉岡真紀医師：The American Board of Internal Medicine certified</p></div></div></section>'
 f'<section class="sec"><div class="wrap"><div class="sec-hd"><div><h2>各医院のご案内</h2></div><a class="more" href="location.html">ロケーション ›</a></div><div class="grid g-l">{clinic_cards("clinic-about")}</div>'
 f'<p class="kv" style="margin-top:20px">メディカルスパ：{ext(SPA,"AdvancedMD Aesthetics of Atlanta（別サイト）")}</p></div></section>' + cta_band())
page('staff','当院について・医師紹介','倉岡クリニックについて。倉岡真紀医師、レオム マーク医師、ムーン・ステファニーPA-C、宮崎郁医師、表西恵Ph.D.、提携医の松木隆志医師の経歴と、アトランタ・ダラス・オハイオ各医院のご案内。', s_body, 'staff')

# --- 診療科目（一覧）
sv_body = ph('診療科目', '日本語と英語で、一般内科・小児科の診察と治療、人間ドックや各種検診、予防接種、ペイン・クリニック、禁煙外来、カウンセリング、オンライン診療を行っています。', crumb=True)
sv_body += f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-s">{services_cards("svc-page")}</div></div></section>' + cta_band()
page('services', '診療科目', '倉岡クリニックの診療科目一覧。一般内科・小児科、人間ドック、婦人科・小児科検診、予防接種、ペイン・クリニック、禁煙外来、カウンセリング、オンライン診療。', sv_body, 'services')

# --- 求人
sub('careers','求人情報','倉岡クリニック オハイオ医院のスタッフ募集。',
 '<h2>オハイオ医院</h2><p>アシスタント業務ができる方を募集しています。ご興味がある方は<a href="mailto:nami@kuraokaclinic.com">nami@kuraokaclinic.com</a>まで、履歴書をお送りください。</p>',
 lead='オハイオ医院ではスタッフを募集しています。')

print('built', sorted(p.name for p in OUT.glob('*.html')))

# =====================================================================
# ENGLISH (/home-en/): the clinic's own English from the existing page. Only changes: dashes between words removed, spelling typos fixed.
EN_HOURS = {
 'atlanta': [('Monday, Tuesday, Thursday, Friday','8:30 AM to 4:30 PM'),('Saturday','8:30 AM to Noon'),('Wednesday, Sunday and Holidays','Closed')],
 'dallas': [('Monday to Friday','8:30 AM to 4:30 PM'),('Saturday, Sunday and Holidays','Closed')],
 'ohio': [('Monday, Tuesday, Wednesday, Friday','8:30 AM to 4:30 PM'),('Saturday','8:30 AM to Noon'),('Thursday, Sunday and Holidays','Closed')],
}
EN_LOC = {'atlanta':('Atlanta location','770.980.0000','770.217.4164','1640 Powers Ferry Road SE • Bldg. 30, Suite 100<br>Marietta, GA 30067',''),
 'dallas':('Dallas location','972.306.0808','678.890.8291','3012 E. Hebron Pkwy. • Suite 104<br>Carrollton, TX 75010',''),
 'ohio':('Ohio location','614.766.5500','614.489.6391','1151 Bethel Road, Suite 101<br>Columbus, OH 43220','Ohio office has moved.* Please enter through the right door of the main entrance on the road side, take the elevator down to the first floor, and proceed to the right.')}

def en_hours(cid):
    return '<table class="hours"><tbody>' + ''.join(f'<tr{" class=off" if v=="Closed" else ""}><td>{d}</td><td>{v}</td></tr>' for d, v in EN_HOURS[cid]) + '</tbody></table>'

def en_clinic_detail(c):
    n, tel, fax, addr, note = EN_LOC[c['id']]
    s = (f'<p class="stline">{state_svg(c["st"], c["state_en"])}<span>{c["state_en"]}</span></p><p class="kv">{addr}</p>'
         f'<p class="kv">Phone: <a href="{telhref(c["tel"])}">{tel}</a>　FAX: {fax}<br>Email: <a href="mailto:{c["mail"]}">{c["mail"]}</a></p>'
         f'<h3 style="font-size:15px;margin:14px 0 0">Hours</h3>{en_hours(c["id"])}')
    if note: s += f'<p class="kv" style="margin-top:8px">{note}</p>'
    s += f'<p class="kv" style="margin-top:12px">{ext("https://www.google.com/maps/search/?api=1&query=" + c["map"], "Google Maps")}　{ext(c["fb"], "Facebook")}</p>'
    return s

def callpop_en():
    rows = ''.join(f'<div class="cp-row"><b>{EN_LOC[c["id"]][0]}</b><small>{EN_HOURS[c["id"]][0][0]}: {EN_HOURS[c["id"]][0][1]}</small><a class="tel" href="{telhref(c["tel"])}">{PHONE}{EN_LOC[c["id"]][1]}</a></div>' for c in CLINICS)
    return (f'<div class="callpop" id="callpop" role="dialog" aria-label="Appointment"><h3>Please call to make an appointment.</h3>{rows}'
            f'<p class="cp-note">Email: <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>, <a href="mailto:dallas@kuraokaclinic.com">dallas@kuraokaclinic.com</a>, <a href="mailto:ohio@kuraokaclinic.com">ohio@kuraokaclinic.com</a></p></div>')

def header_en():
    items = [('#services','Services'),('#insurance','Insurance'),('#about','About Us'),('#doctors','Doctors'),('#locations','Locations')]
    nav = ''.join(f'<a href="{h}">{t}</a>' for h, t in items) + '<a class="lang" href="index.html" lang="ja">日本語</a>'
    sheet = ''.join(f'<a class="m" href="{h}">{t}</a>' for h, t in items) + '<a class="m" href="index.html" lang="ja">日本語</a>' + ext(SPA, 'Medical Spa ↗', 'm')
    return (f'<header class="hd" data-lang="en"><div class="hd-in"><a class="logo" href="en.html" aria-label="Kuraoka Clinic">{img("logo", "Kuraoka Clinic", lazy=False)}</a>'
            f'<nav class="nav" aria-label="Menu">{nav}</nav>'
            f'<button class="cta" type="button" data-call aria-expanded="false" aria-controls="callpop">{PHONE}<span>Appointment</span></button>'
            f'<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sheet">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            f'</div></header><nav class="sheet" id="sheet" aria-label="Menu">{sheet}</nav>{callpop_en()}')

def footer_en():
    cl = ''.join(f'<div><h4>{EN_LOC[c["id"]][0]}</h4><ul><li><a href="{telhref(c["tel"])}">{EN_LOC[c["id"]][1]}</a></li><li><a href="mailto:{c["mail"]}">{c["mail"]}</a></li><li>{ext(c["fb"], "Facebook")}</li></ul></div>' for c in CLINICS)
    return (f'<footer class="ft"><div class="ft-grid"><div class="fl">{img("logo", "Kuraoka Clinic")}<p>{EN_ABOUT}</p></div>{cl}'
            f'<div><h4>Medical Spa</h4><ul><li>{ext(SPA, "VISIT WEBSITE")}</li><li><a href="index.html" lang="ja">日本語</a></li></ul></div></div>'
            f'<div class="cr"><span>Copyright © 2026 Kuraoka Clinic. All Rights Reserved</span>{CREDIT("https://silverfoxpro.com/")}</div></footer>')

EN_INTRO = 'Kuraoka Clinic provides general internal medicine and pediatric services, including regular adult medical examinations, pediatric examinations, gynecological examinations, smoking cessation clinic, pain clinics, and counseling. Our clinic offers cutting edge medical care in Georgia, Ohio, Texas and Online Telemedicine.'
EN_ABOUT = 'Kuraoka Clinic is a state of the art medical service that provides general internal medicine and pediatric examinations and treatments, complete medical checkups, pediatric checkups, gynecological examinations, smoking cessation outpatient clinics, pain clinics, and counseling in both Japanese and English. Currently, we have clinics in Georgia, Ohio, and Texas to help Japanese people living in the United States manage their health.'
EN_SVC = [
 ('hero-family','Internal Medicine &amp; Pediatrics','Please contact us if you or your family member have any concern about your health.',
  '<p>Please contact us if you or your family member have flu like symptoms, concern about lifestyle related diseases such as hypertension, diabetes, hyperlipidemia, etc., experience any allergy symptoms such as hives and asthma, have pain or discomfort in your stomach, or have any concern about your health.</p>'),
 ('hero-tele','Telemedicine','Please call us for more details about our Telemedicine services.',
  '<p>Telemedicine allows our doctors to evaluate, diagnose and treat patients in remote locations using online video communication system. It allows patients to access medical expertise quickly, efficiently at home or work without travel. Please call us for more details about our Telemedicine services.</p>'
  '<ul><li>Please call <a href="tel:+17709800000">770-980-0000</a> to make an appointment.</li><li>Please go to <a href="https://doxy.me/kuraoka" target="_blank" rel="noopener">https://doxy.me/kuraoka</a> on your phone, computer, or tablet. *This link is for patients in GA only.</li><li>Please make sure that your camera and your microphone are both enabled.</li><li>Please type in your name and click check in.</li></ul>'),
 ('dock','Annual Physical Preventive Care','It is very important to have wellness visits and standard immunizations for your health.',
  '<p>It is very important to have wellness visits and standard immunizations for your health. We provide adult screenings for blood pressure, cancer, cholesterol, depression, obesity, diabetes, and gynecology screenings; pediatric screenings for developmental disorders, depression and obesity.</p>'),
 ('pain','Pain Clinic','We provide interventional pain management at our clinic.',
  '<p>We provide interventional pain management at our clinic. This approach relies on treatments that intervene in the transmission of pain signals within the body. It reduces the need for surgery, and allows patients to return to their normal lives, in many of cases right after the treatment.</p>'),
 ('en-counselling','Counselling','We provide counseling for individuals, couples, and families.',
  '<p>We provide counseling for individuals, couples, and families, including learning disabilities, and diagnosis of ADHD for children. Please consult our specialists for problems of work, family and relationships, depression, stress, anxiety, trauma, abuse, PTSD, panic attacks, addiction, domestic violence and etc.</p>'),
 ('kinen','Smoking Cessation Clinic','Stopping smoking and lower risk for lung cancer, heart disease, stroke, and peripheral vascular disease.',
  '<p>Stopping smoking and lower risk for lung cancer, heart disease, stroke, and peripheral vascular disease. We provide an easy, effective and intensive treatments to smokers motivated to quit and to be treated dependence ensuring a higher success rate, but also treats “difficult” patients.</p>'),
]
EN_DOCS = [
 ('dr-kuraoka','MAKI KURAOKA RHEAUME, M.D.','',[('EDUCATIONS','Hyogo Ikadaigaku, Medical School, 1999<br>Atlanta Medical Center, Residency, 2005'),('CERTIFICATIONS','American Board of Internal Medicine'),('LANGUAGE','English, Spanish &amp; Japanese')]),
 ('dr-rheaume','MARK RHEAUME, M.D.','',[('EDUCATIONS','University of Tennessee College of Medicine 2002<br>Emory University, Residency, 2007'),('CERTIFICATIONS','Diagnostic Radiology by the American Board of Radiology'),('LANGUAGE','English &amp; Japanese')]),
 ('dr-miyazaki','KAORU MIYAZAKI, M.D.','OHIO',[('EDUCATIONS','Ohio State University College of Medicine &amp; Public Health, 2010<br>Riverside Methodist Hospital, Residency, 2013'),('CERTIFICATIONS','Am Bd Family Medicine, 2013'),('LANGUAGE','English &amp; Japanese')]),
 ('pa-moon','STEPHANIE MOON, PA-C','ATLANTA',[('EDUCATIONS','University of Georgia with a Bachelor’s degree in Microbiology, minoring in Korean, and graduating with Magna Cum Laude honors.<br>Master’s degree in Physician Assistant (PA) from Mercer University.'),('LANGUAGES','English &amp; Japanese')]),
 ('dr-omonishi','MEGUMI OMONISHI, PH.D.','OHIO',[('EDUCATIONS','Southern Arkansas University<br>Central Arkansas University, Master in Psychology<br>Georgia State University, Doctor of Psychology<br>Tennessee University Health Science Center, Internship'),('LANGUAGES','English &amp; Japanese')]),
 ('dr-matsuki','TAKASHI MATSUKI, M.D.','GA &amp; TX',[('CERTIFICATIONS','Board Certified in Psychiatry by the American Board of Psychiatry and Neurology<br>Assistant Professor of Psychiatry, Icahn School of Medicine at Mount Sinai<br>Medical Director, Attending Psychiatrist, Mount Sinai St. Luke’s and West Hospitals, Comprehensive Psychiatric Emergency Program'),('LANGUAGES','English &amp; Japanese')]),
]
LANG[0] = 'en'
en_hero = (f'<section class="hero" aria-label="Kuraoka Clinic"><div class="hero-track"><div class="slide">{img("hero-family", "Kuraoka Clinic", lazy=False)}'
           f'<div class="slide-tx"><h1 style="font-size:clamp(30px,4.6vw,52px);font-weight:700;line-height:1.15">Kuraoka Clinic</h1>'
           f'<p>Georgia · Ohio · Texas · Online Telemedicine</p><button class="btn btn-p" type="button" data-call>Please call to make an appointment</button></div></div></div></section>')
en_cta_tels = ''.join(f'<a href="{telhref(c["tel"])}"><small>{EN_LOC[c["id"]][0]}</small>{EN_LOC[c["id"]][1]}</a>' for c in CLINICS)
en_body = f"""{en_hero}
<section class="sec"><div class="wrap"><p class="lead rv">{EN_INTRO}</p></div></section>
<section class="sec alt" aria-labelledby="up-h"><div class="wrap"><div class="sec-hd"><div><h2 id="up-h">Updates</h2></div></div><div class="grid g-2">
{card_ph('en-up','spa','Medical Spa Division','Using a variety of medical esthetic equipment, we offer a wide range of cosmetic treatments.','<p>Using a variety of medical esthetic equipment, we offer a wide range of cosmetic treatments, from skin concerns such as blemishes to improving sagging, lifting, hair removal, removing tattoos and more.</p>', ey='Updates', href=SPA, label='VISIT WEBSITE ↗', glass=False)}
{card_ph('en-up','hair','Now Medical Spa Division offers Hair Transplant','For more information please VISIT WEBSITE.','<p>Now Medical Spa Division offers Hair Transplant. For more information please visit website.</p>', ey='Updates', href='https://advancedmdaesthetics.com/hair-loss/', label='VISIT WEBSITE ↗', glass=False)}
</div></div></section>
<section class="sec" id="services" aria-labelledby="sv-h"><div class="wrap"><div class="sec-hd"><div><h2 id="sv-h">Services</h2></div></div>
<div class="grid g-l">{''.join(card_ph('en-svc', im, t, ds, dt, fig=('fit' if im=='en-counselling' else '')) for im, t, ds, dt in EN_SVC)}</div></div></section>
<section class="sec alt" id="insurance" aria-labelledby="in-h"><div class="wrap"><div class="sec-hd"><div><h2 id="in-h">Insurance</h2></div></div><div class="grid g-2">
{card_tx('en-ins','In Network','ATLANTA OFFICE','In Network: Blue Cross Blue Shield (PPO &amp; POS), Cigna, Aetna, UHC, Humana, Ambetter, First Health','<p>In Network:</p><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['Blue Cross Blue Shield (PPO &amp; POS)','Cigna','Aetna','UHC','Humana','Ambetter','First Health']) + '</ul><p>Please contact us about other insurances.</p>')}
{card_tx('en-ins','Insurance','OHIO OFFICE &amp; TEXAS OFFICE','Please contact each clinic about insurance.','<p>Please contact each clinic about insurance.</p><p class="kv">Dallas 972.306.0808 · Ohio 614.766.5500</p>')}
</div></div></section>
<section class="sec" id="about" aria-labelledby="ab-h"><div class="wrap"><div class="sec-hd"><div><h2 id="ab-h">About Us</h2></div></div><p class="lead rv">{EN_ABOUT}</p></div></section>
<section class="sec alt" id="doctors" aria-labelledby="dr-h"><div class="wrap"><div class="sec-hd"><div><h2 id="dr-h">Doctors</h2></div></div><div class="grid g-p">
{''.join(card_ph('en-doc', im, n, '', ''.join(f'<p><b>{k}:</b><br>{v}</p>' for k, v in rows), ey=role, portrait=True, alt=n) for im, n, role, rows in EN_DOCS)}
</div></div></section>
<section class="sec" id="locations" aria-labelledby="lc-h"><div class="wrap"><div class="sec-hd"><div><h2 id="lc-h">Locations</h2></div></div><div class="grid g-l">
{''.join(card_ph('en-loc', c['img'], EN_LOC[c['id']][0], f'{c["city"]}, {c["region"]}<br>{EN_HOURS[c["id"]][0][0]}: {EN_HOURS[c["id"]][0][1]}', en_clinic_detail(c), ey=c['state_en'], alt=EN_LOC[c['id']][0], badge=state_svg(c['st'], c['state_en'])) for c in CLINICS)}
</div></div></section>
<section class="sec" aria-labelledby="cta-h"><div class="wrap"><div class="band-cta rv"><div><h2 id="cta-h">Please call to make an appointment.</h2></div><div class="tels">{en_cta_tels}</div></div></div></section>"""
page('en', 'Kuraoka Clinic', EN_INTRO, en_body)
LANG[0] = 'ja'

if WPMODE:
    import hashlib as _h
    css = '@import url("https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap");\n' + (ROOT/'assets'/'style.css').read_text(encoding='utf-8')
    js = (ROOT/'assets'/'app.js').read_text(encoding='utf-8')
    data = {'version': VER, 'css': css, 'js': js, 'pages': WP_PAGES, 'lang': WP_LANG}
    (OUT/'wp').mkdir(parents=True, exist_ok=True)
    (OUT/'wp'/'data.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    print('wp export', len(WP_PAGES), 'pages', sorted(WP_PAGES))
