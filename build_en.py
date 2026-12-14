# English version: same pages and layout as the Japanese site.
# Wording: the clinic's own English wherever it existed; everything else translated from the Japanese pages.
# No dashes between words (site rule). Executed from build.py (shares its helpers).

HOLIDAY_EN = 'Closed on major U.S. holidays.'
EN_CL = {
 'atlanta': dict(name='Atlanta location', short='Mon, Tue, Thu, Fri 8:30 AM to 4:30 PM / <span class="nobr">Sat 8:30 AM to Noon</span>', tel='770.980.0000', fax='770.217.4164',
   addr='1640 Powers Ferry Road SE • Bldg. 30, Suite 100<br>Marietta, GA 30067', note=''),
 'dallas': dict(name='Dallas location', short='Mon to Fri 9 AM to 4 PM', tel='972.306.0808', fax='678.890.8291',
   addr='3012 E. Hebron Pkwy. • Suite 104<br>Carrollton, TX 75010', note=''),
 'ohio': dict(name='Ohio location', short='Mon, Tue, Wed, Fri 8:30 AM to 4:30 PM / <span class="nobr">Sat 8:30 AM to Noon</span>', tel='614.766.5500', fax='614.489.6391',
   addr='1151 Bethel Road, Suite 101<br>Columbus, OH 43220', note='Ohio office has moved.* Please enter through the right door of the main entrance on the road side, take the elevator down to the first floor, and proceed to the right.'),
}
EN_HOURS = {
 'atlanta': [('Monday','8:30 AM to 4:30 PM'),('Tuesday','8:30 AM to 4:30 PM'),('Wednesday','Closed'),('Thursday','8:30 AM to 4:30 PM'),('Friday','8:30 AM to 4:30 PM'),('Saturday','8:30 AM to Noon'),('Sunday','Closed')],
 'dallas': [('Monday','9 AM to 4 PM'),('Tuesday','9 AM to 4 PM'),('Wednesday','9 AM to 4 PM'),('Thursday','9 AM to 4 PM'),('Friday','9 AM to 4 PM'),('Saturday','Closed'),('Sunday','Closed')],
 'ohio': [('Monday','8:30 AM to 4:30 PM'),('Tuesday','8:30 AM to 4:30 PM'),('Wednesday','8:30 AM to 4:30 PM'),('Thursday','Closed'),('Friday','8:30 AM to 4:30 PM'),('Saturday','8:30 AM to Noon'),('Sunday','Closed')],
}
def en_hours(cid):
    return '<table class="hours"><tbody>' + ''.join(f'<tr{" class=off" if v=="Closed" else ""}><td>{d}</td><td>{v}</td></tr>' for d, v in EN_HOURS[cid]) + '</tbody></table>'

def en_clinic_detail(c):
    e = EN_CL[c['id']]
    s = (f'<p class="stline">{state_svg(c["st"], c["state_en"])}<span>{c["state_en"]}</span></p><p class="kv">{e["addr"]}</p>'
         f'<p class="kv">Phone: <a href="{telhref(c["tel"])}">{e["tel"]}</a>　FAX: {e["fax"]}<br>Email: <a href="mailto:{c["mail"]}">{c["mail"]}</a></p>'
         f'<h3 style="font-size:15px;margin:14px 0 0">Hours</h3>{en_hours(c["id"])}<p class="kv" style="margin-top:8px">{HOLIDAY_EN}</p>')
    s += clinic_rooms(c, True)
    if e['note']: s += f'<p class="kv">{e["note"]}</p>'
    if c['id'] == 'ohio': s += '<p class="kv">The Ohio office is hiring. (<a href="en-careers.html">Details</a>)</p>'
    s += f'<p class="kv" style="margin-top:12px">{ext("https://www.google.com/maps/search/?api=1&query=" + c["map"], "Open in Google Maps")}　{ext(c["fb"], "Facebook")}</p>'
    return s

def en_clinic_cards(group='clinic'):
    return ''.join(card_ph(group, c['img'], EN_CL[c['id']]['name'], f'{c["city"]}, {c["region"]}<br>{EN_CL[c["id"]]["short"]}', en_clinic_detail(c),
                           ey=c['state_en'], href=f'en-location.html#{c["id"]}', label='Go to Locations', alt=f'{EN_CL[c["id"]]["name"]} staff',
                           badge=state_svg(c['st'], c['state_en'])) for c in CLINICS)

def cta_band_en():
    tels = ''.join(f'<a href="{telhref(c["tel"])}"><small>{EN_CL[c["id"]]["name"]}</small>{EN_CL[c["id"]]["tel"]}</a>' for c in CLINICS)
    return (f'<section class="sec" aria-labelledby="cta-h"><div class="wrap"><div class="band-cta rv">'
            f'<div><h2 id="cta-h">Appointments and Inquiries</h2><p>Please call to make an appointment. Feel free to talk with us in Japanese or English. '
            f'Telemedicine visits are also by appointment only.</p></div><div class="tels">{tels}</div></div></div></section>')

def aside_call_en(extra=''):
    tels = ''.join(f'<p class="kv"><b>{EN_CL[c["id"]]["name"]}</b><br><a href="{telhref(c["tel"])}">{EN_CL[c["id"]]["tel"]}</a>　<a href="mailto:{c["mail"]}">{c["mail"]}</a></p>' for c in CLINICS)
    return f'<aside class="aside"><h3>Appointments</h3>{tels}{extra}<button class="btn btn-p" type="button" data-call>{PHONE}Call to make an appointment</button></aside>'

def pdf_links_en():
    lab = {'atlanta':'For the Atlanta location','dallas':'For the Dallas location','ohio':'For the Ohio location'}
    return '<div class="dl">' + ''.join(
        f'<a href="{UP}{DOCK_PDF[k]}" target="_blank" rel="noopener"><span>{lab[k]}<small>Package details, prices and application form (PDF, Japanese)</small></span>{DL}</a>' for k in ['atlanta','dallas','ohio']) + '</div>'

NAV_EN = [('en-services.html','Services','services'),('en-ningendoc.html','Checkups','ningendoc'),('en-telemedicine.html','Telemedicine','telemedicine'),
          ('en-hoken.html','Insurance','hoken'),('en-staff.html','About Us','staff'),('en-location.html','Locations','location'),('en-forms.html','Forms','forms')]

def callpop_en():
    rows = ''.join(f'<div class="cp-row"><b>{EN_CL[c["id"]]["name"]}</b><small>{EN_CL[c["id"]]["short"]}</small><a class="tel" href="{telhref(c["tel"])}">{PHONE}{EN_CL[c["id"]]["tel"]}</a></div>' for c in CLINICS)
    return (f'<div class="callpop" id="callpop" role="dialog" aria-label="Appointments and inquiries"><h3>Please call to make an appointment.</h3>{rows}'
            f'<p class="cp-note">{HOLIDAY_EN}<br>Email: <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a> (Atlanta), '
            f'<a href="mailto:dallas@kuraokaclinic.com">dallas@</a>, <a href="mailto:ohio@kuraokaclinic.com">ohio@</a><br>'
            f'<a href="en-telemedicine.html">About telemedicine</a> · <a href="en-forms.html">Forms</a></p></div>')

def header_en(cur=None):
    cur = cur or CUR_NAV[0]
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV_EN)
    nav += f'<a class="lang" href="{PAIR(CUR[0])}.html" lang="ja">日本語</a>'
    sheet = ''.join(f'<a class="m" href="{h}">{t}</a>' for h, t, k in NAV_EN)
    subnav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV_EN)
    sheet += ('<h4>More</h4><a class="m" href="en-careers.html">Careers</a>' + ext(SPA, 'Medical Spa (cosmetic treatments) ↗', 'm') + f'<a class="m" href="{PAIR(CUR[0])}.html" lang="ja">日本語</a>')
    return (f'<header class="hd" data-lang="en"><div class="hd-in"><a class="logo" href="en.html" aria-label="Kuraoka Clinic home">{img("logo", "Kuraoka Clinic", lazy=False)}</a>'
            f'<nav class="nav" aria-label="Main menu">{nav}</nav>'
            f'<a class="lang-pill" href="{PAIR(CUR[0])}.html" lang="ja" aria-label="日本語">日本語</a>'
            f'<button class="cta" type="button" data-call aria-expanded="false" aria-controls="callpop">{PHONE}<span class="full">Appointments</span><span class="short">Call</span></button>'
            f'<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sheet">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            f'</div><nav class="subnav" aria-label="Menu">{subnav}</nav></header><nav class="sheet" id="sheet" aria-label="Mobile menu">{sheet}</nav>{callpop_en()}')

def footer_en():
    cl = ''.join(f'<div><h4>{EN_CL[c["id"]]["name"]}</h4><ul><li><a href="{telhref(c["tel"])}">{EN_CL[c["id"]]["tel"]}</a></li><li><a href="mailto:{c["mail"]}">{c["mail"]}</a></li><li>{ext(c["fb"], "Facebook")}</li></ul></div>' for c in CLINICS)
    svc = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in [('en-naika.html','Internal Medicine &amp; Pediatrics'),('en-ningendoc.html','Checkups (Adult)'),('en-fujinka.html','Gynecological Checkup'),
        ('en-shonika.html','Pediatric Checkup'),('en-yobosesshu.html','Vaccinations'),('en-pain.html','Pain Clinic'),('en-kinen.html','Smoking Cessation Clinic'),('en-counselling.html','Counselling'),('en-telemedicine.html','Telemedicine')])
    return (f'<footer class="ft"><div class="ft-grid"><div class="fl">{img("logo", "Kuraoka Clinic")}'
            f'<p>Kuraoka Clinic provides Japanese people living in Georgia, Texas, Ohio and nearby states with internal medicine and pediatric care, comprehensive checkups and screenings, a pain clinic, a smoking cessation clinic and more. Our Japanese doctors and staff explain everything carefully in Japanese.</p>'
            f'<p>If you have Japanese travel insurance, you can use it cashless. We also offer convenient online telemedicine.</p></div>'
            f'{cl}<div><h4>Services</h4><ul>{svc}</ul></div></div>'
            f'<div class="ft-grid" style="margin-top:24px"><div class="fl"></div><div><h4>About Us</h4><ul><li><a href="en-staff.html">Doctors and Staff</a></li><li><a href="en-hoken.html">Insurance</a></li><li><a href="en-location.html">Locations</a></li><li><a href="en-careers.html">Careers</a></li></ul></div>'
            f'<div><h4>Forms</h4><ul><li><a href="en-forms.html">Download forms</a></li></ul></div>'
            f'<div><h4>Medical Spa</h4><ul><li>{ext(SPA, "AdvancedMD Aesthetics of Atlanta")}</li></ul></div>'
            '</div>'
            f'<div class="cr"><span>Copyright © 2026 Kuraoka Clinic. All Rights Reserved</span>{CREDIT("https://silverfoxpro.com/")}</div></footer>')

