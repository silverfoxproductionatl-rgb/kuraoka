# Preview: advancedmdaesthetics.com rebuilt with the Kuraoka Clinic design system.
# Reuses build.py helpers (cards, lightbox markup) and ../assets/style.css + app.js.
import os, html, re
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
src = (ROOT/'build.py').read_text(encoding='utf-8').split('\n')
cut = next(i for i, l in enumerate(src) if l.startswith('# =====')) # helpers only
ns = {'__file__': str(ROOT/'build.py')}
exec('\n'.join(src[:cut]), ns)
g = ns; E = html.escape
O = 'https://advancedmdaesthetics.com'
U = O + '/wp-content/uploads/'
SIZES = {}
def reg(name, path, w, h): SIZES[name] = (U + path, w, h)
for n, p, w, h in [('logo','2022/11/2405649-2.png',325,108),('hero','2022/11/hero-bg-final-1.png',1440,929),
    ('cta','2022/11/CTA-form-bg.png',1440,732),('duo','2022/11/img1.jpg',652,565),('girl','2022/11/gallery-girl-Desktop-1.png',653,621),
    ('body','2022/11/body-min.jpg',350,350),('skin','2022/11/Skin-and-face-min.jpg',350,350),('inj','2022/11/injectables-min.jpg',350,350),
    ('well','2022/11/wellness-min.jpg',350,350),('r19','2022/11/Rectangle-19.png',360,500),('r20','2022/11/Rectangle-20.png',360,500),
    ('r21','2022/11/Rectangle-21.png',360,500),('r22','2022/11/Rectangle-22-1.png',360,500),('fav','2022/12/AdvancedMDFavIcon.png',64,64)]:
    reg(n, p, w, h)
TPIC = {'trusculpt-id': ('2022/12/AdobeStock_287013920-1.jpg', 575, 877), 'trusculpt-flex': ('2022/12/AdobeStock_499029559-1.jpg', 585, 877), 'laser-hair-removal': ('2022/11/AdobeStock_329110059-1-min.jpg', 650, 975), 'laser-tattoo-removal': ('2022/11/AdobeStock_201941443-1-min.jpg', 605, 875), 'chemical-peels': ('2022/12/AdobeStock_433221062-1-1.jpg', 601, 792), 'laser-facials': ('2022/11/AdobeStock_210649401-1-min.jpg', 355, 532), 'acne-treatment-with-aviclear': ('2022/11/AdobeStock_241922640-1.jpg', 605, 908), 'rf-microneedling': ('2022/12/AdobeStock_518250482-1.jpg', 650, 877), 'non-surgical-facelift': ('2022/12/AdobeStock_287975599-1-min.jpg', 736, 908), 'dermaplaning': ('2022/12/AdobeStock_498343304-1.jpg', 608, 877), 'hydrafacial': ('2022/11/AdobeStock_380238019-1.jpg', 605, 908), 'hydrafacial-keravive': ('2022/11/AdobeStock_468971040-1.jpg', 605, 908), 'alma-ted-hair-restoration': ('2022/12/AdobeStock_494129421-1-min.jpg', 370, 490), 'botox': ('2022/11/AdobeStock_280740720_Preview-1.png', 604, 877), 'dermal-fillers': ('2022/11/AdobeStock_546038867-1-min.jpg', 604, 906), 'prp-platelet-rich-plasma': ('2022/12/AdobeStock_330456406-1-min.jpg', 355, 497), 'iv-therapy': ('2022/12/AdobeStock_231426556-1.jpg', 656, 877), 'vitamin-b12-injections': ('2022/12/AdobeStock_383216669-1-min.jpg', 585, 877), 'semaglutide-weight-loss-injection': ('2022/12/AdobeStock_182184535-1-min.jpg', 1080, 1358), 'nad-injections': ('2023/03/AdobeStock_267995972-1-min.jpg', 900, 1311), 'stem-cells': ('2024/04/stem-cells-5-min.jpg', 604, 877), 'sexual-wellness': ('2024/04/sexual-wellness-treatment-1-min.jpg', 604, 877)}
for k,(pp,w,h) in TPIC.items(): reg('t-'+k, pp, w, h)
g['ifile'] = lambda n: SIZES[n][0]
g['isize'] = lambda n: SIZES[n][1:]
g['GO'] = lambda: 'Learn more'
g['LANG'][0] = 'en'
card_ph, card_tx, img, ext = g['card_ph'], g['card_tx'], g['img'], g['ext']
PHONE, EXT = g['PHONE'], g['EXT']
TEL, TELH = '678-846-3737', 'tel:+16788463737'
ADDR = '1640 Powers Ferry Road SE, Building 30, Marietta, GA 30067'

