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
CUR = ['index']
def PAIR(slug):
    if slug.startswith('en'): return 'index' if slug == 'en' else slug[3:]
    return 'en' if slug == 'index' else 'en-' + slug
def GO(): return 'Learn More' if LANG[0] == 'en' else '詳しく見る'
def CREDIT(url):
    return (f'<span class="credit">Website designed &amp; developed by <a href="{url}" target="_blank" rel="noopener">'
            f'<span class="nobr">Silver Fox Production ATL, Inc.</span></a></span>')
STATE_D = {"ga": "M8.7,2.4 L52.4,2.0 L48.7,6.3 L58.6,11.9 L67.9,27.7 L75.4,38.0 L83.5,52.5 L91.3,63.4 L87.0,70.1 L81.2,90.8 L76.6,90.8 L71.1,98.0 L68.1,93.7 L21.8,90.8 L19.3,84.8 L17.4,79.0 L18.5,64.1 L21.3,58.7 L16.2,46.5Z", "tx": "M28.3,4.7 L50.6,4.7 L50.6,21.2 L56.5,24.1 L64.5,24.8 L73.2,26.3 L81.7,26.9 L91.0,29.0 L94.3,29.8 L94.3,43.0 L98.0,49.9 L96.5,59.4 L95.7,62.6 L89.6,64.3 L83.6,69.7 L76.6,74.0 L69.9,82.2 L69.6,90.6 L71.5,94.4 L68.7,95.3 L63.5,93.4 L57.2,90.3 L54.1,81.2 L49.8,76.0 L43.6,65.2 L38.4,61.8 L32.4,62.0 L27.8,68.7 L21.7,66.2 L17.9,63.6 L16.1,58.9 L13.7,54.2 L5.6,48.0 L2.7,44.8 L2.0,43.0 L28.2,42.9Z", "oh": "M5.4,9.6 L33.8,8.8 L41.7,12.5 L49.6,16.3 L70.1,15.0 L79.6,8.2 L94.6,2.0 L94.6,38.2 L91.4,39.9 L92.9,47.4 L87.9,63.7 L79.6,72.3 L70.5,75.3 L68.0,80.4 L63.1,83.1 L59.3,93.7 L51.5,98.0 L46.9,94.2 L37.2,92.6 L29.1,92.9 L21.4,88.8 L15.8,82.0 L5.4,79.6Z"}
def state_svg(k, label=''):
    return (f'<svg class="st" viewBox="0 0 100 100" role="img" aria-label="{E(label)}"><path d="{STATE_D[k]}"/></svg>')

# ---------- clinics ----------
CLINICS = [
 dict(id='atlanta', name='アトランタ医院', en='Atlanta', tel='770-980-0000', fax='770.217.4164', mail='info@kuraokaclinic.com',
      addr='1640 Powers Ferry Road SE • Bldg. 30, Suite 100<br>Marietta, GA 30067', street='1640 Powers Ferry Road SE, Bldg. 30, Suite 100', city='Marietta', region='GA', zip='30067',
      hours=[('月曜日','08:30 - 16:30'),('火曜日','08:30 - 16:30'),('水曜日','休診'),('木曜日','08:30 - 16:30'),('金曜日','08:30 - 16:30'),('土曜日','08:30 - 12:00'),('日曜日','休診')],
      short='<span class="nobr">月・火・木・金 8:30–16:30</span>／<span class="nobr">土 8:30–12:00</span>', fb='https://www.facebook.com/KuraokaClinic', img='staff-atlanta', st='ga', state_en='Georgia',
      map='kuraoka%20clinic%20atlanta', note='', state='ジョージア州'),
 dict(id='dallas', name='ダラス医院', en='Dallas', tel='972-306-0808', fax='678.890.8291', mail='dallas@kuraokaclinic.com',
      addr='3012 E. Hebron Pkwy. • Suite 104<br>Carrollton, TX 75010', street='3012 E. Hebron Pkwy., Suite 104', city='Carrollton', region='TX', zip='75010',
      hours=[('月曜日','09:00 - 16:00'),('火曜日','09:00 - 16:00'),('水曜日','09:00 - 16:00'),('木曜日','09:00 - 16:00'),('金曜日','09:00 - 16:00'),('土曜日','休診'),('日曜日','休診')],
      short='月〜金 9:00–16:00', fb='https://www.facebook.com/profile.php?id=100063895420030', img='staff-dallas', st='tx', state_en='Texas',
      map='kuraoka%20clinic%20dallas', note='', state='テキサス州'),
 dict(id='ohio', name='オハイオ医院', en='Ohio', tel='614-766-5500', fax='614-489-6391', mail='ohio@kuraokaclinic.com',
      addr='1151 Bethel Road • Suite 101<br>Columbus, OH 43220', street='1151 Bethel Road, Suite 101', city='Columbus', region='OH', zip='43220',
      hours=[('月曜日','08:30 - 16:30'),('火曜日','08:30 - 16:30'),('水曜日','08:30 - 16:30'),('木曜日','休診'),('金曜日','08:30 - 16:30'),('土曜日','08:30 - 12:00'),('日曜日','休診')],
      short='<span class="nobr">月・火・水・金 8:30–16:30</span>／<span class="nobr">土 8:30–12:00</span>', fb='https://www.facebook.com/profile.php?id=100065647113148', img='staff-ohio', st='oh', state_en='Ohio',
      map='kuraoka%20clinic%20ohio', note='移転先の上記住所で診療しています。＊道路側にある正面玄関の右側のドアから入り、エレベーターで1階に降りて、右に進んでください。', state='オハイオ州'),
]
HOLIDAY = 'アメリカの主な祝日は休診です。'
CL_ROOMS = {'atlanta':[('','https://doxy.me/kuraoka')], 'dallas':[('','https://doxy.me/nakashima')],
            'ohio':[('','https://doxy.me/miyazaki'),('カウンセリング|Counseling','https://doxy.me/omonishi')]}
def clinic_rooms(c, en=False):
    rows = ''
    for lab, u in CL_ROOMS[c['id']]:
        l = lab.split('|')[1 if en else 0] if lab else ''
        btn = ('Join Visit' if en else '診察ルームを開く') + (f'（{l}）' if l and not en else (f' ({l})' if l else ''))
        rows += (f'<div class="cr-row"><code class="room-url">{u}</code><div class="room-acts">'
                 f'<a class="btn btn-p" href="{u}" target="_blank" rel="noopener">{btn}</a>'
                 f'<button class="btn btn-w room-copy" type="button" data-copy="{u}" data-done="{"Copied" if en else "コピーしました"}">{"Copy Link" if en else "リンクをコピー"}</button></div></div>')
    h = 'Join Your Video Visit' if en else 'オンライン診療の診察ルーム'
    n = ('Telemedicine is by appointment only. Please join 5 minutes before your scheduled time.' if en else '完全予約制です。予約時間の5分前に開いてください。')
    more = ('<a href="en-telemedicine.html">How Telemedicine Works ›</a>' if en else '<a href="telemedicine.html">オンライン診療の流れ ›</a>')
    return f'<div class="cl-room"><h3>{h}</h3>{rows}<p class="room-note">{n}　{more}</p></div>'
def telhref(t): return 'tel:+1' + t.replace('-', '').replace('.', '')

FORMS = {
 'atlanta': [('患者登録票','初診の方、登録内容に変更がある方のみ','2026/08/Registration-Form-ATL-Rev08-25-26.pdf'),('問診票','','2024/08/All-monshinhyo-202408.pdf'),('人間ドック申込書','','2026/07/Kuraoka_Atlanta-Ningendoc_From-202607.pdf')],
 'dallas': [('患者登録票','初診の方、登録内容に変更がある方のみ','2026/08/Registration-Form-Dallas-Rev08-25-26.pdf'),('問診票','','2024/08/All-monshinhyo-202408.pdf'),('人間ドック申込書','','2026/04/Dallas-ningendoc-info-application-form-v202601.pdf')],
 'ohio': [('患者登録票','初診の方、登録内容に変更がある方のみ','2026/10/Registration-Form-Ohio-Rev10-21-26.pdf'),('問診票','','2024/08/All-monshinhyo-202408.pdf'),('人間ドック申込書','','2026/02/PHY_APPLICATION_FORM_OHIO-fillable-v20250813.pdf')],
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
         f'<p class="kv">電話 <a href="{telhref(c["tel"])}">{c["tel"]}</a>　FAX {c["fax"]}<br>メール <a href="mailto:{c["mail"]}">{c["mail"]}</a></p>'
         f'<h3 style="font-size:15px;margin:14px 0 0">診療時間</h3>{hours_table(c)}<p class="kv" style="margin-top:8px">{HOLIDAY}</p>')
    s += clinic_rooms(c)
    if c['note']: s += f'<p class="kv">{c["note"]}</p>'
    if c['id'] == 'ohio': s += '<p class="kv">オハイオ医院ではスタッフを募集しています。（<a href="careers.html">詳しくはこちら</a>）</p>'
    s += (f'<p class="kv" style="margin-top:12px">{ext("https://www.google.com/maps/search/?api=1&query=" + c["map"], "Googleマップで開く")}　'
          f'{ext(c["fb"], "Facebook")}</p>')
    return s

def clinic_cards(group='clinic'):
    out = []
    for c in CLINICS:
        out.append(card_ph(group, c['img'], c['name'], f'{c["city"]}, {c["region"]}<br>{c["short"]}', clinic_detail(c),
                           ey=c['state'], href=f'location.html#{c["id"]}', label='医院案内・アクセスへ', alt=f'{c["name"]}のスタッフ', badge=state_svg(c['st'], c['state'])))
    return ''.join(out)

def cta_band():
    if LANG[0] == 'en': return cta_band_en()
    tels = ''.join(f'<a href="{telhref(c["tel"])}"><small>{c["name"]}</small>{c["tel"]}</a>' for c in CLINICS)
    return (f'<section class="sec" aria-labelledby="cta-h"><div class="wrap"><div class="band-cta rv">'
            f'<div><h2 id="cta-h">ご予約・お問い合わせ</h2><p>ご予約はお電話で承っています。日本語でお気軽にご相談ください。'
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
WP_TITLE = {}
WP_META = {}
for _k in list(WP_PATH):
    if _k not in ('en',): WP_PATH['en-' + _k] = '/en' + WP_PATH[_k]
WP_PATH['en-index'] = '/home-en/'
def wplinks(h):
    return re.sub(r'(["\'])([a-z][a-z-]*)\.html(#[\w-]+)?\1', lambda m: m.group(1) + WP_PATH[m.group(2)] + (m.group(3) or '') + m.group(1), h)

INTRO = lambda: (f'<div class="intro" id="intro" aria-hidden="true"><img src="{ifile("logo")}" alt="" width="230" height="100"></div>'
    "<script>try{if(sessionStorage.getItem('krIntro'))document.getElementById('intro').remove();else sessionStorage.setItem('krIntro','1')}catch(e){}</script>")

# ---------- layout ----------
NAV = [('services.html','診療科目','services'),('ningendoc.html','人間ドック','ningendoc'),('telemedicine.html','オンライン診療','telemedicine'),
       ('hoken.html','保険','hoken'),('staff.html','当院について','staff'),('location.html','医院案内・アクセス','location'),('forms.html','各種書類','forms')]

def callpop():
    rows = ''.join(f'<div class="cp-row"><b>{c["name"]}</b><small>{c["short"]}</small><a class="tel" href="{telhref(c["tel"])}">{PHONE}{c["tel"]}</a></div>' for c in CLINICS)
    return (f'<div class="callpop" id="callpop" role="dialog" aria-label="ご予約・お問い合わせ"><h3>お電話でご予約ください</h3>{rows}'
            f'<p class="cp-note">{HOLIDAY}<br>メール：<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>（アトランタ）／'
            f'<a href="mailto:dallas@kuraokaclinic.com">dallas@</a>／<a href="mailto:ohio@kuraokaclinic.com">ohio@</a><br>'
            f'<a href="telemedicine.html">オンライン診療について</a>・<a href="forms.html">各種書類</a></p></div>')

def header(cur):
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV)
    nav += f'<a class="lang" href="{PAIR(CUR[0])}.html" lang="en">English</a>'
    sheet = ''.join(f'<a class="m" href="{h}">{t}</a>' for h, t, k in NAV)
    subnav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV)
    sheet += ('<h4>そのほか</h4>' + f'<a class="m" href="careers.html">求人情報</a>' + ext(SPA, 'メディカルスパ（美容診療）↗', 'm') + f'<a class="m" href="{PAIR(CUR[0])}.html" lang="en">English</a>')
    return (f'<header class="hd"><div class="hd-in"><a class="logo" href="index.html" aria-label="{SITE} トップページ">{img("logo", "Kuraoka Clinic 倉岡クリニック", lazy=False)}</a>'
            f'<nav class="nav" aria-label="メインメニュー">{nav}</nav>'
            f'<a class="lang-pill" href="{PAIR(CUR[0])}.html" lang="en" aria-label="English">EN</a>'
            f'<button class="cta" type="button" data-call aria-expanded="false" aria-controls="callpop">{PHONE}<span class="full">予約・お問い合わせ</span><span class="short">予約</span></button>'
            f'<button class="menu-btn" type="button" aria-label="メニュー" aria-expanded="false" aria-controls="sheet">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            f'</div><nav class="subnav" aria-label="メニュー">{subnav}</nav></header><nav class="sheet" id="sheet" aria-label="モバイルメニュー">{sheet}</nav>{callpop()}')

def footer():
    cl = ''.join(f'<div><h4>{c["name"]}</h4><ul><li><a href="{telhref(c["tel"])}">{c["tel"]}</a></li><li><a href="mailto:{c["mail"]}">{c["mail"]}</a></li>'
                 f'<li>{ext(c["fb"], "Facebook")}</li></ul></div>' for c in CLINICS)
    svc = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in [('naika.html','一般内科・小児科'),('ningendoc.html','人間ドック（成人向け）'),('fujinka.html','婦人科検診'),
        ('shonika.html','小児科健診'),('yobosesshu.html','予防接種'),('pain.html','ペインクリニック'),('kinen.html','禁煙外来'),('counselling.html','カウンセリング'),('telemedicine.html','オンライン診療')])
    return (f'<footer class="ft"><div class="ft-grid"><div class="fl">{img("logo", "Kuraoka Clinic")}'
            f'<p>倉岡クリニックは、ジョージア州、テキサス州、オハイオ州とその近隣州にお住まいの皆さまに、一般内科・小児科、人間ドック、各種検診、ペインクリニック、禁煙外来などを提供しています。日本人医師とスタッフが、日本語で丁寧にご説明します。</p>'
            f'<p>日本の海外旅行保険をお持ちの方は、キャッシュレスでご利用いただけます。ご自宅から受診できるオンライン診療も行っています。</p></div>'
            f'{cl}<div><h4>診療科目</h4><ul>{svc}</ul></div></div>'
            f'<div class="ft-grid" style="margin-top:24px"><div class="fl"></div><div><h4>当院について</h4><ul><li><a href="staff.html">医師・スタッフ</a></li><li><a href="hoken.html">保険の取り扱いについて</a></li><li><a href="location.html">医院案内・アクセス</a></li><li><a href="careers.html">求人情報</a></li></ul></div>'
            f'<div><h4>各種書類</h4><ul><li><a href="forms.html">各種書類のダウンロード</a></li></ul></div>'
            f'<div><h4>メディカルスパ</h4><ul><li>{ext(SPA, "AdvancedMD Aesthetics of Atlanta")}</li></ul></div>'
            '</div>'
            f'<div class="cr"><span>Copyright © 2026 Kuraoka Clinic – All Rights Reserved</span>{CREDIT("https://silverfoxpro.com/jap/")}</div></footer>')