CUR_NAV = ['']
def page_en(slug, title, desc, body, cur=''):
    CUR_NAV[0] = cur
    page(slug, title, desc, body, cur)

def sub_en(slug, title, desc, inner, cur='', lead='', im=None, alt='', ar=None, aside=True, cls=''):
    body = ph(title, lead, im=im, alt=alt, ar=ar, cls=cls)
    if aside:
        body += f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">{inner}</div>{aside_call()}</div></section>'
    else:
        body += inner
    body += cta_band()
    page_en(slug, f'{title} | Kuraoka Clinic', desc, body, cur)

LANG[0] = 'en'

# ---------------- shared EN card sets ----------------
def en_services_cards(group='svc'):
    S = [
     ('steth','Internal Medicine &amp; Pediatrics','From colds to lifestyle diseases and children',
      '<p>Please contact us if you or your family member have flu like symptoms, concern about lifestyle related diseases such as hypertension, diabetes, hyperlipidemia, etc., experience any allergy symptoms such as hives and asthma, have pain or discomfort in your stomach, or have any concern about your health. We also care for children’s illnesses and injuries.</p>','en-naika.html','hero-family'),
     ('dock','Checkups (Ningen Dock)','A thorough checkup once a year',
      '<p>A ningen dock is a comprehensive health checkup that finds diseases with no symptoms yet, and your risk of future illness, early. It covers more tests than a regular physical, in more detail.</p>','en-ningendoc.html','dock'),
     ('fem','Gynecological Checkup','A women’s checkup once a year',
      '<p>Have a gynecological checkup once a year to catch problems early and address discomfort. The gynecological package can be added to any adult checkup package. We also have a breast clinic.</p>','en-fujinka.html','il-fujinka'),
     ('kid','Pediatric Checkup','Book before the new school year',
      '<p>Finish your child’s checkup before the new school year starts at their local school. We have a corner just for children.</p>','en-shonika.html','il-kodomo'),
     ('vac','Vaccinations','Vaccines in the U.S. and flu shots',
      '<p>Vaccines in the U.S. differ from Japan in type and number of doses. We issue the forms needed to enroll in Georgia public schools (FORM 3231 and 3300). The Atlanta office is giving this season’s flu shots.</p>','en-yobosesshu.html','hero-flu'),
     ('pain','Pain Clinic','Specialized treatment for pain',
      '<p>If you suffer from a strained back, frozen shoulder, neck pain, chronic back pain, joint pain, golf or tennis elbow or any other pain, please talk with us. We treat pain without surgery, starting with nerve blocks.</p>','en-pain.html','pain'),
     ('nosmoke','Smoking Cessation Clinic','For those who want to quit but can’t',
      '<p>Smoking is not just a habit. It is a disease called nicotine dependence. Get treatment under a doctor’s guidance, use quit smoking medication well, and succeed in quitting.</p>','en-kinen.html','kinen'),
     ('chat','Counselling','Talk about your worries in Japanese',
      '<p>We provide counseling for individuals, couples, and families, and IQ tests, learning disability and ADHD diagnosis for children, in Japanese. (Assessment and diagnosis for children are currently offered in Ohio only.)</p>','en-counselling.html','il-stress'),
     ('video','Telemedicine','See a doctor by video call',
      '<p>An online visit using the video call function of your computer, smartphone or tablet. By appointment only. Please call us to book.</p>','en-telemedicine.html','hero-tele'),
     ('mind','Psychiatry','Telemedicine with our partner psychiatrist',
      '<p>In Texas, Georgia and Alabama, Dr. Takashi Matsuki, a psychiatrist based in New York, provides psychiatric care, prescriptions and psychotherapy (counseling) in Japanese by telemedicine.</p>','en-staff.html#matsuki','matsuki-feature'),
     ('spark','Medical Spa','On the 3rd floor of the Atlanta office',
      '<p>On the 3rd floor of the Atlanta office, we use a variety of medical laser equipment to offer cosmetic treatments, from skin concerns such as spots to firming and lifting, hair removal, tattoo removal and more. We also offer Botox and hyaluronic acid injections.</p><p class="kv">Medical Spa: AdvancedMD Aesthetics of Atlanta (separate website)</p>',SPA,'spa'),
     ('shield','Insurance','Japanese travel insurance, cashless',
      '<p>Overseas travel insurance purchased in Japan can be used cashless (we bill the insurer for you). *Checkups, vaccinations and preexisting conditions are not covered. Accepted U.S. insurance differs by office.</p>','en-hoken.html','il-hoken'),
    ]
    return ''.join(card_sm(group, icn, t, ds, dt, href, im, 'Visit website ↗' if href == SPA else 'Learn more') for icn, t, ds, dt, href, im in S)

EN_TOPICS = [
 ('dock','Checkups','Get a checkup once a year!','A comprehensive checkup to find hidden illness and future risks early.',
  '<p>A ningen dock is a comprehensive health checkup that finds diseases with no symptoms yet, and your risk of future illness, early. It covers more tests than a regular physical, in more detail.</p>','en-ningendoc.html',None),
 ('hair','Medical Spa','Now Medical Spa Division offers Hair Transplant','If you are worried about thinning hair, a receding hairline or hair loss, talk with us.',
  '<p>Our cosmetic division now offers hair transplants. If you are worried about thinning hair, a receding hairline or hair loss, please talk with us.</p>','https://advancedmdaesthetics.com/hair-loss/','About hair transplants ↗'),
 ('spa','Medical Spa','Cosmetic treatments on the 3rd floor','Spots, firming and lifting, hair removal, tattoo removal and more.',
  '<p>On the 3rd floor of the Atlanta office, we use a variety of medical laser equipment to offer cosmetic treatments, from skin concerns such as spots to firming and lifting, hair removal, tattoo removal and more. We also offer Botox and hyaluronic acid injections.</p>',SPA,'VISIT WEBSITE ↗'),
 ('pain','Pain Clinic','Suffering from back pain?','We also offer specialized pain treatment (Pain Clinic).',
  '<p>We also offer specialized pain treatment (Pain Clinic). If you suffer from a strained back, frozen shoulder, neck pain, chronic back pain, joint pain, golf or tennis elbow or any other pain, please talk with us. Treatment is available at Kuraoka Clinic.</p>','en-pain.html',None),
 ('uric','Internal Medicine','Worried about your uric acid level?','Get tested and receive the right treatment.',
  '<p>Uric acid is one of the waste products made in the body. If the level in your blood stays high, uric acid crystals build up and can cause gout or worsen lifestyle diseases. Get tested and receive the right treatment.</p>','en-naika.html',None),
 ('pylori','Internal Medicine','H. pylori, the bacteria that inflames the stomach','Start with a test.',
  '<p>Many people with stomach or duodenal ulcers are infected with H. pylori, which is considered a major cause of ulcers. Get tested, and if it is positive, make sure it is eradicated.</p>','en-naika.html',None),
 ('kinen','Smoking Cessation Clinic','Want to quit but can’t? Talk with us.','Quit smoking treatment under a doctor’s guidance.',
  '<p>You know smoking is bad for your health, and your family wants you to quit. There are fewer places to smoke, yet you still can’t stop. We offer quit smoking treatment for people like you.</p>','en-kinen.html',None),
 ('matsuki-feature','Psychiatry','Partnering with a psychiatrist','Telemedicine, prescriptions and psychotherapy in Japanese.',
  '<p>In Texas, Georgia and Alabama, Dr. Takashi Matsuki, a psychiatrist based in New York, provides psychiatric care, prescriptions and psychotherapy (counseling) in Japanese by telemedicine.</p>','en-staff.html#matsuki','Dr. Matsuki’s profile'),
]

