# English version: same pages and layout as the Japanese site.
# Wording: natural American English written for U.S. patients (not a literal translation).
# No dashes in running text (site rule); hyphens only where a medical term needs one. Executed from build.py (shares its helpers).

HOLIDAY_EN = 'Closed on major U.S. holidays.'
EN_CL = {
 'atlanta': dict(name='Atlanta Location', short='Mon, Tue, Thu, Fri 8:30 AM to 4:30 PM / <span class="nobr">Sat 8:30 AM to Noon</span>', tel='770.980.0000', fax='770.217.4164',
   addr='1640 Powers Ferry Road SE • Bldg. 30, Suite 100<br>Marietta, GA 30067', note=''),
 'dallas': dict(name='Dallas Location', short='Mon to Fri 9 AM to 4 PM', tel='972.306.0808', fax='678.890.8291',
   addr='3012 E. Hebron Pkwy. • Suite 104<br>Carrollton, TX 75010', note=''),
 'ohio': dict(name='Ohio Location', short='Mon, Tue, Wed, Fri 8:30 AM to 4:30 PM / <span class="nobr">Sat 8:30 AM to Noon</span>', tel='614.766.5500', fax='614.489.6391',
   addr='1151 Bethel Road, Suite 101<br>Columbus, OH 43220', note='Our Ohio office has moved to the address above.* To find us, use the door to the right of the main entrance on the street side, take the elevator down to the first floor, and turn right.'),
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
         f'<p class="kv">Phone: <a href="{telhref(c["tel"])}">{e["tel"]}</a>　Fax: {e["fax"]}<br>Email: <a href="mailto:{c["mail"]}">{c["mail"]}</a></p>'
         f'<h3 style="font-size:15px;margin:14px 0 0">Hours</h3>{en_hours(c["id"])}<p class="kv" style="margin-top:8px">{HOLIDAY_EN}</p>')
    s += clinic_rooms(c, True)
    if e['note']: s += f'<p class="kv">{e["note"]}</p>'
    if c['id'] == 'ohio': s += '<p class="kv">Our Ohio office is hiring. (<a href="en-careers.html">Learn More</a>)</p>'
    s += f'<p class="kv" style="margin-top:12px">{ext("https://www.google.com/maps/search/?api=1&query=" + c["map"], "Open in Google Maps")}　{ext(c["fb"], "Facebook")}</p>'
    return s

def en_clinic_cards(group='clinic'):
    return ''.join(card_ph(group, c['img'], EN_CL[c['id']]['name'], f'{c["city"]}, {c["region"]}<br>{EN_CL[c["id"]]["short"]}', en_clinic_detail(c),
                           ey=c['state_en'], href=f'en-location.html#{c["id"]}', label='View Location', alt=f'{EN_CL[c["id"]]["name"]} staff',
                           badge=state_svg(c['st'], c['state_en'])) for c in CLINICS)

def cta_band_en():
    tels = ''.join(f'<a href="{telhref(c["tel"])}"><small>{EN_CL[c["id"]]["name"]}</small>{EN_CL[c["id"]]["tel"]}</a>' for c in CLINICS)
    return (f'<section class="sec" aria-labelledby="cta-h"><div class="wrap"><div class="band-cta rv">'
            f'<div><h2 id="cta-h">Appointments &amp; Questions</h2><p>Please call to schedule an appointment. Our staff can help you in Japanese or English. '
            f'Telemedicine visits are also by appointment only.</p></div><div class="tels">{tels}</div></div></div></section>')

def aside_call_en(extra=''):
    tels = ''.join(f'<p class="kv"><b>{EN_CL[c["id"]]["name"]}</b><br><a href="{telhref(c["tel"])}">{EN_CL[c["id"]]["tel"]}</a>　<a href="mailto:{c["mail"]}">{c["mail"]}</a></p>' for c in CLINICS)
    return f'<aside class="aside"><h3>Appointments</h3>{tels}{extra}<button class="btn btn-p" type="button" data-call>{PHONE}Call to Schedule</button></aside>'

def pdf_links_en():
    lab = {'atlanta':'Atlanta Location','dallas':'Dallas Location','ohio':'Ohio Location'}
    return '<div class="dl">' + ''.join(
        f'<a href="{UP}{DOCK_PDF[k]}" target="_blank" rel="noopener"><span>{lab[k]}<small>Package details, pricing and application form (PDF, in Japanese)</small></span>{DL}</a>' for k in ['atlanta','dallas','ohio']) + '</div>'

NAV_EN = [('en-services.html','Services','services'),('en-ningendoc.html','Checkups','ningendoc'),('en-telemedicine.html','Telemedicine','telemedicine'),
          ('en-hoken.html','Insurance','hoken'),('en-staff.html','About Us','staff'),('en-location.html','Locations','location'),('en-forms.html','Forms','forms')]

def callpop_en():
    rows = ''.join(f'<div class="cp-row"><b>{EN_CL[c["id"]]["name"]}</b><small>{EN_CL[c["id"]]["short"]}</small><a class="tel" href="{telhref(c["tel"])}">{PHONE}{EN_CL[c["id"]]["tel"]}</a></div>' for c in CLINICS)
    return (f'<div class="callpop" id="callpop" role="dialog" aria-label="Appointments and questions"><h3>Call to Schedule an Appointment</h3>{rows}'
            f'<p class="cp-note">{HOLIDAY_EN}<br>Email: <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a> (Atlanta), '
            f'<a href="mailto:dallas@kuraokaclinic.com">dallas@</a>, <a href="mailto:ohio@kuraokaclinic.com">ohio@</a><br>'
            f'<a href="en-telemedicine.html">About Telemedicine</a> · <a href="en-forms.html">Forms</a></p></div>')

def header_en(cur=None):
    cur = cur or CUR_NAV[0]
    nav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV_EN)
    nav += f'<a class="lang" href="{PAIR(CUR[0])}.html" lang="ja">日本語</a>'
    sheet = ''.join(f'<a class="m" href="{h}">{t}</a>' for h, t, k in NAV_EN)
    subnav = ''.join(f'<a href="{h}"{" aria-current=page" if k==cur else ""}>{t}</a>' for h, t, k in NAV_EN)
    sheet += ('<h4>More</h4><a class="m" href="en-careers.html">Careers</a>' + ext(SPA, 'Medical Spa (Cosmetic Treatments) ↗', 'm') + f'<a class="m" href="{PAIR(CUR[0])}.html" lang="ja">日本語</a>')
    return (f'<header class="hd" data-lang="en"><div class="hd-in"><a class="logo" href="en.html" aria-label="Kuraoka Clinic home">{img("logo", "Kuraoka Clinic", lazy=False)}</a>'
            f'<nav class="nav" aria-label="Main menu">{nav}</nav>'
            f'<a class="lang-pill" href="{PAIR(CUR[0])}.html" lang="ja" aria-label="日本語">日本語</a>'
            f'<button class="cta" type="button" data-call aria-expanded="false" aria-controls="callpop">{PHONE}<span class="full">Appointments</span><span class="short">Call</span></button>'
            f'<button class="menu-btn" type="button" aria-label="Menu" aria-expanded="false" aria-controls="sheet">'
            f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
            f'</div><nav class="subnav" aria-label="Menu">{subnav}</nav></header><nav class="sheet" id="sheet" aria-label="Mobile menu">{sheet}</nav>{callpop_en()}')

def footer_en():
    cl = ''.join(f'<div><h4>{EN_CL[c["id"]]["name"]}</h4><ul><li><a href="{telhref(c["tel"])}">{EN_CL[c["id"]]["tel"]}</a></li><li><a href="mailto:{c["mail"]}">{c["mail"]}</a></li><li>{ext(c["fb"], "Facebook")}</li></ul></div>' for c in CLINICS)
    svc = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in [('en-naika.html','Internal Medicine &amp; Pediatrics'),('en-ningendoc.html','Adult Health Checkups'),('en-fujinka.html','Women’s Health Screenings'),
        ('en-shonika.html','Pediatric Checkups'),('en-yobosesshu.html','Vaccinations'),('en-pain.html','Pain Management'),('en-kinen.html','Smoking Cessation'),('en-counselling.html','Counseling'),('en-telemedicine.html','Telemedicine')])
    return (f'<footer class="ft"><div class="ft-grid"><div class="fl">{img("logo", "Kuraoka Clinic")}'
            f'<p>Kuraoka Clinic provides bilingual medical care in Japanese and English for patients in Georgia, Texas, Ohio and nearby states, including internal medicine, pediatrics, comprehensive health checkups and screenings, pain management and smoking cessation. Our Japanese doctors and staff take the time to explain everything clearly in Japanese.</p>'
            f'<p>Direct billing (cashless) is available for travel insurance issued in Japan. We also offer telemedicine visits you can join from home.</p></div>'
            f'{cl}<div><h4>Services</h4><ul>{svc}</ul></div></div>'
            f'<div class="ft-grid" style="margin-top:24px"><div class="fl"></div><div><h4>About Us</h4><ul><li><a href="en-staff.html">Our Doctors &amp; Staff</a></li><li><a href="en-hoken.html">Insurance</a></li><li><a href="en-location.html">Locations</a></li><li><a href="en-careers.html">Careers</a></li></ul></div>'
            f'<div><h4>Forms</h4><ul><li><a href="en-forms.html">Download Forms</a></li></ul></div>'
            f'<div><h4>Medical Spa</h4><ul><li>{ext(SPA, "AdvancedMD Aesthetics of Atlanta")}</li></ul></div>'
            '</div>'
            f'<div class="cr"><span>Copyright © 2026 Kuraoka Clinic. All Rights Reserved</span>{CREDIT("https://silverfoxpro.com/")}</div></footer>')