def page(slug, title, desc, body, cur='', extra_head=''):
    CUR[0] = slug
    t = title if LANG[0] == 'en' else f'{title}｜{SITE}' if slug != 'index' else f'{SITE}｜アトランタ・ダラス・オハイオの日本語クリニック'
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
        if en:
            WP_LANG[WP_PATH[slug]] = 'en'
            if slug != 'en': WP_TITLE[WP_PATH[slug]] = title
        WP_PAGES[WP_PATH[slug]] = wplinks(b)
        WP_META[WP_PATH[slug]] = dict(slug=slug, lang=LANG[0], desc=desc, title=title)
        return
    (OUT/f'{slug}.html').write_text(doc, encoding='utf-8')

def ph(title, lead='', crumb=True, im=None, alt='', ar=None, cls=''):
    en = LANG[0] == 'en'
    c = f'<p class="crumb"><a href="{"en" if en else "index"}.html">{"Home" if en else "ホーム"}</a> › {title}</p>' if crumb else ''
    pic = ''
    if im:
        w, h = isize(im)
        pic = f'<div class="ph-img" style="--ar:{ar or f"{w}/{h}"}">{img(im, alt or title, lazy=False)}</div>'
    side = bool(im) and isize(im)[0] / isize(im)[1] < 2
    if side:
        return f'<section class="ph side {cls}"><div>{c}<h1>{title}</h1>{f"<p>{lead}</p>" if lead else ""}</div>{pic}</section>'
    return f'<section class="ph {cls}">{c}<h1>{title}</h1>{f"<p>{lead}</p>" if lead else ""}{pic}</section>'

def aside_call(extra=''):
    if LANG[0] == 'en': return aside_call_en(extra)
    tels = ''.join(f'<p class="kv"><b>{c["name"]}</b><br><a href="{telhref(c["tel"])}">{c["tel"]}</a>　<a href="mailto:{c["mail"]}">{c["mail"]}</a></p>' for c in CLINICS)
    return f'<aside class="aside"><h3>ご予約・ご相談</h3>{tels}{extra}<button class="btn btn-p" type="button" data-call>{PHONE}電話で予約する</button></aside>'

def pdf_links(kind='dock'):
    if LANG[0] == 'en': return pdf_links_en()
    lab = {'atlanta':'アトランタ医院で受診される方','dallas':'ダラス医院で受診される方','ohio':'オハイオ医院で受診される方'}
    return '<div class="dl">' + ''.join(
        f'<a href="{UP}{DOCK_PDF[k]}" target="_blank" rel="noopener"><span>{lab[k]}<small>パッケージ詳細・料金・申込書（PDF）</small></span>{DL}</a>' for k in ['atlanta','dallas','ohio']) + '</div>'

# =====================================================================
# INDEX
# =====================================================================
HERO = [
 ('hero-tele','Telemedicine','オンライン診療も<wbr>行っています','ご来院が難しい場合も、ご自宅から受診できます。','<a class="btn btn-w" href="telemedicine.html">詳しく見る</a>','オンライン診療も行っています'),
 ('hero-flu','Flu Shot','インフルエンザの<wbr>予防接種を<wbr>受け付けています','流行シーズンに備えて、早めの接種をおすすめします。','<button class="btn btn-w" type="button" data-call>お電話でご予約ください</button>','インフルエンザの予防接種を受け付けています'),
 ('hero-dock','Annual Checkup','人間ドック','年に一度、人間ドックを受けましょう。','<a class="btn btn-w" href="ningendoc.html">詳しく見る</a>','人間ドック'),
 ('hero-family','Bilingual Care','日本語で<wbr>受診できます','','<a class="btn btn-w" href="#services">診療科目を見る</a>','日本語で受診できます'),
]
def hero():
    sl = ''.join(f'<div class="slide" role="group" aria-roledescription="スライド" aria-label="{i+1} / {len(HERO)}">{img(im, alt, lazy=i>0)}'
                 f'<div class="slide-tx"><p class="k" lang="en">{k}</p><h2>{h}</h2>{f'<p>{p}</p>' if p else '<p></p>'}{b}</div></div>' for i, (im, k, h, p, b, alt) in enumerate(HERO))
    dots = ''.join(f'<button type="button" aria-label="スライド{i+1}"{" aria-current=true" if i==0 else " aria-current=false"}></button>' for i in range(len(HERO)))
    arr = '<button class="h-arrow p" type="button" aria-label="前のスライド"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M12.5 4l-6 6 6 6"/></svg></button><button class="h-arrow n" type="button" aria-label="次のスライド"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M7.5 4l6 6-6 6"/></svg></button>'
    return f'<section class="hero" aria-roledescription="カルーセル" aria-label="お知らせ"><div class="hero-track">{sl}</div>{arr}<div class="dots">{dots}</div></section>'

WELCOME = '倉岡クリニックは、アトランタ、ダラス、オハイオに拠点を持つ、日本語と英語で受診できるクリニックです。一般内科・小児科をはじめ、人間ドック、婦人科検診、予防接種、ペインクリニック、禁煙外来、カウンセリングなど、幅広い診療を通じて、アメリカで暮らす皆さまの健康をサポートしています。'

def services_cards(group='svc'):
    S = [
     ('steth','一般内科・小児科','お子さまから大人まで、幅広い症状に対応',
      '<p>風邪や体調不良、生活習慣病（高血圧、糖尿病、高脂血症など）、アレルギー症状、胃の不快感など、お気軽にご相談ください。お子さまの病気やけが、健康に関するお悩みにも対応しています。</p>','naika.html','hero-family'),
     ('dock','人間ドック','年に一度、人間ドックを受けましょう',
      '<p>人間ドックは、自覚症状のない病気や将来の病気のリスクを早期に見つけるための総合的な健康診断です。一般的な健康診断よりも検査項目が多く、より詳しく調べることができます。</p>','ningendoc.html','dock'),
     ('fem','婦人科検診','年に一度の婦人科検診を',
      '<p>病気の早期発見や不調の解消のために、年に一度は婦人科検診を受けましょう。婦人科パッケージは、成人向け人間ドックの各コースに追加できます。乳腺外来も行っています。</p>','fujinka.html','il-fujinka'),
     ('kid','小児科健診','新学期前の健診はお早めに',
      '<p>現地校の新学期が始まる前に、小児科健診を済ませておきましょう。当院には、お子さま専用のスペースがあります。</p>','shonika.html','il-kodomo'),
     ('vac','予防接種','各種予防接種・インフルエンザワクチン',
      '<p>アメリカと日本では、予防接種の種類や回数が異なります。ジョージア州の公立校への入学に必要な証明書（FORM 3231・3300）も発行しています。アトランタ医院では、今シーズンのインフルエンザ予防接種を行っています。</p>','yobosesshu.html','hero-flu'),
     ('pain','ペインクリニック','手術をしない痛みの治療',
      '<p>ぎっくり腰、五十肩、首の痛み、慢性的な腰痛、関節痛、ゴルフ肘・テニス肘など、痛みでお悩みの方はご相談ください。神経ブロック注射をはじめとする、手術以外の方法で治療します。</p>','pain.html','pain'),
     ('nosmoke','禁煙外来','たばこをやめたい方へ',
      '<p>禁煙が難しい背景には、ニコチンへの依存があります。医師が一人ひとりに合った治療計画を立て、必要に応じて禁煙補助薬を使いながら、禁煙をサポートします。</p>','kinen.html','kinen'),
     ('chat','カウンセリング','日本語で受けられるカウンセリング',
      '<p>個人・カップル・ご家族を対象に、日本語でカウンセリングを行っています。お子さまの知能検査、学習障害・ADHDの評価と診断にも対応しています。（＊お子さまの知能検査、学習障害・ADHDの評価と診断は、現在オハイオ州のみで行っています）</p>','counselling.html','il-stress'),
     ('video','オンライン診療','ビデオ通話で受診できます',
      '<p>パソコンやスマートフォン、タブレットを使って、ご自宅からビデオ通話で医師の診察を受けられます。完全予約制のため、事前にお電話でご予約ください。</p>','telemedicine.html','hero-tele'),
     ('mind','精神科・心療内科','提携医によるオンライン診療',
      '<p>テキサス州、ジョージア州、アラバマ州にお住まいの方を対象に、ニューヨーク在住の精神科・心療内科専門医、松木隆志先生が、オンライン診療による精神科・心療内科の診療、お薬の処方、心理療法（サイコセラピー、カウンセリング）を日本語で行っています。</p>','staff.html#matsuki','matsuki-feature'),
     ('spark','美容診療','アトランタ医院3階のメディカルスパ',
      '<p>アトランタ医院の3階では、医療用レーザー機器を使い、シミなどのお肌のお悩みから、たるみの改善やリフトアップ、脱毛、タトゥー除去まで、さまざまな美容診療を行っています。ボトックスやヒアルロン酸の注射治療も行っています。</p><p class="kv">メディカルスパ：AdvancedMD Aesthetics of Atlanta（別サイト）</p>',SPA,'spa'),
     ('shield','保険の取り扱い','海外旅行保険はキャッシュレス',
      '<p>日本で加入された海外旅行保険は、キャッシュレスでご利用いただけます（代理請求サービス）。＊健診、予防接種、持病は対象外です。アメリカの保険の取り扱いは医院ごとに異なります。</p>','hoken.html','il-hoken'),
    ]
    return ''.join(card_sm(group, icn, t, ds, dt, href, im, '外部サイトを見る ↗' if href == SPA else None) for icn, t, ds, dt, href, im in S)