EN_DOCTORS = [
 ('kuraoka','dr-kuraoka','MAKI KURAOKA RHEAUME, M.D.','Board Certified in Internal Medicine',
  ['From Osaka. Hyogo Ikadaigaku, Medical School, 1999','Atlanta Medical Center, Residency, 2005','Board Certified by the American Board of Internal Medicine','Licensed to practice in the U.S. and Japan',
   'Sees patients of all ages, from children to adults, explaining carefully in Japanese','School physician for the Japanese School of Georgia; board member of the Atlanta Japanese medical professionals association','Named in Who’s Who in Asian American Communities 2006','Appeared on Yomiuri TV “Gutto! Chikyubin” and TBS “Nihonjin Tsuma wa Mita!”'],
  'English, Spanish &amp; Japanese',''),
 ('rheaume','dr-rheaume','MARK RHEAUME, M.D.','Radiology and Pain Clinic',
  ['From Atlanta. University of Tennessee College of Medicine 2002','Studied at Osaka University School of Medicine in 1997 as a Fulbright scholar','Emory University, Residency, 2007 (Radiology)','Fellowship in Interventional Radiology','Diagnostic Radiology by the American Board of Radiology','Board Certified in Interventional Radiology','Dr. Maki Kuraoka’s husband and father of two','At Kuraoka Clinic he handles the pain clinic and reads barium studies, X rays and ultrasounds'],
  'English &amp; Japanese',''),
 ('moon','pa-moon','STEPHANIE MOON, PA-C','Atlanta',
  ['Born in Nagasaki to an American father and a Japanese mother; moved to the U.S. at age 4','Attended the Japanese School of Georgia through 6th grade and is fluent in Japanese','University of Georgia with a Bachelor’s degree in Microbiology, minoring in Korean, and graduating with Magna Cum Laude honors.','Volunteered in medical work in South Africa, then worked in dermatology','Master’s degree in Physician Assistant (PA) from Mercer University.','Works at the Kuraoka Clinic Atlanta office'],
  'English &amp; Japanese',''),
 ('miyazaki','dr-miyazaki','KAORU MIYAZAKI, M.D.','Ohio · Internal Medicine and Pediatrics',
  ['From Tochigi. Case Western Reserve University','Ohio State University College of Medicine &amp; Public Health, 2010','Riverside Methodist Hospital, Residency, 2013 (Family Medicine)','Am Bd Family Medicine, 2013','Specializes in preventive medicine, nutrition and family medicine','Member of the American Medical Association and the American Academy of Family Physicians','Sees internal medicine and pediatric patients at Kuraoka Clinic in Ohio'],
  'English &amp; Japanese',''),
 ('omonishi','dr-omonishi','MEGUMI OMONISHI, PH.D.','Counseling · Ohio',
  ['From Osaka. Kansai University; Southern Arkansas University','Central Arkansas University, Master in Psychology (Counseling Psychology)','Georgia State University, Doctor of Psychology','Tennessee University Health Science Center, Internship','Licensed psychologist in Ohio, New York and New Jersey','Provides counseling at Kuraoka Clinic Ohio every month'],
  'English &amp; Japanese',
  '<p>Author of “Amerikajin wa kigaru ni seishinkai ni iku” (Wani Books)　' + ext('https://www.kinokuniya.co.jp/f/dsg-01-9784847065637','Buy the book') + '　' + ext('https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224','eBook') + '</p>'),
 ('matsuki','dr-matsuki','TAKASHI MATSUKI, M.D.','Psychiatry (GA &amp; TX, partner physician)',
  ['Tokyo Medical and Dental University School of Medicine; trained at U.S. Naval Hospital Yokosuka and Yokosuka Uwamachi Hospital','Completed psychiatry residency at Mount Sinai Beth Israel, New York','Board Certified in Psychiatry by the American Board of Psychiatry and Neurology','Assistant Professor of Psychiatry, Icahn School of Medicine at Mount Sinai','Medical Director, Attending Psychiatrist, Mount Sinai St. Luke’s and West Hospitals, Comprehensive Psychiatric Emergency Program','Provides telemedicine across Texas, Georgia and Alabama (Kuraoka Clinic partner physician)','Actively offers psychotherapy (counseling) as well as medication'],
  'English &amp; Japanese',
  '<p>' + ext('https://georgia.takashimatsukimd.com/','Georgia details') + '　' + ext('https://texas.takashimatsukimd.com/','Texas details') + '</p>'),
]
def en_doctor_cards(group='staff', only=None):
    out = []
    for did, im, n, role, lines, lang, extra in EN_DOCTORS:
        if only and did not in only: continue
        detail = '<ul>' + ''.join(f'<li>{l}</li>' for l in lines) + f'</ul><p class="kv">Languages: {lang}</p>{extra}'
        c = card_ph(group, im, n, '', detail, ey=role, portrait=True, alt=n)
        out.append(c.replace('<article ', f'<article id="{did}" ', 1) if group == 'staff' else c)
    return ''.join(out)

# ---------------- TOP (/home-en/) ----------------
EN_HERO = [
 ('hero-tele','Telemedicine','Online visits available','Very convenient when you can’t come to the clinic.','<a class="btn btn-w" href="en-telemedicine.html">Learn more</a>','Online visits available'),
 ('hero-flu','Flu Shot','Flu vaccine now available','We recommend getting vaccinated early, before flu season.','<button class="btn btn-w" type="button" data-call>Please call to make an appointment</button>','Flu vaccine now available'),
 ('hero-dock','Annual Checkup','Ningen Dock checkup','Get a checkup once a year.','<a class="btn btn-w" href="en-ningendoc.html">Learn more</a>','Checkups'),
 ('hero-family','Bilingual services','Care in Japanese and English','','<a class="btn btn-w" href="en-services.html">See our services</a>','Care in Japanese and English'),
]
def en_hero():
    sl = ''.join(f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(EN_HERO)}">{img(im, alt, lazy=i>0)}'
                 f'<div class="slide-tx"><p class="k" lang="en">{k}</p><h2>{h}</h2>{f"<p>{p}</p>" if p else "<p></p>"}{b}</div></div>' for i, (im, k, h, p, b, alt) in enumerate(EN_HERO))
    dots = ''.join(f'<button type="button" aria-label="Slide {i+1}"{" aria-current=true" if i==0 else " aria-current=false"}></button>' for i in range(len(EN_HERO)))
    arr = '<button class="h-arrow p" type="button" aria-label="Previous slide"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M12.5 4l-6 6 6 6"/></svg></button><button class="h-arrow n" type="button" aria-label="Next slide"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M7.5 4l6 6-6 6"/></svg></button>'
    return f'<section class="hero" aria-roledescription="carousel" aria-label="News"><div class="hero-track">{sl}</div>{arr}<div class="dots">{dots}</div></section>'

EN_WELCOME = 'Kuraoka Clinic provides general internal medicine and pediatric services, including regular adult medical examinations, pediatric examinations, gynecological examinations, smoking cessation clinic, pain clinics, and counseling. Our clinic offers cutting edge medical care in Georgia, Ohio, Texas and Online Telemedicine.'
en_index = f'''{en_hero()}
<section class="sec" aria-labelledby="welcome-h"><div class="wrap">
 <h1 id="welcome-h" class="rv" style="font-size:clamp(26px,3.6vw,40px);margin-bottom:16px">Kuraoka Clinic</h1><p class="subtitle rv">Cutting edge medical care in Japanese and English</p>
 <p class="lead rv">{EN_WELCOME}</p>
</div></section>
<section class="sec alt" id="services" aria-labelledby="svc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="svc-h">Services</h2><p>Tap a card to see an overview. Swipe left or right to switch cards.</p></div></div>
 <div class="grid g-s">{en_services_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="topics-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="topics-h">Updates</h2></div></div>
 <div class="grid g-l g-4">{''.join(card_ph('topics', im, t, ds, dt, ey=ey, href=href, label=lab or 'Learn more', glass=False) for im, ey, t, ds, dt, href, lab in EN_TOPICS)}</div>
</div></section>
<section class="sec alt" aria-labelledby="loc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="loc-h">Our three locations</h2><p>{HOLIDAY_EN}</p></div><a class="more" href="en-location.html">Location details ›</a></div>
 <div class="grid g-l g-stack">{en_clinic_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="staff-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="staff-h">Doctors and Staff</h2><p>Our Japanese doctors and staff explain everything carefully in Japanese, so you can feel at ease.</p></div><a class="more" href="en-staff.html">About Us ›</a></div>
 <div class="grid g-p">{en_doctor_cards('staff-top')}</div>
</div></section>
<section class="sec alt" aria-labelledby="first-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="first-h">Before your visit</h2></div></div>
 <div class="grid g-l g-stack">
  {card_tx('before','Insurance','Insurance','Japanese overseas travel insurance can be used cashless.','<p>Overseas travel insurance purchased in Japan can be used cashless (we bill the insurer for you). *Checkups, vaccinations and preexisting conditions are not covered.</p><p>In network insurance plans differ by office. For other insurance, please contact us by phone or email.</p>','en-hoken.html','See insurance details')}
  {card_tx('before','Forms','Download forms','New patient registration, medical questionnaire and checkup application (PDF)','<p>Click each form to download the PDF. Fill it in on your device and print it, or print it and fill it in, and bring it with you. You can also send it to the email address of each office.</p>','en-forms.html','Go to Forms')}
  {card_tx('before','Online','Telemedicine','By appointment only. Please call us first.','<p>We use a telemedicine site called Doxy.me. All you need is a computer, smartphone or tablet with a camera and microphone. By appointment only (no visits without an appointment; please call us to book).</p>','en-telemedicine.html','Telemedicine details')}
 </div>
</div></section>
{cta_band()}'''
page_en('en', 'Kuraoka Clinic', EN_WELCOME, en_index)