CUR_NAV = ['']
def page_en(slug, title, desc, body, cur=''):
    CUR_NAV[0] = cur
    page(slug, title, desc, body, cur)

def sub_en(slug, title, desc, inner, cur='', lead='', im=None, alt='', ar=None, aside=True, cls='', cta=True):
    body = ph(title, lead, im=im, alt=alt, ar=ar, cls=cls)
    if aside:
        body += f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">{inner}</div>{aside_call()}</div></section>'
    else:
        body += inner
    if cta: body += cta_band()
    page_en(slug, f'{title} | Kuraoka Clinic', desc, body, cur)

LANG[0] = 'en'

# ---------------- shared EN card sets ----------------
EN_INS_CARD = '<p>Direct billing (cashless) is available for travel insurance issued in Japan. *Checkups, vaccinations and preexisting conditions are not covered.</p>'
def en_services_cards(group='svc'):
    S = [
     ('steth','Internal Medicine &amp; Pediatrics','Care for adults and children',
      '<p>We see patients for colds and other everyday illnesses, lifestyle conditions such as high blood pressure, diabetes and high cholesterol, allergy symptoms, stomach discomfort and any other health concerns. We also care for children’s illnesses and injuries.</p>','en-naika.html','hero-family'),
     ('dock','Health Checkups (Ningen Dock)','Comprehensive annual health checkups',
      '<p>A Ningen Dock is a comprehensive health checkup designed to help detect potential health problems early, even before symptoms appear. It includes more tests than a standard physical and looks at your health in greater detail.</p>','en-ningendoc.html','dock'),
     ('fem','Women’s Health Screenings','Annual women’s health screenings',
      '<p>An annual gynecological screening can help find problems early and address any discomfort. The women’s health screening package can be added to any adult health checkup. Breast care services are also available.</p>','en-fujinka.html','il-fujinka'),
     ('kid','Pediatric Checkups','Schedule your child’s school physical',
      '<p>Get your child’s checkup done before the new school year begins. We have a dedicated children’s area at the clinic.</p>','en-shonika.html','il-kodomo'),
     ('vac','Vaccinations','Routine vaccinations and flu shots',
      '<p>The vaccines children receive and the number of doses differ between the U.S. and Japan. We issue the forms required for enrollment in Georgia public schools (Form 3231 and Form 3300). Flu shots for this season are available at our Atlanta location.</p>','en-yobosesshu.html','hero-flu'),
     ('pain','Pain Management','Nonsurgical treatment for pain',
      '<p>If you are dealing with a strained back, frozen shoulder, neck pain, chronic back pain, joint pain, golfer’s or tennis elbow or any other kind of pain, we can help. We treat pain without surgery, using options such as nerve block injections.</p>','en-pain.html','pain'),
     ('nosmoke','Smoking Cessation','Personalized support to help you quit smoking',
      '<p>Nicotine dependence can make quitting hard. Our doctors create a treatment plan tailored to you and, when appropriate, use medication to support your efforts to quit.</p>','en-kinen.html','kinen'),
     ('chat','Counseling','Counseling services in Japanese',
      '<p>We offer counseling in Japanese for individuals, couples and families, as well as cognitive testing and evaluations for learning disabilities and ADHD in children. (Testing and evaluations for children are currently available in Ohio only.)</p>','en-counselling.html','il-stress'),
     ('video','Telemedicine','See your doctor online',
      '<p>Meet with your doctor by video using your computer, smartphone or tablet. Telemedicine visits are available by appointment only. Please call us to schedule your visit.</p>','en-telemedicine.html','hero-tele'),
     ('mind','Psychiatry','Telemedicine with our partner psychiatrist',
      '<p>Dr. Takashi Matsuki, a New York based psychiatrist, provides psychiatric care, prescriptions and psychotherapy (counseling) in Japanese by telemedicine for patients in Texas, Georgia and Alabama.</p>','en-staff.html#matsuki','matsuki-feature'),
     ('spark','Medical Spa','On the 3rd floor of our Atlanta location',
      '<p>On the 3rd floor of our Atlanta location, we use medical laser technology to offer a range of cosmetic treatments, from skin concerns such as dark spots to skin tightening and lifting, hair removal and tattoo removal. We also offer Botox and hyaluronic acid filler injections.</p><p class="kv">Medical Spa: AdvancedMD Aesthetics of Atlanta (separate website)</p>',SPA,'spa'),
     ('shield','Insurance','Cashless billing for travel insurance from Japan',
      EN_INS_CARD[:-4] + ' Accepted U.S. insurance plans vary by location.</p>','en-hoken.html','il-hoken'),
    ]
    return ''.join(card_sm(group, icn, t, ds, dt, href, im, 'Visit Website ↗' if href == SPA else 'Learn More') for icn, t, ds, dt, href, im in S)

EN_TOPICS = [
 ('dock','Health Checkups','Make an annual checkup part of your routine','A comprehensive health checkup that helps detect hidden health problems and future risks early.',
  '<p>A Ningen Dock is a comprehensive health checkup designed to help detect potential health problems early, even before symptoms appear. It includes more tests than a standard physical and looks at your health in greater detail.</p>','en-ningendoc.html',None),
 ('hair','Medical Spa','Hair transplants now available','If you are concerned about thinning hair, a receding hairline or hair loss, talk with us.',
  '<p>Our medical spa now offers hair transplants. If you are concerned about thinning hair, a receding hairline or hair loss, please talk with us.</p>','https://advancedmdaesthetics.com/hair-loss/','About Hair Transplants ↗'),
 ('spa','Medical Spa','Cosmetic treatments on our 3rd floor','Dark spots, skin tightening and lifting, hair removal, tattoo removal and more.',
  '<p>On the 3rd floor of our Atlanta location, we use medical laser technology to offer a range of cosmetic treatments, from skin concerns such as dark spots to skin tightening and lifting, hair removal and tattoo removal. We also offer Botox and hyaluronic acid filler injections.</p>',SPA,'Visit Website ↗'),
 ('pain','Pain Management','Living with back pain?','We also offer pain management.',
  '<p>We also offer pain management. If you are dealing with a strained back, frozen shoulder, neck pain, chronic back pain, joint pain, golfer’s or tennis elbow or any other kind of pain, please talk with us. Treatment is available right here at Kuraoka Clinic.</p>','en-pain.html',None),
 ('uric','Internal Medicine','Concerned about your uric acid level?','Get tested and find the right treatment.',
  '<p>Uric acid is a waste product your body makes naturally. When the level in your blood stays high, uric acid crystals can build up in the body, causing gout or making other lifestyle conditions worse. Get tested and find the right treatment.</p>','en-naika.html',None),
 ('pylori','Internal Medicine','H. pylori and stomach inflammation','Start with a simple test.',
  '<p>Many people with stomach or duodenal ulcers are infected with H. pylori, which is considered a leading cause of ulcers. Get tested, and if the result is positive, make sure the infection is fully treated.</p>','en-naika.html',None),
 ('kinen','Smoking Cessation','Ready to quit smoking? We can help.','Treatment with support from a doctor.',
  '<p>You may already know that smoking affects your health, and your family may be asking you to quit. Even so, quitting can be hard. We offer smoking cessation treatment to help you succeed.</p>','en-kinen.html',None),
 ('matsuki-feature','Psychiatry','Our partner psychiatrist','Telemedicine, prescriptions and psychotherapy in Japanese.',
  '<p>Dr. Takashi Matsuki, a New York based psychiatrist, provides psychiatric care, prescriptions and psychotherapy (counseling) in Japanese by telemedicine for patients in Texas, Georgia and Alabama.</p>','en-staff.html#matsuki','Dr. Matsuki’s Profile'),
]

