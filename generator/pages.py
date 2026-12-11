# ---------- HOME ----------
def walk_svg():
    # cross-section from back door to deep water: 5 stretches
    return '''<svg class="walk-svg" viewBox="0 0 1200 360" role="img" aria-label="Illustrated cross-section from a house and deck, across a bulkhead and marsh boardwalk, out a dock to a boat house over deep water">
<defs><linearGradient id="wsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a1a4a"/><stop offset=".7" stop-color="#ff8a5c"/><stop offset="1" stop-color="#ffc56b"/></linearGradient>
<linearGradient id="wwat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb46b" stop-opacity=".55"/><stop offset=".25" stop-color="#3b2a63"/><stop offset="1" stop-color="#140d26"/></linearGradient></defs>
<rect width="1200" height="360" fill="url(#wsky)"/><circle cx="930" cy="215" r="58" fill="#ffd58a" class="w-sun"/>
<path d="M0 230 L330 230 L330 300 L0 300Z" fill="#2b1f3f"/>
<path d="M330 236 L1200 236 L1200 360 L330 360Z" fill="url(#wwat)"/>
<path d="M330 250 C 420 262 470 280 560 292 L560 360 L330 360Z" fill="#241836"/>
<g class="w-grass" stroke="#c9a24a" stroke-width="2" stroke-linecap="round">'''+''.join(f'<path d="M{x} {262+((x*7)%14)} q {(x%5)-2} -18 {((x*3)%9)-4} -30"/>' for x in range(360,560,9))+'''</g>
<g class="w-seg" data-seg="0"><path d="M70 150 L160 104 L250 150 Z" fill="#3a2a55"/><rect x="88" y="150" width="144" height="80" fill="#4a376a"/><rect x="140" y="182" width="30" height="48" fill="#ffcf7a" opacity=".85"/><rect x="232" y="198" width="88" height="10" class="hl"/><g stroke="#e9c27a" stroke-width="3"><path d="M240 208v22M310 208v22M240 186v12M310 186v12M240 186h70"/></g></g>
<g class="w-seg" data-seg="1"><rect x="322" y="214" width="12" height="96" class="hl"/><path d="M334 226h20" stroke="#e9c27a" stroke-width="3"/></g>
<g class="w-seg" data-seg="2"><rect x="338" y="226" width="250" height="8" class="hl"/><g stroke="#e9c27a" stroke-width="3">'''+''.join(f'<path d="M{x} 234v40"/>' for x in range(360,590,45))+'''</g></g>
<g class="w-seg" data-seg="3"><rect x="588" y="226" width="300" height="8" class="hl"/><g stroke="#e9c27a" stroke-width="3">'''+''.join(f'<path d="M{x} 234v80"/>' for x in range(605,890,55))+'''</g><rect x="890" y="238" width="80" height="12" rx="3" class="hl"/><rect x="896" y="250" width="68" height="10" fill="#6b5a8a"/></g>
<g class="w-seg" data-seg="4"><path d="M980 160 L1060 128 L1140 160Z" class="hl"/><g stroke="#e9c27a" stroke-width="4"><path d="M992 160v150M1128 160v150"/></g><path d="M1000 214 q60 18 120 0" stroke="#fff3df" stroke-width="5" fill="none"/><rect x="1000" y="202" width="120" height="6" fill="#e9c27a"/></g>
<g font-family="Space Mono, monospace" font-size="13" fill="#fff3df" class="w-lab"><text x="160" y="96" text-anchor="middle">01 DECK</text><text x="328" y="206" text-anchor="middle">02 BULKHEAD</text><text x="462" y="218" text-anchor="middle">03 MARSH WALK</text><text x="740" y="218" text-anchor="middle">04 DOCK</text><text x="1060" y="118" text-anchor="middle">05 BOAT HOUSE</text></g></svg>'''
WALK=[("01","Deck","The back door","decks","porchdeck","Wood or composite decks that blend into the house, with railings, electrical, benches and stairs."),
      ("02","Bulkhead","The shoreline","bulkheads","bulkhead","Vinyl or wood bulkheads with deep-driven poles and a tieback rod on every pole to hold your yard against the water."),
      ("03","Marsh walk","Across the grass","docks-floating-docks","marshwalk","Walkways across the marsh, built with techniques that keep the impact on the marsh and its wildlife low."),
      ("04","Dock","Out over the water","docks-floating-docks","floatdock","Fixed and floating docks in wood, composite, concrete or aluminum, with gangways, ladders, lighting, water and power."),
      ("05","Boat house","Deep water","boat-houses-boat-lifts","boathouse","Boat houses with shingle or metal roofs and boat lifts fitted to your boat, single or multi-story.")]