# ---------------- Services list ----------------
page_en('en-services', 'Services | Kuraoka Clinic', 'Services at Kuraoka Clinic: internal medicine and pediatrics, checkups, gynecological and pediatric checkups, vaccinations, pain clinic, smoking cessation clinic, counseling and telemedicine.',
  ph('Services', 'In Japanese and English, we offer internal medicine and pediatric care, checkups and screenings, vaccinations, a pain clinic, a smoking cessation clinic, counseling and telemedicine.')
  + f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-s">{en_services_cards("svc-page")}</div></div></section>' + cta_band(), 'services')

# ---------------- Internal medicine & pediatrics ----------------
EN_NAIKA = ['When you have a cold or feel unwell','When you think you may have metabolic syndrome','When you are concerned about lifestyle diseases (high blood pressure, diabetes, high cholesterol and others)','When you have symptoms that may be allergies, such as hives or asthma',
  'When you have pain or discomfort in your stomach or lower abdomen','When you want to be tested for H. pylori','When you have bad heartburn or burping','When your cough won’t stop','When you are concerned about your uric acid level','When you want advice on preventing lifestyle diseases','When it’s not quite an illness, but you are worried about your health']
sub_en('en-naika','Internal Medicine &amp; Pediatrics','Internal medicine and pediatrics at Kuraoka Clinic, in Japanese and English: colds, lifestyle diseases, allergies, H. pylori and uric acid tests, children’s illnesses and injuries, pediatric checkups and vaccination records written in your Japanese Boshi Techo.',
 '<h2>Internal Medicine</h2><p>If any of the following apply to you, please don’t hesitate to talk with us.</p><ul>' + ''.join(f'<li>{x}</li>' for x in EN_NAIKA) + '</ul>'
 '<p><a href="en-ningendoc.html">Checkup package details ›</a></p>'
 '<h2>Pediatrics</h2><p>We also handle any trouble or question about your child’s health, including illnesses and injuries. If you are unsure which department should see your child’s symptoms, come to our clinic first.</p>'
 '<p>Finish your child’s checkup before the new school year starts at their local school. In the U.S., vaccination records are required when entering a new school, and a medical form is often required to start sports. If you try to book a checkup at the last minute, you may not get an appointment right away, so we recommend preparing during summer vacation.</p>'
 '<div class="note"><p>* We record your child’s U.S. vaccinations in Japanese in your Japanese Boshi Techo (mother and child handbook).</p><p style="margin:0">* Even if you have your medical records sent from another clinic to Kuraoka Clinic, you can still go to that clinic, so please don’t worry.</p></div>'
 '<p style="margin-top:1.2em"><a href="en-shonika.html">Pediatric checkup package ›</a>　<a href="en-yobosesshu.html">Vaccinations ›</a></p>'
 f'<figure>{img("il-naika","Internal medicine illustration")}</figure>',
 cur='services', lead='In Japanese, for children and adults alike. If in doubt, talk with us first.', im='hero-family', alt='Care in Japanese and English')

# ---------------- Ningen Dock ----------------
EN_DOCKF = ['X rays, ultrasound and barium studies of the stomach are all done at our clinic','X rays and other imaging (ultrasound, MRI and more) are read by U.S. board certified radiologists','Checkups available on Saturdays','Fully electronic medical records','A private waiting room for checkup patients','Everything in Japanese, from booking to the exam','Results and their details are sent to you in Japanese']
en_dock_inner = ('<h2>Adult package</h2><p><b>Get a checkup every year to prevent lifestyle diseases!</b></p>'
 '<p>Looking at the causes of death in Japan, two out of three people die of lifestyle diseases such as cancer, heart disease and stroke. Most lifestyle diseases progress slowly over many years. Daily habits such as an unbalanced diet, lack of exercise, heavy drinking, smoking and irregular routines add up and can lead to life threatening illness.</p>'
 '<p>So how can you prevent lifestyle diseases? Reviewing your own life and building healthy habits (primary prevention) is very important, of course. But that alone is not enough, because by the time most lifestyle diseases cause symptoms, they are likely to be quite advanced.</p>'
 '<p>That is why early detection through a ningen dock (secondary prevention) matters. Finding problems before symptoms appear and getting treated early is very effective in preventing lifestyle diseases and keeping them from getting worse.</p>'
 '<h2>Kuraoka Clinic adult checkup package</h2><ul>' + ''.join(f'<li>{x}</li>' for x in EN_DOCKF) + '</ul>'
 '<h2>Package details, prices and application forms</h2><p>Please download the package details, prices and application form for each office here.</p>' + pdf_links() +
 '<p style="margin-top:1em" class="kv">Each office has its own application form. Choose your office, download the PDF, fill it in, and send it by fax or as a scan by email.</p>'
 f'<figure>{img("il-heart","Illustration about preventing lifestyle diseases")}</figure>')
en_dock_cards = (f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Checkup packages</h2></div></div><div class="grid g-l g-4">'
 + card_ph('pkg','dock','Adult package','X rays, ultrasound and stomach barium, all at our clinic.','<p>X rays, ultrasound and barium studies of the stomach are all done at our clinic. Saturday checkups are available. Results and their details are sent to you in Japanese. See each office’s PDF for package details and prices.</p>',ey='Checkup',href='#pdf',label='See application forms')
 + card_ph('pkg','il-fujinka','Gynecological package','Can be added to an adult checkup. Breast clinic too.','<p>Have a gynecological checkup once a year. This package can be added to any adult checkup package. If you want only the gynecological checkup, a separate exam fee applies.</p>',ey='Gynecology',href='en-fujinka.html',label='See the gynecological package',alt='Gynecological checkup illustration',contain=True)
 + card_ph('pkg','il-kodomo','Pediatric checkup package','We have a corner just for children.','<p>Finish your child’s checkup before the new school year starts at their local school. Kuraoka Clinic has a corner just for children.</p>',ey='Pediatrics',href='en-shonika.html',label='See the pediatric package',alt='Pediatric checkup (eye test) illustration',contain=True)
 + card_ph('pkg','report','Checkup experience report','A patient’s account of a checkup at Kuraoka Clinic.','<p>A self described hospital hater reports on his checkup at Kuraoka Clinic, including a nasal endoscopy and abdominal ultrasound.</p>',ey='Patient story',href='en-report.html',label='Read the report')
 + '</div></div></section>')
page_en('en-ningendoc','Checkups (Ningen Dock) | Kuraoka Clinic','Comprehensive checkups (ningen dock) at Kuraoka Clinic: adult, gynecological and pediatric packages. X rays, ultrasound and stomach barium at the clinic, read by U.S. board certified radiologists. Saturdays available, all in Japanese.',
  ph('Checkups (Ningen Dock)','Get a checkup once a year. A comprehensive health checkup that finds diseases with no symptoms yet, and your risk of future illness, early.', im='dock', alt='Checkups', cls='ph-jitter')
  + en_dock_cards + f'<section class="sec" id="pdf"><div class="wrap split"><div class="prose">{en_dock_inner}</div>{aside_call()}</div></section>' + cta_band(), 'ningendoc')

# ---------------- Gynecological package ----------------
sub_en('en-fujinka','Gynecological package','Kuraoka Clinic gynecological checkup package, which can be added to an adult checkup. Test items for the Atlanta, Dallas and Ohio offices, and our breast clinic.',
 '<p><b>Have a gynecological checkup once a year!</b></p><p>As women get older, the risks they carry increase. Uterine problems and breast cancer are never someone else’s problem. Have a gynecological checkup once a year to catch disease early and address discomfort.</p>'
 '<p>Gynecological diseases are sometimes found through signs such as bleeding outside your period or unusual discharge, but they can also progress with no symptoms at all, without you noticing. It is not unusual for uterine cancer to be found by chance during tests at an obstetrics visit for pregnancy. Gynecological checkups are very important for early detection.</p>'
 f'<h2>Gynecological package test items (Atlanta and Dallas)</h2><figure>{img("pkg-fujinka-atl","Gynecological package test items (Atlanta and Dallas, in Japanese)")}</figure>'
 '<p>This gynecological package can be added to any adult checkup package. If you want only the gynecological checkup, please note that a separate exam fee applies.</p>'
 '<div class="note"><p>* If you choose W2, W3 or W4, breast cancer screening is done by breast ultrasound. (We usually recommend breast ultrasound for women under 40.)</p><p style="margin:0">* If you would like a mammogram, it is done at another facility. We can book it for you, but payment is not included in the package, so be sure to show your insurance card at the facility where you are booked.</p></div>'
 f'<h2>Gynecological package test items (Ohio)</h2><figure>{img("pkg-fujinka-ohio","Gynecological package test items (Ohio, in Japanese)")}</figure>'
 '<p>This gynecological package can be added to any adult checkup package. If you want only the gynecological checkup, please note that a separate exam fee applies. (Items marked ● are billed to your own health insurance.)</p>'
 '<div class="note"><p>* Under Ohio law, cervical cancer screening must go through insurance.</p><p>** We usually recommend breast ultrasound for women under 40. (Covered by insurance from age 40.)</p><p style="margin:0">*** If you would like a mammogram, it is done at another facility. We can book it for you, but payment is not included in the package, so be sure to show your insurance card at the facility where you are booked.</p></div>'
 '<h2>Details and application forms</h2><p>Details and application forms for adult, pediatric and gynecological checkups: each office has its own form. Choose your office below, download the PDF, fill it in, and send it by fax or as a scan by email.</p>' + pdf_links() +
 '<h2>Breast clinic</h2><p>A specialized breast clinic focused on early detection and diagnosis of breast cancer. If a breast cancer screening found something that needs a closer look or follow up, or if you have a lump, swelling, painful redness, nipple discharge or any other concern, please contact us. Depending on the diagnosis, tests such as the breast ultrasound above may be needed. (In that case, exam and test fees apply.)</p>',
 cur='ningendoc', lead='Have a gynecological checkup once a year. It can be added to any adult checkup package.')

# ---------------- Pediatric package ----------------
sub_en('en-shonika','Pediatric checkup package','Kuraoka Clinic pediatric checkup package, with a corner just for children. Download each office’s application form (PDF).',
 f'<figure>{img("pkg-shonika","Pediatric checkup package test items (in Japanese)")}</figure>'
 '<div class="note"><p style="margin:0">* For the K3 package, we mail you a stool test kit for parasite eggs before the visit. Please collect the sample and bring it on the day.</p></div>'
 '<p style="margin-top:1.2em">Kuraoka Clinic has a corner just for children. Please feel free to use it when you visit.</p>'
 '<h2>Details and application forms</h2><p>Details and application forms for adult, pediatric and gynecological checkups: each office has its own form. Choose your office below, download the PDF, fill it in, and send it by fax or as a scan by email.</p>' + pdf_links() +
 f'<figure>{img("il-kodomo","Pediatric checkup illustration")}</figure>',
 cur='ningendoc', lead='Prepare your child’s checkup with plenty of time before the new school year.')

# ---------------- Vaccinations ----------------
EN_STEPS = [
 ('STEP 1','Send copies of the Boshi Techo','Email copies of the cover and all vaccination pages to info@kuraokaclinic.com.','<p>Send copies of the cover of your Boshi Techo and all of its vaccination pages to <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>. If you have any English records, send them too.</p>'),
 ('STEP 2','GRITS entry and booking','We enter the records into Georgia’s system, then you book a visit.','<p>After we enter the information into Georgia’s immunization system (Georgia Registry of Immunization Transactions &amp; Services, “GRITS”), book your visit at our clinic.</p>'),
 ('STEP 3','Exam and certificates','After the exam, vision and hearing tests and any needed vaccines, you receive the forms.','<p>After the exam, vision test, hearing test and any additional vaccines needed at our clinic, you receive the certificates (3300 and 3231).</p>'),
]
EN_YNOTE = ['Please don’t shrink the Boshi Techo copies too much, so the text is readable.','If you have more than one child, make it clear which copies belong to which child.','Entering the records takes at least about one week, so please send them early.',
 'Please have the dental part of FORM 3300 done by a dentist.','If you had the dental exam first, bring the form with the dental section filled in to your checkup at our clinic.',
 'GRITS registration and certificates are issued on the condition that your child receives the vaccines and exam at our clinic. If you are not seen here, there is a GRITS registration fee of $50 per child.']
CDC = 'https://www.cdc.gov/vaccines/parents/records/keeping-track.html'
en_y = ph('Vaccinations','Children’s vaccinations in the U.S., the forms needed to enroll in Georgia public schools, and flu shots.', im='hero-flu', alt='Flu vaccine now available')
en_y += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>Children’s vaccinations in the U.S.</h2><p>Vaccines in the U.S. differ from Japan in type and number of doses. If you plan to stay more than a year, it is best to follow the U.S. schedule. In particular, you must show that certain vaccines are complete when your child enters elementary school or kindergarten. If you are staying less than a year, we can also vaccinate following the Japanese schedule.</p>'
 '<p>In the U.S., it is common to give several shots at once. Vaccinations in the U.S. follow the recommendations of the AAP (American Academy of Pediatrics) and the CDC (Centers for Disease Control and Prevention).</p>'
 f'<p>{ext(CDC,"Visit the CDC website")}　{ext(CDC,"Visit the AAP website")}</p>'
 '<h2>Flu shots</h2><p>The Atlanta office is giving this season’s flu shots. To protect yourself and your family before flu season, please consider getting vaccinated early.</p>'
 '<p>Eligible: ages 6 months to 64 years<br>※ For flu shots at the Dallas and Ohio offices, please contact each office directly.</p>'
 '<p><button class="btn btn-p" type="button" data-call>Please call to make an appointment</button></p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Forms needed to enter a Georgia public school</h2><p>1. FORM 3231 (Certificate of Immunization)　2. FORM 3300 (Eye, Ear and Dental Certificate)<br>Kuraoka Clinic issues both forms 1 and 2.</p></div></div>'
 '<div class="grid g-l">' + ''.join(card_tx('ysteps', n, t, ds, dt) for n, t, ds, dt in EN_STEPS) + '</div>'
 '<div class="prose" style="margin-top:28px"><h3>Please note</h3><ul>' + ''.join(f'<li>{x}</li>' for x in EN_YNOTE) + '</ul>'
 '<p>For appointments and questions, please contact us by email (<a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>) or phone (<a href="tel:+17709800000">770.980.0000</a>).</p>'
 f'<figure style="max-width:320px">{img("il-vaccine","Vaccination illustration")}</figure></div></div></section>' + cta_band())