EN_DOCTORS = [
 ('kuraoka','dr-kuraoka','MAKI KURAOKA RHEAUME, M.D.','Board Certified in Internal Medicine',
  ['Born in Osaka; graduated from Hyogo College of Medicine (1999)','Internal medicine residency, Atlanta Medical Center (2005)','Board certified by the American Board of Internal Medicine','Licensed to practice medicine in the U.S. and Japan',
   'Provides care for patients of all ages, from children to adults, with clear explanations in Japanese','School physician for the Japanese School of Georgia and board member of the Atlanta Japanese medical professionals association','Named in Who’s Who in Asian American Communities (2006)','Appeared on Yomiuri TV’s “Gutto! Chikyubin” and TBS’s “Nihonjin Tsuma wa Mita!”'],
  'English, Spanish &amp; Japanese',''),
 ('rheaume','dr-rheaume','MARK RHEAUME, M.D.','Radiology &amp; Pain Management',
  ['Born in Atlanta; graduated from the University of Tennessee College of Medicine (2002)','Studied at Osaka University School of Medicine as a Fulbright scholar (1997)','Radiology residency, Emory University (2007)','Fellowship in interventional radiology','Board certified in diagnostic radiology by the American Board of Radiology','Board certified in interventional radiology','Husband of Dr. Maki Kuraoka and father of two','At Kuraoka Clinic, he provides pain management and reads barium studies, X-rays and ultrasounds'],
  'English &amp; Japanese',''),
 ('moon','pa-moon','STEPHANIE MOON, PA-C','Atlanta',
  ['Born in Nagasaki to an American father and a Japanese mother; moved to the U.S. at age 4','Attended the Japanese School of Georgia through 6th grade and speaks fluent Japanese','Bachelor’s degree in microbiology with a minor in Korean from the University of Georgia, graduated magna cum laude','Did volunteer medical work in South Africa, then worked in dermatology','Master’s degree in Physician Assistant (PA) studies from Mercer University','Practices at the Kuraoka Clinic Atlanta location'],
  'English &amp; Japanese',''),
 ('miyazaki','dr-miyazaki','KAORU MIYAZAKI, M.D.','Ohio · Internal Medicine &amp; Pediatrics',
  ['Born in Tochigi; graduated from Case Western Reserve University','Ohio State University College of Medicine &amp; Public Health (2010)','Family medicine residency, Riverside Methodist Hospital (2013)','American Board of Family Medicine (2013)','Focuses on preventive medicine, nutrition and family medicine','Member of the American Medical Association and the American Academy of Family Physicians','Sees adults and children at Kuraoka Clinic in Ohio'],
  'English &amp; Japanese',''),
 ('omonishi','dr-omonishi','MEGUMI OMONISHI, Ph.D.','Counseling · Ohio',
  ['Born in Osaka; graduated from Kansai University and Southern Arkansas University','Master’s degree in counseling psychology, Central Arkansas University','Doctorate, Georgia State University','Internship, Tennessee University Health Science Center','Licensed psychologist in Ohio, New York and New Jersey','Provides counseling at the Kuraoka Clinic Ohio location every month'],
  'English &amp; Japanese',
  '<p>Author of “Amerikajin wa Kigaru ni Seishinkai ni Iku” (Wani Books)　' + ext('https://www.kinokuniya.co.jp/f/dsg-01-9784847065637','Buy the Book') + '　' + ext('https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224','eBook') + '</p>'),
 ('matsuki','dr-matsuki','TAKASHI MATSUKI, M.D.','Psychiatry (Partner Physician)',
  ['Graduated from Tokyo Medical and Dental University School of Medicine; trained at U.S. Naval Hospital Yokosuka and Yokosuka Uwamachi Hospital','Completed his psychiatry residency at Mount Sinai Beth Israel in New York','Board certified in psychiatry by the American Board of Psychiatry and Neurology','Assistant Professor of Psychiatry, Icahn School of Medicine at Mount Sinai','Medical Director and Attending Psychiatrist, Comprehensive Psychiatric Emergency Program, Mount Sinai St. Luke’s and West Hospitals','Provides telemedicine throughout Texas, Georgia and Alabama as a Kuraoka Clinic partner physician','Offers psychotherapy (counseling) as well as medication'],
  'English &amp; Japanese',
  '<p>' + ext('https://georgia.takashimatsukimd.com/','Georgia Practice') + '　' + ext('https://texas.takashimatsukimd.com/','Texas Practice') + '</p>'),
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
 ('hero-tele','Telemedicine','Online Visits Available','See your doctor from the comfort of home.','<a class="btn btn-w" href="en-telemedicine.html">Learn More</a>','Online visits available'),
 ('hero-flu','Flu Shot','Flu Shots Now Available','We recommend getting your flu shot early, before flu season.','<button class="btn btn-w" type="button" data-call>Call to Schedule</button>','Flu shots now available'),
 ('hero-dock','Annual Checkup','Comprehensive Health Checkups','Make an annual checkup part of your routine.','<a class="btn btn-w" href="en-ningendoc.html">Learn More</a>','Comprehensive health checkups'),
 ('hero-family','Bilingual Care','Medical Care in Japanese and English','','<a class="btn btn-w" href="en-services.html">View Our Services</a>','Medical care in Japanese and English'),
]
def en_hero():
    sl = ''.join(f'<div class="slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(EN_HERO)}">{img(im, alt, lazy=i>0)}'
                 f'<div class="slide-tx"><p class="k" lang="en">{k}</p><h2>{h}</h2>{f"<p>{p}</p>" if p else "<p></p>"}{b}</div></div>' for i, (im, k, h, p, b, alt) in enumerate(EN_HERO))
    dots = ''.join(f'<button type="button" aria-label="Slide {i+1}"{" aria-current=true" if i==0 else " aria-current=false"}></button>' for i in range(len(EN_HERO)))
    arr = '<button class="h-arrow p" type="button" aria-label="Previous slide"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M12.5 4l-6 6 6 6"/></svg></button><button class="h-arrow n" type="button" aria-label="Next slide"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2"><path d="M7.5 4l6 6-6 6"/></svg></button>'
    return f'<section class="hero" aria-roledescription="carousel" aria-label="News"><div class="hero-track">{sl}</div>{arr}<div class="dots">{dots}</div></section>'

EN_WELCOME = ('Kuraoka Clinic provides medical care for adults and children in Japanese and English, with locations in Atlanta, Dallas and Ohio. '
              'Our services include internal medicine, pediatrics, comprehensive health checkups, women’s health screenings, vaccinations, pain management, smoking cessation and counseling. '
              'We also offer telemedicine appointments for patients who prefer to see a doctor from home.')
en_index = f'''{en_hero()}
<section class="sec" aria-labelledby="welcome-h"><div class="wrap">
 <h1 id="welcome-h" class="rv" style="font-size:clamp(26px,3.6vw,40px);margin-bottom:16px">Kuraoka Clinic</h1><p class="subtitle rv">Medical Care in Japanese and English</p>
 <p class="lead rv">{EN_WELCOME}</p>
</div></section>
<section class="sec alt" id="services" aria-labelledby="svc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="svc-h">Services</h2><p>Tap a card to see an overview. Swipe left or right to see more.</p></div></div>
 <div class="grid g-s">{en_services_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="topics-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="topics-h">News &amp; Features</h2></div></div>
 <div class="grid g-l g-4">{''.join(card_ph('topics', im, t, ds, dt, ey=ey, href=href, label=lab or 'Learn More', glass=False) for im, ey, t, ds, dt, href, lab in EN_TOPICS)}</div>
</div></section>
<section class="sec alt" aria-labelledby="loc-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="loc-h">Our Three Locations</h2><p>{HOLIDAY_EN}</p></div><a class="more" href="en-location.html">Location Details ›</a></div>
 <div class="grid g-l g-stack">{en_clinic_cards()}</div>
</div></section>
<section class="sec" aria-labelledby="staff-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="staff-h">Our Doctors &amp; Staff</h2><p>Our Japanese doctors and staff take the time to explain everything clearly in Japanese.</p></div><a class="more" href="en-staff.html">About Us ›</a></div>
 <div class="grid g-p">{en_doctor_cards('staff-top')}</div>
</div></section>
<section class="sec alt" aria-labelledby="first-h"><div class="wrap">
 <div class="sec-hd"><div><h2 id="first-h">Before Your Visit</h2></div></div>
 <div class="grid g-l g-stack">
  {card_tx('before','Insurance','Insurance','Direct billing is available for travel insurance issued in Japan.',EN_INS_CARD + '<p>Accepted U.S. insurance plans vary by location. For other plans, please contact us by phone or email.</p>','en-hoken.html','View Insurance Details')}
  {card_tx('before','Forms','Download Forms','New patient registration, medical history questionnaire and health checkup application (PDF)','<p>Download the forms you need. You can complete them electronically or print them and fill them out by hand. Bring the completed forms to your appointment or email them to your preferred location.</p>','en-forms.html','Go to Forms')}
  {card_tx('before','Online','Telemedicine','By appointment only. Please call us first.','<p>Our telemedicine visits use Doxy.me, a secure video visit platform. All you need is a computer, smartphone or tablet with a camera and microphone. Visits are by appointment only, so please call us to schedule.</p>','en-telemedicine.html','Telemedicine Details')}
 </div>
</div></section>
{cta_band()}'''
page_en('en', 'Kuraoka Clinic', 'Kuraoka Clinic provides medical care for adults and children in Japanese and English in Atlanta, Dallas and Ohio: internal medicine, pediatrics, comprehensive health checkups (Ningen Dock), vaccinations, counseling and telemedicine.', en_index)

