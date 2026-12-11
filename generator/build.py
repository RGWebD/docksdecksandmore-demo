import os, json, shutil, html, re, hashlib
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data.py')).read())
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'site'); SRC=os.path.join(HERE,'src')
E=html.escape
V=hashlib.md5(open(SRC+'/styles.css','rb').read()+open(SRC+'/script.js','rb').read()).hexdigest()[:8]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,400..800&family=Instrument+Serif:ital@0;1&family=DM+Sans:opsz,wght@9..40,400..700&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">'
SUN='<svg class="sunmark" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="22" r="9" fill="currentColor"/><g stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M20 4v5M6 12l3.5 3M34 12l-3.5 3M2 26h6M32 26h6"/></g><path d="M0 30h40v10H0z" fill="var(--ink)"/><g stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 33h32M10 37h20"/></g></svg>'
def img(k,pre,eager=False,sizes="(max-width:760px) 92vw, 50vw",cls=""):
    lz='fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img{" class="+chr(34)+cls+chr(34) if cls else ""} src="{pre}img/{k}-800.webp" srcset="{pre}img/{k}-800.webp 800w, {pre}img/{k}-1600.webp 1600w" sizes="{sizes}" alt="{E(ALT[k])}" {lz} decoding="async">'
def nav(pre,cur):
    links=[("Services","services/"),("Areas","service-areas/"),("Gallery","gallery/"),("Reviews","reviews/"),("About","about/"),("FAQ","faq/"),("Contact","contact/")]
    li=''.join(f'<a href="{pre}{h}"{" aria-current=page" if cur==h else ""}>{t}</a>' for t,h in links)
    return f'''<a class="skip" href="#main">Skip to content</a><div class="meter" aria-hidden="true"><i></i></div>
<header class="hdr"><div class="wrap hdr-in"><a class="brand" href="{pre}" aria-label="{NAME} home">{SUN}<span><b>Docks, Decks</b><em>&amp; More</em></span></a>
<nav class="nav" aria-label="Main">{li}</nav>
<a class="btn call" href="tel:{TEL}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.2 15.2 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/></svg><span>{PHONE}</span></a>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><i></i><i></i></button></div>
<div id="mnav" class="mnav" hidden>{li}<a class="btn call" href="tel:{TEL}">Call {PHONE}</a></div></header>'''
def foot(pre):
    s=''.join(f'<li><a href="{pre}services/{x["slug"]}/">{x["name"]}</a></li>' for x in SERVICES)
    a=''.join(f'<li><a href="{pre}service-areas/{x["slug"]}/">{x["name"]}</a></li>' for x in AREAS)
    h=''.join(f'<li><span>{d[:3]}</span><span>{t}</span></li>' for d,t in HOURS)
    so=' · '.join(f'<a href="{u}" rel="noopener">{k}</a>' for k,u in SOCIAL.items())
    return f'''<footer class="foot"><div class="planks" aria-hidden="true"></div><div class="wrap fgrid">
<div><a class="brand big" href="{pre}">{SUN}<span><b>Docks, Decks</b><em>&amp; More</em></span></a><p>{LEGAL} · family owned · building in Northeast Florida since {SINCE}.</p><p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{ADDR}</p><p class="soc">{so}</p></div>
<div><h2>Services</h2><ul>{s}<li><a href="{pre}services/">All services</a></li></ul></div>
<div><h2>Areas</h2><ul>{a}<li><a href="{pre}service-areas/">All areas</a></li></ul></div>
<div><h2>Hours</h2><ul class="hrs">{h}</ul><p><a href="{pre}about/">About</a> · <a href="{pre}gallery/">Gallery</a> · <a href="{pre}reviews/">Reviews</a> · <a href="{pre}faq/">FAQ</a> · <a href="{pre}contact/">Contact</a></p></div></div>
<p class="wrap fine">© {LEGAL} · Design preview by RGWebD · <span class="egg-hint">Psst: type <kbd>sunset</kbd></span></p></footer>
<nav class="mbar" aria-label="Quick contact"><a href="tel:{TEL}">Call</a><a href="sms:{TEL}">Text</a><a href="{pre}contact/#quote" class="q">Free quote</a></nav>
<a class="demo" href="https://rgwebd.github.io/" rel="noopener">Design preview by RGWebD</a>'''
def ld_biz(pre):
    return {"@context":"https://schema.org","@type":"GeneralContractor","@id":BASE+"#biz","name":NAME,"legalName":LEGAL,"url":BASE,"telephone":"+1-904-226-3688","email":EMAIL,
     "image":BASE+"img/longdock-1600.webp","logo":BASE+"img/logo-orig.webp","foundingDate":str(SINCE),
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "areaServed":[{"@type":"City","name":a["name"]+", FL"} for a in AREAS]+[{"@type":"AdministrativeArea","name":"North Florida and South Georgia"}],
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"07:00","closes":"18:00"}],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":RCOUNT},
     "review":[{"@type":"Review","author":{"@type":"Person","name":n},"reviewRating":{"@type":"Rating","ratingValue":5},"reviewBody":t} for n,w,t,_ in REVIEWS],
     "sameAs":list(SOCIAL.values())+[GMAPS],
     "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s["name"],"url":BASE+"services/"+s["slug"]+"/"}} for s in SERVICES]}