T = [  # (category, name, path, description from the current site)
 ('Body','TruSculpt iD','trusculpt-id','A non-surgical body contouring treatment that uses monopolar radiofrequency (RF) energy to sculpt the body.'),
 ('Body','TruSculpt Flex','trusculpt-flex','A non-invasive body sculpting treatment that builds muscle with electrical stimulation.'),
 ('Body','Laser Hair Removal','laser-hair-removal','An effective and permanent way to eliminate unwanted hair everywhere on the body.'),
 ('Body','Laser Tattoo Removal','laser-tattoo-removal','The most reliable method of lifting unwanted ink pigments from the skin to erase a tattoo.'),
 ('Skin & Face','Chemical Peel','chemical-peels','A quick skin refresh with exceptional results, professionally administered.'),
 ('Skin & Face','Laser Facial','laser-facials','Quick laser procedures that improve the skin and its tone and stimulate collagen production.'),
 ('Skin & Face','Acne Treatment with AviClear','acne-treatment-with-aviclear','Acne can continue into your adult years. AviClear is here to help.'),
 ('Skin & Face','RF Microneedling','rf-microneedling','One of the most in-demand aesthetic procedures today. Rejuvenates the skin and works for all skin types.'),
 ('Skin & Face','Non-Surgical Facelift','non-surgical-facelift','As we age we lose collagen in the skin. A non-surgical facelift can help bring those features back.'),
 ('Skin & Face','Dermaplaning','dermaplaning','A painless way to remove unwanted facial hair and get super soft, smooth skin.'),
 ('Skin & Face','HydraFacial','hydrafacial','An innovative facial treatment that cleans and rejuvenates the face.'),
 ('Skin & Face','HydraFacial Keravive','hydrafacial-keravive','A unique scalp treatment that cleanses, stimulates, nourishes and hydrates, so it stays healthy.'),
 ('Skin & Face','Hair Restoration','alma-ted-hair-restoration','Alma TED is an innovative hair restoration treatment for thinning hair.'),
 ('Injectables','Botox','botox','Even if you are starting to see the first signs of wrinkles on your face, Botox can help.'),
 ('Injectables','Dermal Fillers','dermal-fillers','One of the most beloved anti-aging treatments. Quick, easy, and no recovery.'),
 ('Injectables','PRP','prp-platelet-rich-plasma','A safe and natural treatment that uses your blood to improve hair growth and revive the skin.'),
 ('Wellness','IV Therapy','iv-therapy','An intravenous solution of vitamins and minerals to replenish your body.'),
 ('Wellness','B12 Injections','vitamin-b12-injections','Essential vitamins like B12 help make up for what the body lacks.'),
 ('Wellness','Semaglutide Injections','semaglutide-weight-loss-injection','Start your weight loss journey with semaglutide weight loss injections.'),
 ('Wellness','NAD+ Injections','nad-injections','NAD+ injections can help relieve fatigue and brain fog.'),
 ('Wellness','Stem Cells','stem-cells','Regenerative medicine for skin, hair, healing and joint function.'),
 ('Wellness','Sexual Wellness','sexual-wellness','Treatment options to enhance intimacy and satisfaction.'),
]
CATS = [('Body','body','Contour, tone and smooth'),('Skin & Face','skin','Clear, bright and firm skin'),
        ('Injectables','inj','Natural looking rejuvenation'),('Wellness','well','Feel your best, inside and out')]