# ---------------- Services list ----------------
page_en('en-services', 'Services | Kuraoka Clinic', 'Services at Kuraoka Clinic: internal medicine and pediatrics, comprehensive health checkups, women’s health screenings, pediatric checkups, vaccinations, pain management, smoking cessation, counseling and telemedicine.',
  ph('Services', 'We offer internal medicine, pediatrics, comprehensive health checkups and screenings, vaccinations, pain management, smoking cessation, counseling and telemedicine, all in Japanese and English.')
  + f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-s">{en_services_cards("svc-page")}</div></div></section>' + cta_band(), 'services')

# ---------------- Internal medicine & pediatrics ----------------
EN_NAIKA = ['Colds and general illness','Concerns about metabolic syndrome','High blood pressure, diabetes or high cholesterol','Allergies, hives or asthma',
  'Stomach pain or abdominal discomfort','H. pylori testing','Heartburn or frequent belching','Persistent cough','Concerns about your uric acid level','Advice on preventing lifestyle conditions','General concerns about your health, even if you don’t feel sick']
sub_en('en-naika','Internal Medicine &amp; Pediatrics','Internal medicine and pediatrics at Kuraoka Clinic, in Japanese and English: colds, lifestyle conditions, allergies, H. pylori and uric acid testing, children’s illnesses and injuries, pediatric checkups and vaccination records written in your child’s Boshi Techo.',
 '<h2>Internal Medicine</h2><p>We can help with a wide range of health concerns, including:</p><ul>' + ''.join(f'<li>{x}</li>' for x in EN_NAIKA) + '</ul>'
 '<p><a href="en-ningendoc.html">Health checkup package details ›</a></p>'
 '<h2>Pediatrics</h2><p>We care for children’s illnesses and injuries and are happy to answer any questions about your child’s health. If you’re not sure which specialist your child should see, start with us.</p>'
 '<p>Get your child’s checkup done before the new school year begins. In the U.S., schools require vaccination records when a child enrolls, and many sports programs ask for a physical form. Appointments can be hard to get at the last minute, so we recommend scheduling during summer break.</p>'
 '<div class="note"><p>* We can record your child’s U.S. vaccinations in Japanese in their Boshi Techo (Japanese maternal and child health handbook).</p><p style="margin:0">* Transferring your medical records to Kuraoka Clinic does not prevent you from continuing to see your other doctor.</p></div>'
 '<p style="margin-top:1.2em"><a href="en-shonika.html">Pediatric checkup package ›</a>　<a href="en-yobosesshu.html">Vaccinations ›</a></p>'
 f'<figure>{img("il-naika","Internal medicine illustration")}</figure>',
 cur='services', lead='We provide care in Japanese and English for patients of all ages. If you’re unsure whether you need to see a doctor, feel free to give us a call.', im='hero-family', alt='Medical care in Japanese and English')

# ---------------- Ningen Dock ----------------
EN_DOCKF = ['X-rays, ultrasounds and upper GI barium studies are all done at our clinic','X-rays and other imaging (ultrasound, MRI and more) are read by U.S. board certified radiologists','Saturday appointments available','Electronic medical records','A private waiting room for checkup patients','Japanese language support from scheduling through your exam','Your results and a detailed explanation are sent to you in Japanese']
en_dock_inner = ('<h2>Adult Health Checkup</h2><p><b>An annual checkup is one of the best ways to prevent lifestyle related diseases.</b></p>'
 '<p>In Japan, about two out of three deaths are caused by lifestyle related diseases such as cancer, heart disease and stroke. Most of these conditions develop slowly over many years. Everyday habits such as an unbalanced diet, lack of exercise, heavy drinking, smoking and an irregular schedule can add up over time and lead to serious illness.</p>'
 '<p>Taking a close look at your lifestyle and building healthy habits (primary prevention) is very important. But it isn’t always enough, because many lifestyle related diseases have already progressed by the time symptoms appear.</p>'
 '<p>That’s why early detection through a Ningen Dock (secondary prevention) matters. Finding problems before symptoms appear and starting treatment early can help prevent disease and keep it from getting worse.</p>'
 '<h2>Our Adult Health Checkup</h2><ul>' + ''.join(f'<li>{x}</li>' for x in EN_DOCKF) + '</ul>'
 '<h2>Package Details, Pricing and Application Forms</h2><p>Download the package details, pricing and application form for your location below.</p>' + pdf_links() +
 '<p style="margin-top:1em" class="kv">Each location has its own application form. Select your preferred location, download the PDF, complete the form and return it by fax or by email as a scanned copy.</p>'
 f'<figure>{img("il-heart","Illustration about preventing lifestyle related diseases")}</figure>')
en_dock_cards = (f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Checkup Packages</h2></div></div><div class="grid g-l g-4">'
 + card_ph('pkg','dock','Adult Health Checkup','X-rays, ultrasounds and upper GI barium studies, all at our clinic.','<p>X-rays, ultrasounds and upper GI barium studies are all done at our clinic, and Saturday appointments are available. Your results and a detailed explanation are sent to you in Japanese. See the PDF for your location for package details and pricing.</p>',ey='Checkup',href='#pdf',label='View Application Forms')
 + card_ph('pkg','il-fujinka','Women’s Health Screening Package','Can be added to an adult checkup. Breast care services are also available.','<p>We recommend a gynecological screening once a year. This package can be added to any of our adult health checkup packages. If you would like the gynecological screening only, a separate exam fee applies.</p>',ey='Women’s Health',href='en-fujinka.html',label='View Package',alt='Women’s health screening illustration',contain=True)
 + card_ph('pkg','il-kodomo','Pediatric Checkup Package','We have a dedicated children’s area.','<p>Get your child’s checkup done before the new school year begins. Kuraoka Clinic has a dedicated children’s area.</p>',ey='Pediatrics',href='en-shonika.html',label='View Package',alt='Pediatric checkup (vision test) illustration',contain=True)
 + card_ph('pkg','report','A Patient’s Checkup Experience','A patient shares his checkup experience at Kuraoka Clinic.','<p>A self described hospital avoider shares his checkup experience at Kuraoka Clinic, including a transnasal endoscopy and an abdominal ultrasound.</p>',ey='Patient Story',href='en-report.html',label='Read the Story')
 + '</div></div></section>')
page_en('en-ningendoc','Comprehensive Health Checkups (Ningen Dock) | Kuraoka Clinic','Comprehensive health checkups (Ningen Dock) at Kuraoka Clinic: adult, women’s health and pediatric packages. X-rays, ultrasounds and barium studies at the clinic, read by U.S. board certified radiologists. Saturday appointments, with Japanese language support.',
  ph('Comprehensive Health Checkups (Ningen Dock)','A Ningen Dock is a comprehensive health checkup designed to help detect potential health problems early, even before symptoms appear.', im='dock', alt='Comprehensive health checkups', cls='ph-jitter')
  + en_dock_cards + f'<section class="sec" id="pdf"><div class="wrap split"><div class="prose">{en_dock_inner}</div>{aside_call()}</div></section>' + cta_band(), 'ningendoc')

# ---------------- Women's health package ----------------
sub_en('en-fujinka','Women’s Health Screening Package','Kuraoka Clinic’s women’s health screening package, which can be added to an adult health checkup. Test items for our Atlanta, Dallas and Ohio locations, plus breast care services.',
 '<p><b>We recommend a gynecological screening once a year.</b></p><p>Some gynecological conditions can develop without noticeable symptoms. Regular screenings can help identify potential concerns early and give you a better understanding of your health. You can add a gynecological screening to any of our adult health checkup packages.</p>'
 '<p>Some conditions are found because of signs such as bleeding between periods or a change in discharge, but others progress without any symptoms at all. It’s not unusual for uterine cancer to be found during routine tests at a pregnancy visit. That’s why regular gynecological screenings are so important for early detection.</p>'
 f'<h2>Women’s Health Package Test Items (Atlanta and Dallas)</h2><figure>{img("pkg-fujinka-atl","Women’s health package test items (Atlanta and Dallas, in Japanese)")}</figure>'
 '<p>This package can be added to any of our adult health checkup packages. If you would like the gynecological screening only, please note that a separate exam fee applies.</p>'
 '<div class="note"><p>* If you choose W2, W3 or W4, breast cancer screening is done by breast ultrasound. (We generally recommend breast ultrasound for women under 40.)</p><p style="margin:0">* If you would like a mammogram, it is performed at another facility. We can schedule it for you, but it is not included in the package price, so please be sure to present your insurance card at that facility.</p></div>'
 f'<h2>Women’s Health Package Test Items (Ohio)</h2><figure>{img("pkg-fujinka-ohio","Women’s health package test items (Ohio, in Japanese)")}</figure>'
 '<p>This package can be added to any of our adult health checkup packages. If you would like the gynecological screening only, please note that a separate exam fee applies. (Items marked ● are billed to your health insurance.)</p>'
 '<div class="note"><p>* Under Ohio law, cervical cancer screening must be billed through insurance.</p><p>** We generally recommend breast ultrasound for women under 40. (Covered by insurance for women 40 and older.)</p><p style="margin:0">*** If you would like a mammogram, it is performed at another facility. We can schedule it for you, but it is not included in the package price, so please be sure to present your insurance card at that facility.</p></div>'
 '<h2>Details and Application Forms</h2><p>Details and application forms for adult health checkups, pediatric checkups and women’s health screenings are below. Each location has its own form. Select your preferred location, download the PDF, complete the form and return it by fax or by email as a scanned copy.</p>' + pdf_links() +
 '<h2>Breast Care Services</h2><p>Our breast clinic focuses on the early detection and diagnosis of breast cancer. If a breast cancer screening found something that needs a closer look or follow up, or if you have a lump, swelling, painful redness, nipple discharge or any other concern, please contact us. Depending on the diagnosis, additional tests such as the breast ultrasound above may be needed. (In that case, exam and testing fees apply.)</p>',
 cur='ningendoc', lead='Annual women’s health screenings. This package can be added to any adult health checkup.')

# ---------------- Pediatric package ----------------
sub_en('en-shonika','Pediatric Checkup Package','Kuraoka Clinic’s pediatric checkup package. We have a dedicated children’s area. Download the application form (PDF) for your location.',
 f'<figure>{img("pkg-shonika","Pediatric checkup package test items (in Japanese)")}</figure>'
 '<div class="note"><p style="margin:0">* For the K3 package, we will mail you a stool test kit (for parasite eggs) before your visit. Please collect the sample and bring it with you to your appointment.</p></div>'
 '<p style="margin-top:1.2em">Kuraoka Clinic has a dedicated children’s area. Please feel free to use it during your visit.</p>'
 '<h2>Application Forms</h2><p>Select your preferred location below to download the application form. Complete the form and return it by fax or email.</p>' + pdf_links() +
 f'<figure>{img("il-kodomo","Pediatric checkup illustration")}</figure>',
 cur='ningendoc', lead='Schedule your child’s checkup well in advance of the new school year.')

# ---------------- Vaccinations ----------------
EN_STEPS = [
 ('STEP 1','Send copies of the Boshi Techo','Email copies of the cover and all vaccination pages to info@kuraokaclinic.com.','<p>Email copies of the cover of your child’s Boshi Techo and all of its vaccination pages to <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>. If you have any vaccination records in English, please send those as well.</p>'),
 ('STEP 2','GRITS entry and scheduling','We enter the records into Georgia’s system, then you schedule a visit.','<p>Once we enter your child’s information into the Georgia Registry of Immunization Transactions &amp; Services (GRITS), please schedule a visit at our clinic.</p>'),
 ('STEP 3','Exam and certificates','After the exam, vision and hearing tests and any needed vaccines, you receive the forms.','<p>After the exam, vision test, hearing test and any additional vaccines your child needs, we will give you the certificates (Form 3300 and Form 3231).</p>'),
]
EN_YNOTE = ['Please don’t shrink the Boshi Techo copies too much. The text needs to be easy to read.','If you have more than one child, please label which copies belong to each child.','Entering the records takes at least one week, so please send them early.',
 'The dental section of Form 3300 must be completed by a dentist.','If your child has already had the dental exam, bring the form with the dental section completed to your child’s checkup at our clinic.',
 'GRITS registration and certificates are issued only when your child receives the exam and vaccines at our clinic. If your child is not seen here, there is a GRITS registration fee of $50 per child.']
CDC = 'https://www.cdc.gov/vaccines/parents/records/keeping-track.html'
en_y = ph('Vaccinations','Childhood vaccinations in the U.S., the forms required for Georgia public school enrollment, and flu shots.', im='hero-flu', alt='Flu shots now available')
en_y += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>Childhood Vaccinations in the U.S.</h2><p>The vaccines children receive, the number of doses and the recommended schedule may differ between the U.S. and Japan. Our team can help you understand your child’s vaccination needs based on their age and how long you plan to stay. If you will be in the U.S. for more than a year, families generally follow the U.S. schedule, and schools and kindergartens require proof that certain vaccines are complete. If you will be here for less than a year, we can also follow the Japanese schedule.</p>'
 '<p>In the U.S., it is common to give several vaccines at one visit. U.S. vaccinations follow the recommendations of the AAP (American Academy of Pediatrics) and the CDC (Centers for Disease Control and Prevention).</p>'
 f'<p>{ext(CDC,"Visit the CDC Website")}　{ext(CDC,"Visit the AAP Website")}</p>'
 '<h2>Flu Shots</h2><p>Flu shots for this season are available at our Atlanta location. We recommend getting your flu shot early to help protect yourself and your family before flu season.</p>'
 '<p>Eligible ages: 6 months to 64 years<br>※ For flu shots at our Dallas and Ohio locations, please contact each location directly.</p>'
 '<p><button class="btn btn-p" type="button" data-call>Call to Schedule</button></p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Forms Required for Georgia Public Schools</h2><p>1. Form 3231 (Certificate of Immunization)　2. Form 3300 (Eye, Ear and Dental Certificate)<br>Kuraoka Clinic issues both Form 3231 and Form 3300.</p></div></div>'
 '<div class="grid g-l">' + ''.join(card_tx('ysteps', n, t, ds, dt) for n, t, ds, dt in EN_STEPS) + '</div>'
 '<div class="prose" style="margin-top:28px"><h3>Please Note</h3><ul>' + ''.join(f'<li>{x}</li>' for x in EN_YNOTE) + '</ul>'
 '<p>For appointments and questions, please contact us by email at <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a> or by phone at <a href="tel:+17709800000">770.980.0000</a>.</p>'
 f'<figure style="max-width:320px">{img("il-vaccine","Vaccination illustration")}</figure></div></div></section>' + cta_band())