def walk_block(pre):
    tabs=''.join(f'<button role="tab" id="wt{i}" aria-controls="wp{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-w="{i}"><span>{n}</span>{t}</button>' for i,(n,t,_,_,_,_) in enumerate(WALK))
    panels=''.join(f'<div class="w-panel" role="tabpanel" id="wp{i}" aria-labelledby="wt{i}"{"" if i==0 else " hidden"}><div class="w-ph">{img(ph,pre,sizes="(max-width:760px) 92vw, 40vw")}</div><div><p class="kick">Stretch {n} · {k}</p><h3>{t}</h3><p>{d}</p><a class="btn ghost" href="{pre}services/{s}/">See {t.lower()} work</a></div></div>' for i,(n,t,k,s,ph,d) in enumerate(WALK))
    return f'''<section class="sec walk" id="walk">{sec_h("The walk","What can we build between your back door and deep water?","Most waterfront lots need a few of these. Tap a stretch of the walk to see it.")}<div class="wrap"><div class="w-stage">{walk_svg()}</div><div class="w-tabs" role="tablist" aria-label="Stretches of the walk">{tabs}</div>{panels}</div></section>'''
def tide_gauge():
    rows=[(str(SINCE),"The year we started building in Jacksonville","yr"),(RATING,f"Google rating from {RCOUNT} reviews","st"),("1000","Pounds a typical float supports","lb"),("5","Days a week, 7 AM to 6 PM","dy")]
    out=''
    for v,l,c in rows:
        digs=''.join(f'<span class="od"><span style="--n:{d}">0123456789</span></span>' if d.isdigit() else f'<span class="odx">{d}</span>' for d in v)
        out+=f'<div class="tg"><div class="tg-staff" aria-hidden="true"></div><p class="tg-v"><span class="odo" aria-hidden="true">{digs}</span><span class="sr">{v}</span></p><p class="tg-l">{l}</p></div>'
    return f'<section class="sec tide">{sec_h("Tide board","The numbers we stand on")}<div class="wrap tg-row">{out}</div></section>'