page_en('en-yobosesshu','Vaccinations | Kuraoka Clinic','Children’s vaccinations in the U.S., FORM 3231 and FORM 3300 for Georgia public school enrollment, and flu shots at the Atlanta office.', en_y, 'services')

# ---------------- Pain clinic ----------------
EN_PAIN = ['Pain from shingles (herpes zoster), and postherpetic neuralgia (such as intercostal neuralgia)','Headaches (migraine, cluster headache, tension headache and others)',
 'Pain from the back of the neck to the shoulders and hands (whiplash, cervical spondylosis, cervical disc herniation, thoracic outlet syndrome, stiff shoulders and others)','Shoulder joint pain (frozen shoulder, rotator cuff tear)',
 'Elbow pain (tennis elbow, baseball elbow), tendinitis, carpal tunnel syndrome','Pain from the lower back to the legs (low back pain, strained back, facet joint disease, lumbar disc herniation, spondylolisthesis, spinal stenosis, pain that returns after back surgery and others)',
 'Hip and knee pain from various conditions','Pain and discomfort at surgical scars','Pain after amputation (stump pain, phantom limb pain)','Complex regional pain syndrome (causalgia), deafferentation pain, shoulder hand syndrome (pain after stroke), thalamic pain',
 'Arteriosclerosis obliterans, thromboangiitis obliterans (Buerger’s disease), Raynaud’s syndrome','Others (pain from rheumatoid arthritis, collagen disease, gout, diabetes, cancer and more)']
sub_en('en-pain','Pain Clinic','Pain clinic at Kuraoka Clinic: we treat back pain, shoulder pain, headaches, postherpetic neuralgia and other pain without surgery, using nerve blocks and more.',
 '<p>A pain clinic specializes in treating pain. It is sometimes called a pain outpatient clinic. We treat pain with methods other than surgery, starting with nerve blocks.</p>'
 '<p>A nerve block is an injection of a local anesthetic, with a small amount of anti inflammatory medicine or hormone (medicine that reduces inflammation and swelling), near the nerve causing the pain. This improves blood flow where it hurts and relaxes the muscles there. As the muscles relax, the substances causing pain that have built up there are washed away by the blood flow, and the swelling goes down.</p>'
 '<p>Each injection only works for a short time (a few hours at most), yet the pain gradually eases, and it is not unusual for it to go away completely.</p>'
 '<p><a href="en-report.html">A patient’s story ›</a></p>'
 '<h2>Main conditions we treat</h2><ul>' + ''.join(f'<li>{x}</li>' for x in EN_PAIN) + '</ul><p><b>If you are suffering from pain, talk with us today.</b></p>'
 f'<p><a class="btn btn-p" href="en-location.html">Contact us</a></p><figure style="max-width:300px">{img("il-pain","Back pain illustration")}</figure>',
 cur='services', lead='We specialize in treating pain, without surgery.', im='pain', alt='Suffering from back pain?')

# ---------------- Smoking cessation ----------------
EN_KSTEPS = [('1','Nicotine dependence check','We ask questions to see how dependent you are on nicotine.','<p>We ask questions to see how dependent you are on nicotine. Some facilities also test urine to measure nicotine byproducts.</p>'),
 ('2','Exhaled carbon monoxide test','We check how much your breath is affected by smoking.','<p>We check how much your breath is affected by smoking.</p>'),
 ('3','Quit smoking medication','Patches or pills matched to your level of dependence.','<p>We prescribe quit smoking medication matched to your nicotine dependence, using patches or pills.</p>'),
 ('4','Advice on quitting','Tips for withdrawal symptoms and handling stress.','<p>Doctors and nurses give you advice on daily habits for coping with withdrawal symptoms and on relieving stress, so you can succeed. You can also talk about any worries.</p>')]
en_k = ph('Smoking Cessation Clinic','Smoking that you want to stop but can’t is no longer a habit. It is a disease.', im='kinen', alt='Smoking Cessation Clinic')
en_k += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<p>Smoking is not just a habit. It is a disease called nicotine dependence, caused by the nicotine in tobacco. Based on the idea of treating it as a disease, we run a smoking cessation clinic. Because treatment is guided by a doctor, it is said to be more successful than quitting on your own.</p>'
 '<p>So what kind of treatment does the clinic provide? When treatment starts, we look at how smoking affects your body, such as your level of nicotine dependence, and then decide on a treatment plan.</p>'
 '<p>Smoking that you want to stop but can’t is no longer a habit. It is a disease. Get treatment under a doctor’s guidance, use quit smoking medication well, and succeed in quitting. Start by talking with us.</p>'
 f'<p><a class="btn btn-p" href="en-location.html">Contact us</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>How the clinic works</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('ksteps', n, t, ds, dt) for n, t, ds, dt in EN_KSTEPS) + '</div></div></section>' + cta_band())
page_en('en-kinen','Smoking Cessation Clinic | Kuraoka Clinic','Smoking cessation clinic at Kuraoka Clinic: nicotine dependence check, exhaled carbon monoxide test, quit smoking medication and advice, all guided by a doctor.', en_k, 'services')

# ---------------- Counselling ----------------
EN_DEP = ['Things you used to enjoy no longer feel enjoyable at all','Whenever something bad happens, you always blame yourself','You are so restless or upset that you always have to be moving or doing something','You feel you have no value at all',
  'You have no energy to do anything','You are always irritable','You sleep much less (or much more) than before','Your weight has dropped (or risen) sharply','You think you would end your life if you had the chance']