page_en('en-yobosesshu','Vaccinations | Kuraoka Clinic','Childhood vaccinations in the U.S., Form 3231 and Form 3300 for Georgia public school enrollment, and flu shots at our Atlanta location.', en_y, 'services')

# ---------------- Pain management ----------------
EN_PAIN = ['Pain from shingles (herpes zoster) and postherpetic neuralgia (such as intercostal neuralgia)','Headaches (migraine, cluster headache, tension headache and others)',
 'Pain from the back of the neck to the shoulders and hands (whiplash, cervical spondylosis, cervical osteochondrosis, cervical disc herniation, thoracic outlet syndrome, scapulocostal syndrome, stiff shoulders and others)','Shoulder joint pain (frozen shoulder, rotator cuff tear)',
 'Elbow pain (tennis elbow, baseball elbow), tendinitis, carpal tunnel syndrome','Pain from the lower back to the legs (low back pain, strained back, facet joint disease, lumbar disc herniation, spondylolisthesis, spinal stenosis, pain that returns after back surgery and others)',
 'Hip and knee pain from various conditions','Pain and discomfort at surgical scars','Pain after amputation (stump pain, phantom limb pain)','Complex regional pain syndrome (causalgia), deafferentation pain, shoulder hand syndrome (pain after stroke), thalamic pain',
 'Arteriosclerosis obliterans, thromboangiitis obliterans (Buerger’s disease), Raynaud’s syndrome','Other pain (from rheumatoid arthritis, collagen disease, gout, diabetes, cancer and more)']
sub_en('en-pain','Pain Management','Pain management at Kuraoka Clinic: nonsurgical treatment for back pain, neck and shoulder pain, headaches, postherpetic neuralgia and other conditions, including nerve block injections.',
 '<p>Our pain management clinic offers nonsurgical treatment for back pain, neck and shoulder pain, joint pain and other conditions. Treatment options include nerve block injections and are tailored to your symptoms and individual needs.</p>'
 '<p>A nerve block is an injection of a local anesthetic, along with a small amount of anti-inflammatory medication or hormone medication (medication that reduces inflammation and swelling), near the nerve causing the pain. The injection improves blood flow to the painful area and relaxes the muscles there. As the muscles relax, the substances that cause pain are carried away by the blood flow, and the swelling goes down.</p>'
 '<p>Each injection works for only a short time, a few hours at most, yet the pain often eases gradually, and it’s not unusual for it to go away completely.</p>'
 '<p><a href="en-report.html">Read a patient’s story ›</a></p>'
 '<h2>Conditions We Treat</h2><ul>' + ''.join(f'<li>{x}</li>' for x in EN_PAIN) + '</ul><p><b>If pain is affecting your daily life, please talk with us.</b></p>'
 f'<p><a class="btn btn-p" href="en-location.html">Contact Us</a></p><figure style="max-width:300px">{img("il-pain","Back pain illustration")}</figure>',
 cur='services', lead='Nonsurgical treatment for many kinds of pain.', im='pain', alt='Living with back pain?')

# ---------------- Smoking cessation ----------------
EN_KSTEPS = [('1','Nicotine dependence assessment','We ask questions to understand your level of nicotine dependence.','<p>We ask questions to understand your level of nicotine dependence. Some facilities also use a urine test to measure nicotine byproducts.</p>'),
 ('2','Exhaled carbon monoxide test','We measure the carbon monoxide level in your breath.','<p>We measure the carbon monoxide level in your breath to see how smoking is affecting you.</p>'),
 ('3','Medication to help you quit','Patches or pills, matched to your level of dependence.','<p>When appropriate, we prescribe medication matched to your level of nicotine dependence, such as patches or pills.</p>'),
 ('4','Ongoing support','Tips for managing withdrawal symptoms and stress.','<p>Our doctors and nurses offer practical tips for managing withdrawal symptoms and stress so you can stay on track. You can also talk with us about any concerns along the way.</p>')]
en_k = ph('Smoking Cessation','Quitting smoking can be challenging, especially when nicotine dependence makes it difficult to stop on your own.', im='kinen', alt='Smoking cessation')
en_k += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>Help Quitting Smoking</h2><p>Quitting smoking can be challenging, especially when nicotine dependence makes it difficult to stop on your own.</p>'
 '<p>Our doctors will assess your health and level of nicotine dependence, then work with you to develop a personalized treatment plan. Medication may also be recommended to support your efforts to quit. Many people find it easier to quit with a doctor’s support than on their own.</p>'
 '<p>When you’re ready, we’re here to help.</p>'
 f'<p><a class="btn btn-p" href="en-location.html">Contact Us</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>What to Expect</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('ksteps', n, t, ds, dt) for n, t, ds, dt in EN_KSTEPS) + '</div></div></section>' + cta_band())
page_en('en-kinen','Smoking Cessation | Kuraoka Clinic','Smoking cessation at Kuraoka Clinic: a nicotine dependence assessment, exhaled carbon monoxide test, medication when appropriate and ongoing support from a doctor.', en_k, 'services')

# ---------------- Counseling ----------------
EN_DEP = ['Things you used to enjoy no longer bring you any pleasure','You always blame yourself when something goes wrong','You feel so restless or agitated that you always have to be moving or doing something','You feel worthless',
  'You have no energy to do anything','You feel irritable all the time','You are sleeping much less (or much more) than usual','You have lost (or gained) a lot of weight','You think you would end your life if you had the chance']
en_c = ph('Counseling','We offer counseling in Japanese for individuals, couples and families.')
en_c += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<p>We offer counseling in Japanese for individuals, couples and families. In Ohio, we also provide cognitive testing and evaluations for learning disabilities and ADHD in children. You don’t have to work through things alone. Our specialists are here to help.</p>'
 '<div class="note"><p style="margin:0">* Cognitive testing and evaluations and diagnosis of learning disabilities and ADHD in children are currently available in Ohio only.</p></div>'
 '<h3>Common Reasons People Seek Counseling</h3><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['Work stress','Family issues','Relationships','Concerns about personality or behavior','Depression','Bipolar disorder','Stress','Anxiety','Trauma','Abuse','PTSD (post-traumatic stress disorder)','Panic disorder','Addiction','Domestic violence (DV)']) + '</ul><p>and more</p>'
 '<h2>You Don’t Have to Face It Alone</h2><p>Living in the U.S. can be stressful, especially when you’re adjusting to a different culture or navigating everyday life in another language. Just like your body, your mind can get worn down. Talking with a trusted friend or family member can help, and so can talking with a trained mental health professional. The American Psychological Association (APA) offers guidance on how stress affects us and how to manage it.</p>'
 f'<p><a href="en-stress.html">Read more about stress ›</a></p><figure style="max-width:300px">{img("il-stress","Stress illustration")}</figure>'
 '<h2>Are You Experiencing Any of These Symptoms?</h2><p>These may be signs of depression. If any of them sound familiar, please talk with us.</p><ul>' + ''.join(f'<li>{x}</li>' for x in EN_DEP) + '</ul>'
 '<p><a class="btn btn-p" href="en-location.html">Contact Us</a></p>'
 '<h2>What Is a Psychologist?</h2><p>In the U.S., a psychologist is a licensed mental health professional who helps people with emotional concerns and mental health conditions. The profession is less familiar in Japan. To treat patients as a psychologist in the U.S., you need a state license, similar to a national license in Japan.</p>'
 f'<p><a href="en-psychologist.html">Read more about psychologists ›</a></p></div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Our Specialists</h2></div><a class="more" href="en-staff.html">All Doctors &amp; Staff ›</a></div><div class="grid g-l">'
 + en_doctor_cards('counsel-staff', ['omonishi','matsuki']) + '</div></div></section>' + cta_band())