CONCERNS = [('Age Spots','age-spots','r19','Dark spots that seem to pop up on the face almost overnight can be lifted away with science based treatments.'),
            ('Hair Loss','hair-loss','r20','Thinning hair can happen at any age. Advanced options help restore fullness.'),
            ('Rosacea','rosacea','r21','Flushed skin that turns red quickly? Learn how rosacea can be calmed and managed.'),
            ('Weight Loss','weight-loss','r22','Stubborn weight that will not budge? Medical weight loss can help.')]
REVIEWS = [('Alexandrea Peralta','So happy to have found Advanced Aesthetics! As somebody who has been getting treatments done for some time in different places, this has been by…'),
           ('happyGinger100','Great experience here getting the first treatment of brow permanent makeup removal. Dr. Maki and staff were very welcoming and respectful…'),
           ('Constance Colley','Dr. Maki and her staff are the absolute best. She is so skilled and she takes the time to listen to exactly what you need…'),
           ('Angela James','I had a HydraFacial with Josselyn and had a great experience. First she is extremely kind and thoughtful with her clients…'),
           ('Asia Nelson','I’ve gone here multiple times for lip flips and lip filler, I love it every single time. The staff is so friendly and Dr. Maki…')]

def tr_card(c, n, p, d):
    return card_ph('treat', 't-'+p, n, d, f'<p>{d}</p><p class="kv">Category: {c}</p>', ey=c, href=f'{O}/treatments/{p}/', label='Read the full page ↗', glass=False)

hero = [('hero','Medical Spa in Atlanta','Unlock your true beauty','Trust your skin, face, and body to AdvancedMD Aesthetics.','#treatments','View all treatments'),
        ('cta','Consultation','Schedule a consultation','Every treatment starts with a one on one consultation with Dr. Maki Rheaume.','call','Call 678-846-3737'),
        ('duo','For women and men','Natural looking results','Advanced aesthetic treatments for your best skin, face, and body.','#concerns','Find your concern')]
def slide(i, s):
    k, eb, h, p, href, lab = s
    btn = (f'<button class="btn btn-w" type="button" data-call>{lab}</button>' if href == 'call' else f'<a class="btn btn-w" href="{href}">{lab}</a>')
    return (f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(hero)}">{img(k, h, lazy=i>0)}'
            f'<div class="slide-tx"><p class="k">{eb}</p><h2>{h}</h2><p>{p}</p>{btn}</div></div>')
HERO = ('<section class="hero" aria-roledescription="carousel" aria-label="Highlights"><div class="hero-track">' + ''.join(slide(i, s) for i, s in enumerate(hero)) + '</div>'
        '<button class="h-arrow p" type="button" aria-label="Previous slide"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M12.5 4l-6 6 6 6"/></svg></button>'
        '<button class="h-arrow n" type="button" aria-label="Next slide"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M7.5 4l6 6-6 6"/></svg></button>'
        '<div class="dots">' + ''.join(f'<button type="button" aria-label="Slide {i+1}" aria-current={"true" if i==0 else "false"}></button>' for i in range(len(hero))) + '</div></section>')

def cat_detail(c):
    items = ''.join(f'<li><a href="{O}/treatments/{p}/" target="_blank" rel="noopener">{n}</a></li>' for cc, n, p, d in T if cc == c)
    return f'<ul>{items}</ul>'