en_c = ph('Counselling','Counseling for individuals, couples and families, and IQ tests, learning disability and ADHD diagnosis for children, in Japanese.')
en_c += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<p>Kuraoka Clinic provides counseling for individuals, couples and families, as well as IQ tests and diagnosis of learning disabilities and ADHD for children, in Japanese. Please talk with a specialist.</p>'
 '<div class="note"><p style="margin:0">* IQ tests and the assessment and diagnosis of learning disabilities and ADHD for children are currently offered in Ohio only.</p></div>'
 '<h3>Examples of what you can talk about</h3><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['Work problems','Family problems','Relationships','Personality worries','Depression','Bipolar disorder','Stress','Anxiety','Trauma','Abuse','PTSD (post traumatic stress disorder)','Panic disorder','Addiction','Domestic violence (DV)']) + '</ul><p>and more</p>'
 '<h2>Life in the U.S. can be stressful. Are you carrying your worries alone?</h2><p>Like the body, the mind can get tired and unwell. What should you do when that happens? Talking with a trusted friend or family member is good. And if you could talk more easily with a therapist who has the knowledge and skills, how reassuring that would be. The American Psychological Association (APA) describes the nature of stress and ways to cope with it.</p>'
 f'<p><a href="en-stress.html">Read more about stress ›</a></p><figure style="max-width:300px">{img("il-stress","Stress illustration")}</figure>'
 '<h2>Are you suffering from symptoms like these?</h2><p>These may be symptoms of depression. If you are concerned, please talk with us.</p><ul>' + ''.join(f'<li>{x}</li>' for x in EN_DEP) + '</ul>'
 '<p><a class="btn btn-p" href="en-location.html">Contact us</a></p>'
 '<h2>A psychologist is not a “researcher of psychology”</h2><p>Let us introduce the profession of the psychologist, a specialist of the mind. It is not well known in Japan, but in the U.S. it generally means a professional who treats mental worries and mental illness. To see patients as a psychologist in the U.S., you need a license, similar to a national license in Japan.</p>'
 f'<p><a href="en-psychologist.html">Read more about psychologists ›</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Our specialists</h2></div><a class="more" href="en-staff.html">All doctors and staff ›</a></div><div class="grid g-l">'
 + en_doctor_cards('counsel-staff', ['omonishi','matsuki']) + '</div></div></section>' + cta_band())
page_en('en-counselling','Counselling | Kuraoka Clinic','Counseling at Kuraoka Clinic in Japanese: individuals, couples and families, plus IQ tests, learning disability and ADHD diagnosis for children (Ohio). With a psychologist and a partner psychiatrist.', en_c, 'services')

# ---------------- Stress article ----------------
EN_STRESS = [
 ('', 'Life in the U.S. can be stressful. Are you carrying your worries alone? Like the body, the mind can get tired and unwell. What should you do when that happens? Talking with a trusted friend or family member is good. And if you could talk more easily with a therapist who has the knowledge and skills, how reassuring that would be. The American Psychological Association (APA) describes the nature of stress and ways to cope with it. We hope it helps.'),
 ('Mind and body: stress', 'Anyone can feel stress at any time. There is situational stress, such as being stuck in traffic, and stress from ongoing, complex problems such as troubled relationships, illness in the family or the death of a spouse. On the other hand, some stress can motivate you, for example when you are working to achieve a goal.'),
 ('Dangerous stress', 'Strong stress can make daily life difficult. Stress that continues for a long time is considered high risk. Even when the cause is relatively minor, you may feel “out of control” and not know how to cope. As a result, symptoms such as constant fatigue, poor concentration and being unable to relax appear. Long term stress is often related to past trauma and can increase suicidal thoughts without your noticing, so it needs special attention.'),
 ('A natural reaction', 'The stress response is a natural function of the human body, and it sometimes shows up physically. For example, your hands sweat when you think about presenting at an important meeting, or your heart pounds when you watch a scary movie. Scientists believe these reactions are caused by hormones released to help our ancestors cope with a dangerous environment long ago. When the cause of stress is temporary, the physical response usually ends quickly.'
  '<br><br>One study reported that, regardless of sleep or diet, the exam pressure college students feel is linked to more and worse acne, and that acne decreased after exams ended. Stomach aches and constipation are also linked to situational stress. Even after a hard situation has passed and your mind no longer feels stressed, your body may keep feeling it and keep reacting. This can lead to more serious health problems.'),
 ('Physical wear and tear', 'As the saying “Stress ages a person” suggests, the link between stress and aging has been studied recently. A study of women who had cared for seriously ill family members or children with disabilities for many years showed that their bodies could no longer fully renew blood cells and were physically 10 years older than their actual age. Physical wear and tear changes the immune system and is linked to “aging” conditions such as declining body function, cardiovascular disease, osteoporosis, inflammatory arthritis, type 2 diabetes and some cancers. Research also suggests that stress impairs the brain’s ability to block certain toxins and potentially harmful molecules. This is also common in patients with Alzheimer’s disease.'),
 ('Links to disease', 'Studies so far have linked sudden psychological stress in previously healthy people to serious heart dysfunction. However, whether chronic stress alone causes cardiovascular disease is not yet known. What is clear is that excessive stress worsens existing risk factors such as high blood pressure and high cholesterol, and that people who are quick to anger and often hostile (a stress behavior) have a higher risk of heart disease. The hopeless feelings that come with stress can turn into chronic depression, which can lead you to neglect healthy eating and activity. In the end, this raises the risk of heart disease, obesity and kidney problems.'
  '<br><br>Stress also slows recovery from serious illness. A Swedish study reported that heart attack patients experiencing excessive marital stress, such as a spouse’s affair, alcohol abuse, or physical or emotional abuse, tended to have a poor outlook. On the other hand, stress management training has been shown to help recovery from heart attacks.'),
 ('There is a lot you can do, starting now!', 'Even if you are sure you can cope with any stress or difficulty, we recommend actively learning effective ways to cope with unknown future stress now. The most common long term stresses (for example, illness in the family, recovery from injury, and much of work related stress) often come without warning, and several at once. If your family history includes high blood pressure or heart disease, stress management is especially important.'),
]
EN_STIPS = [('Find the cause','Surprisingly, stress may come from small things. Why not find, analyze and make an action plan for your stressors together with a therapist?'),
 ('Write down your ups and downs','When you feel stressed, we recommend briefly writing down what led to it, and your feelings and thoughts at the time. Again, the cause may be much smaller than you first thought.'),
 ('Have relaxing time at least 2 or 3 times a week','Having relaxing time, ideally at least 10 minutes every day, refreshes your mood and eases your body’s stress response. Turn off your phone and spend quiet time alone, meditate, or listen to your favorite music, whatever helps you rest your mind and body most.'),
 ('Count to 10','Instead of reacting to anger right away, count to 10 to calm your mind. Then look at the situation again. Walking or light exercise also helps calm the mind.'),
 ('Review your schedule','Set priorities and hand lower priority tasks to others (for example, get takeout for dinner on a busy day). The trick is to tell “should” from “must”: do what you must, and drop what you merely should.'),
 ('Go easy','Try not to expect perfection from others or yourself.')]
EN_BOOK = (f'<h2>Dr. Megumi Omonishi has published a book</h2><figure style="max-width:180px;border:0">{img("book-omonishi","Book cover")}</figure>'
 '<p>Japan is said to have more people suffering from mental worries and stress at home and at work than the U.S., and more suicides. Why is “mental illness” still taboo in Japan? A psychologist who helps patients in the U.S. writes about (1) the difference between how Japan and the U.S. face mental illness, (2) social prejudice in Japan, (3) innovative psychological assessment in the U.S., and (4) how to spot the signals of mental illness and what to do when they appear, from coping methods to practical ways to prevent problems.</p>'
 '<p>The book also suggests treatments based on scientific research for depression, anxiety, refusal to go to work or school, social anxiety, PTSD, panic disorder, suicidal thoughts, fear of flying, relationship and parenting worries, and worries about your own personality. (In Japanese.)</p>'
 f'<p>{ext("https://www.kinokuniya.co.jp/f/dsg-01-9784847065637","Buy the book","btn btn-g")}　{ext("https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224","Buy the eBook","btn btn-g")}</p>'
 f'<figure style="max-width:170px;border:0">{img("report-omonishi","A publication Dr. Omonishi contributed to")}</figure>'
 '<p class="kv">Other publications: Dr. Omonishi wrote “Special feature I. Psychiatric care around the world: Psychiatric care in the U.S., the psychologist in American society” in this publication.</p>')
sub_en('en-stress','About stress','The nature of stress and how to cope with it, from the American Psychological Association (APA), introduced in Japanese by psychologist Megumi Omonishi, Ph.D.',
 ''.join((f'<h2>{h}</h2>' if h else '') + f'<p>{p}</p>' for h, p in EN_STRESS)
 + '<ul>' + ''.join(f'<li><b>{h}:</b> {p}</li>' for h, p in EN_STIPS) + '</ul>'
 + f'<p class="kv">Source: APA American Psychological Association. Translated by Megumi Omonishi, Ph.D. (Counseling Psychology)<br>Reference: {ext("http://www.apa.org/helpcenter/stress.aspx","http://www.apa.org/helpcenter/stress.aspx")}</p>' + EN_BOOK,
 cur='services', lead='Counselling › The nature of stress in mind and body, and how to cope with it.')