page_en('en-counselling','Counseling | Kuraoka Clinic','Counseling in Japanese at Kuraoka Clinic for individuals, couples and families, plus cognitive testing and evaluations for learning disabilities and ADHD in children (Ohio). With a licensed psychologist and a partner psychiatrist.', en_c, 'services')

# ---------------- Stress article ----------------
EN_STRESS = [
 ('', 'Living in the U.S. can be stressful, especially when you’re adjusting to a different culture or navigating everyday life in another language. If you’re feeling overwhelmed, you don’t have to face it alone. Just like your body, your mind can get worn down. Talking with a trusted friend or family member can help, and so can talking with a trained mental health professional. Below is an overview of what the American Psychological Association (APA) says about stress and how to cope with it.'),
 ('Stress and Your Health', 'Everyone feels stress from time to time. Some stress comes from a specific situation, like being stuck in traffic. Other stress comes from ongoing, complicated problems such as a strained relationship, a family member’s illness or the death of a spouse. Some stress can even be helpful, giving you the motivation to reach a goal.'),
 ('When Stress Becomes a Concern', 'Intense stress can make it hard to get through the day. Stress that lasts a long time is considered a higher risk. Even when the cause seems minor, you may feel “out of control” and unsure how to cope. This can lead to ongoing fatigue, trouble concentrating and difficulty relaxing. Long term stress is often connected to past trauma and can increase suicidal thoughts without your realizing it, so it calls for special attention.'),
 ('A Natural Response', 'The stress response is a natural part of how the human body works, and it sometimes shows up as physical symptoms. Your palms may sweat when you think about presenting at an important meeting, or your heart may race during a scary movie. Scientists believe these reactions come from hormones that helped our ancestors survive in a dangerous world. When the cause of stress is short lived, the physical response usually fades quickly.'
  '<br><br>One study found that, regardless of sleep or diet, college students under exam pressure had more and worse acne, and their skin improved after exams ended. Stomach aches and constipation have also been linked to short term stress. Even after a difficult situation is over and your mind has moved on, your body may keep reacting as if it is still under stress. Over time, this can lead to more serious health problems.'),
 ('Stress and Wear on the Body', 'There is a saying that “stress ages a person,” and researchers have recently been studying the link between stress and aging. One study of women who had spent many years caring for a seriously ill family member or a child with a disability found that their bodies could no longer fully renew blood cells, making them physically about 10 years older than their actual age. This kind of wear and tear changes the immune system and has been linked to age related conditions such as declining physical function, cardiovascular disease, osteoporosis, inflammatory arthritis, type 2 diabetes and some cancers. Research also suggests that stress weakens the brain’s ability to block certain toxins and potentially harmful molecules, a pattern also seen in patients with Alzheimer’s disease.'),
 ('Stress and Illness', 'Research has linked sudden psychological stress to serious heart problems, even in people who were previously healthy. Whether chronic stress alone causes cardiovascular disease is still unknown. What is clear is that excessive stress worsens existing risk factors such as high blood pressure and high cholesterol, and that people who anger easily and often act with hostility (a common stress behavior) face a higher risk of heart disease. Feelings of hopelessness that come with stress can develop into chronic depression, which can make it harder to keep up healthy eating and exercise habits. Over time, this raises the risk of heart disease, obesity and kidney problems.'
  '<br><br>Stress can also slow recovery from serious illness. A Swedish study found that heart attack patients dealing with severe marital stress, such as a spouse’s affair, alcohol abuse, or physical or emotional abuse, tended to have a poorer outlook. On the other hand, stress management training has been shown to help people recover from heart attacks.'),
 ('There’s a Lot You Can Do, Starting Today', 'Even if you feel confident handling stress now, it helps to learn effective coping skills before you need them. Common long term stressors, such as a family member’s illness, recovery from an injury or pressure at work, often arrive without warning, and sometimes several at once. If high blood pressure or heart disease runs in your family, managing stress is especially important.'),
]
EN_STIPS = [('Identify the source','Stress can come from things that seem small. A therapist can help you identify your stressors, understand them and create a plan to address them.'),
 ('Track your mood','When you feel stressed, jot down what led to it and how you felt and what you were thinking at the time. You may find the cause is smaller than you first thought.'),
 ('Take time to relax at least 2 or 3 times a week','Setting aside quiet time, ideally at least 10 minutes a day, can refresh your mood and ease your body’s stress response. Turn off your phone and spend some time alone, meditate or listen to your favorite music, whatever helps you rest your mind and body.'),
 ('Count to 10','Instead of reacting to anger right away, count to 10 and give yourself a moment to calm down. Then take another look at the situation. A walk or some light exercise can also help clear your head.'),
 ('Review your schedule','Set priorities and hand off less important tasks when you can (for example, pick up takeout for dinner on a busy day). The key is knowing the difference between “should” and “must”: focus on what you must do, and let go of what you only feel you should do.'),
 ('Go easy on yourself','Try not to expect perfection from yourself or others.')]
EN_BOOK = (f'<h2>A Book by Dr. Megumi Omonishi</h2><figure style="max-width:180px;border:0">{img("book-omonishi","Book cover")}</figure>'
 '<p>Japan is said to have more people struggling with emotional distress and stress at home and at work than the U.S., as well as more suicides. So why is mental illness still taboo in Japan? Drawing on her work with patients in the U.S., psychologist Dr. Omonishi covers (1) how Japan and the U.S. approach mental illness differently, (2) social stigma in Japan, (3) innovative psychological assessment in the U.S., and (4) how to recognize the warning signs of mental illness and what to do when they appear, along with practical ways to prevent problems.</p>'
 '<p>The book also describes research based treatments for depression, anxiety, school or work refusal, social anxiety, PTSD, panic disorder, suicidal thoughts, fear of flying, relationship and parenting concerns, and concerns about one’s own personality. (Written in Japanese.)</p>'
 f'<p>{ext("https://www.kinokuniya.co.jp/f/dsg-01-9784847065637","Buy the Book","btn btn-g")}　{ext("https://www.kinokuniya.co.jp/disp/CSfGoodsPage_001.jsp?CAT=08&GOODS_STK_NO=EK-0281224","Buy the eBook","btn btn-g")}</p>'
 f'<figure style="max-width:170px;border:0">{img("report-omonishi","A publication Dr. Omonishi contributed to")}</figure>'
 '<p class="kv">Other publications: Dr. Omonishi wrote “Special Feature I. Psychiatric Care Around the World: Psychiatric Care in the U.S., the Psychologist in American Society” for this publication.</p>')
sub_en('en-stress','Understanding and Managing Stress','How stress affects your mind and body and how to manage it, based on guidance from the American Psychological Association (APA), introduced in Japanese by psychologist Megumi Omonishi, Ph.D.',
 ''.join((f'<h2>{h}</h2>' if h else '') + f'<p>{p}</p>' for h, p in EN_STRESS)
 + '<h2>Ways to Manage Stress</h2><ul>' + ''.join(f'<li><b>{h}:</b> {p}</li>' for h, p in EN_STIPS) + '</ul>'
 + f'<p class="kv">Source: American Psychological Association (APA). Translated by Megumi Omonishi, Ph.D. (Counseling Psychology)<br>Reference: {ext("http://www.apa.org/helpcenter/stress.aspx","http://www.apa.org/helpcenter/stress.aspx")}</p>' + EN_BOOK,
 cur='services', lead='Counseling › How stress affects your mind and body, and what you can do about it.')