cats = ''.join(card_ph('cat', k, c, sub, cat_detail(c), ey='Treatments', href='#treatments', label='See all treatments', glass=False) for c, k, sub in CATS)
treats = ''.join(tr_card(*t) for t in T)
concerns = ''.join(card_ph('concern', k, n, d, f'<p>{d}</p>', ey='Concern', portrait=True, href=f'{O}/{p}/', label='Read more ↗') for n, p, k, d in CONCERNS)
reviews = ''.join(f'<article class="card rv" data-group="topics" tabindex="0" role="button" aria-haspopup="dialog"><div class="cb"><p class="ey">Google review</p><h3>{E(n)}</h3><p class="ds">{E(t)}</p><span class="go">Read</span></div>'
                  f'<div class="det"><p>“{E(t)}”</p><p class="kv">— {E(n)}</p></div></article>' for n, t in REVIEWS)

BODY = f'''{HERO}
<section class="sec" aria-labelledby="welcome-h"><div class="wrap">
 <h1 id="welcome-h" class="rv" style="font-size:clamp(26px,3.6vw,40px);margin-bottom:16px">AdvancedMD Aesthetics</h1><p class="subtitle rv">Premier medical spa in Atlanta</p>
 <p class="lead rv">Beauty is in the eye of the beholder, and advanced aesthetic treatments are half the secret to achieving your best skin, face, and body. We offer a wide range of skin rejuvenation and body enhancing treatments.</p>
</div></section>
<section class="sec alt" id="categories" aria-labelledby="cat-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="cat-h">What we offer</h2><p>Tap a card to see the treatments in each category.</p></div></div>
 <div class="grid g-l g-4">{cats}</div>
</div></section>
<section class="sec" id="treatments" aria-labelledby="tr-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="tr-h">Treatments</h2><p>Tap a card for an overview. Swipe left or right to see the next one.</p></div></div>
 <div class="grid g-l g-4">{treats}</div>
</div></section>
<section class="sec alt" id="concerns" aria-labelledby="co-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="co-h">Concerns</h2><p>Not sure where to start? Begin with what bothers you.</p></div></div>
 <div class="grid g-p amd4">{concerns}</div>
</div></section>
<section class="sec" id="about" aria-labelledby="ab-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="ab-h">Meet Dr. Maki Rheaume, MD</h2></div></div>
 <div class="grid g-2" style="align-items:center">
  <div class="prose rv"><p>Dr. Maki Rheaume, MD, spearheads AdvancedMD Aesthetics of Atlanta. Dr. Rheaume is originally from Japan and has served the Japanese community in Atlanta for many years. She is an expert injector and aesthetic specialist with a keen eye for natural rejuvenation.</p>
  <p>Dr. Rheaume welcomes every patient with an initial consultation before every treatment. She listens to every patient intently and compassionately to create an individualized beauty and anti aging plan specific to their needs.</p>
  <p>Her specialty is cosmetic injectables and fillers. She also routinely performs platelet rich plasma (PRP) for skin and hair rejuvenation, and IV hydration therapy for wellness, skin concerns, headaches, and even jet lag.</p>
  <p><a class="btn btn-p" href="{O}/about-us/" target="_blank" rel="noopener">About us {EXT}</a></p></div>
  <div class="rv" style="border-radius:var(--r);overflow:hidden">{img("girl","AdvancedMD Aesthetics")}</div>
 </div>
</div></section>
<section class="sec alt" aria-labelledby="rv-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="rv-h">What our patients say</h2></div></div>
 <div class="grid g-l g-4">{reviews}</div>
</div></section>
<section class="sec" id="contact" aria-labelledby="cta-h"><div class="wrap"><div class="band-cta rv"><div><h2 id="cta-h">Schedule a consultation</h2>
 <p>{ADDR}<br>Office hours: Monday to Friday 9:00 am to 5:00 pm. Closed Saturday and Sunday.</p></div>
 <div class="tels"><a href="{TELH}"><small>Call or text</small>{TEL}</a><a href="{O}/contact/" target="_blank" rel="noopener"><small>Online</small>Booking form</a><a href="{O}/payment-plans/" target="_blank" rel="noopener"><small>Financing</small>Payment plans</a></div></div></div></section>'''