# ---------------- Psychologist article ----------------
EN_PSY = ('<p><b>A psychologist is not a “researcher of psychology”</b></p>'
 '<p>Let us introduce the profession of the psychologist, a specialist of the mind. It is not well known in Japan, but in the U.S. it generally means a professional who treats mental worries and mental illness. To see patients as a psychologist in the U.S., you need a license, similar to a national license in Japan. Getting this license is quite demanding: after graduating with a degree in psychology or a related field, you go on to graduate school and must earn a doctorate. Along the way you complete internships and other practical training, and after graduating you gain one more year of clinical experience before you finally earn the right to take the licensing exam. That is nearly 7 years after college. When you pass the exam set by each state, you become a psychologist.</p>'
 '<p>The U.S. places great importance on this field, so the bar to become a psychologist is set very high. There are psychologists under contract with schools and companies, and psychologists with specialties to handle all kinds of individual concerns. It is hard to understand why Japan, which is said to have far more suicides than the U.S. and more people suffering from mental worries and stress, lags so far behind the U.S. in this field. (In Japan, certified public psychologists who provide psychotherapy are now nationally licensed, but there still seem to be many limits on health insurance coverage, and their training is not as strict or as long as that of U.S. psychologists.) This institutional lag may be why psychotherapy and psychological assessment are still unfamiliar in Japan.</p>'
 '<p>In general, a psychologist’s work falls into two main areas: psychotherapy and psychological assessment. In the U.S. these are considered medical care, so health insurance can be used. Let us explain these a little more.</p>'
 '<h2>What is psychotherapy?</h2><p>Psychotherapy “works on the thoughts and behaviors of people who have problems and find life hard, and aims to bring about desirable change.”* That is a little hard to follow, but in short, it is the psychologist’s core treatment: helping patients with their mental worries and illness using treatments based on scientific research. The therapist helps patients analyze and better understand their own ways of thinking, seeing and behaving, and supports them in “coping on their own.”</p>'
 '<p>Psychotherapy is usually one on one between the therapist and the patient, but depending on the treatment it may also involve couples, families, or groups of people with similar worries. It covers a wide range of problems, for example:</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['Depression','Anxiety','Refusal to go to work or school','Social anxiety','PTSD from various causes','Panic disorder','Suicidal thoughts','Personality worries','Relationship worries','Parenting worries','Marriage worries','Many other worries']) + '</ul>'
 '<p>Psychologists follow strict confidentiality and provide treatment under a formal agreement, so what you talk about will not leave the room. In Japan there is still social prejudice about the problems above, and given the situation there, I strongly feel this must change quickly. In the U.S., people visit psychologists and psychiatrists casually, and it is no exaggeration to say this prevents many problems.</p>'
 '<h2>What is psychological assessment?</h2><p>“Psychological assessment uses various psychological tests and observation interviews to clarify an individual’s unique characteristics and where problems lie. The findings are sometimes reviewed with other specialists and used to find better ways to help.”* Again a little hard to follow, but in short, assessment gathers as much hidden information as possible through tests that a regular interview cannot easily reveal, and uses it for diagnosis and treatment. Assessment generally covers the following areas, but please feel free to ask about other problems too. You may find a good treatment.</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['Personality','Intelligence','Brain function','Psychological function','Vocational aptitude','Mental disorders','Attention deficit hyperactivity disorder (ADHD)','Memory, learning disabilities (LD)','Developmental disorders, and more']) + '</ul>'
 '<h2>Where psychologists work</h2><p>Psychologists are highly specialized, yet they work in many parts of society: school counseling rooms, hospitals, clinics, jails, juvenile facilities, prisons, nursing homes, companies and more.</p>'
 '<h2>Psychologists and psychiatrists</h2><p>Psychologists are often confused with psychiatrists. The big differences are their degrees and how they approach mental illness. As above, psychologists must hold a doctorate (Ph.D. or Psy.D.), while psychiatrists must be physicians (M.D. or D.O.). Psychiatrists generally treat mental illness with medication, while psychologists use psychotherapy. Depending on the symptoms, combining therapy and medication is now considered more effective. Psychologists and psychiatrists sometimes work at the same hospital or clinic and treat patients together.</p>'
 '<p class="kv">* Reference: website of the Foundation of the Japanese Certification Board for Clinical Psychologists<br>Megumi Omonishi, Ph.D. (Counseling Psychology)</p>' + EN_BOOK)
sub_en('en-psychologist','What is a psychologist?','Megumi Omonishi, Ph.D. explains the work of the American mental health specialist, the psychologist (psychotherapy and psychological assessment), and how it differs from a psychiatrist.', EN_PSY, cur='services', lead='Counselling › About the psychologist, the American specialist of the mind.')

# ---------------- Checkup report ----------------
EN_REPORT = ['A ningen dock is a comprehensive health checkup aimed at preventing lifestyle diseases and finding cancer early. What it includes varies by facility, but many combine screening for the major cancers common in Japanese people and for diseases caused by hardening of the arteries with a general physical.',
 'Many cancer survivors are surprised when advanced cancer is found, saying “but I had a checkup every year…” Regular annual physicals include almost no cancer screening. Advanced cancer is a heavy burden physically, mentally and financially. That is why you should have a checkup every year and aim for early detection and treatment before symptoms appear. This time, here is a report on a checkup at Kuraoka Clinic.',
 'Most people hate hospitals… right? They feel somehow dark and cold, full of sick people, as if even a healthy person could get sick. The doctor is curt and gives you only a moment. Am I the only one who thinks hospitals are painful, smelly and dirty?',
 'This time I wanted someone to look at the pain around my throat that had lasted over a year, so I worked up the courage to book a nasal endoscopy at the newly opened Kuraoka Clinic. But as a hospital hater, I was nervous for about two weeks after booking. I really do hate hospitals.',
 'On the day, when I arrived at Kuraoka Clinic and went in, the reception staff greeted me warmly. Ah, it’s nice that a Japanese clinic feels so homey. A Japanese DVD was playing in the waiting room, which made me happy. For parents with children there is a children’s waiting area with coloring and space to play.',
 'My personal first impression so far: clean, bright, spotless! So I could wait for my name to be called with peace of mind. When my name was called, I was shown to a very clean changing room to get ready for the checkup. On top of that, the lounge just for checkup patients has a nice view and Japanese TV, and there were coffee, chocolates and other snacks, probably for after the tests. It felt just like an airport business class lounge.',
 'Even the endoscopy I feared most was preceded by Dr. Rheaume kindly explaining each step in detail. That greatly eased my fear. I mean, when you hear an “endoscope” goes in through your nose, don’t you think “what?!” But I learned from experience that it is far easier than going through the throat. I hear there are still only a few nasal endoscopies in Atlanta. You can see right away from the photo how they use the latest technology so patients can be tested without suffering and stay relaxed. In the U.S., going through the throat under general anesthesia is the norm. Thank you, Kuraoka Clinic, for testing me without any suffering!',
 'Knowing nothing, I thought it would be just the endoscopy, but they also did an abdominal ultrasound (liver, gallbladder, pancreas, kidneys, spleen). It is included in package D and above. I thought ultrasound was only for pregnant women, but I could see all sorts of organs. I hear it shows cancer and tumors too. If you feel a lump or pain, I think it is a good idea to have it checked.',
 'Besides that, of course Dr. Kuraoka took my history and examined me, and they did the standard weight, height, blood pressure, body fat, vision and hearing tests. There was also a chest X ray, ECG, fecal occult blood test, urine test, blood test and more. A truly complete course. With all this checked, I can enjoy life with peace of mind for a while.',
 'It was a checkup far different from what I had imagined. Kuraoka Clinic was all about bringing in the latest technology so you can be tested comfortably.',
 'Rather than going to the hospital after finding a lump or feeling pain, most diseases can be cured completely if you have regular checkups and find them early. Why not start getting checkups once you are in your 30s?',
 'Finally, Dr. Kuraoka, Dr. Rheaume and all the well trained staff who took care of me during my checkup were very friendly and kind. Even a hospital hater like me would gladly come here again. No flattery. Thank you very much, everyone at Kuraoka Clinic.']
sub_en('en-report','Why get a checkup: a patient’s report','A patient’s report on a checkup at Kuraoka Clinic, including a nasal endoscopy, abdominal ultrasound, consultation and other tests.',
 ''.join(f'<p>{p}</p>' for p in EN_REPORT) + '<p style="text-align:right">(Hiroyasu Sato)</p><p><a href="en-ningendoc.html">See checkup packages ›</a></p>',
 cur='ningendoc', lead='A checkup experience report from Kuraoka Clinic', im='report', alt='Checkup experience report')

# ---------------- Telemedicine ----------------
EN_TSTEP = [('Day 1','Sign in 5 minutes early','Sign in to doxy.me at least 5 minutes before your time and wait.','<p>Sign in to doxy.me at least 5 minutes before your appointment as follows, and wait.</p>'),
 ('Day 2','Enter the video room','Open the link for your office (or use the buttons at the top).','<p>Tap the link for your office to open the video room (typing the URL into the address bar works too). No visits without an appointment. Please don’t use the link outside your appointment time.</p><ul><li>Atlanta location: <a href="https://doxy.me/kuraoka" target="_blank" rel="noopener">https://doxy.me/kuraoka</a></li><li>Ohio location: <a href="https://doxy.me/miyazaki" target="_blank" rel="noopener">https://doxy.me/miyazaki</a> (counseling: <a href="https://doxy.me/omonishi" target="_blank" rel="noopener">https://doxy.me/omonishi</a>)</li><li>Dallas location: <a href="https://doxy.me/nakashima" target="_blank" rel="noopener">https://doxy.me/nakashima</a></li></ul><p>You can also go straight in with the buttons in “Enter the video room” at the top of this page.</p>'),
 ('Day 3','Turn on camera and mic','Follow the picture to turn on your camera and microphone.','<p>Follow the picture to turn on your camera and microphone.</p>'),
 ('Day 4','Enter your name and Check In','Type your full name in English letters and click Check In.','<p>Type your full name in English letters, then click or tap Check In.</p>')]