# ---------------- Psychologist article ----------------
EN_PSY = ('<p><b>A psychologist is a mental health professional who can help people understand and manage emotional, behavioral and psychological concerns.</b></p>'
 '<p>Psychologists may provide therapy, conduct assessments and help patients develop strategies for coping with challenges in everyday life. The profession is not well known in Japan, but in the U.S., psychologists are a familiar part of mental health care. To treat patients as a psychologist in the U.S., you need a license, similar to a national license in Japan. Earning that license takes years of work: after completing a degree in psychology or a related field, you go on to graduate school and earn a doctorate. Along the way, you complete internships and other supervised training, and after graduation you complete another year of clinical experience before you can take the licensing exam. All in all, it takes nearly 7 years after college. Once you pass the exam required by your state, you can practice as a psychologist.</p>'
 '<p>The U.S. places a high value on this field, so the bar to become a psychologist is set high. Some psychologists work under contract with schools and companies, and others specialize in particular concerns. Japan is said to have far more suicides than the U.S. and more people struggling with emotional distress and stress, yet it lags well behind the U.S. in this field. (In Japan, certified public psychologists who provide psychotherapy are now nationally licensed, but insurance coverage still appears to be limited, and their training is not as rigorous or as long as that of U.S. psychologists.) These differences in the system may be one reason psychotherapy and psychological assessment are still unfamiliar to many people in Japan.</p>'
 '<p>A psychologist’s work generally falls into two main areas: psychotherapy and psychological assessment. In the U.S., both are considered medical care, so health insurance can be used. Here is a closer look at each.</p>'
 '<h2>What Is Psychotherapy?</h2><p>Psychotherapy “works on the thoughts and behaviors of people who have problems and find life hard, and aims to bring about desirable change.”* Put simply, it is the core of a psychologist’s work: helping patients with emotional concerns and mental health conditions using treatments grounded in scientific research. The therapist helps patients examine and better understand their own patterns of thinking and behavior, and supports them in learning to cope on their own.</p>'
 '<p>Psychotherapy is usually one on one between the therapist and the patient, but depending on the treatment, it may also involve couples, families or groups of people with similar concerns. It can help with a wide range of issues, for example:</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['Depression','Anxiety','School or work refusal','Social anxiety','PTSD from various causes','Panic disorder','Suicidal thoughts','Personality concerns','Relationship concerns','Parenting concerns','Marriage concerns','Many other concerns']) + '</ul>'
 '<p>Psychologists follow strict confidentiality rules and provide treatment under a formal agreement, so what you share stays private. In Japan, there is still social stigma around these issues, and given the situation there, I strongly believe this needs to change quickly. In the U.S., many people see psychologists and psychiatrists as a normal part of life, and it is no exaggeration to say this helps prevent many problems.</p>'
 '<h2>What Is Psychological Assessment?</h2><p>“Psychological assessment uses various psychological tests and observation interviews to clarify an individual’s unique characteristics and where problems lie. The findings are sometimes reviewed with other specialists and used to find better ways to help.”* In short, assessment uses a range of tests to gather information that a regular interview may not reveal, and that information guides diagnosis and treatment. Assessments generally cover the following areas, but please feel free to ask about other concerns as well. It may help you find the right treatment.</p><ul class="chips">'
 + ''.join(f'<li>{x}</li>' for x in ['Personality','Intelligence','Brain function','Psychological function','Career aptitude','Mental health conditions','Attention deficit hyperactivity disorder (ADHD)','Memory and learning disabilities (LD)','Developmental disorders and more']) + '</ul>'
 '<h2>Where Psychologists Work</h2><p>Although psychology is a highly specialized field, psychologists work in many settings, including school counseling offices, hospitals, clinics, jails, juvenile facilities, prisons, nursing homes and companies.</p>'
 '<h2>Psychologists and Psychiatrists</h2><p>Psychologists are often confused with psychiatrists. The main differences are their training and how they approach mental health conditions. Psychologists hold a doctorate (Ph.D. or Psy.D.), while psychiatrists are physicians (M.D. or D.O.). Psychiatrists generally treat mental health conditions with medication, while psychologists use psychotherapy. Depending on the symptoms, a combination of therapy and medication is now considered more effective. Psychologists and psychiatrists sometimes work at the same hospital or clinic and treat patients together.</p>'
 '<p class="kv">* Reference: website of the Foundation of the Japanese Certification Board for Clinical Psychologists<br>Megumi Omonishi, Ph.D. (Counseling Psychology)</p>' + EN_BOOK)
sub_en('en-psychologist','What Is a Psychologist?','Megumi Omonishi, Ph.D. explains what psychologists do in the U.S. (psychotherapy and psychological assessment) and how they differ from psychiatrists.', EN_PSY, cur='services', lead='Counseling › An introduction to psychologists in the U.S.')

# ---------------- Checkup report ----------------
EN_REPORT = ['A Ningen Dock is a comprehensive health checkup designed to help prevent lifestyle related diseases and catch cancer early. What’s included varies from place to place, but many combine screenings for the cancers most common among Japanese people and for diseases related to hardening of the arteries with a general physical.',
 'A lot of cancer survivors are shocked when advanced cancer is found. “But I got a checkup every year!” The thing is, a regular annual physical includes very little cancer screening. Advanced cancer takes a heavy toll physically, emotionally and financially. That’s why it makes sense to get a Ningen Dock every year and catch problems before symptoms show up. So here’s my report on getting one at Kuraoka Clinic.',
 'Let’s be honest. Most people hate going to the doctor, right? Clinics always seem a little dark and cold, full of sick people, like you might catch something just by sitting there. The doctor is curt and only spends a moment with you. Am I the only one who thinks of doctor’s offices as painful, smelly and dirty?',
 'This time, I wanted someone to look at a pain around my throat that had been bothering me for over a year. So I worked up the courage to book a transnasal endoscopy at Kuraoka Clinic, which had just opened. But since I hate going to the doctor, I was a nervous wreck for about two weeks after booking. I really can’t stand doctor’s offices.',
 'On the day of my appointment, I walked into Kuraoka Clinic and the front desk staff greeted me warmly. As a Japanese person, it was nice to be at a Japanese clinic that felt so welcoming. There was a Japanese DVD playing in the waiting room, which made me happy. For parents, there’s also a children’s waiting area with coloring pages and space to play.',
 'My first impression: clean, bright, spotless! I could relax while I waited for my name to be called. When it was, I was shown to a very clean changing room to get ready. On top of that, the lounge just for checkup patients has a nice view and Japanese TV, plus coffee, chocolates and other snacks (probably for after the tests). It honestly felt like an airport business class lounge.',
 'The endoscopy was what scared me most, but before we started, Dr. Rheaume kindly walked me through every step in detail. That took away a lot of my fear. I mean, when someone says they’re going to put a camera in through your nose, don’t you think, “Wait, what?” But I found out firsthand that it’s much easier than going through the throat. I hear only a handful of places in Atlanta offer transnasal endoscopy. One look at the photo and you can see how they use the latest technology to keep patients relaxed and comfortable. In the U.S., going through the throat under general anesthesia is the norm. Thank you, Kuraoka Clinic, for making it painless!',
 'I didn’t know much going in and assumed it would just be the endoscopy, but they also did an abdominal ultrasound (liver, gallbladder, pancreas, kidneys and spleen). It’s included in package D and above. I thought ultrasounds were just for pregnant women, but I got to see all kinds of organs. Apparently it can show cancer and tumors too. If you’ve noticed a lump or have any pain, I’d say it’s worth getting checked.',
 'On top of all that, Dr. Kuraoka went over my history and examined me, and they did the usual weight, height, blood pressure, body fat, vision and hearing tests. There was also a chest X-ray, ECG, fecal occult blood test, urine test, blood work and more. It was a truly thorough checkup. With all that done, I feel like I can enjoy life without worrying for a while.',
 'It was nothing like the checkup I had imagined. Kuraoka Clinic is all about using the latest technology to make the experience as comfortable as possible.',
 'Instead of waiting until you find a lump or feel pain, regular checkups can catch most diseases early enough that they can be fully treated. Once you hit your 30s, why not give a checkup a try?',
 'Finally, Dr. Kuraoka, Dr. Rheaume and the whole well trained staff were friendly and kind from start to finish. Even someone like me who hates going to the doctor would gladly come back. And I’m not just saying that. Thank you so much to everyone at Kuraoka Clinic.']
sub_en('en-report','My Experience Getting a Health Checkup at Kuraoka Clinic','A patient’s firsthand account of a health checkup (Ningen Dock) at Kuraoka Clinic, including a transnasal endoscopy, abdominal ultrasound, consultation and other tests.',
 ''.join(f'<p>{p}</p>' for p in EN_REPORT) + '<p style="text-align:right">(Hiroyasu Sato)</p><p><a href="en-ningendoc.html">View health checkup packages ›</a></p>',
 cur='ningendoc', lead='A patient’s checkup experience', im='report', alt='A patient’s checkup experience')

# ---------------- Telemedicine ----------------
EN_TSTEP = [('Step 1','Sign in 5 minutes early','Sign in to doxy.me at least 5 minutes before your appointment and wait.','<p>Sign in to doxy.me at least 5 minutes before your appointment using the steps below, and wait to be seen.</p>'),
 ('Step 2','Join your video visit','Open the link for your location (or use the buttons at the top of this page).','<p>Tap the link for your location to open the video room (you can also type the address into your browser). Visits are by appointment only. Please don’t use the link outside your scheduled time.</p><ul><li>Atlanta Location: <a href="https://doxy.me/kuraoka" target="_blank" rel="noopener">https://doxy.me/kuraoka</a></li><li>Ohio Location: <a href="https://doxy.me/miyazaki" target="_blank" rel="noopener">https://doxy.me/miyazaki</a> (counseling: <a href="https://doxy.me/omonishi" target="_blank" rel="noopener">https://doxy.me/omonishi</a>)</li><li>Dallas Location: <a href="https://doxy.me/nakashima" target="_blank" rel="noopener">https://doxy.me/nakashima</a></li></ul><p>You can also join directly with the buttons under “Join Your Video Visit” at the top of this page.</p>'),
 ('Step 3','Turn on your camera and microphone','Follow the picture to turn on your camera and microphone.','<p>Follow the picture to turn on your camera and microphone.</p>'),
 ('Step 4','Enter your name and check in','Type your full name and click Check In.','<p>Type your full name in English letters, then click or tap Check In.</p>')]