NAV = [('#categories','Treatments'),('#concerns','Concerns'),('#about','About us'),(O+'/blog/','Blog'),(O+'/payment-plans/','Payment Plans'),('#contact','Contact')]
nav = ''.join(f'<a href="{h}">{t}</a>' for h, t in NAV)
HEADER = (f'<header class="hd" data-lang="en"><div class="hd-in"><a class="logo" href="#main" aria-label="AdvancedMD Aesthetics home">{img("logo","AdvancedMD Aesthetics of Atlanta", lazy=False)}</a>'
          f'<nav class="nav" aria-label="Main menu">{nav}</nav>'
          f'<button class="cta" type="button" data-call aria-expanded="false" aria-controls="callpop">{PHONE}<span class="full">Book now</span><span class="short">Book</span></button>'
          '<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sheet"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
          f'</div><nav class="subnav" aria-label="Menu">{nav}</nav></header>'
          f'<nav class="sheet" id="sheet" aria-label="Mobile menu">' + ''.join(f'<a class="m" href="{h}">{t}</a>' for h, t in NAV) + '</nav>'
          f'<div class="callpop" id="callpop" role="dialog" aria-label="Book now"><h3>Book a consultation</h3>'
          f'<div class="cp-row"><b>AdvancedMD Aesthetics</b><small>Mon to Fri 9:00 am to 5:00 pm</small><a class="tel" href="{TELH}">{PHONE}{TEL}</a></div>'
          f'<p class="cp-note">{ADDR}<br><a href="{O}/contact/" target="_blank" rel="noopener">Online booking form</a></p></div>')
FOOTER = (f'<footer class="ft"><div class="ft-grid"><div class="fl">{img("logo","AdvancedMD Aesthetics")}<p>Unlock your true beauty and trust your face, body, and skin to AdvancedMD Aesthetics of Atlanta.</p></div>'
          f'<div><h4>Visit us</h4><ul><li>{ADDR}</li></ul></div><div><h4>Contact</h4><ul><li><a href="{TELH}">{TEL}</a></li><li>Mon to Fri 9:00 am to 5:00 pm</li></ul></div>'
          f'<div><h4>Treatments</h4><ul>' + ''.join(f'<li><a href="#treatments">{c}</a></li>' for c, k, s in CATS) + '</ul></div></div>'
          f'<div class="cr"><span>© 2026 AdvancedMD Aesthetics of Atlanta</span>{g["CREDIT"]("https://silverfoxpro.com/")}</div></footer>')

DOC = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>AdvancedMD Aesthetics | Premier Medical Spa in Atlanta (design preview)</title>
<meta name="robots" content="noindex">
<link rel="icon" href="{SIZES["fav"][0]}">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@400;500;700&display=swap">
<link rel="stylesheet" href="../assets/style.css?v={g["VER"]}">
<style>
:root{{--brand:#6cc3cd;--brand-d:#2b8a96;--brand-l:#e7f5f6}}
@media (min-width:701px){{.grid.g-p.amd4{{grid-template-columns:repeat(2,1fr)}}}} @media (min-width:1000px){{.grid.g-p.amd4{{grid-template-columns:repeat(4,1fr)}}}}
.card[data-group=treat] .ci{{aspect-ratio:4/3}} .card[data-group=treat] .ci img{{object-position:50% 22%}}
.prose .btn{{display:inline-flex;gap:6px;align-items:center}} .prose .btn svg{{width:16px;height:16px}}
</style></head>
<body>
<a class="sr" href="#main">Skip to content</a>
{HEADER}
<main id="main">
{BODY}
</main>
{FOOTER}
<script src="../assets/app.js?v={g["VER"]}"></script>
</body></html>
'''
(Path(__file__).parent/'index.html').write_text(DOC, encoding='utf-8')
print('ok', len(DOC))