def faq_ld(faqs): return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}
def crumbs_ld(items): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(items)]}
PAGES=[]
def page(path,title,desc,body,lds,cur="",ogimg="longdock",home=False):
    depth=path.count('/'); pre='../'*depth
    assert 46<=len(title)<=62,(path,len(title),title); assert 115<=len(desc)<=155,(path,len(desc),desc)
    canon=BASE+path
    ld=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in lds)
    intro='''<div class="intro" hidden aria-hidden="true"><div class="i-sky"></div><div class="i-sun"></div><div class="i-boards">'''+''.join(f'<i style="--i:{i}"></i>' for i in range(9))+'''</div><p>Back door to deep water</p></div>''' if home else ''
    h=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}img/{ogimg}-1600.webp"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1d1433"><link rel="icon" href="{pre}img/favicon.svg" type="image/svg+xml">{FONTS}<link rel="stylesheet" href="{pre}styles.css?v={V}">{ld}</head>
<body class="{"home" if home else "inner"}">{intro}{nav(pre,cur)}<main id="main">{body.replace("__P__",pre)}</main>{foot(pre)}<script src="{pre}script.js?v={V}" defer></script></body></html>'''
    PAGES.append((path,h))
def sec_h(k,t,sub=""): return f'<div class="sh"><p class="kick">{k}</p><h2>{t}</h2>{f"<p class=lede>{sub}</p>" if sub else ""}</div>'
def frame(keys,pre,label="Project photos",big=False):
    sl=''.join(f'<div class="fs{" on" if i==0 else ""}">{img(k,pre,eager=(i==0 and big),sizes="(max-width:760px) 92vw, 46vw")}</div>' for i,k in enumerate(keys))
    strips=''.join(f'<i style="--i:{i}"></i>' for i in range(8))
    ctl=f'<div class="f-ctl"><button type="button" class="f-b" data-fnav="-1" aria-label="Previous photo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button><span class="f-dots" aria-hidden="true">{"".join("<b></b>" for _ in keys)}</span><button type="button" class="f-b" data-fnav="1" aria-label="Next photo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div>' if len(keys)>1 else ''
    return f'<div class="frame{" big" if big else ""}" data-frame role="region" aria-roledescription="carousel" aria-label="{E(label)}"><div class="f-win">{sl}<div class="f-lay" aria-hidden="true">{strips}</div></div>{ctl}</div>'
def faq_block(faqs):
    return '<div class="faqs">'+''.join(f'<details class="fq"><summary><h3>{E(q)}</h3><span aria-hidden="true"></span></summary><p>{E(a)}</p></details>' for q,a in faqs)+'</div>'
def stars(): return '<span class="stars" aria-hidden="true"><span>★★★★★</span><span style="width:98%">★★★★★</span></span>'
def review_cards(rs):
    return '<div class="rv-grid">'+''.join(f'<figure class="rv"><blockquote class="rq"><p>{E(t)}</p></blockquote><figcaption><b>{E(n)}</b><span>Google review · {w}</span></figcaption></figure>' for n,w,t,_ in rs)+'</div>'
def quote_form(pre,sel=""):
    opts=''.join(f'<option{" selected" if s["slug"]==sel else ""}>{s["name"]}</option>' for s in SERVICES)+'<option>Repair / not sure yet</option>'
    return f'''<form class="qf" id="quote" data-quote novalidate><div class="qf-h"><p class="kick">Project sheet</p><h2>Get a free quote</h2><p>Fill this in and it opens a ready-to-send email or text to our office. Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a>.</p></div>