en_t = ph('Telemedicine','Meet with your doctor by video using your computer, smartphone or tablet. Telemedicine visits are available by appointment only. Please call us to schedule your visit.', im='hero-tele', alt='Online visits available')
en_t += rooms_block(True)
en_t += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap split"><div class="prose">'
 '<h2>What Is Telemedicine?</h2><p>Telemedicine lets you see our doctors by video, so you can be evaluated, diagnosed and treated without coming to the clinic. Our visits use Doxy.me, a secure video visit platform. All you need is the following.</p>'
 '<ul><li>An appointment (we can’t see patients without one, so please call us to schedule)</li><li>A computer, smartphone or tablet with a camera and microphone</li></ul>'
 '<h2>How to Schedule (By Appointment Only)</h2><h3>New Patients</h3><ol><li>Call us. We’ll hold a tentative appointment date for you.</li><li>Download the <a href="en-forms.html">New Patient Registration Form and Medical History Questionnaire</a>, fill them out, and email them to your location.<br>'
 'Atlanta Location: <a href="mailto:info@kuraokaclinic.com">info@kuraokaclinic.com</a>　Ohio Location: <a href="mailto:ohio@kuraokaclinic.com">ohio@kuraokaclinic.com</a>　Dallas Location: <a href="mailto:dallas@kuraokaclinic.com">dallas@kuraokaclinic.com</a></li>'
 '<li>Your appointment is confirmed once you receive our telemedicine instructions at the email address you registered.</li></ol><h3>Returning Patients</h3><p>Please call us to schedule.</p>'
 '<h2>When to Consider Telemedicine</h2><ul><li>You would like to see a doctor in Japanese, but there is no Japanese speaking clinic near you.</li><li>You aren’t feeling well but don’t have time to come in.</li><li>You have young children and it’s hard to get away for an appointment.</li><li>You have difficulty traveling to the clinic.</li></ul>'
 '<h2>Fees</h2><p>The same exam fees apply as for an in person visit. Insurance coverage for telemedicine depends on your insurance company and plan, so please check with your insurer directly. If you don’t have insurance, please contact us.</p>'
 '<h2>Please Note</h2><p>Depending on your symptoms, a telemedicine visit may not be appropriate. If you need blood work, X-rays or other tests, you may be able to have them done at a lab or imaging center near your home. If medication is prescribed, we will send the prescription electronically to the pharmacy of your choice.</p>'
 f'</div>{aside_call()}</div></section>'
 '<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>On the Day of Your Visit</h2></div></div><div class="grid g-l g-4">'
 + ''.join(card_tx('tsteps', n, t, ds, dt) for n, t, ds, dt in EN_TSTEP) +
 f'</div><figure style="margin:28px 0 0;background:#fff;border-radius:var(--r);overflow:hidden">{img("tele-how","doxy.me check in steps: turn on your camera and microphone, type your full name, then click Check In")}</figure></div></section>' + cta_band())
page_en('en-telemedicine','Telemedicine | Kuraoka Clinic','Telemedicine in Japanese and English at Kuraoka Clinic: video visits through Doxy.me, by appointment only. How to schedule, what to do on the day of your visit, fees and important notes.', en_t, 'telemedicine')

# ---------------- Forms ----------------
EN_FORMS = {k: [('New Patient Registration Form','For first visits, or if your registration information has changed'),('Medical History Questionnaire',''),('Health Checkup Application Form','')] for k in ('atlanta','dallas','ohio')}
ef = ''
for c in CLINICS:
    links = ''.join(f'<a href="{UP}{p}" target="_blank" rel="noopener"><span>{t}{f"<small>{s2}</small>" if s2 else ""}</span>{DL}</a>' for (t, s2), (_, _, p) in zip(EN_FORMS[c['id']], FORMS[c['id']]))
    ef += f'<div class="rv"><h2 style="font-size:20px;margin:0 0 12px">{EN_CL[c["id"]]["name"]}</h2><div class="dl">{links}</div><p class="kv" style="margin-top:10px">* Email completed forms to <a href="mailto:{c["mail"]}">{c["mail"]}</a></p></div>'
sub_en('en-forms','Forms','Download the New Patient Registration Form, Medical History Questionnaire and Health Checkup Application Form (PDF) for Kuraoka Clinic’s Atlanta, Dallas and Ohio locations.',
 f'<section class="sec alt" style="padding-top:clamp(20px,3vw,40px)"><div class="wrap"><div class="grid g-l">{ef}</div>'
 '<p class="kv" style="margin-top:24px">* If a PDF doesn’t open or download, please refresh this page. The forms are in Japanese.</p></div></section>',
 cur='forms', lead='Download the forms you need below. You can complete them electronically or print them and fill them out by hand. Bring the completed forms to your appointment or email them to your preferred location.', aside=False)

# ---------------- Insurance ----------------
TRAVEL_EN = ['AIU','Tokio Marine &amp; Nichido','Mitsui Sumitomo Insurance','Sompo Japan','JI Accident &amp; Fire','Aioi','Prestige']
en_h = ph('Insurance','Kuraoka Clinic accepts select U.S. health insurance plans and travel insurance policies issued in Japan. Accepted plans vary by location.')
en_h += ('<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap">'
 '<div class="grid g-2">'
 + card_tx('ins','Japanese Insurance','Travel Insurance Issued in Japan','Direct billing is available for the travel insurance policies issued in Japan listed below.',
   '<p>Direct billing (cashless) is available for the following travel insurance policies issued in Japan. We bill your insurance company for you.</p><ul>' + ''.join(f'<li>{x}</li>' for x in TRAVEL_EN) + '</ul><p><b>* Checkups, vaccinations and preexisting conditions are not covered.</b></p>')
 + card_tx('ins','U.S. Insurance','Understanding Your Insurance Network','If we have a contract with your insurance company, your plan is “in network.”',
   '<p>If our clinic has a contract with your insurance company, your plan is considered “in network.” Plans from insurance companies we don’t have a contract with are “out of network.”</p><p>* Even if your plan is out of network, your insurance company may still cover part of your visit, depending on your plan.</p><p>* For other insurance plans, please contact us by phone or email.</p>')
 + card_tx('ins','Atlanta Location','Accepted Insurance Plans','Blue Cross Blue Shield (PPO &amp; POS), Cigna, Aetna, Ambetter, First Health',
   '<ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['Blue Cross Blue Shield (PPO and POS only; HMO plans are out of network)','Cigna','Aetna','Ambetter','First Health']) + '</ul><p>For other insurance plans, please contact us.</p><p>* Even if your plan is out of network, your insurance company may still cover part of your visit, depending on your plan.</p><p class="kv">770.980.0000 / info@kuraokaclinic.com</p>')
 + card_tx('ins','Ohio Location','Accepted Insurance Plans','UHC, UMR, Surest',
   '<ul class="chips">' + ''.join(f'<li>{x}</li>' for x in ['UHC','UMR','Surest']) + '</ul><p>For other insurance plans, please contact us.</p><p class="kv">614.766.5500 / ohio@kuraokaclinic.com</p>')
 + card_tx('ins','Dallas Location','Insurance','Please contact us by phone or email.','<p>Please contact us by phone or email.</p><p class="kv">972.306.0808 / dallas@kuraokaclinic.com</p>')
 + '</div><div class="prose" style="margin-top:32px"><h2>Travel Insurance Issued in Japan (Direct Billing)</h2><ul class="chips">' + ''.join(f'<li>{x}</li>' for x in TRAVEL_EN) + '</ul><p>* Checkups, vaccinations and preexisting conditions are not covered.</p></div></div></section>' + cta_band())
page_en('en-hoken','Insurance | Kuraoka Clinic','Insurance at Kuraoka Clinic: direct billing for travel insurance issued in Japan, and accepted U.S. insurance plans at our Atlanta and Ohio locations.', en_h, 'hoken')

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
page_en('en-location','Locations | Kuraoka Clinic','Addresses, phone numbers, hours and maps for Kuraoka Clinic’s Atlanta (Marietta, GA), Dallas (Carrollton, TX) and Ohio (Columbus, OH) locations.',
        ph('Locations', HOLIDAY_EN) + en_jump + en_l + cta_band(), 'location')

# ---------------- About / staff ----------------
EN_ABOUT = ('At Kuraoka Clinic, we understand how important it is to discuss your health in a language you feel comfortable speaking. '
            'Our doctors and staff provide care in Japanese and English at our locations in Georgia, Texas and Ohio. We take the time to explain your symptoms, test results and treatment options so you can make informed decisions about your health. '
            'Direct billing is available for travel insurance issued in Japan, and we also offer telemedicine visits from home.')
en_s = ph('About Us','Our Japanese doctors and staff take the time to explain everything clearly in Japanese.', im='staff-atlanta', alt='Kuraoka Clinic Atlanta staff')
en_s += (f'<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap"><p class="lead rv">{EN_ABOUT}</p></div></section>'
 f'<section class="sec alt"><div class="wrap"><div class="sec-hd"><div><h2>Our Doctors &amp; Staff</h2><p>Open a card to see each provider’s background.</p></div></div><div class="grid g-p">{en_doctor_cards()}</div>'
 f'<div style="display:flex;align-items:center;gap:14px;margin-top:24px">{img("abim-badge","American Board of Internal Medicine certification badge")}<p class="kv" style="margin:0">Dr. Maki Kuraoka: Board certified by the American Board of Internal Medicine</p></div></div></section>'
 f'<section class="sec"><div class="wrap"><div class="sec-hd"><div><h2>Our Locations</h2></div><a class="more" href="en-location.html">Locations ›</a></div><div class="grid g-l g-stack">{en_clinic_cards("clinic-about")}</div>'
 f'<p class="kv" style="margin-top:20px">Medical Spa: {ext(SPA,"AdvancedMD Aesthetics of Atlanta (separate website)")}</p></div></section>' + cta_band())
page_en('en-staff','About Us | Kuraoka Clinic','About Kuraoka Clinic: meet Dr. Maki Kuraoka, Dr. Mark Rheaume, Stephanie Moon, PA-C, Dr. Kaoru Miyazaki, Megumi Omonishi, Ph.D. and partner physician Dr. Takashi Matsuki, and find our Atlanta, Dallas and Ohio locations.', en_s, 'staff')

# ---------------- Careers ----------------
sub_en('en-careers','Careers','Kuraoka Clinic’s Ohio office is hiring an assistant.',
 '<section class="sec" style="padding-top:clamp(12px,2vw,24px)"><div class="wrap"><div class="prose"><h2>Ohio Location</h2><p>We’re hiring an assistant at our Ohio office. To apply, please email your resume to <a href="mailto:nami@kuraokaclinic.com">nami@kuraokaclinic.com</a>.</p>'
 '<p><a class="btn btn-p" href="mailto:nami@kuraokaclinic.com">Email Your Resume</a></p></div></div></section>',
 lead='Our Ohio office is hiring.', aside=False, cta=False)

LANG[0] = 'ja'