en_t = ph('Telemedicine','An online visit using the video call function of your computer, smartphone or tablet.', im='hero-tele', alt='Online visits available')
en_t += rooms_block(True)
en_t += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>What is telemedicine?</h2><p>Telemedicine allows our doctors to evaluate, diagnose and treat patients in remote locations using online video communication system. We use a telemedicine site called “Doxy.me,” so with the devices and setup below, you can be seen easily.</p>'
 '<ul><li>By appointment only (no visits without an appointment; please call us to book)</li><li>A computer, smartphone or tablet with a camera and microphone</li></ul>'
 '<h2>How to book (by appointment only)</h2><h3>If you have never been seen at our clinic</h3><ol><li>Call us. We first hold a date for you as a tentative booking.</li><li>Download the “New patient registration” and “Medical questionnaire” <a href="en-forms.html">forms</a>, fill them in, and email them to your office.<br>'
 'Send to: Atlanta location <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>　Ohio location <a href="mailto:ohio@kuraokaclinic.com">ohio@kuraokaclinic.com</a>　Dallas location <a href="mailto:dallas@kuraokaclinic.com">dallas@kuraokaclinic.com</a></li>'
 '<li>When our telemedicine instructions arrive at the email address you registered, your booking is complete.</li></ol><h3>If you have been seen at our clinic before</h3><p>Please call us.</p>'
 '<h2>Recommended when…</h2><ul><li>You want to be seen in Japanese, but there is no clinic nearby that speaks Japanese!</li><li>You are too busy to go to the clinic, but you feel unwell!</li><li>Your children are small and you can’t take time for a visit!</li><li>You are not confident driving!</li></ul>'
 '<h2>Fees</h2><p>As with a regular visit to the clinic, exam fees apply. Whether insurance covers telemedicine depends on your insurance company and plan, so please ask your insurance company directly. If you don’t have insurance, please contact us.</p>'
 '<h2>* Please note</h2><p>Depending on your symptoms, a telemedicine visit may not be possible. If blood tests, X rays or other tests are needed, you can go to a testing facility near your home. If medicine is prescribed, we send the prescription electronically to the pharmacy you choose.</p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>On the day of your visit</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('tsteps', n, t, ds, dt) for n, t, ds, dt in EN_TSTEP) +
 f'</div><figure style="margin:28px 0 0;background:#fff;border-radius:var(--r);overflow:hidden">{img("tele-how","doxy.me check in steps: turn on camera and microphone, type your full name, click Check In")}</figure></div></section>' + cta_band())
page_en('en-telemedicine','Telemedicine | Kuraoka Clinic','Telemedicine at Kuraoka Clinic: video visits with Doxy.me, by appointment only. How to book, what to do on the day, fees and notes.', en_t, 'telemedicine')

# ---------------- Forms ----------------
EN_FORMS = {'atlanta':[('New patient registration','First visit, or if your personal information has changed'),('Medical questionnaire',''),('Checkup application','')],
            'dallas':[('New patient registration','First visit, or if your personal information has changed'),('Medical questionnaire',''),('Checkup application','')],
            'ohio':[('New patient registration','First visit, or if your personal information has changed'),('Medical questionnaire',''),('Checkup application','')]}
ef = ''
for c in CLINICS:
    links = ''.join(f'<a href="{UP}{p}" target="_blank" rel="noopener"><span>{t}{f"<small>{s2}</small>" if s2 else ""}</span>{DL}</a>' for (t, s2), (_, _, p) in zip(EN_FORMS[c['id']], FORMS[c['id']]))
    ef += f'<div class="rv"><h2 style="font-size:20px;margin:0 0 12px">{EN_CL[c["id"]]["name"]}</h2><div class="dl">{links}</div><p class="kv" style="margin-top:10px">* Send forms by email to: <a href="mailto:{c["mail"]}">{c["mail"]}</a></p></div>'
sub_en('en-forms','Forms','Download new patient registration forms, medical questionnaires and checkup applications (PDF) for the Atlanta, Dallas and Ohio offices of Kuraoka Clinic.',
 f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-l">{ef}</div>'
 '<p class="kv" style="margin-top:24px">* If a PDF does not display or download, please reload (refresh) this page. The forms are in Japanese.</p></div></section>',
 cur='forms', lead='Click each form to download the PDF. Fill it in on your device and print it, or print it and fill it in, and bring it with you. You can also send it to the email address below.', aside=False)

# ---------------- Insurance ----------------
TRAVEL_EN = ['AIU','Tokio Marine &amp; Nichido','Mitsui Sumitomo Insurance','Sompo Japan','JI Accident &amp; Fire','Aioi','Prestige']
en_h = ph('Insurance','You can use the following health insurance at Kuraoka Clinic.')
en_h += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap">'
 '<div class="grid g-2">'
 + card_tx('ins','Japanese insurance','Japanese overseas travel insurance','Overseas travel insurance purchased in Japan can be used cashless.',
   '<p>The following overseas travel insurance purchased in Japan can be used cashless (we bill the insurer for you).</p><ul>' + ''.join(f'<li>{x}</li>' for x in TRAVEL_EN) + '</ul><p><b>* Checkups, vaccinations and preexisting conditions are not covered.</b></p>')
 + card_tx('ins','U.S. insurance','In network and out of network','If we have a contract with your insurer, it is “in network.”',
   '<p>If our clinic has a contract with your insurance company, it is “in network.” Other insurance companies without a contract are “out of network.”</p><p>* Even with out of network insurance, your insurer may pay depending on your plan.</p><p>* For other insurance, please contact us by phone or email.</p>')
 + card_tx('ins','Atlanta location','In Network insurance','Blue Cross Blue Shield (PPO &amp; POS), Cigna, Aetna, Ambetter, First Health',
   '<ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['Blue Cross Blue Shield (PPO and POS only; HMO is out of network)','Cigna','Aetna','Ambetter','First Health']) + '</ul><p>Please contact us about other insurances.</p><p>* Even with out of network insurance, your insurer may pay depending on your plan.</p><p class="kv">770.980.0000 / info@kuraokaclinic.com</p>')
 + card_tx('ins','Ohio location','In Network insurance','UHC, UMR, Surest',
   '<ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['UHC','UMR','Surest']) + '</ul><p>Please contact us about other insurances.</p><p class="kv">614.766.5500 / ohio@kuraokaclinic.com</p>')
 + card_tx('ins','Dallas location','Insurance','Please contact us by phone or email.','<p>Please contact us by phone or email.</p><p class="kv">972.306.0808 / dallas@kuraokaclinic.com</p>')
 + '</div><div class="prose" style="margin-top:32px"><h2>Japanese overseas travel insurance (cashless)</h2><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in TRAVEL_EN) + '</ul><p>* Checkups, vaccinations and preexisting conditions are not covered.</p></div></div></section>' + cta_band())
page_en('en-hoken','Insurance | Kuraoka Clinic','Insurance at Kuraoka Clinic: Japanese overseas travel insurance can be used cashless. In network insurance at the Atlanta and Ohio offices.', en_h, 'hoken')

# ---------------- Locations ----------------
en_l = ''
for c in CLINICS:
    e = EN_CL[c['id']]
    en_l += (f'<section class="sec{" alt" if c["id"]=="dallas" else ""}" id="{c["id"]}"><div class="wrap split"><div class="rv">'
             f'<h2 style="font-size:clamp(22px,3vw,32px);margin-bottom:12px">{e["name"]}</h2>{en_clinic_detail(c)}'
             f'<p style="margin-top:16px"><a class="btn btn-p" href="{telhref(c["tel"])}">{PHONE}{e["tel"]}</a></p></div>'
             f'<div class="rv"><div style="border-radius:var(--r);overflow:hidden;margin-bottom:14px">{img(c["img"], e["name"] + " staff")}</div>'
             f'<iframe class="map" title="Map of {e["name"]}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={c["map"]}&t=m&z=12&output=embed&iwloc=near"></iframe></div></div></section>')
en_jump = '<div class="wrap" style="padding-bottom:8px"><div class="chips" style="margin:0">' + ''.join(f'<a class="btn btn-g" href="#{c["id"]}">{EN_CL[c["id"]]["name"]}</a>' for c in CLINICS) + '</div></div>'
page_en('en-location','Locations | Kuraoka Clinic','Addresses, phone numbers, hours and maps for Kuraoka Clinic: Atlanta (Marietta, GA), Dallas (Carrollton, TX) and Ohio (Columbus, OH).',
        ph('Locations', HOLIDAY_EN) + en_jump + en_l + cta_band(), 'location')

# ---------------- About / staff ----------------
EN_ABOUT = 'Kuraoka Clinic is a state of the art medical service that provides general internal medicine and pediatric examinations and treatments, complete medical checkups, pediatric checkups, gynecological examinations, smoking cessation outpatient clinics, pain clinics, and counseling in both Japanese and English. Currently, we have clinics in Georgia, Ohio, and Texas to help Japanese people living in the United States manage their health.'
en_s = ph('About Us','Our Japanese doctors and staff explain everything carefully in Japanese, so you can feel at ease.', im='staff-atlanta', alt='Kuraoka Clinic Atlanta staff')
en_s += (f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap"><p class="lead rv">{EN_ABOUT}</p></div></section>'
 f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Doctors and Staff</h2><p>Open a card to see their background.</p></div></div><div class="grid g-p">{en_doctor_cards()}</div>'
 f'<div style="display:flex;align-items:center;gap:14px;margin-top:24px">{img("abim-badge","American Board of Internal Medicine certification badge")}<p class="kv" style="margin:0">Dr. Maki Kuraoka: The American Board of Internal Medicine certified</p></div></div></section>'
 f'<section class="sec"><div class="wrap"><div class="sec-hd"><div><h2>Our locations</h2></div><a class="more" href="en-location.html">Locations ›</a></div><div class="grid g-l g-stack">{en_clinic_cards("clinic-about")}</div>'
 f'<p class="kv" style="margin-top:20px">Medical Spa: {ext(SPA,"AdvancedMD Aesthetics of Atlanta (separate website)")}</p></div></section>' + cta_band())
page_en('en-staff','About Us | Kuraoka Clinic','About Kuraoka Clinic: backgrounds of Dr. Maki Kuraoka, Dr. Mark Rheaume, Stephanie Moon PA-C, Dr. Kaoru Miyazaki, Megumi Omonishi Ph.D. and partner physician Dr. Takashi Matsuki, and our Atlanta, Dallas and Ohio offices.', en_s, 'staff')

# ---------------- Careers ----------------
sub_en('en-careers','Careers','Kuraoka Clinic Ohio office is hiring.',
 '<h2>Ohio location</h2><p>We are looking for someone who can work as an assistant. If you are interested, please send your resume to <a href="mailto:nami@kuraokaclinic.com">nami@kuraokaclinic.com</a>.</p>',
 lead='The Ohio office is hiring.')

LANG[0] = 'ja'