<label>Your name<input name="name" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Project<select name="project">{opts}</select></label>
<label>Property city<input name="city" placeholder="e.g. Jacksonville Beach"></label>
<label class="wide">Tell us about it<textarea name="msg" rows="4" placeholder="Water type, size, materials, what you have now…"></textarea></label>
<div class="qf-b wide"><button class="btn sun" type="submit" data-via="mail">Email my quote request</button><button class="btn ghost" type="submit" data-via="sms">Text it instead</button></div><p class="qf-note wide" aria-live="polite"></p></form>'''
def cta(pre,t,sub):
    return f'''<section class="cta"><canvas class="grass" aria-hidden="true"></canvas><div class="cta-sun" aria-hidden="true"></div><div class="wrap cta-in"><p class="kick">Golden hour</p><h2>{t}</h2><p>{sub}</p><div class="ctas"><a class="btn sun xl" href="tel:{TEL}">Call {PHONE}</a><a class="btn ghost xl" href="{pre}contact/#quote">Request a quote</a></div></div></section>'''
def phero(pre,kick,h1,answer,ph,extra=""):
    return f'''<section class="ph"><div class="ph-sky" aria-hidden="true"></div><canvas class="grass" aria-hidden="true"></canvas><div class="wrap ph-g"><div class="ph-c"><p class="kick">{kick}</p><h1>{h1}</h1><p class="answer speak">{answer}</p><div class="ctas"><a class="btn sun" href="tel:{TEL}">Call {PHONE}</a><a class="btn ghost" href="{pre}contact/#quote">Free quote</a></div>{extra}</div><div class="ph-p">{frame([ph],pre)}</div></div></section>'''
def bc(items,pre):
    return '<nav class="bc wrap" aria-label="Breadcrumb">'+' / '.join([f'<a href="{pre}">Home</a>']+[f'<a href="{pre}{u}">{n}</a>' if i<len(items)-1 else f'<span aria-current="page">{n}</span>' for i,(n,u) in enumerate(items)])+'</nav>'
def speak_ld(url,name): return {"@context":"https://schema.org","@type":"WebPage","name":name,"url":BASE+url,"speakable":{"@type":"SpeakableSpecification","cssSelector":[".speak","h1"]}}
exec(open(os.path.join(HERE,'pages.py')).read()); exec(open(os.path.join(HERE,'pages_b.py')).read())
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
for path,h in PAGES:
    fp=os.path.join(OUT,path,'index.html') if path and not path.endswith('.html') else os.path.join(OUT,path or 'index.html')
    os.makedirs(os.path.dirname(fp),exist_ok=True); open(fp,'w').write(h)
shutil.copytree(os.path.join(HERE,'img'),os.path.join(OUT,'img'))
shutil.copy(SRC+'/styles.css',OUT); shutil.copy(SRC+'/script.js',OUT)
open(OUT+'/img/favicon.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" rx="9" fill="#1d1433"/><circle cx="20" cy="21" r="9" fill="#ffb347"/><path d="M0 28h40v12H0z" fill="#1d1433"/><path d="M5 31h30M10 35h20" stroke="#ffb347" stroke-width="2.4" stroke-linecap="round"/></svg>')
urls=[p for p,_ in PAGES if p!='404.html']
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc></url>' for u in urls)+'</urlset>')
open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
open(OUT+'/.nojekyll','w').write('')
llms=f"""# {NAME}
> {LEGAL} is a family-owned marine and residential construction company in Jacksonville Beach, Florida, building docks, floating docks, decks, boat houses, boat lifts and bulkheads in Northeast Florida and South Georgia since {SINCE}.

- Phone: {PHONE}
- Email: {EMAIL}
- Office: {ADDR}
- Hours: Monday–Friday 7 AM–6 PM; Saturday and Sunday closed
- Google rating: {RATING} from {RCOUNT} reviews
- Serves: {", ".join(a["name"] for a in AREAS)}, and the wider North Florida / South Georgia area

## Services
""" + "\n".join(f'- [{s["name"]}]({BASE}services/{s["slug"]}/): {s["lead"]}' for s in SERVICES) + "\n\n## Service areas\n" + "\n".join(f'- [{a["name"]}]({BASE}service-areas/{a["slug"]}/): {a["lead"]}' for a in AREAS) + f"\n\n## Pages\n- [About]({BASE}about/)\n- [Gallery]({BASE}gallery/)\n- [Reviews]({BASE}reviews/)\n- [FAQ]({BASE}faq/)\n- [Contact and quote]({BASE}contact/)\n"
open(OUT+'/llms.txt','w').write(llms)
# checks
bad=re.compile(r'per their|from their site|their website|according to|please confirm|call to confirm|index\.html"|docksdecksandmore\.com/(?!.*@)',re.I)
for path,h in PAGES:
    body=re.sub(r'<script type="application/ld\+json">.*?</script>','',h,flags=re.S)
    m=bad.search(body.replace(EMAIL,''))
    assert not m,(path,m.group(0))
    assert body.count('<h1')==1,(path,'h1')
    txt=re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style|header|footer|nav)\b.*?</\1>','',body,flags=re.S))
    wc=len(txt.split())
    if path!='404.html': assert wc>=300,(path,wc)
    assert 'figcaption' not in body or 'rv' in body
print('built',len(PAGES),'pages v',V)