def pt_tool():
    opts=[("Dry, above ground","Store-shelf lumber is .25 lb per cubic foot. Fine for dry use above ground, not for the water.",".25"),
          ("Ground contact or salt splash","Use a minimum of .40 PT lumber, which has 60% more CCA than .25 lumber.",".40"),
          ("Fresh water immersion","For fresh water immersion, such as freshwater bulkheads, use a minimum of .80 PT lumber.",".80"),
          ("Brackish water","For brackish water immersion, use 1.0 PT lumber.","1.0"),
          ("Salt water immersion","For saltwater immersion, use 2.5 PT lumber: 10 times the treatment of .25 boards.","2.5")]
    tabs=''.join(f'<button role="tab" aria-selected="{"true" if i==1 else "false"}" tabindex="{0 if i==1 else -1}" data-pt="{i}" data-v="{v}" data-d="{E(d)}">{t}</button>' for i,(t,d,v) in enumerate(opts))
    return f'''<section class="sec pt">{sec_h("Lumber tag","What treatment level does wood need near the water?","Not all treated wood is the same. Pick where the wood will live and we'll show the minimum treatment level from our own buyer's guide.")}
<div class="wrap pt-g"><div class="pt-tabs" role="tablist" aria-label="Where will the wood be?">{tabs}</div><div class="pt-tag" role="tabpanel" aria-live="polite"><span class="pt-hole" aria-hidden="true"></span><p class="kick">Minimum treatment</p><p class="pt-v"><b>.40</b><span>lb / cu ft</span></p><p class="pt-d">Use a minimum of .40 PT lumber, which has 60% more CCA than .25 lumber.</p></div></div></section>'''
def steps_block():
    st=[("Look at the site","We look at your project from every angle: water depth, shoreline, environmental conditions and what you need."),
        ("Design & drawings","We design the layout of your dock, deck or bulkhead and prepare the drawings."),
        ("Permits & paperwork","We prepare the paperwork for the proper authorities and work with the DEP to protect the ecosystem."),
        ("Build it right","Jetted poles, stainless screws, doubled stringers, quality materials. Commercial or residential."),
        ("Finish the job","When we start a job, we don't leave until we're finished.")]
    li=''.join(f'<li class="st" style="--i:{i}"><span class="st-n">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(st))
    return f'<section class="sec steps">{sec_h("Walking it out","How does a project go from idea to finished?","We can handle everything from beginning to end.")}<div class="wrap"><div class="st-rail" aria-hidden="true"><i></i></div><ol class="st-list">{li}</ol></div></section>'
home_body=f'''<section class="hero"><div class="h-sky" aria-hidden="true"></div><div class="h-sun" aria-hidden="true"></div><canvas class="grass hero-grass" aria-hidden="true"></canvas>
<div class="wrap h-g"><div class="h-c"><p class="kick">Family owned · Jacksonville Beach · since {SINCE}</p>
<h1><span class="sr">Docks, Decks &amp; More: dock, deck, bulkhead, boat house and boat lift construction in Jacksonville, FL</span><span class="h1v" aria-hidden="true"><span class="w">From the</span> <span class="w">back door</span> <span class="w it">to deep</span> <span class="w it">water.</span></span></h1>
<p class="answer speak">{LEGAL} is a family-owned marine construction company in Jacksonville Beach, building custom docks, floating docks, decks, boat houses, boat lifts and bulkheads across North Florida and South Georgia since {SINCE}.</p>
<div class="ctas"><a class="btn sun xl" href="tel:{TEL}">Call {PHONE}</a><a class="btn ghost xl" href="contact/#quote">Get a free quote</a></div>
<a class="trust" href="reviews/"><span class="tr-r">{RATING}</span>{stars()}<span>{RCOUNT} Google reviews</span><span class="live" data-live>Mon–Fri 7–6</span></a></div>
<div class="h-p">{frame(["longdock","floatdock","sunsetlift","multideck","marshwalk","bulkdeck"],"",label="Recent projects",big=True)}</div></div></section>
<div class="marq" aria-hidden="true"><div>{"".join(f"<span>{t}</span>" for t in ["Docks","Floating docks","Decks","Boat houses","Boat lifts","Bulkheads","Gangways","Railings","Composite","Vinyl","Retention walls","Repairs"]*2)}</div></div>
<section class="sec intro-sec"><div class="wrap two"><div>{sec_h("Since "+str(SINCE),"Who builds docks and decks in Jacksonville Beach?")}<p class="speak">Docks, Decks and More, Inc. is a family-owned business in Jacksonville Beach, FL. We've provided residential, commercial and marine construction across North Florida and South Georgia since {SINCE}, specializing in custom docks, bulkheads, boat lifts, retention walls and more.</p><p>We combine customer service, quality materials and careful marine construction technique on every dock, deck and bulkhead. We do commercial and residential projects, and we use only the highest-quality materials for each job.</p><div class="ctas"><a class="btn sun" href="about/">Our story</a><a class="btn ghost" href="services/">All services</a></div></div><div class="stack-ph">{img("stairs","",sizes="(max-width:760px) 92vw, 40vw",cls="tall")}{img("riverdock","",sizes="(max-width:760px) 60vw, 24vw",cls="small")}</div></div></section>
{walk_block("")}
{tide_gauge()}
<section class="sec svc">{sec_h("Four trades, one crew","Which services do we offer?")}<div class="wrap svc-grid">{"".join(f'<a class="svc-c" href="services/{s["slug"]}/"><div class="svc-ph">{img(s["ph"],"",sizes="(max-width:760px) 92vw, 25vw")}</div><p class="kick">{s["kick"]}</p><h3>{s["name"]}</h3><p>{s["lead"]}</p><span class="go">Explore →</span></a>' for s in SERVICES)}</div></section>
{steps_block()}
<section class="sec rv-sec">{sec_h("Notes from the end of the dock","What do customers say?",f"{RATING} stars on Google from {RCOUNT} reviews.")}<div class="wrap">{review_cards(REVIEWS[:3])}<div class="ctas c"><a class="btn ghost" href="reviews/">Read all reviews</a><a class="btn ghost" href="{GREVIEW}" rel="noopener">Leave a review</a></div></div></section>
{pt_tool()}
<section class="sec qsec"><div class="wrap">{quote_form("")}</div></section>
{cta("","Let's build your walk to the water.","Tell us about your waterfront. We answer questions and quote projects Monday through Friday, 7 AM to 6 PM.")}'''
HOME_FAQ=[("What does Docks, Decks & More build?","Docks and floating docks, decks, boat houses, boat lifts and bulkheads, plus retention walls, for residential and commercial clients."),
          ("Where are you located?",f"Our office is at {ADDR}. We serve Jacksonville and North Florida and South Georgia."),
          ("Do you handle permits?","Yes. We can prepare paperwork and drawings for the proper authorities and work with the DEP.")]
page("", "Docks, Decks & More | Jacksonville Dock & Deck Builder", f"Family-owned Jacksonville Beach builder of docks, floating docks, decks, boat houses, boat lifts and bulkheads since {SINCE}. Call {PHONE}.",
     home_body+f'<section class="sec"><div class="wrap">{sec_h("Quick answers","Common questions")}{faq_block(HOME_FAQ)}</div></section>',
     [ld_biz(""),faq_ld(HOME_FAQ),speak_ld("","Home")],home=True)
# ---------- SERVICES ----------
for s in SERVICES:
    pre="../../"
    others=[o for o in SERVICES if o is not s]
    gal=''.join(f'<div class="g-i">{img(k,pre,sizes="(max-width:760px) 46vw, 30vw")}</div>' for k in s["photos"])
    rv=[r for r in REVIEWS if r[3] in (s["short"].lower(),"all") or (s["slug"].startswith("docks") and r[3]=="docks")][:3]
    body=bc([("Services","services/"),(s["name"],f'services/{s["slug"]}/')],pre)+phero(pre,s["kick"],f'{s["name"]} in Jacksonville, FL',s["answer"],s["ph"])+f'''
<section class="sec"><div class="wrap two"><div>{sec_h("The work",f"What goes into our {s['short'].lower()} work?")}<p class="lede">{s["lead"]}</p>{"".join(f"<p>{p}</p>" for p in s["body"])}</div>
<aside class="spec"><p class="kick">Spec sheet</p><h3>Options & add-ons</h3><ul class="chips">{"".join(f"<li>{o}</li>" for o in s["opts"])}</ul><a class="btn sun" href="{pre}contact/#quote">Quote my {s["short"].lower()}</a></aside></div></section>
<section class="sec steps">{sec_h("Built right","How do we build it?")}<div class="wrap"><ol class="st-list">{"".join(f'<li class="st on" style="--i:{i}"><span class="st-n">{i+1:02d}</span><p>{t}</p></li>' for i,t in enumerate(s["steps"]))}</ol></div></section>
<section class="sec">{sec_h("Project photos",f"What does our {s['short'].lower()} work look like?")}<div class="wrap g-grid">{gal}</div></section>
<section class="sec">{sec_h("Questions",f"{s['name']} FAQ")}<div class="wrap">{faq_block(s["faq"])}</div></section>
<section class="sec rv-sec">{sec_h("Notes from the end of the dock","What do customers say?")}<div class="wrap">{review_cards(rv)}</div></section>
<section class="sec">{sec_h("Keep walking","Related services")}<div class="wrap rel">{"".join(f'<a class="rel-c" href="{pre}services/{o["slug"]}/"><span class="kick">{o["kick"]}</span><b>{o["name"]}</b></a>' for o in others)}</div></section>
{cta(pre,f"Ready to start your {s['short'].lower()} project?","Call for questions or a quote, Monday through Friday, 7 AM to 6 PM.")}'''
    t=f'{s["name"]} in Jacksonville, FL | Docks, Decks & More'
    if len(t)>62: t=f'{s["name"]} Jacksonville FL | Docks, Decks & More'
    if len(t)<46: t=f'{s["name"]} Construction in Jacksonville FL | DDM'
    d=s["lead"]; d=d if len(d)<=155 else d[:150].rsplit(' ',1)[0]+'.'
    if len(d)<115: d=d+f" Call {PHONE}."
    page(f'services/{s["slug"]}/',t,d,body,[ld_biz(pre),{"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["name"],"provider":{"@id":BASE+"#biz"},"areaServed":"Jacksonville, FL","description":s["answer"]},faq_ld(s["faq"]),crumbs_ld([("Home",""),("Services","services/"),(s["name"],f'services/{s["slug"]}/')]),speak_ld(f'services/{s["slug"]}/',s["name"])],cur="services/",ogimg=s["ph"])
pre="../"
SVC_FAQ=[("Do you do residential and commercial work?","Yes. We take on commercial and residential projects."),("Do you repair as well as build?","Yes. We build, rebuild and repair docks, decks, boat houses, boat lifts and bulkheads."),("Can you combine a dock and deck in one project?","Yes. Many of our projects run from the back deck down to the dock.")]
body=bc([("Services","services/")],pre)+phero(pre,"Four trades, one crew","Dock, deck &amp; marine construction services","We build and repair docks and floating docks, decks, boat houses and boat lifts, and bulkheads in Jacksonville and across North Florida and South Georgia. Every project can be handled from start to finish, including drawings and permitting.","marsh2")+f'''
<section class="sec svc">{sec_h("Pick a stretch","Which service do you need?","Each one has its own page with materials, how we build it, photos and answers.")}<div class="wrap svc-grid">{"".join(f'<a class="svc-c" href="{s["slug"]}/"><div class="svc-ph">{img(s["photos"][0],pre,sizes="(max-width:760px) 92vw, 25vw")}</div><p class="kick">{s["kick"]}</p><h3>{s["name"]}</h3><p>{s["lead"]}</p><span class="go">Explore →</span></a>' for s in SERVICES)}</div></section>
<section class="sec"><div class="wrap two"><div>{sec_h("Built for this coast","How do we approach marine construction?")}<p>Docks, Decks and More takes into consideration the environmental conditions in Northeast Florida along with each client's needs. We look at your project from every angle and work with the DEP to protect the ecosystem.</p><p>We use only the highest-quality materials. Dock boards go down with stainless steel screws, outside stringers are doubled, bulkhead poles are driven deep and tied back, and composite decking is chosen so it won't contaminate the environment around it.</p><p>When we start a job, we don't leave until we're finished, and we can take care of everything from beginning to end: the design, the drawings, the paperwork and the build.</p></div><div>{faq_block(SVC_FAQ)}</div></div></section>
{cta(pre,"Not sure which stretch you need?","Tell us about your property and we'll talk it through.")}'''
page("services/","Dock, Deck, Bulkhead & Boat Lift Services | Jacksonville","Docks, floating docks, decks, boat houses, boat lifts and bulkheads built and repaired in Jacksonville and North Florida by a family-owned crew since 2001.",body,[ld_biz(pre),faq_ld(SVC_FAQ),crumbs_ld([("Home",""),("Services","services/")]),speak_ld("services/","Services")],cur="services/",ogimg="marsh2")