TOPICS = [
 ('dock','人間ドック','年に一度、人間ドックを受けましょう','自覚症状のない病気や将来のリスクを、早期に見つけるための総合的な健康診断です。',
  '<p>人間ドックは、自覚症状のない病気や将来の病気のリスクを早期に見つけるための総合的な健康診断です。一般的な健康診断よりも検査項目が多く、より詳しく調べることができます。</p>','ningendoc.html',None),
 ('hair','美容診療','植毛治療を始めました','薄毛や生え際の後退、脱毛症でお悩みの方はご相談ください。',
  '<p>美容診療部門で植毛治療（ヘア・トランスプラント）を始めました。薄毛や生え際の後退、脱毛症でお悩みの方はご相談ください。</p>','https://advancedmdaesthetics.com/hair-loss/','植毛治療について ↗'),
 ('spa','美容診療','3階で美容診療を行っています','シミ、たるみの改善やリフトアップ、脱毛、タトゥー除去など。',
  '<p>アトランタ医院の3階では、医療用レーザー機器を使い、シミなどのお肌のお悩みから、たるみの改善やリフトアップ、脱毛、タトゥー除去まで、さまざまな美容診療を行っています。ボトックスやヒアルロン酸の注射治療も行っています。</p>',SPA,'メディカルスパのサイトへ ↗'),
 ('pain','ペインクリニック','腰痛などでお悩みではありませんか','痛みに対する専門的な治療（ペインクリニック）も行っています。',
  '<p>痛みに対する専門的な治療（ペインクリニック）も行っています。ぎっくり腰、五十肩、首の痛み、慢性的な腰痛、関節痛、ゴルフ肘・テニス肘など、痛みでお悩みの方はご相談ください。治療は当院で受けられます。</p>','pain.html',None),
 ('uric','一般内科','尿酸値が気になる方へ','検査を受けて、適切な治療につなげましょう。',
  '<p>尿酸は、体内でできる老廃物の一つです。血液中の尿酸の濃度が高い状態が続くと、体内に尿酸の結晶がたまって痛風を起こしたり、生活習慣病を悪化させたりすることがあります。検査を受けて、適切な治療につなげましょう。</p>','naika.html',None),
 ('pylori','一般内科','胃の炎症の原因になるピロリ菌','まずは検査を受けましょう。',
  '<p>胃潰瘍や十二指腸潰瘍のある方の多くがピロリ菌に感染しており、潰瘍の大きな原因と考えられています。検査で陽性の場合は、しっかりと除菌しておきましょう。</p>','naika.html',None),
 ('kinen','禁煙外来','たばこをやめたい方、ご相談ください','医師のサポートのもとで行う禁煙治療です。',
  '<p>たばこが健康によくないことはわかっていて、ご家族からも禁煙をすすめられている。それでもなかなかやめられない、という方は少なくありません。当院では、そのような方の禁煙治療を行っています。</p>','kinen.html',None),
 ('matsuki-feature','精神科・心療内科','精神科・心療内科の専門医と提携','日本語でのオンライン診療、処方、心理療法。',
  '<p>テキサス州、ジョージア州、アラバマ州にお住まいの方を対象に、ニューヨーク在住の精神科・心療内科専門医、松木隆志先生が、オンライン診療による精神科・心療内科の診療、お薬の処方、心理療法（サイコセラピー、カウンセリング）を日本語で行っています。</p>','staff.html#matsuki','松木先生のプロフィール'),
]

DOCTORS = [
 ('kuraoka','dr-kuraoka','倉岡 真紀','MAKI KURAOKA, M.D.','内科専門認定医',
  ['大阪出身、兵庫医科大学卒業','Atlanta Medical Center 内科レジデンシー修了','アメリカ内科専門認定医（The American Board of Internal Medicine certified）','アメリカと日本の医師免許を保有',
   'お子さまから大人まで、幅広い診察と治療を日本語で丁寧に行っている','ジョージア日本語学校校医、アトランタ医療従事者会幹事','Who’s Who in Asian American Communities 2006に選ばれる','読売テレビ『ぐっと！地球便』出演','TBS『日本人妻はみた！』出演'],
  '日本語、英語＆スペイン語',''),
 ('rheaume','dr-rheaume','レオム マーク','MARK RHEAUME, M.D.','放射線科・ペインクリニック',
  ['アトランタ出身、テネシー大学医学部卒業','フルブライト奨学生として1997年大阪大学医学部に在籍','Emory大学病院 放射線科レジデンシー修了','インターベンショナルラジオロジーのフェローシップ修了','アメリカ放射線専門認定医','アメリカ インターベンショナルラジオロジー専門認定医','倉岡真紀医師の夫で、2児の父','当院でペインクリニック、胃部バリウム検査、レントゲン、超音波などの診断を担当'],
  '英語＆日本語',''),
 ('moon','pa-moon','ムーン・ステファニー','STEPHANIE MOON, PA-C','アトランタ医院',
  ['長崎生まれ。父はアメリカ人、母は日本人。4歳で渡米','ジョージア日本語学校に6年生まで在学し、日本語が堪能','ジョージア大学（UGA）で微生物学の学士号を取得（韓国語副専攻）。マグナ・クム・ラウデ（優等）で卒業','南アフリカで医療ボランティア活動に参加。その後、皮膚科での勤務を経験','マーサー大学で Physician Assistant（PA）の修士号を取得','倉岡クリニック アトランタ医院に勤務'],
  '日本語＆英語',''),
 ('miyazaki','dr-miyazaki','宮崎 郁','KAORU MIYAZAKI, M.D.','オハイオ医院・内科／小児科',
  ['栃木県出身、ケース・ウェスタン・リザーブ大学卒業','オハイオ州立大学医学部卒業','Riverside Methodist病院でファミリーメディスンのレジデンシー修了','予防医学、栄養学、ファミリーメディスンが専門','American Medical Association 会員','American Academy of Family Physicians 会員','オハイオ州の倉岡クリニックで内科・小児科の診療を担当'],
  '日本語＆英語',''),
 ('omonishi','dr-omonishi','表西 恵','MEGUMI OMONISHI, Ph.D.','カウンセリング（オハイオ）',
  ['大阪出身、関西大学卒業、サザンアーカンソー州立大学卒業','Central Arkansas大学大学院カウンセリング心理学科卒業','Georgia州立大学にて同科博士号取得','Tennessee大学 Health Science Centerでインターンシップ修了','オハイオ州、ニューヨーク州、ニュージャージー州の認定サイコロジスト','毎月、倉岡クリニック オハイオ医院でカウンセリングを担当'],
  '日本語＆英語',
  '<p>著書：『アメリカ人は気軽に精神科医に行く』（ワニブックス）　' + ext('https://www.kinokuniya.co.jp/f/dsg-01-9784847065637','本を購入') + '　' + ext('https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224','電子版') + '</p>'),
 ('matsuki','dr-matsuki','松木 隆志','TAKASHI MATSUKI, M.D.','精神科（倉岡クリニック提携医師）',
  ['東京医科歯科大学医学部医学科卒業。横須賀米海軍病院、横須賀市立うわまち病院救急総合診療部で研修修了','ニューヨーク市のマウントサイナイ医科大学ベスイスラエル病院精神科で、精神科専門医研修を修了','米国精神科専門医資格を取得','マウントサイナイ医科大学精神科助教授、同医科大学セントルークス・ウェスト病院精神科救急部の指導医','テキサス州、ジョージア州、アラバマ州全域を対象にオンライン診療も提供（倉岡クリニック提携医師）','薬による治療だけでなく、サイコセラピー（精神療法・カウンセリング）にも積極的に取り組んでいる'],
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
 <h1 id="welcome-h" class="rv" style="font-size:clamp(26px,3.6vw,40px);margin-bottom:16px">倉岡クリニック</h1><p class="subtitle rv">日本語と英語で、<wbr>安心して受けられる<wbr>医療を。</p>
 <p class="lead rv">{WELCOME}</p>
</div></section>
<section class="sec alt" id="services" aria-labelledby="svc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="svc-h">診療科目</h2><p>カードをタップすると概要が表示されます。左右にスワイプすると切り替わります。</p></div></div>
 <div class="grid g-s">{services_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="topics-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="topics-h">特集・お知らせ</h2></div></div>
 <div class="grid g-l g-4">{''.join(card_ph('topics', im, t, ds, dt, ey=ey, href=href, label=lab, glass=False) for im, ey, t, ds, dt, href, lab in TOPICS)}</div>
</div></section>
<section class="sec alt" aria-labelledby="loc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="loc-h">3つの医院</h2><p>{HOLIDAY}</p></div><a class="more" href="location.html">医院案内・アクセス ›</a></div>
 <div class="grid g-l g-stack">{clinic_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="staff-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="staff-h">医師・スタッフ</h2><p>日本人医師とスタッフが、日本語で丁寧にご説明します。</p></div><a class="more" href="staff.html">当院について ›</a></div>
 <div class="grid g-p">{doctor_cards('staff-top')}</div>
</div></section>
<section class="sec alt" aria-labelledby="first-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="first-h">ご来院の前に</h2></div></div>
 <div class="grid g-l g-stack">
  {card_tx('before','保険','保険の取り扱いについて','日本の海外旅行保険はキャッシュレスでご利用いただけます。','<p>日本で加入された海外旅行保険は、キャッシュレスでご利用いただけます（代理請求サービス）。＊健診、予防接種、持病は対象外です。</p><p>アメリカの保険は、医院ごとにネットワーク内の保険が異なります。その他の保険については、お電話またはメールでお問い合わせください。</p>','hoken.html','保険の詳細を見る')}
  {card_tx('before','書類','各種書類のダウンロード','患者登録票・問診票・人間ドック申込書（PDF）','<p>必要な書類をダウンロードし、パソコンなどで入力してから印刷するか、印刷後に手書きでご記入ください。記入済みの書類は、ご来院時にお持ちいただくか、各医院のメールアドレスまでお送りください。</p>','forms.html','書類ページへ')}
  {card_tx('before','オンライン','オンライン診療（Telemedicine）','完全予約制です。まずはお電話ください。','<p>オンライン診療サービス「Doxy.me」を使って、ビデオ通話で診察を受けられます。カメラとマイクの付いたパソコン、スマートフォン、タブレットがあれば受診できます。完全予約制のため、予約なしでの診察はできません。必ずお電話でご予約ください。</p>','telemedicine.html','オンライン診療の詳細')}
 </div>
</div></section>
{cta_band()}'''
page('index', '', '倉岡クリニックは、ジョージア州（アトランタ）、テキサス州（ダラス）、オハイオ州で、一般内科・小児科、人間ドック、婦人科検診、小児科健診、予防接種、ペインクリニック、禁煙外来、カウンセリング、オンライン診療を日本語と英語で行うクリニックです。',
     index_body, extra_head=f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n')

# =====================================================================
# SUBPAGES
# =====================================================================
def sub(slug, title, desc, inner, cur='', lead='', im=None, alt='', ar=None, aside=True, aside_extra='', cta=True):
    body = ph(title, lead, im=im, alt=alt, ar=ar)
    if aside:
        body += f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">{inner}</div>{aside_call(aside_extra)}</div></section>'
    else:
        body += inner
    if cta: body += cta_band()
    page(slug, title, desc, body, cur)

# --- 一般内科・小児科
NAIKA = ['風邪や体調不良','メタボリックシンドロームが気になる','生活習慣病（高血圧、糖尿病、高脂血症など）が気になる','じんましん、ぜんそくなど、アレルギーのような症状がある',
         '胃や下腹部の痛み・不快感','ピロリ菌の検査を受けたい','胸やけ、げっぷがひどい','せきが止まらない','尿酸値が気になる','生活習慣病の予防について相談したい','病気というほどではないが、健康に不安がある']
sub('naika','一般内科・小児科','倉岡クリニックの一般内科・小児科。風邪や生活習慣病、アレルギー、ピロリ菌検査、尿酸値から、お子さまの病気・けが、小児科健診、予防接種記録の母子手帳への日本語記入まで対応します。',
 '<h2>一般内科</h2><p>次のような症状やお悩みがありましたら、お気軽にご相談ください。</p><ul>' + ''.join(f'<li>{x}</li>' for x in NAIKA) + '</ul>'
 '<p><a href="ningendoc.html">人間ドックのパッケージ詳細 ›</a></p>'
 '<h2>小児科</h2><p>お子さまの病気やけが、健康に関するお悩みなど、お気軽にご相談ください。「どの科を受診すればよいかわからない」という場合も、まずは当院へお越しください。</p>'
 '<p>現地校の新学期が始まる前に、小児科健診を済ませておきましょう。アメリカでは、新しく学校に入る際に予防接種の記録の提出が必要です。スポーツを始める際にも、健康診断書の提出を求められることがよくあります。直前に予約しようとしても、すぐには取れない場合がありますので、夏休みの間に余裕を持って準備しておくことをおすすめします。</p>'
 '<div class="note"><p>＊ お子さまの予防接種の記録を、日本の母子手帳に日本語で記入します。</p><p style="margin:0">＊ ほかのクリニックから当院に医療記録（Medical Record）を取り寄せた場合でも、そのクリニックを受診できなくなることはありませんので、ご安心ください。</p></div>'
 '<p style="margin-top:1.2em"><a href="shonika.html">小児科健診パッケージ ›</a>　<a href="yobosesshu.html">予防接種 ›</a></p>'
 f'<figure>{img("il-naika","一般内科のイメージイラスト")}</figure>',
 cur='services', lead='お子さまから大人まで、日本語で安心して受診いただけます。気になる症状がありましたら、お気軽にご相談ください。', im='hero-family', alt='日本語で受診できます')

# --- 人間ドック
DOCKF = ['レントゲン、超音波、胃部バリウム検査も院内で実施','レントゲンなどの放射線画像や、超音波・MRIなどの画像を、米国の放射線専門認定医が読影','土曜日も人間ドックを受診可能','電子カルテを導入しています','人間ドック受診者専用の待合室','ご予約から診察まで、すべて日本語で対応','検査結果とその詳しい説明を日本語でお届け']
dock_inner = ('<h2>成人向け人間ドック</h2><p><b>毎年の人間ドックで、生活習慣病を予防しましょう。</b></p>'
 '<p>日本人の死因を見ると、3人に2人が、がん、心臓病、脳卒中などの生活習慣病で亡くなっています。生活習慣病の多くは、長い年月をかけて少しずつ進行します。偏った食生活、運動不足、過度の飲酒、喫煙、不規則な生活など、日々の生活習慣の積み重ねが、命に関わる病気につながることがあります。</p>'
 '<p>生活習慣病を予防するには、ご自身の生活を見直し、健康的な生活習慣を身につけること（一次予防）がとても大切です。ただ、それだけでは十分とはいえません。生活習慣病の多くは、自覚症状が現れたときには、すでにある程度進行していることが多いためです。</p>'
 '<p>そこで大切になるのが、人間ドックによる早期発見（二次予防）です。自覚症状のない段階で異常を見つけ、早めに治療につなげることが、生活習慣病の予防と重症化の防止に役立ちます。</p>'
 '<h2>倉岡クリニックの成人向け人間ドック</h2><ul>' + ''.join(f'<li>{x}</li>' for x in DOCKF) + '</ul>'
 '<h2>パッケージ詳細・料金・申込書</h2><p>各医院のパッケージ詳細と料金、申込書は、こちらからダウンロードしてください。</p>' + pdf_links() +
 '<p style="margin-top:1em" class="kv">申込書は医院ごとに異なります。受診される医院を選んでPDFファイルをダウンロードし、ご記入のうえ、ファックス、またはスキャンしてメールでお送りください。</p>'
 f'<figure>{img("il-heart","生活習慣病予防のイメージイラスト")}</figure>')
dock_cards = (f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>人間ドックのパッケージ</h2></div></div><div class="grid g-l g-4">'
 + card_ph('pkg','dock','成人向け人間ドック','レントゲン、超音波、胃部バリウム検査まで院内で実施。','<p>レントゲン、超音波、胃部バリウム検査も院内で実施しています。土曜日の受診も可能です。検査結果とその詳しい説明は日本語でお届けします。パッケージ詳細と料金は、各医院のPDFをご覧ください。</p>',ey='人間ドック',href='#pdf',label='申込書を見る')
 + card_ph('pkg','il-fujinka','婦人科パッケージ','成人向け人間ドックに追加できます。乳腺外来にも対応しています。','<p>年に一度は婦人科検診を受けましょう。婦人科パッケージは、成人向け人間ドックの各コースに追加できます。婦人科検診のみをご希望の場合は、別途診察料がかかります。</p>',ey='婦人科',href='fujinka.html',label='婦人科パッケージを見る',alt='婦人科検診のイラスト',contain=True)
 + card_ph('pkg','il-kodomo','小児科健診パッケージ','お子さま専用のスペースもご用意しています。','<p>現地校の新学期が始まる前に、小児科健診を済ませておきましょう。当院には、お子さま専用のスペースがあります。</p>',ey='小児科',href='shonika.html',label='小児科健診パッケージを見る',alt='小児科健診（視力検査）のイラスト',contain=True)
 + card_ph('pkg','report','人間ドック体験レポート','倉岡クリニックで人間ドックを受けた方の体験談です。','<p>病院が苦手な筆者が、倉岡クリニックで胃カメラ（経鼻）や腹部超音波を含む人間ドックを受けた体験をレポートしています。</p>',ey='体験談',href='report.html',label='レポートを読む')
 + '</div></div></section>')
body = ph('人間ドック','年に一度、人間ドックを受けましょう。自覚症状のない病気や将来の病気のリスクを、早期に見つけるための総合的な健康診断です。', im='dock', alt='人間ドック', cls='ph-jitter')
body += dock_cards
body += f'<section class="sec" id="pdf"><div class="wrap split"><div class="prose">{dock_inner}</div>{aside_call()}</div></section>' + cta_band()
page('ningendoc','人間ドック','倉岡クリニックの人間ドック（成人向け・婦人科・小児科パッケージ）。レントゲン・超音波・胃部バリウム検査を院内で実施し、米国の放射線専門認定医が読影。土曜日も受診可能、予約から結果まで日本語で対応。アトランタ・ダラス・オハイオ。', body, 'ningendoc')

# --- 婦人科
sub('fujinka','婦人科パッケージ','倉岡クリニックの婦人科検診パッケージ。成人向け人間ドックに追加できます。アトランタ・ダラス・オハイオ各医院の検査項目と、乳腺外来のご案内。',
 '<p><b>年に一度、婦人科検診を受けましょう。</b></p><p>婦人科の病気には、自覚症状がないまま進行するものもあります。定期的な検診は、ご自身の健康状態を把握し、病気の早期発見につなげるために大切です。当院では、成人向け人間ドックの各コースに婦人科検診を追加できます。</p>'
 '<p>婦人科の病気は、「生理以外の出血がある」「おりものがいつもと違う」など、体のサインがきっかけで見つかることもあります。一方で、症状がないまま気づかないうちに進行していることもあります。妊娠をきっかけに産婦人科を受診し、そのときの検査で子宮がんが見つかることも珍しくありません。婦人科検診は、病気の早期発見のためにとても大切です。</p>'
 f'<h2>婦人科パッケージの検査項目（アトランタ医院・ダラス医院）</h2><figure>{img("pkg-fujinka-atl","婦人科パッケージの検査項目（アトランタ医院・ダラス医院）")}</figure>'
 '<p>婦人科パッケージは、成人向け人間ドックの各コースに追加できます。婦人科検診のみをご希望の場合は、別途診察料がかかりますのでご了承ください。</p>'
 '<div class="note"><p>* W2・W3・W4を選択された方は、乳房超音波による乳がん検診となります。（通常、40歳未満の方には乳房超音波をおすすめしています。）</p><p style="margin:0">＊マンモグラフィをご希望の方は、別の医療機関で受けていただきます。ご予約は当院で承りますが、費用はパッケージに含まれていません。必ず、予約先の医療機関で保険証をご提示ください。</p></div>'
 f'<h2>婦人科パッケージの検査項目（オハイオ医院）</h2><figure>{img("pkg-fujinka-ohio","婦人科パッケージの検査項目（オハイオ医院）")}</figure>'
 '<p>婦人科パッケージは、成人向け人間ドックの各コースに追加できます。婦人科検診のみをご希望の場合は、別途診察料がかかりますのでご了承ください。（●印の項目は、お持ちの健康保険への請求となります）</p>'
 '<div class="note"><p>* オハイオ州の法律により、子宮頸がん検査は保険を通して行う必要があります。</p><p>** 通常、40歳未満の方には乳房超音波をおすすめしています。（保険適用は40歳以上）</p><p style="margin:0">*** マンモグラフィをご希望の方は、別の医療機関で受けていただきます。ご予約は当院で承りますが、費用はパッケージに含まれていません。必ず、予約先の医療機関で保険証をご提示ください。</p></div>'
 '<h2>詳細と申込書</h2><p>人間ドック、小児科健診、婦人科検診の詳細と申込書です。申込書は医院ごとに異なります。受診される医院を下のリンクから選んでPDFファイルをダウンロードし、ご記入のうえ、ファックス、またはスキャンしてメールでお送りください。</p>' + pdf_links() +
 '<h2>乳腺外来にも対応しています</h2><p>乳がんの早期発見と診断に特化した、乳腺の専門外来です。乳がん検診などで精密検査や経過観察が必要と言われた方、しこり、腫れ、赤みを伴う痛み、乳頭からの分泌物など、気になる症状がある方はお気軽にお問い合わせください。診断によっては、上記の乳房超音波などの検査が必要になります。（この場合、診察料と検査費がかかります）</p>',
 cur='ningendoc', lead='年に一度の婦人科検診を。成人向け人間ドックの各コースに追加できます。')

# --- 小児科健診
sub('shonika','小児科健診パッケージ','倉岡クリニックの小児科健診パッケージ。お子さま専用のスペースがあります。各医院の申込書（PDF）をダウンロードできます。',
 f'<figure>{img("pkg-shonika","小児科健診パッケージの検査項目")}</figure>'
 '<div class="note"><p style="margin:0">＊ K3パッケージの場合は、寄生虫卵の検便キットを受診前に郵送しますので、採取のうえ当日お持ちください。</p></div>'
 '<p style="margin-top:1.2em">当院には、お子さま専用のスペースがあります。ご来院の際は、ご自由にご利用ください。</p>'
 '<h2>詳細と申込書</h2><p>人間ドック、小児科健診、婦人科検診の詳細と申込書です。申込書は医院ごとに異なります。受診される医院を下のリンクから選んでPDFファイルをダウンロードし、ご記入のうえ、ファックス、またはスキャンしてメールでお送りください。</p>' + pdf_links() +
 f'<figure>{img("il-kodomo","小児科健診のイメージイラスト")}</figure>',
 cur='ningendoc', lead='新学期に向けて、お子さまの健康診断はお早めにご予約ください。')

# --- 予防接種
STEPS = [
 ('STEP 1','母子手帳のコピーを送付','母子手帳の表紙と、予防接種記録のすべてのページのコピーを info@kuraokaclinic.com へ送付。','<p>母子手帳の表紙と、予防接種記録のすべてのページのコピーを <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a> へお送りください。英文の記録などがあれば、あわせてお送りください。</p>'),
 ('STEP 2','GRITSへの入力・診察のご予約','当院がジョージア州の予防接種システムに情報を入力した後、診察をご予約。','<p>当院がジョージア州の予防接種システム（Georgia Registry of Immunization Transactions &amp; Services、以下GRITS）に情報を入力した後、当院での診察をご予約ください。</p>'),
 ('STEP 3','診察・証明書の受け取り','診察、視力・聴力検査、必要な追加の予防接種の後、証明書をお渡し。','<p>当院での診察、視力検査、聴力検査、必要な追加の予防接種の後、証明書（3300、3231）をお渡しします。</p>'),
]
YNOTE = ['母子手帳のコピーは、文字が読めるよう、あまり縮小せずにお送りください。','お子さまが複数いらっしゃる場合は、どのお子さまのコピーかわかるようにしてください。','入力には少なくとも1週間ほどかかりますので、早めにお送りください。',
         'FORM 3300の歯科検査の部分は、歯科医院で受診してください。','先に歯科検査を受けられた場合は、歯科検査の部分が記入された証明書を、当院での健診の際にお持ちください。',
         'GRITSへの登録と証明書の発行は、当院で予防接種と診察を受けていただくことが条件です。当院で受診されない場合は、GRITS登録料としてお子さま1人につき$50をいただきます。']
CDC = 'https://www.cdc.gov/vaccines/parents/records/keeping-track.html'
y_body = ph('予防接種','アメリカでのお子さまの予防接種、ジョージア州公立校の入学書類、インフルエンザ予防接種のご案内です。', im='hero-flu', alt='インフルエンザの予防接種を受け付けています')
y_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>アメリカでのお子さまの予防接種</h2><p>アメリカと日本では、予防接種の種類や接種回数、スケジュールが異なります。お子さまの年齢や滞在予定期間に応じて、予防接種についてご相談いただけます。1年以上滞在される予定の場合は、アメリカのスケジュールに合わせて接種するのが一般的です。特に、小学校や幼稚園への入学の際には、決められた予防接種を済ませていることの証明が必要です。滞在が1年未満の場合は、日本のスケジュールに合わせて接種することもできます。</p>'
 '<p>また、アメリカでは一度に複数の予防接種を行うのが一般的です。アメリカの予防接種は、AAP（American Academy of Pediatrics、米国小児科学会）と CDC（Centers for Disease Control and Prevention、米国疾病予防管理センター）の推奨に基づいて行われています。</p>'
 f'<p>{ext(CDC,"CDCのウェブサイトを見る（英語のみ）")}　{ext(CDC,"AAPのウェブサイトを見る（英語のみ）")}</p>'
 '<h2>インフルエンザ予防接種</h2><p>アトランタ医院では、今シーズンのインフルエンザ予防接種を行っています。流行シーズンに備えて、ご自身やご家族の健康を守るためにも、早めの接種をご検討ください。</p>'
 '<p>対象：生後6か月以上～64歳以下の方<br>※ ダラス医院・オハイオ医院でのインフルエンザ予防接種については、各医院へ直接お問い合わせください。</p>'
 '<p><button class="btn btn-p" type="button" data-call>お電話でご予約ください</button></p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>ジョージア州の公立校に入学する際に必要な書類</h2><p>1. FORM 3231（予防接種証明書）　2. FORM 3300（視力・聴力・歯科検査証明書）<br>当院では、1と2の両方の証明書を発行しています。</p></div></div>'
 '<div class="grid g-l">' + ''.join(card_tx('ysteps', n, t, ds, dt) for n, t, ds, dt in STEPS) + '</div>'
 '<div class="prose" style="margin-top:28px"><h3>ご注意</h3><ul>' + ''.join(f'<li>{x}</li>' for x in YNOTE) + '</ul>'
 '<p>ご予約やご質問は、メール（<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>）またはお電話（<a href="tel:+17709800000">770-980-0000</a>）でお問い合わせください。</p>'
 f'<figure style="max-width:320px">{img("il-vaccine","予防接種のイメージイラスト")}</figure></div></div></section>')
y_body += cta_band()
page('yobosesshu','予防接種','アメリカでのお子さまの予防接種、ジョージア州公立校の入学に必要なFORM 3231・FORM 3300の発行、インフルエンザ予防接種（アトランタ医院）のご案内。', y_body, 'services')

# --- ペイン
PAIN = ['帯状疱疹（ヘルペス）による痛み、帯状疱疹後神経痛（肋間神経痛など）','頭痛（片頭痛、群発頭痛、緊張型頭痛、その他の頭痛）',
 '首の後ろから肩、手にかけての痛み（外傷性頚部症候群、頚椎症、頚椎骨軟骨症、頚椎椎間板ヘルニア、胸郭出口症候群、肩甲肋骨症候群、肩こりなど）','肩関節の痛み（四十肩、五十肩、腱板断裂）',
 '肘関節の痛み（テニス肘、野球肘）、腱鞘炎、手根管症候群','腰から脚にかけての痛み（いわゆる腰痛症、ぎっくり腰、腰椎椎間関節症、腰椎椎間板ヘルニア、腰椎分離すべり症、脊柱管狭窄症、腰の手術後に再発する痛みなど）',
 'さまざまな病気による股関節、膝関節の痛み','手術の傷あとの痛み、不快感（瘢痕性疼痛症候群）','手足の切断後の痛み（断端痛、幻肢痛）','複合性局所疼痛症候群（カウザルギー）、求心路遮断性疼痛、肩手症候群（脳卒中後の痛み）、視床痛',
 '閉塞性動脈硬化症、閉塞性血栓血管炎（バージャー病）、レイノー症候群','その他（関節リウマチ、膠原病、痛風、糖尿病、悪性腫瘍などによる痛み）']
sub('pain','ペインクリニック','倉岡クリニックのペインクリニック。神経ブロック注射など手術以外の方法で、腰痛、肩の痛み、頭痛、帯状疱疹後神経痛などの痛みを治療します。',
 '<p>ペインクリニックでは、腰痛、肩や首の痛み、関節痛など、さまざまな痛みに対して、神経ブロック注射をはじめとする手術以外の治療を行っています。痛みの原因や症状に応じて、一人ひとりに合った治療方法をご提案します。</p>'
 '<p>神経ブロックとは、痛みの原因となっている神経に、局所麻酔薬と少量の抗炎症剤やホルモン剤（炎症や腫れを抑える薬）などを注射する方法です。この注射によって、痛みのある場所の血流がよくなり、筋肉の緊張がゆるみます。筋肉の緊張がゆるむと、その場所にたまっていた痛みの原因物質（発痛物質）が血流によって流され、腫れが引いていきます。</p>'
 '<p>1回の注射で薬が効いている時間は短く、長くても数時間ほどですが、次第に痛みが軽くなり、すっかり治るケースも珍しくありません。</p>'
 '<p><a href="report.html">患者さんによる体験談 ›</a></p>'
 '<h2>主な対象疾患</h2><ul>' + ''.join(f'<li>{x}</li>' for x in PAIN) + '</ul><p><b>痛みでお悩みの方は、お気軽にご相談ください。</b></p>'
 f'<p><a class="btn btn-p" href="location.html">ご相談はこちら</a></p><figure style="max-width:300px">{img("il-pain","腰の痛みのイメージイラスト")}</figure>',
 cur='services', lead='手術以外の方法で、さまざまな痛みを治療します。', im='pain', alt='腰痛などでお悩みではありませんか')

# --- 禁煙
KSTEPS = [('1','ニコチン依存度の判定','問診などで、ニコチンへの依存度を調べます。','<p>問診などで、ニコチンへの依存度を調べます。施設によっては尿検査を行い、ニコチンの代謝物の量を測定します。</p>'),
 ('2','呼気一酸化炭素濃度の測定','吐く息に含まれる一酸化炭素の濃度を調べます。','<p>吐く息にどの程度たばこの影響が出ているか、一酸化炭素の濃度を調べます。</p>'),
 ('3','禁煙補助薬の処方','ニコチン依存度に合わせて、貼り薬や飲み薬を使います。','<p>ニコチン依存度に合わせて禁煙補助薬を処方します。貼り薬や飲み薬を使います。</p>'),
 ('4','禁煙のためのアドバイス','離脱症状への対処法やストレス解消法をアドバイスします。','<p>禁煙を続けられるよう、医師や看護師が、離脱症状に対処するための生活の工夫やストレス解消法をアドバイスします。不安なことも気軽にご相談いただけます。</p>')]
k_body = ph('禁煙外来','たばこをやめたいと思っていても、自分の力だけで禁煙するのは難しいことがあります。', im='kinen', alt='禁煙外来')
k_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>たばこをやめたい方へ</h2><p>たばこをやめたいと思っていても、ニコチンへの依存によって、自分の力だけで禁煙することが難しい場合があります。</p>'
 '<p>当院の禁煙外来では、医師がニコチンへの依存度や健康状態を確認し、一人ひとりに合った治療計画を立てます。必要に応じて禁煙補助薬を使用しながら、禁煙をサポートします。医師のサポートを受けることで、ひとりで取り組むよりも禁煙に成功しやすいといわれています。</p>'
 '<p>まずはお気軽にご相談ください。</p>'
 f'<p><a class="btn btn-p" href="location.html">ご相談はこちら</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>禁煙外来の流れ</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('ksteps', n, t, ds, dt) for n, t, ds, dt in KSTEPS) + '</div></div></section>' + cta_band())
page('kinen','禁煙外来','倉岡クリニックの禁煙外来。ニコチン依存度の判定、呼気一酸化炭素濃度の測定、禁煙補助薬の処方、禁煙のアドバイスまで、医師が禁煙をサポートします。', k_body, 'services')

# --- カウンセリング
DEP = ['以前は楽しかったことが、まったく楽しく感じられなくなった','何かよくないことが起きると、いつも自分を責めてしまう','そわそわしたり動揺したりして、常に動いているか、何かをしていないと落ち着かない','自分には価値がないと感じる',
       '何をする気力もわかない','いつもイライラしている','睡眠時間が極端に減った（または増えた）','体重が極端に減った（または増えた）','機会があれば自殺したいと思う']
c_body = ph('カウンセリング','個人・カップル・ご家族を対象に、日本語でカウンセリングを行っています。')
c_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<p>個人・カップル・ご家族を対象に、日本語でカウンセリングを行っています。また、オハイオ州では、お子さまの知能検査や、学習障害・ADHDの評価および診断にも対応しています。一人で抱え込まず、専門家にご相談ください。</p>'
 '<div class="note"><p style="margin:0">＊お子さまの知能検査、学習障害・ADHDの評価と診断は、現在オハイオ州のみで行っています。</p></div>'
 '<h3>ご相談内容の例</h3><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['仕事の悩み','家族の問題','人間関係','性格や行動の悩み','うつ病','双極性障害（躁うつ病）','ストレス','不安','トラウマ','虐待','PTSD（心的外傷後ストレス障害）','パニック障害','依存症','ドメスティック・バイオレンス（DV、家庭内暴力）']) + '</ul><p>など</p>'
 '<h2>一人で悩みを抱え込んでいませんか</h2><p>慣れない環境や文化の違いなど、アメリカでの生活にはさまざまなストレスが伴います。心も体と同じように疲れて、調子を崩すことがあります。信頼できる友人やご家族に相談するのもよいでしょう。また、知識と技術を持つ心理の専門家に気軽に相談できれば、大きな支えになります。米国心理学会（American Psychological Association、APA）は、ストレスの特徴とその対処法を紹介しています。</p>'
 f'<p><a href="stress.html">ストレスについて詳しく読む ›</a></p><figure style="max-width:300px">{img("il-stress","ストレスのイメージイラスト")}</figure>'
 '<h2>次のような症状はありませんか</h2><p>これらは、うつ病の症状かもしれません。気になる方はご相談ください。</p><ul>' + ''.join(f'<li>{x}</li>' for x in DEP) + '</ul>'
 '<p><a class="btn btn-p" href="location.html">ご相談はこちら</a></p>'
 '<h2>アメリカのサイコロジストとは</h2><p>「サイコロジスト（Psychologist）」は、日本語の「心理学者」とは少し意味が異なります。アメリカでは一般的に、心の悩みや心の病気を扱う専門家を指します。日本ではあまりなじみのない職業ですが、アメリカでサイコロジストとして患者さんを診るには、日本の国家資格にあたる免許が必要です。</p>'
 f'<p><a href="psychologist.html">サイコロジストについて続きを読む ›</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>担当の専門家</h2></div><a class="more" href="staff.html">医師・スタッフ一覧 ›</a></div><div class="grid g-l">'
 + doctor_cards('counsel-staff', ['omonishi','matsuki']) + '</div></div></section>' + cta_band())
page('counselling','カウンセリング','倉岡クリニックの日本語カウンセリング。個人・カップル・ご家族のカウンセリング、お子さまの知能検査・学習障害・ADHDの評価と診断（オハイオ州）に対応。サイコロジストと提携精神科医が担当します。', c_body, 'services')

# --- stress article
STRESS = [
 ('', '慣れない環境や文化の違いなど、アメリカでの生活にはさまざまなストレスが伴います。一人で悩みを抱え込んでいませんか。心も体と同じように疲れて、調子を崩すことがあります。信頼できる友人やご家族に相談するのもよいでしょう。また、知識と技術を持つ心理の専門家に気軽に相談できれば、大きな支えになります。ここでは、米国心理学会（American Psychological Association、APA）が紹介しているストレスの特徴とその対処法をご紹介します。ご参考にしてください。'),
 ('心と体の健康とストレス', 'ストレスは、誰でも、いつでも感じるものです。交通渋滞に巻き込まれるといった一時的な状況によるストレスもあれば、人間関係のもつれ、家族の病気、配偶者の死など、長く続く複雑な問題によるストレスもあります。一方で、目標に向かって取り組むときなど、ストレスがやる気を引き出すこともあります。'),
 ('注意が必要なストレス', '強いストレスによって、日常生活を送ることが難しくなることがあります。このような状態が長く続く場合のストレスは、注意が必要なものと考えられます。原因が比較的小さなことであっても、「自分ではどうにもできない」と感じ、どう対処すればよいかわからなくなることがあります。その結果、疲れが取れない、集中できない、リラックスできないなどの症状が現れます。長く続くストレスは、過去の心的外傷体験（トラウマ）が関係していることも多く、自覚のないまま自殺願望を強める可能性もあるため、特に注意が必要です。'),
 ('ストレスは自然な反応', 'ストレス反応は、人間の体にもともと備わっている自然な働きで、体の反応として現れることもあります。たとえば、会社の大事な会議で発表することを考えると手に汗をかいたり、怖い映画を見ると心臓がドキドキしたりするのがその例です。こうした反応は、はるか昔、危険と隣り合わせの環境で暮らしていた私たちの祖先が身を守るために、ホルモンが分泌されることで起こるものと考えられています。ストレスの原因が一時的なものであれば、体の反応も通常は短い期間でおさまります。'
  '<br><br>ある研究では、睡眠時間や食事の内容に関係なく、大学生が試験のプレッシャーを感じるとニキビが増えたり悪化したりし、試験が終わるとニキビが減ったと報告されています。腹痛や便秘も、一時的なストレスと関係があるとされています。困難な状況が過ぎ去り、心ではもうストレスを感じていなくても、体はストレスを感じ続け、反応が続くことがあります。これが、より深刻な健康問題につながる場合もあります。'),
 ('ストレスと体の消耗', '英語には「Stress ‘Ages’ A Person（ストレスは人を老けさせる）」という言葉がありますが、近年、ストレスと老化の関係が研究されています。重い病気の家族や障害のあるお子さまの世話を長年続けてきた女性を対象にした研究では、彼女たちの体は血液細胞を十分に再生できなくなっており、実年齢より身体的に10歳年を取っていることが示されました。体の消耗は免疫システムを変化させ、身体機能の低下、心血管疾患、骨粗しょう症、炎症性関節炎、2型糖尿病、一部のがんなど、加齢に関わる病気とも関連があるとされています。また、ストレスによって、特定の毒素や有害となりうる分子をブロックする脳の働きが損なわれることも示唆されています。こうした状態は、アルツハイマー病の患者さんにも共通して見られるものです。'),
 ('病気との関わり', 'これまでの研究では、それまで健康だった人でも、突然の強い心理的ストレスによって重い心機能の低下が起こることが報告されています。ただし、慢性的なストレスだけで心血管疾患になるかどうかは、まだ解明されていません。はっきりしているのは、過剰なストレスが高血圧や高脂血症など、すでにある危険因子を悪化させること、そして怒りっぽく、敵意を示すことの多い人（ストレス時の行動）は心臓病のリスクが高いということです。ストレスに伴う絶望感は、慢性的なうつ病に進むことがあります。慢性的なうつ病になると、健康的な食生活や運動の習慣がおろそかになりやすく、結果として心臓病、肥満、腎機能障害のリスクが高まることになります。'
  '<br><br>ストレスは、重い病気からの回復力も低下させます。スウェーデンの研究では、心臓発作を起こした患者さんのうち、配偶者の不倫、アルコールの乱用、身体的・精神的な暴力など、夫婦間で強いストレスを抱えている人は、予後がよくない傾向にあると報告されています。一方で、ストレスマネジメントのトレーニングを受けることが、心臓発作からの回復を助けることも示されています。'),
 ('今からできることはたくさんあります', 'どんなストレスや困難にも対処できると思っている方でも、将来起こりうるストレスに備えて、効果的な対処法を今から身につけておくことをおすすめします。家族の病気やけがからの回復、仕事に関するストレスなど、よくある長期的なストレスは、前触れなく、いくつも重なって起こることがあります。ご家族に高血圧や心臓病の病歴がある場合は、ストレスマネジメントが特に大切です。'),
]
STIPS = [('原因を探る','ストレスは、意外にも小さなことから生まれているかもしれません。心理の専門家と一緒にストレスの原因を見つけて分析し、それに対処するための行動計画を立ててみませんか。'),
 ('気分の浮き沈みを書き留める','ストレスを感じたときは、そのきっかけや、そのときの気持ち、考えたことを簡単に書き留めておくことをおすすめします。原因は、最初に思っていたほど深刻なものではなく、ほんの小さなことかもしれません。'),
 ('ゆったりした時間を、少なくとも週に2～3回持つ','できれば毎日10分以上、ゆったりした時間を持つことで気分がリフレッシュし、ストレスによる体の反応をやわらげることができます。携帯電話の電源を切って一人で静かに過ごしたり、瞑想したり、好きな音楽を聴いたりと、ご自身に合った方法で心と体を休めてください。'),
 ('10まで数える','怒りを感じたときは、すぐに反応せず、10まで数えて気持ちを落ち着けましょう。それから、もう一度状況を見直してみてください。ウォーキングや軽い運動も、心を落ち着けるのに役立ちます。'),
 ('スケジュールを見直す','物事に優先順位をつけ、優先度の低いことはほかの人に任せましょう（たとえば、忙しい日の夕食はテイクアウトで済ませるなど）。コツは「Should（したほうがよいこと）」と「Must（しなければならないこと）」を見分けることです。しなければならないことを優先し、したほうがよい程度のことは手放しましょう。'),
 ('ほどほどに','ほかの人にも自分にも、完璧を求めすぎないようにしましょう。')]
BOOK = (f'<h2>表西恵先生の著書</h2><figure style="max-width:180px;border:0">{img("book-omonishi","『アメリカ人は気軽に精神科医に行く』表紙")}</figure>'
 '<p>アメリカよりも、家庭や職場で心の悩みやストレスに苦しむ人が多く、自殺者も多いとされる日本。その日本で、なぜ「心の病」はタブー視されるのでしょうか。アメリカで患者さんの心理援助にあたるサイコロジストが、（1）日米の「心の病」への向き合い方の違い、（2）日本における社会的な偏見、（3）アメリカの先進的な心理アセスメント、（4）「心の病」のサインの見つけ方と、サインが出たときの対処法など、問題を未然に防ぐための実践的な方法まで幅広く紹介しています。</p>'
 '<p>さらに、うつ病、不安症、出社・登校拒否、対人恐怖症、PTSD、パニック障害、自殺願望、飛行機恐怖症、人間関係の悩み、子育ての悩み、ご自身の性格の悩みまで、さまざまな心の悩みや病気に応じて、科学的な研究に基づく治療法も紹介しています。</p>'
 f'<p>{ext("https://www.kinokuniya.co.jp/f/dsg-01-9784847065637","本を購入","btn btn-g")}　{ext("https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224","電子版を購入","btn btn-g")}</p>'
 f'<figure style="max-width:170px;border:0">{img("report-omonishi","表西恵先生が執筆を担当した出版物")}</figure>'
 '<p class="kv">その他の出版物：表西恵先生は、この中の『特集　I．各国の精神科医療事情: 米国の精神科医療事情－アメリカ社会におけるサイコロジスト』を執筆しました。</p>')
sub('stress','ストレスとの向き合い方','米国心理学会（APA）が紹介するストレスの特徴と対処法を、サイコロジストの表西恵 Ph.D.が日本語でご紹介します。',
 ''.join((f'<h2>{h}</h2>' if h else '') + f'<p>{p}</p>' for h, p in STRESS)
 + '<h2>ストレスへの対処法</h2><ul>' + ''.join(f'<li><b>{h}：</b>{p}</li>' for h, p in STIPS) + '</ul>'
 + f'<p class="kv">出典：APA（米国心理学会）、訳：表西 恵<br>表西 恵 Ph.D.（カウンセリング心理学博士／おもにし めぐみ）<br>参考：{ext("http://www.apa.org/helpcenter/stress.aspx","http://www.apa.org/helpcenter/stress.aspx")}</p>' + BOOK,
 cur='services', lead='カウンセリング › ストレスの特徴と、心と体を守るための対処法。')

PSY = ('<p><b>「サイコロジスト（Psychologist）」は、日本語の「心理学者」とは少し意味が異なります</b></p>'
 '<p>ここでは、心の専門家である「サイコロジスト」という職業をご紹介します。日本ではあまりなじみのない職業ですが、アメリカでは一般的に、心の悩みや心の病気を扱う専門家を指します。アメリカでサイコロジストとして患者さんを診るには、日本の国家資格にあたる免許が必要です。この免許を取得するのは簡単ではなく、大学で心理学部または関連学部を卒業した後、大学院に進んで博士号を取得することが条件となっています。その間にインターンシップなどさまざまな実習を経験し、卒業後もさらに1年間の臨床経験を積んで、ようやく資格試験を受けることができます。ここまでで、大学卒業後7年近くかかります。各州が定める資格試験に合格すると、サイコロジストとして活動できるようになります。</p>'
 '<p>アメリカではこの分野が非常に重視されており、サイコロジストになるためのハードルも高く設定されています。学校や企業と契約しているサイコロジストや、さまざまな悩みに個別に対応できる専門分野を持つサイコロジストもいます。アメリカよりも自殺者が多く、心の悩みやストレスに苦しむ人がより多いといわれる日本が、この分野でアメリカより大きく遅れているのは残念なことです（日本でも、心理療法を行う公認心理師が国家資格として認められていますが、健康保険の適用にはまだ多くの制約があるようです。また、トレーニングの内容や期間も、米国のサイコロジストほど厳しくはありません）。こうした制度面の違いが、日本で心理療法や心理アセスメントがなじみの薄いものになっている一因かもしれません。</p>'
 '<p>サイコロジストの仕事は、大きく二つに分かれます。心理療法（心理セラピー）と心理査定（アセスメント）です。アメリカではこれらは医療行為とみなされており、健康保険も利用できます。それぞれについて、もう少し詳しくご説明します。</p>'
 '<h2>心理療法（心理セラピー）とは</h2><p>心理療法は、「問題を抱え生き辛さを感じている人の認知と行動に働きかけ、そこに望ましい変容をもたらすことを目指します」＊。少し難しい表現ですが、患者さんの心の悩みや病気に応じて、科学的な研究に基づくさまざまな治療法を用いて心理的な援助を行う、サイコロジストのもっとも中心的な治療です。セラピストは、患者さんがご自身の考え方や物事のとらえ方、行動を分析して理解を深められるよう支援し、患者さんが「自ら対処」できるようサポートします。</p>'
 '<p>心理療法は、セラピストと患者さんの1対1で行うのが一般的ですが、治療内容によっては、カップルやご家族、同じ悩みを持つ人が集まるグループ形式で行うこともあります。対象となる問題は多岐にわたり、たとえば次のようなものがあります。</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['うつ病','不安症','出社・登校拒否','対人恐怖症','さまざまな要因によるPTSD（心的外傷後ストレス障害）','パニック障害','自殺願望','性格の悩み','人間関係の悩み','子育ての悩み','夫婦関係の悩み','その他のさまざまな悩み']) + '</ul>'
 '<p>サイコロジストには厳しい守秘義務があり、所定の同意書を取り交わしたうえで治療を行いますので、相談内容が外部に漏れることはありません。日本では今も、こうした問題に対する社会的な偏見がありますが、日本の現状を考えると、早急に変わっていく必要があると強く感じています。アメリカでは多くの人が気軽にサイコロジストや精神科医を訪れており、それが問題を未然に防ぐことにつながっているといっても過言ではありません。</p>'
 '<h2>心理査定（アセスメント）とは</h2><p>「心理アセスメントとは種々の心理検査や心理・観察面接を通じて、個人の独自性や個別性の特徴や問題点の所在を明らかにする試みであり、そこで得られた所見は時には他の専門家ととも検討を行い、より望ましい援助の方法を探る材料とします」＊。これも少し難しい表現ですが、通常の面接ではなかなか得られない情報を、さまざまな検査によってできる限り集め、診断とその後の治療に役立てるものです。アセスメントの対象は、一般的に次のような分野です。そのほかの問題についても、お気軽にご相談ください。よい治療方法が見つかるかもしれません。</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['性格','知能','大脳機能','心理機能','職業適性','精神障害','注意欠如・多動症（ADHD）','記憶、学習障害（LD）','発達障害、など']) + '</ul>'
 '<h2>サイコロジストが活躍する場所</h2><p>サイコロジストは専門性の高い職業ですが、社会のさまざまな分野で活躍しています。学校の相談室、病院、診療所、拘置所、少年院、刑務所、ナーシングホーム、企業など、活動の場は多岐にわたります。</p>'
 '<h2>サイコロジストと精神科医（Psychiatrist、サイカイアトリスト）の違い</h2><p>サイコロジストは、よく精神科医と混同されます。二つの職業の大きな違いは、学位と、心の病気へのアプローチの方法です。前述のとおり、サイコロジストには博士号（Ph.D.またはPsy.D.）が必要ですが、精神科医には医師の資格（M.D.、D.O.）が必要です。精神科医は一般的に薬を用いて心の病気を治療し、サイコロジストは心理療法でアプローチします。症状の程度にもよりますが、現在では心理療法と薬を組み合わせた治療がより効果的だと考えられています。サイコロジストと精神科医が同じ病院や診療所に所属し、協力して治療にあたることもあります。</p>'
 '<p class="kv">＊参考文献：日本臨床心理士資格認定協会ウェブサイト<br>表西 恵 Ph.D.（カウンセリング心理学博士／おもにし めぐみ）</p>' + BOOK)
sub('psychologist','アメリカのサイコロジストとは？','アメリカの心の専門家「サイコロジスト」の仕事（心理療法・心理アセスメント）と精神科医との違いを、表西恵 Ph.D.が解説します。', PSY, cur='services', lead='カウンセリング › アメリカの心の専門家「サイコロジスト」について。')

REPORT = ['人間ドックとは、生活習慣病の予防やがんの早期発見などを目的とした総合的な健康診断です。検査内容は施設によってさまざまですが、日本人に多い主ながんや、動脈硬化が原因となる病気の検診を、一般的な健康診断と組み合わせているところが多いようです。',
 'がんを経験した方の中には、進行がんが見つかってから「毎年健診を受けていたのに…」と驚く人が少なくありません。実は、毎年の一般的な健康診断には、がん検診はほとんど含まれていないのです。がんは進行すると、体にも心にも、そしてお金の面でも大きな負担になる病気です。だからこそ、毎年人間ドックを受けて、自覚症状が出る前の早期発見・早期治療を心がけたいものです。今回は、倉岡クリニックで受けた人間ドックの体験をレポートします。',
 '病院って、ほとんどの人は苦手ですよね？　なんとなく暗くて寒くて、病人がいっぱいいて、元気な自分まで病気になってしまいそう。先生も無愛想で、ほんの一瞬しか相手にしてくれない。病院は痛い、臭い、汚い……なんて思っているのは私だけでしょうか。',
 '今回は、1年以上続いている喉のあたりの痛みを診てもらいたくて、胃カメラ（経鼻）で検査をしてもらおうと、思い切って新しく開業した倉岡クリニックに予約を入れました。ですが、病院嫌いの私は、予約を入れた2週間ほど前から緊張しっぱなし。なにしろ病院は苦手ですから。',
 '当日、倉岡クリニックに到着して中に入ると、受付のスタッフが温かく迎えてくれました。やっぱり日本人には、日本人のクリニックがアットホームでいいですね。待合室には日本語のDVDが流れていて、うれしい限りです。お子さま連れの方のための待合スペースもあり、塗り絵をしたり遊んだりできるようになっています。',
 'ここまでの私の第一印象は「きれい、明るい、清潔！」。おかげで、安心して名前を呼ばれるのを待つことができました。名前を呼ばれると、とてもきれいな更衣室に案内され、人間ドックの準備をします。しかも、人間ドックを受ける人専用のラウンジは眺めもよく、日本語の番組も見られます。検査後のためだと思うのですが、コーヒーやチョコなどのお菓子も置いてありました。まるで空港のビジネスクラスラウンジのようです。',
 'いちばん怖かった胃カメラも、検査の前にレオム先生がこれからの流れを細かく、親切に説明してくださいました。おかげで、胃カメラへの恐怖はかなり薄れました。だって、鼻から通す「胃カメラ」と聞くと、「えっ？」と思いませんか？　でも、喉から通すよりはるかに楽だということが、実際に体験してわかりました。この経鼻の胃カメラは、アトランタではまだ数か所でしか受けられないそうです。最新の技術を取り入れて、患者がいかに苦しまず、リラックスして検査を受けられるかを考えていることは、写真を見ていただければすぐにわかると思います。アメリカでは、全身麻酔をして喉から通す方法が主流です。倉岡クリニックさん、苦しまずに検査してくれてありがとうございます！',
 '何も知らなかった私は、胃カメラだけだと思っていたのですが、腹部超音波（肝臓、胆のう、膵臓、腎臓、脾臓）の検査までしていただきました。人間ドックのパッケージD以上に含まれているそうです。妊婦さんにしか使わないと思っていた超音波検査で、いろいろな内臓が見えました。がんや腫瘍も見えるそうです。しこりや痛みを感じている方は、ぜひ診てもらうとよいと思います。',
 'そのほかにも、倉岡先生による問診と診察はもちろん、定番の体重、身長、血圧、体脂肪の測定、視力検査、聴力検査もしていただきました。さらに胸部X線、心電図、便潜血検査、尿検査、血液検査などなど、至れり尽くせりのコースでした。これだけ診ていただければ、しばらくは安心して人生を楽しめそうです。',
 '自分が想像していた人間ドックとは、まったく違う人間ドックでした。とにかく最新の技術を取り入れ、いかに快適に検査を受けられるかを大切にしている、それが倉岡クリニックでした。',
 'しこりを見つけたり痛みが出たりしてから病院に行くより、定期的に検診を受けて早期に発見すれば、ほとんどの病気は完治するといわれています。皆さんも、30代になったら一度検診を受けてみてはいかがでしょうか。',
 '最後に、人間ドックでお世話になった倉岡先生、レオム先生、そしてよく教育されたスタッフの皆さんは、とても感じがよく親切でした。病院嫌いの私も、ここならぜひ今後もお世話になりたいと思いました。お世辞抜きです。倉岡クリニックのスタッフの皆さま、どうもありがとうございました。']
sub('report','倉岡クリニックで人間ドックを受けてみました','倉岡クリニックで人間ドックを受けた体験レポート。胃カメラ（経鼻）、腹部超音波、問診や各種検査の様子をご紹介します。',
 ''.join(f'<p>{p}</p>' for p in REPORT) + '<p style="text-align:right">（佐藤弘康）</p><p><a href="ningendoc.html">人間ドックのパッケージを見る ›</a></p>',
 cur='ningendoc', lead='人間ドック体験レポート', im='report', alt='人間ドック体験レポート')

ROOMS = [('アトランタ医院','Atlanta Location','https://doxy.me/kuraoka'),('オハイオ医院','Ohio Location','https://doxy.me/miyazaki'),
         ('オハイオ医院（カウンセリング）','Ohio Location (Counseling)','https://doxy.me/omonishi'),('ダラス医院','Dallas Location','https://doxy.me/nakashima')]
def rooms_block(en=False):
    h = ('Join Your Video Visit' if en else '診察ルームに入る（Room URL）')
    lead = ('About 5 minutes before your appointment, tap Join Visit for your location. You can also copy the link and save it for later.'
            if en else '予約時間の5分前になったら、受診する医院の「診察ルームを開く」を押してください。リンクのコピーもできます。')
    note = ('Telemedicine is by appointment only. Please don’t use the link outside your scheduled time.' if en else '完全予約制です。予約時間外のご利用はご遠慮ください。')
    cards = ''.join(
        f'<div class="room"><p class="room-name">{en_n if en else ja}</p><code class="room-url">{u}</code>'
        f'<div class="room-acts"><a class="btn btn-p" href="{u}" target="_blank" rel="noopener">{"Join Visit" if en else "診察ルームを開く"}</a>'
        f'<button class="btn btn-w room-copy" type="button" data-copy="{u}" data-done="{"Copied" if en else "コピーしました"}">{"Copy Link" if en else "リンクをコピー"}</button></div></div>'
        for ja, en_n, u in ROOMS)
    return (f'<section class="sec rooms-sec" style="padding-top:clamp(12px,2vw,24px)" aria-labelledby="rooms-h"><div class="wrap">'
            f'<div class="sec-hd"><div><h2 id="rooms-h">{h}</h2><p>{lead}</p></div></div><div class="rooms">{cards}</div><p class="room-note">{note}</p></div></section>')

# --- オンライン診療
TSTEP = [('STEP 1','5分前にサインイン','予約時間の5分前までに doxy.me にサインインしてお待ちください。','<p>予約時間の5分前までに、次の手順で doxy.me にサインインしてお待ちください。</p>'),
 ('STEP 2','診察ルームに入る','受診する医院のリンクを開きます（ページ上部のボタンからも入れます）。','<p>受診する医院のリンクを押すと、診察ルームが開きます（アドレスバーにURLを入力しても同じです）。予約なしでの診察はできません。予約時間外のご利用はご遠慮ください。</p><ul><li>アトランタ医院：<a href="https://doxy.me/kuraoka" target="_blank" rel="noopener">https://doxy.me/kuraoka</a></li><li>オハイオ医院：<a href="https://doxy.me/miyazaki" target="_blank" rel="noopener">https://doxy.me/miyazaki</a>（カウンセリング：<a href="https://doxy.me/omonishi" target="_blank" rel="noopener">https://doxy.me/omonishi</a>）</li><li>ダラス医院：<a href="https://doxy.me/nakashima" target="_blank" rel="noopener">https://doxy.me/nakashima</a></li></ul><p>このページ上部の「診察ルームに入る」のボタンからも、そのまま入れます。</p>'),
 ('STEP 3','カメラとマイクをオン','図のとおりに、カメラとマイクをオンにします。','<p>図のとおりに、カメラとマイクをオンにしてください。</p>'),
 ('STEP 4','名前を入力して Check In','ローマ字でフルネームを入力し、Check In をクリック（タップ）。','<p>ローマ字でフルネームを入力し、Check In をクリック（タップ）してください。</p>')]
t_body = ph('オンライン診療（Telemedicine）','パソコンやスマートフォン、タブレットを使って、ご自宅からビデオ通話で医師の診察を受けられます。完全予約制のため、事前にお電話でご予約ください。', im='hero-tele', alt='オンライン診療も行っています')
t_body += rooms_block()
t_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>オンライン診療とは</h2><p>パソコンやスマートフォン、タブレットのビデオ通話機能を使って、オンラインで医師の診察を受けられるサービスです。オンライン診療サービス「Doxy.me」を利用しているため、次の環境があれば簡単に受診できます。</p>'
 '<ul><li>完全予約制（予約なしでの診察はできません。必ずお電話でご予約ください）</li><li>カメラとマイクの付いたパソコン、スマートフォン、またはタブレット</li></ul>'
 '<h2>予約方法（完全予約制）</h2><h3>初めて受診される方</h3><ol><li>当院までお電話ください。まず仮予約として、受診日を確保します。</li><li>「患者登録票」と「問診票」を<a href="forms.html">ダウンロード</a>してご記入のうえ、各医院までメールでお送りください。<br>'
 '送付先　アトランタ医院：<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>　オハイオ医院：<a href="mailto:ohio@kuraokaclinic.com">ohio@kuraokaclinic.com</a>　ダラス医院：<a href="mailto:dallas@kuraokaclinic.com">dallas@kuraokaclinic.com</a></li>'
 '<li>ご登録いただいたメールアドレスに、当院からオンライン診療の案内が届いたら、予約完了です。</li></ol><h3>以前に受診されたことがある方</h3><p>当院までお電話ください。</p>'
 '<h2>こんな方におすすめです</h2><ul><li>日本語で診察を受けたいが、近くに日本語で受診できる医療機関がない</li><li>体調はよくないが、忙しくて通院する時間がない</li><li>お子さまが小さく、通院の時間を取るのが難しい</li><li>クリニックまでの移動が難しい</li></ul>'
 '<h2>診察料</h2><p>来院時の診察と同様に、診察料がかかります。オンライン診療が保険の対象になるかどうかは、保険会社やプランによって異なりますので、ご加入の保険会社へ直接お問い合わせください。保険をお持ちでない方は、当院へお問い合わせください。</p>'
 '<h2>ご注意</h2><p>症状によっては、オンライン診療ができない場合があります。血液検査やレントゲンなどの検査が必要な場合は、ご自宅近くの検査機関で受けていただくこともできます。お薬が処方された場合は、ご指定の薬局に処方せんを電子送信します。</p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>診察当日の流れ</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('tsteps', n, t, ds, dt) for n, t, ds, dt in TSTEP) +
 f'</div><figure style="margin:28px 0 0;background:#fff;border-radius:var(--r);overflow:hidden">{img("tele-how","doxy.me のチェックイン手順（カメラとマイクをオンにし、ローマ字でフルネームを入力して Check In）")}</figure></div></section>' + cta_band())
page('telemedicine','オンライン診療','倉岡クリニックの日本語オンライン診療（Telemedicine）。Doxy.meを使ったビデオ通話での診察です。完全予約制。予約方法、当日の流れ、診察料、ご注意のご案内。', t_body, 'telemedicine')

# --- 書類
f_cards = ''
for c in CLINICS:
    links = ''.join(f'<a href="{UP}{p}" target="_blank" rel="noopener"><span>{t}{f"<small>{s}</small>" if s else ""}</span>{DL}</a>' for t, s, p in FORMS[c['id']])
    f_cards += f'<div class="rv"><h2 style="font-size:20px;margin:0 0 12px">{c["name"]}</h2><div class="dl">{links}</div><p class="kv" style="margin-top:10px">＊メールでの書類の送付先：<a href="mailto:{c["mail"]}">{c["mail"]}</a></p></div>'
sub('forms','各種書類','倉岡クリニック各医院（アトランタ・ダラス・オハイオ）の患者登録票、問診票、人間ドック申込書（PDF）をダウンロードできます。',
 f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-l">{f_cards}</div>'
 '<p class="kv" style="margin-top:24px">＊PDFファイルが表示またはダウンロードされない場合は、このページを再読み込み（リロード）してください。</p></div></section>',
 cur='forms', lead='必要な書類をダウンロードし、パソコンなどで入力してから印刷するか、印刷後に手書きでご記入ください。記入済みの書類は、ご来院時にお持ちいただくか、各医院のメールアドレスまでお送りください。', aside=False)

# --- 保険
TRAVEL = ['AIU','東京海上日動火災保険','三井住友保険','損保日本興亜','JI','アイオイ','プレステージ']
ATL_INS = ['Blue Cross Blue Shield（PPO、POSのみ　※HMOはネットワーク外扱い）','Cigna','Aetna','Ambetter','First Health']
OH_INS = ['UHC','UMR','Surest']
h_body = ph('保険の取り扱いについて','当院では、日本の海外旅行保険およびアメリカの各種健康保険を取り扱っています。ご利用いただける保険は医院によって異なりますので、以下をご確認ください。')
h_body += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap">'
 '<div class="grid g-2">'
 + card_tx('ins','日本の保険','日本の海外旅行保険','日本で加入された海外旅行保険は、キャッシュレスでご利用いただけます。',
   '<p>日本で加入された次の海外旅行保険は、キャッシュレスでご利用いただけます（代理請求サービス）。</p><ul>' + ''.join(f'<li>{x}</li>' for x in TRAVEL) + '</ul><p><b>＊健診、予防接種、持病は対象外です。</b></p>')
 + card_tx('ins','アメリカの保険','ネットワーク内・外について','当院と保険会社の間に契約がある場合は「ネットワーク内」になります。',
   '<p>当院と保険会社の間に契約がある場合は「ネットワーク内」、契約のない保険会社は「ネットワーク外」になります。</p><p>＊ネットワーク外の保険をお持ちの方でも、ご加入のプランによっては保険会社から支払いを受けられる場合があります。</p><p>＊その他の保険については、お電話またはメールでお問い合わせください。</p>')
 + card_tx('ins','アトランタ医院','ネットワーク内の保険','Blue Cross Blue Shield（PPO、POS）、Cigna、Aetna、Ambetter、First Health',
   '<ul>' + ''.join(f'<li>{x}</li>' for x in ATL_INS) + '</ul><p>＊その他の保険については、お電話またはメールでお問い合わせください。</p><p>＊ネットワーク外の保険をお持ちの方でも、ご加入のプランによっては保険会社から支払いを受けられる場合があります。</p><p class="kv">770-980-0000／info@kuraokaclinic.com</p>')
 + card_tx('ins','オハイオ医院','ネットワーク内の保険','UHC、UMR、Surest',
   '<ul>' + ''.join(f'<li>{x}</li>' for x in OH_INS) + '</ul><p>＊その他の保険については、お電話またはメールでお問い合わせください。</p><p class="kv">614-766-5500／ohio@kuraokaclinic.com</p>')
 + card_tx('ins','ダラス医院','保険について','お電話またはメールでお問い合わせください。','<p>お電話またはメールでお問い合わせください。</p><p class="kv">972-306-0808／dallas@kuraokaclinic.com</p>')
 + '</div><div class="prose" style="margin-top:32px"><h2>日本の海外旅行保険（キャッシュレス対象）</h2><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in TRAVEL) + '</ul><p>＊健診、予防接種、持病は対象外です。</p></div></div></section>' + cta_band())
page('hoken','保険の取り扱いについて','倉岡クリニックの保険の取り扱い。日本の海外旅行保険はキャッシュレスでご利用いただけます。アトランタ医院・オハイオ医院のネットワーク内保険のご案内。', h_body, 'hoken')

# --- 医院案内・アクセス
l_sec = ''
for c in CLINICS:
    w, h = isize(c['img'])
    l_sec += (f'<section class="sec{" alt" if c["id"]=="dallas" else ""}" id="{c["id"]}"><div class="wrap split"><div class="rv">'
              f'<h2 style="font-size:clamp(22px,3vw,32px);margin-bottom:12px">{c["name"]}</h2>{clinic_detail(c)}'
              f'<p style="margin-top:16px"><a class="btn btn-p" href="{telhref(c["tel"])}">{PHONE}{c["tel"]}</a></p></div>'
              f'<div class="rv"><div style="border-radius:var(--r);overflow:hidden;margin-bottom:14px">{img(c["img"], c["name"] + "のスタッフ")}</div>'
              f'<iframe class="map" title="{c["name"]}の地図" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={c["map"]}&t=m&z=12&output=embed&iwloc=near"></iframe></div></div></section>')
jump = '<div class="wrap" style="padding-bottom:8px"><div class="chips" style="margin:0">' + ''.join(f'<a class="btn btn-g" href="#{c["id"]}">{c["name"]}</a>' for c in CLINICS) + '</div></div>'
page('location','医院案内・アクセス','倉岡クリニック アトランタ医院（Marietta, GA）、ダラス医院（Carrollton, TX）、オハイオ医院（Columbus, OH）の住所、電話番号、診療時間、地図。',
     ph('医院案内・アクセス', HOLIDAY) + jump + l_sec + cta_band(), 'location')

# --- 当院について / スタッフ
s_body = ph('当院について','日本人医師とスタッフが、日本語で丁寧にご説明します。', im='staff-atlanta', alt='倉岡クリニック アトランタ医院のスタッフ')
s_body += (f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap"><p class="lead rv">倉岡クリニックは、ジョージア州、テキサス州、オハイオ州に拠点を持ち、アメリカで暮らす皆さまの健康をサポートしています。日本語と英語の両方で診療を行い、症状や検査結果、治療方針について、わかりやすく丁寧にご説明します。日本の海外旅行保険をお持ちの方はキャッシュレスでご利用いただけます。ご自宅から受診できるオンライン診療も行っています。</p></div></section>'
 f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>医師・スタッフ</h2><p>カードを開くと、経歴をご覧いただけます。</p></div></div><div class="grid g-p">{doctor_cards()}</div>'
 f'<div style="display:flex;align-items:center;gap:14px;margin-top:24px">{img("abim-badge","American Board of Internal Medicine 認定バッジ")}<p class="kv" style="margin:0">倉岡真紀医師：The American Board of Internal Medicine certified</p></div></div></section>'
 f'<section class="sec"><div class="wrap"><div class="sec-hd"><div><h2>各医院のご案内</h2></div><a class="more" href="location.html">医院案内・アクセス ›</a></div><div class="grid g-l g-stack">{clinic_cards("clinic-about")}</div>'
 f'<p class="kv" style="margin-top:20px">メディカルスパ：{ext(SPA,"AdvancedMD Aesthetics of Atlanta（別サイト）")}</p></div></section>' + cta_band())
page('staff','当院について・医師紹介','倉岡クリニックについて。倉岡真紀医師、レオム マーク医師、ムーン・ステファニーPA-C、宮崎郁医師、表西恵Ph.D.、提携医の松木隆志医師の経歴と、アトランタ・ダラス・オハイオ各医院のご案内。', s_body, 'staff')

# --- 診療科目（一覧）
sv_body = ph('診療科目', '日本語と英語で、一般内科・小児科、人間ドック、各種検診、予防接種、ペインクリニック、禁煙外来、カウンセリング、オンライン診療を行っています。', crumb=True)
sv_body += f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-s">{services_cards("svc-page")}</div></div></section>' + cta_band()
page('services', '診療科目', '倉岡クリニックの診療科目一覧。一般内科・小児科、人間ドック、婦人科検診、小児科健診、予防接種、ペインクリニック、禁煙外来、カウンセリング、オンライン診療。', sv_body, 'services')

# --- 求人
sub('careers','求人情報','倉岡クリニック オハイオ医院のスタッフ募集。',
 '<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap"><div class="prose"><h2>オハイオ医院</h2><p>オハイオ医院では、アシスタントを募集しています。ご応募の際は、履歴書を <a href="mailto:nami@kuraokaclinic.com">nami@kuraokaclinic.com</a> までお送りください。</p>'
 '<p><a class="btn btn-p" href="mailto:nami@kuraokaclinic.com">履歴書を送る</a></p></div></div></section>',
 lead='オハイオ医院ではスタッフを募集しています。', aside=False, cta=False)

print('built', sorted(p.name for p in OUT.glob('*.html')))


# ---------- SEO: titles, descriptions, social cards, language pairs, structured data (WordPress export) ----------
def seo_title(m):
    t = re.sub(r'\s*\|\s*Kuraoka Clinic$', '', m['title'] or '').strip()
    if m['lang'] == 'en':
        if m['slug'] in ('en', 'en-index') or not t or t == 'Kuraoka Clinic':
            return 'Kuraoka Clinic | Japanese and English Medical Care in Atlanta, Dallas and Ohio'
        return f'{t} | Kuraoka Clinic (Atlanta, Dallas, Ohio)'
    if m['slug'] == 'index':
        return '倉岡クリニック｜アトランタ・ダラス・オハイオの日本語クリニック（内科・小児科・人間ドック）'
    return f'{t}｜倉岡クリニック（アトランタ・ダラス・オハイオ）'

def org_ld(en):
    days = {'月曜日':'Monday','火曜日':'Tuesday','水曜日':'Wednesday','木曜日':'Thursday','金曜日':'Friday','土曜日':'Saturday','日曜日':'Sunday'}
    def hours(c):
        out = []
        for d, v in c['hours']:
            if v == '休診': continue
            o, cl = [x.strip() for x in v.split('-')]
            out.append({"@type":"OpeningHoursSpecification","dayOfWeek":days[d],"opens":o,"closes":cl})
        return out
    clinics = [{"@type":"MedicalClinic","@id":f"{ORIG}/location/#{c['id']}",
                "name":f"Kuraoka Clinic {c['en']}" if en else f"倉岡クリニック {c['name']}",
                "url":ORIG + ('/en/location/' if en else '/location/'),"telephone":"+1-"+c['tel'],"faxNumber":"+1-"+c['fax'].replace('.','-'),"email":c['mail'],
                "address":{"@type":"PostalAddress","streetAddress":c['street'],"addressLocality":c['city'],"addressRegion":c['region'],"postalCode":c['zip'],"addressCountry":"US"},
                "openingHoursSpecification":hours(c),"availableLanguage":["Japanese","English"],"sameAs":[c['fb']],
                "medicalSpecialty":["PrimaryCare","Pediatric","Gynecologic","Psychiatric"],"parentOrganization":{"@id":f"{ORIG}/#org"}} for c in CLINICS]
    org = {"@type":"MedicalOrganization","@id":f"{ORIG}/#org","name":"Kuraoka Clinic","alternateName":"倉岡クリニック","url":ORIG + '/',
           "logo":ORIG + ifile('logo'),"email":"info@kuraokaclinic.com","sameAs":[c['fb'] for c in CLINICS],
           "areaServed":["Georgia","Texas","Ohio"],"availableLanguage":["Japanese","English"],"subOrganization":[{"@id":x["@id"]} for x in clinics]}
    site = {"@type":"WebSite","@id":f"{ORIG}/#site","url":ORIG + '/',"name":"Kuraoka Clinic","alternateName":"倉岡クリニック","inLanguage":["ja","en"],"publisher":{"@id":f"{ORIG}/#org"}}
    return {"@context":"https://schema.org","@graph":[org, site] + clinics}

def doctors_ld():
    g = []
    for k, im, ja, en, dept, *_ in DOCTORS:
        name = re.sub(r',\s*(M\.D\.|Ph\.D\.|PA-C)$', '', en).title()
        g.append({"@type":"Person","name":name,"alternateName":ja,"jobTitle":dept,"honorificSuffix":en.split(',')[-1].strip(),
                  "image":ORIG + ifile(im),"worksFor":{"@id":f"{ORIG}/#org"}})
    return {"@context":"https://schema.org","@graph":g}

def crumbs_ld(path, name, en):
    home = ORIG + ('/home-en/' if en else '/')
    items = [{"@type":"ListItem","position":1,"name":"Home" if en else "ホーム","item":home}]
    if path not in ('/', '/home-en/'):
        items.append({"@type":"ListItem","position":2,"name":name,"item":ORIG + path})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}

def seo_heads():
    heads = {}
    rev = {v: k for k, v in WP_PATH.items()}
    for path, m in WP_META.items():
        en = m['lang'] == 'en'
        t = seo_title(m); WP_TITLE[path] = t
        url = ORIG + path
        h = [f'<meta name="description" content="{E(m["desc"])}">',
             '<meta property="og:type" content="website">', '<meta property="og:site_name" content="Kuraoka Clinic">',
             f'<meta property="og:title" content="{E(t)}">', f'<meta property="og:description" content="{E(m["desc"])}">',
             f'<meta property="og:url" content="{url}">', f'<meta property="og:image" content="{ORIG}{ifile("hero-family")}">',
             f'<meta property="og:locale" content="{"en_US" if en else "ja_JP"}">', '<meta name="twitter:card" content="summary_large_image">']
        if path.startswith('/en/'): h.append(f'<link rel="canonical" href="{url}">')
        pair = WP_PATH.get(PAIR(m['slug']))
        if pair and pair in WP_META:
            ja_p, en_p = (pair, path) if en else (path, pair)
            h += [f'<link rel="alternate" hreflang="ja" href="{ORIG}{ja_p}">', f'<link rel="alternate" hreflang="en" href="{ORIG}{en_p}">',
                  f'<link rel="alternate" hreflang="x-default" href="{ORIG}{ja_p}">']
        lds = []
        if m['slug'] in ('index', 'en', 'location', 'en-location'): lds.append(org_ld(en))
        if m['slug'] in ('staff', 'en-staff'): lds.append(doctors_ld())
        name = re.sub(r'\s*\|\s*Kuraoka Clinic$', '', m['title'] or '').strip() or ('Kuraoka Clinic' if en else '倉岡クリニック')
        lds.append(crumbs_ld(path, name, en))
        h += [f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds]
        heads[path] = '\n'.join(h) + '\n'
    return heads

exec(open(ROOT/'build_en.py', encoding='utf-8').read())

if WPMODE:
    import hashlib as _h
    css = '@import url("https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap");\n' + (ROOT/'assets'/'style.css').read_text(encoding='utf-8')
    js = (ROOT/'assets'/'app.js').read_text(encoding='utf-8')
    data = {'version': VER, 'css': css, 'js': js, 'pages': WP_PAGES, 'lang': WP_LANG, 'titles': WP_TITLE, 'head': seo_heads()}
    (OUT/'wp').mkdir(parents=True, exist_ok=True)
    (OUT/'wp'/'data.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf-8')
    print('wp export', len(WP_PAGES), 'pages', sorted(WP_PAGES))
