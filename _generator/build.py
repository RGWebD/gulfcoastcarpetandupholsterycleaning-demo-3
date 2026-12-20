
import json, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
REPO = "gulfcoastcarpetandupholsterycleaning-demo-3"
BASE = f"https://rgwebd.github.io/{REPO}/"
NAME = "Gulf Coast Carpet and Upholstery Cleaning"
PHONE = "(239) 482-6663"; TEL = "tel:+12394826663"
EMAIL = "gulfcoastcarpetcleaning@comcast.net"
CID = "https://www.google.com/maps?cid=17704487993703747143"
FB = "http://www.facebook.com/pages/Gulf-Coast-Carpet-and-Upholstery-Cleaning/122451767808587"
ADDR = "13300 S Cleveland Ave, Fort Myers, FL 33907"

MARK = '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M6 34c6-4 10 4 16 0s10 4 16 0 6 2 6 2" fill="none" stroke="#0a3d4d" stroke-width="3.2" stroke-linecap="round"/><path d="M8 26c6-4 10 4 16 0s10 4 16 0" fill="none" stroke="#0f6f86" stroke-width="3.2" stroke-linecap="round"/><circle cx="33" cy="13" r="5" fill="#fff" opacity=".9"/><circle cx="22" cy="9" r="3" fill="#fff" opacity=".75"/></svg>'

NAV = [("index.html","Home"),("services.html","Services"),("gallery.html","Gallery"),("contact.html","Contact")]

def wave(fill, flip=False):
    return f'<div class="wave{" flip" if flip else ""}" aria-hidden="true"><svg viewBox="0 0 2880 90" preserveAspectRatio="none"><path d="M0 50 C 240 90 480 10 720 50 S 1200 90 1440 50 S 1920 10 2160 50 S 2640 90 2880 50 L2880 90 L0 90Z" fill="{fill}"/></svg></div>'

def head(title, desc, page, hero_preload=None, intro=False):
    ld = {"@context":"https://schema.org","@type":"LocalBusiness","name":NAME,"telephone":"+1-239-482-6663","email":EMAIL,
          "url":BASE,"image":BASE+"img/hero.webp","priceRange":"$$",
          "address":{"@type":"PostalAddress","streetAddress":"13300 S Cleveland Ave","addressLocality":"Fort Myers","addressRegion":"FL","postalCode":"33907","addressCountry":"US"},
          "geo":{"@type":"GeoCoordinates","latitude":26.548929,"longitude":-81.8751273},
          "areaServed":["Fort Myers, FL","Lee County, FL","Collier County, FL"],
          "hasMap":CID,"sameAs":[FB, CID],
          "founder":[{"@type":"Person","name":"Chris Hildenbrand"},{"@type":"Person","name":"Kelly Hildenbrand"}]}
    pre = f'<link rel="preload" as="image" href="{hero_preload}">' if hero_preload else ""
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{BASE}img/hero.webp">
<link rel="canonical" href="{BASE}{"" if page=="index.html" else page}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
{pre}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,600;1,9..144,500;1,9..144,600&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
<script type="application/ld+json">{json.dumps(ld)}<\/script>
</head>
<body>
'''

def nav(page):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==page else ""}>{t}</a>' for h,t in NAV)
    return f'''<header class="nav"><div class="wrap">
<a class="brand" href="index.html"><span class="mark">{MARK}</span><span><b>Gulf Coast</b><small>Carpet &amp; Upholstery Cleaning</small></span></a>
<nav class="links" aria-label="Main">{links}<a class="call" href="{TEL}">Call {PHONE}</a></nav>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
</div></header>
'''

INTRO = f'''<div class="intro" id="intro" aria-hidden="true"><div class="foam"></div><div class="wand"></div><div class="in-c"><div class="mk">{MARK}</div><b>Gulf Coast Carpet</b><small>&amp; Upholstery Cleaning &middot; Fort Myers</small></div><button class="skip" type="button">Skip</button></div>
'''

def footer():
    return f'''<footer class="foot">{wave("#041d26")}<div class="wrap"><div class="cols">
<div><a class="brand" href="index.html"><span class="mark">{MARK}</span><span><b>{NAME}</b><small>Family owned &middot; Fort Myers, FL</small></span></a>
<p style="margin-top:18px">Truck-mounted hot water extraction for carpet, upholstery, tile and grout across Fort Myers, Lee County and Collier County.</p></div>
<div><h3>Explore</h3><ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)}</ul></div>
<div><h3>Contact</h3><ul><li><a href="{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{CID}" target="_blank" rel="noopener">{ADDR}</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li></ul></div>
</div><div class="cp"><span>&copy; 2026 {NAME}</span><span>Residential &amp; Commercial &middot; Carpet Cleaning since 2004</span></div></div></footer>
<div class="callbar"><a class="c1" href="{TEL}">Call {PHONE}</a><a class="c2" href="contact.html">Request service</a></div>
<div class="pill">Design preview by RGWebD <button aria-label="Dismiss">&times;</button></div>
<script src="assets/site.js"><\/script>
</body></html>'''

def img(k, alt, cls=""):
    return f'<img src="img/{k}.webp" srcset="img/{k}-600.webp 600w, img/{k}.webp 1200w" sizes="(max-width:760px) 92vw, 560px" alt="{alt}" loading="lazy" decoding="async" width="1200" height="900"{cls}>'

def ba_block():
    return '''<div class="ba-box rv d1">
<div class="ba" role="group" aria-label="Before and after: outdoor cushions">
<img src="img/ba-before.webp" alt="Outdoor cushions with mildew and dirt before cleaning" width="1000" height="750" loading="lazy">
<img class="after" src="img/ba-after.webp" alt="The same outdoor cushions cleaned" width="1000" height="750" loading="lazy">
<span class="lbl b">Before</span><span class="lbl a">After</span>
<div class="handle"><div class="knob"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l-5 6 5 6M15 6l5 6-5 6" fill="none" stroke="#1b2a12" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>
<input type="range" min="0" max="100" value="50" aria-label="Drag to reveal the after photo">
</div>
<div class="ba-ctl"><button type="button" data-ba="100">Show before</button><button type="button" data-ba="50">Split</button><button type="button" data-ba="0">Show after</button></div>
</div>'''

def ticket():
    svcs = ["Carpet cleaning","Upholstery cleaning","Tile &amp; grout","Grout sealing","Area rugs","Mattress cleaning","Pet odor &amp; stains","Fabric protection","Home watch"]
    btns = "".join(f'<button type="button" aria-pressed="false">{s}</button>' for s in svcs)
    return f'''<div class="panel rv d1">
<h3>Build your service request</h3>
<p style="opacity:.8">Tap what you need, add a note, then call us or copy the request to bring with you.</p>
<div class="svc-pick">{btns}</div>
<label for="t-name">Your name</label><input type="text" id="t-name" autocomplete="name">
<label for="t-note">Anything we should know?</label><textarea id="t-note" placeholder="Rooms, pets, stains, timing..."></textarea>
<div class="ticket" id="ticket" aria-live="polite"></div>
<div style="display:flex;gap:12px;flex-wrap:wrap;margin-top:16px"><a class="btn btn-sun" href="{TEL}">Call {PHONE}</a><button class="btn btn-line" type="button" id="t-copy">Copy request</button></div>
<p class="note">Preview form: nothing is sent from this page.</p>
</div>'''

def index():
    h = head(f"{NAME} | Fort Myers, FL", "Family-owned carpet, upholstery, tile and grout cleaning in Fort Myers, Lee and Collier Counties since 2004. Truck-mounted hot water extraction.", "index.html", "img/wand.webp", True)
    h += INTRO + nav("index.html")
    h += f'''<section class="hero">
<div class="hero-bg"><img src="img/kitchen.webp" alt="" aria-hidden="true" width="1200" height="900" fetchpriority="low" style="filter:blur(6px) brightness(.8)"></div>
<div class="bubbles" aria-hidden="true"></div>
<div class="wrap">
<div>
<span class="eyebrow">Family owned in Fort Myers &middot; Since 2004</span>
<h1>Carpets that look <em>brand new</em> again.</h1>
<p class="lede">Chris &amp; Kelly Hildenbrand's family crew cleans carpet, upholstery, tile and grout with truck-mounted hot water extraction across Fort Myers, Lee County and Collier County.</p>
<div class="hero-cta"><a class="btn btn-sun" href="{TEL}">Call {PHONE}</a><a class="btn btn-ghost" href="services.html">See our services</a></div>
<div class="chips"><span class="chip"><span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span> 4.8 on Google</span><span class="chip">Licensed &amp; insured</span><span class="chip">24-hour scheduling</span></div>
</div>
<div class="hero-card"><img src="img/wand.webp" srcset="img/wand-600.webp 640w, img/wand.webp 1200w" sizes="(max-width:980px) 90vw, 480px" alt="Carpet cleaning wand leaving a clean stripe in beige carpet" width="1200" height="900" fetchpriority="high"><span class="tag">Truck-mounted steam extraction</span></div>
</div>
{wave("#0a3d4d")}
</section>

<section class="sec sec-deep" style="background:#0a3d4d"><div class="wrap"><div class="stats">
<div class="stat rv"><b data-count="2004">2004</b><span>Carpet cleaning since</span></div>
<div class="stat rv d1"><b data-count="4.8">4.8</b><span>Google rating</span></div>
<div class="stat rv d2"><b data-count="2">2</b><span>Counties served: Lee &amp; Collier</span></div>
<div class="stat rv d3"><b data-count="24" data-suffix="/7">24/7</b><span>Appointment scheduling</span></div>
</div></div></section>

<section class="sec sec-sand"><div class="wrap">
<div class="head rv"><span class="eyebrow">What we clean</span><h2>Every soft surface and hard floor in your home.</h2></div>
<div class="cards">
<a class="card rv" href="services.html#carpet"><div class="im carpet-art" aria-hidden="true"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice"><defs><linearGradient id="cg" x1="0" x2="1"><stop offset="0" stop-color="#0a3d4d"/><stop offset=".55" stop-color="#0f6f86"/><stop offset=".56" stop-color="#f6c445"/><stop offset="1" stop-color="#ffd970"/></linearGradient><pattern id="fib" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><rect width="8" height="8" fill="none"/><path d="M0 0v8" stroke="rgba(255,255,255,.18)" stroke-width="2"/></pattern></defs><rect width="400" height="300" fill="url(#cg)"/><rect width="400" height="300" fill="url(#fib)"/><g transform="translate(200 150) rotate(-32)"><rect x="-9" y="-150" width="18" height="170" rx="8" fill="#cfd8dc"/><rect x="-9" y="-150" width="7" height="170" rx="4" fill="#eceff1"/><path d="M-9 20h18v22h-9z" fill="#90a4ae"/><rect x="-62" y="40" width="124" height="26" rx="7" fill="#f6c445" stroke="#1b2a12" stroke-width="3"/><rect x="-54" y="66" width="108" height="8" rx="3" fill="#1b2a12" opacity=".55"/></g><path d="M20 250c40-22 70 22 110 0s70 22 110 0 70 22 110 0" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="5" stroke-linecap="round"/></svg></div><div class="bd"><span class="num">01</span><h3>Carpet &amp; Area Rugs</h3><p>Hot water extraction that leaves carpet barely damp, with free deodorizer.</p></div></a>
<a class="card rv d1" href="services.html#upholstery"><div class="im fabric-art" aria-hidden="true"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice"><defs><pattern id="fab" width="40" height="40" patternUnits="userSpaceOnUse"><rect width="40" height="40" fill="#efe2cb"/><circle cx="20" cy="20" r="9" fill="none" stroke="#0f6f86" stroke-width="2.5"/><circle cx="20" cy="20" r="3" fill="#f6c445"/><path d="M0 20h11M29 20h11M20 0v11M20 29v11" stroke="#3fc1c9" stroke-width="2"/></pattern></defs><rect width="400" height="300" fill="url(#fab)"/><path d="M70 210v-70a30 30 0 0130-30h200a30 30 0 0130 30v70" fill="#0a3d4d" opacity=".92"/><rect x="50" y="150" width="40" height="80" rx="16" fill="#0a3d4d"/><rect x="310" y="150" width="40" height="80" rx="16" fill="#0a3d4d"/><rect x="80" y="190" width="240" height="40" rx="12" fill="#0f6f86"/><path d="M120 150v40M200 150v40M280 150v40" stroke="#3fc1c9" stroke-width="3" opacity=".7"/><g fill="#fff" opacity=".9"><circle cx="300" cy="80" r="12"/><circle cx="330" cy="60" r="7"/><circle cx="282" cy="52" r="5"/></g></svg></div><div class="bd"><span class="num">02</span><h3>Upholstery &amp; Cushions</h3><p>Sofas, chairs and outdoor cushions cleaned front, back, sides and both cushion faces.</p></div></a>
<a class="card rv d2" href="services.html#tile"><div class="im"><img src="img/rotary-600.webp" alt="Rotary tile cleaner working on patterned tile" loading="lazy" width="600" height="450"></div><div class="bd"><span class="num">03</span><h3>Tile, Grout &amp; Sealing</h3><p>Ceramic, porcelain, natural stone and marble cleaned, then grout sealed.</p></div></a>
</div></div></section>

<section class="sec sec-deep"><div class="wrap ba-wrap">
<div class="rv"><span class="eyebrow">Drag the sun</span><h2>See the difference a deep clean makes.</h2>
<p style="opacity:.88">Florida sun and humidity leave outdoor cushions dull with dirt and mildew. Slide across this set of outdoor cushions to see them before and after cleaning.</p>
<a class="btn btn-sun" href="gallery.html">View the gallery</a></div>
{ba_block()}
</div></section>

<section class="sec sec-sand2"><div class="wrap split">
<div class="ph rv">{img("vans","Gulf Coast truck-mounted cleaning vans with hoses running to a condo building")}</div>
<div class="rv d1"><span class="eyebrow">Family owned &amp; operated</span><h2>When you call, you get the owner or family.</h2>
<p>We are family owned and operated. When you call us, you get the owner or a family member, not an employee hired a week ago. Most of our business comes through referrals, so your satisfaction is our top priority.</p>
<ul class="checks"><li>Truck-mounted units that pull the dirt out, leaving carpet barely damp</li><li>Environmentally friendly products, safe for children and pets</li><li>Residential and commercial customers welcome</li></ul>
<a class="btn btn-deep" href="contact.html">Plan your cleaning</a></div>
</div></section>

<section class="sec sec-gulf"><div class="wrap quote rv"><span class="qmark">&ldquo;</span>
<blockquote>Chris is friendly, courteous and knows his work. Our carpets always look brand new when he's finished. We've had him clean our tile and seal the grout. We couldn't believe the difference.</blockquote>
<cite>Repeat customer &middot; Cape Coral</cite>
<div style="margin-top:26px"><span class="chip"><span class="stars">&#9733;&#9733;&#9733;&#9733;&#9733;</span> Rated 4.8 on Google</span></div>
</div></section>

<section class="band"><img src="img/living.webp" alt="Open living area with polished tile floors" loading="lazy" width="1200" height="900"><div class="wrap rv"><span class="eyebrow">Ready when you are</span><h2>Call anytime, day or night, to schedule.</h2><p>We offer 24-hour appointment scheduling for carpet, upholstery and tile and grout cleaning.</p><div class="hero-cta"><a class="btn btn-sun" href="{TEL}">Call {PHONE}</a><a class="btn btn-ghost" href="contact.html">Contact us</a></div></div></section>
'''
    return h + footer()

def phero(k, alt, eyebrow, title, text, fill):
    ph_bg = ('<div class="hero-bg"><img src="img/'+k+'.webp" alt="'+alt+'" width="1200" height="900" fetchpriority="high"></div>') if k else '<div class="hero-bg grad"></div>'
    return f'''<section class="phero">{ph_bg}<div class="bubbles" aria-hidden="true"></div>
<div class="wrap"><span class="eyebrow">{eyebrow}</span><h1>{title}</h1><p>{text}</p></div>{wave(fill)}</section>'''

def services():
    h = head(f"Services | {NAME}", "Carpet, upholstery, mattress, area rug, tile and grout cleaning, grout sealing, fabric protection, stain and pet odor removal, and home watch in Fort Myers.", "services.html", "img/rotary.webp")
    h += nav("services.html")
    h += phero("rotary", "Rotary tile cleaner working along a patterned tile border", "Our services", "Cleaned right, down to the fiber.", "Hot water extraction for carpet and upholstery, deep cleaning for tile and grout, and care for your home while you're away.", "var(--sand)")
    bands = [
      ("carpet","sec-sand",False,"wand","Carpet cleaning wand on carpet showing a clean stripe","Carpet &amp; Area Rugs","Our hot water extraction cleaning method is the most effective way to completely and safely clean your carpets and remove stains. It is safe on all types of carpet, including wool and nylon blends, and with our truck-mounted machines your carpet is left barely damp.",["Free deodorizer with every cleaning","Area and throw rugs","Carpet repair &amp; stretching","Wax &amp; gum removal"]),
      ("upholstery","sec-foam",True,"cushions-clean","Cleaned floral outdoor cushions on a patio","Upholstery &amp; Fabric Cleaning","We pre-spray the entire piece and let it penetrate, focusing on marks and stains. We clean the whole seat, front, back and sides, paying particular attention to head rests, arm rests and where feet knock at the bottom. If the cushions turn over, we clean both sides, and we deodorize all upholstery.",["Sofas, sectionals and chairs","Outdoor cushions","Both sides of reversible cushions","Deodorized when we're done"]),
      ("tile","sec-sand2",False,"tile-clean","Clean light tile floor with fresh grout lines","Tile, Grout &amp; Sealing","Even beautiful, expensive tile can look dingy over time as grit and grime build up in the grout lines. We clean ceramic, porcelain, natural stone and marble. After cleaning, we recommend sealing your grout with a high quality sealer that acts as a barrier against dirt, grime and staining.",["Ceramic, porcelain, stone &amp; marble","Grout cleaning","Professional grout sealing"]),
      ("mattress","sec-deep",True,"living","Bright open living area with polished floors","Mattresses, Stains &amp; Pet Odors","Mattresses collect dust, sweat and grime, so we clean and sanitize them, and you can get carpet and mattress cleaning done at once. We can also remove seemingly permanent stains and offensive pet odors with a complete line of pet-odor elimination steps.",["Mattress cleaning &amp; sanitizing","Stain removal","Pet odor &amp; spot removal","Deodorizing"]),
      ("protect","sec-sand",False,"cushions-dirty","Outdoor cushions with mildew before cleaning","Fabric Protection","Scotch Guard protection on carpets and upholstery keeps them looking cleaner, fresher and brighter, longer. It helps protect against oil and water stains, helps fibers resist soiling, and lets spills blot up before they become stains.",["Resists soiling","Easier spill cleanup","Stays cleaned longer"]),
      ("homewatch","sec-sand2",True,"vans","Gulf Coast service vans outside a condo building","Home Watch Service","Away for the season? Our Home Watch service guards your vacant home and helps prevent damage and theft. We regularly check for water leaks, vandalism, power outages, and air conditioning and appliance failures, so you return to find your home the same as when you left.",["Water leak monitoring","Vandalism monitoring","Power outage monitoring","A/C &amp; appliance monitoring"]),
    ]
    for i,(id_,bg,rev,k,alt,t,p,lst) in enumerate(bands):
        dark = " dark" if bg=="sec-deep" else ""
        h += f'''<section class="sec {bg}{dark}" id="{id_}"><div class="wrap split{" rev" if rev else ""}">
<div class="ph rv">{img(k,alt)}</div>
<div class="rv d1"><span class="eyebrow">0{i+1}</span><h2>{t}</h2><p>{p}</p><ul class="checks">{"".join(f"<li>{x}</li>" for x in lst)}</ul></div>
</div></section>'''
    h += f'''<section class="sec sec-gulf"><div class="wrap">
<div class="head center rv"><span class="eyebrow">How it works</span><h2>Our cleaning process</h2></div>
<div class="steps">
<div class="step rv"><h3>Inspect</h3><p>On arrival we inspect your carpets or upholstery for stains or marks you're concerned about.</p></div>
<div class="step rv d1"><h3>Pre-spray &amp; spot</h3><p>We pre-spray and work the spots, and share advice on future care and protection.</p></div>
<div class="step rv d2"><h3>Extract</h3><p>A simultaneous vacuum and steam extraction with truck-mounted equipment.</p></div>
<div class="step rv d3"><h3>Deodorize</h3><p>Free deodorizer comes with every cleaning, and carpet is left barely damp.</p></div>
</div></div></section>

<section class="sec sec-foam"><div class="wrap" style="display:grid;grid-template-columns:1fr 1.3fr;gap:50px" id="faqwrap">
<div class="rv"><span class="eyebrow">Good to know</span><h2>Questions, answered.</h2><p style="color:var(--muted)">Still wondering about something? Call us any time, day or night, to schedule.</p><a class="btn btn-deep" href="{TEL}">Call {PHONE}</a></div>
<div class="faq rv d1">
<details open><summary>Is hot water extraction safe for wool carpet?</summary><p>Yes. Our hot water extraction method is completely safe on all types of carpet, including wool and nylon blends.</p></details>
<details><summary>Will my carpet be left wet?</summary><p>With our powerful truck-mounted machines, your carpet is left barely damp.</p></details>
<details><summary>Are your cleaning products safe for kids and pets?</summary><p>The chemicals we use are environmentally friendly and safe for your children and pets.</p></details>
<details><summary>Do you clean both sides of cushions?</summary><p>Yes. If the cushions turn over, we clean both sides for you.</p></details>
<details><summary>Should grout be sealed after cleaning?</summary><p>We recommend sealing grout after cleaning. A professional quality sealer acts as a barrier against dirt, grime and possible staining.</p></details>
<details><summary>What areas do you serve?</summary><p>Fort Myers and surrounding areas across Lee and Collier Counties, for residential and commercial customers.</p></details>
</div></div></section>

<section class="band"><img src="img/kitchen.webp" alt="Clean tile kitchen floor" loading="lazy" width="1200" height="900"><div class="wrap rv"><h2>Let us take care of those problem areas.</h2><p>Don't keep scrubbing tough stains; you could permanently damage the carpet fibers.</p><a class="btn btn-sun" href="{TEL}">Call {PHONE}</a></div></section>
'''
    h = h.replace('id="faqwrap"', 'id="faqwrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:50px"')
    return h + footer()

GAL = [("wand","Carpet cleaning wand leaving a clean stripe"),("cushions-dirty","Outdoor cushions with mildew before cleaning"),("cushions-clean","Cleaned outdoor cushions"),("rotary","Rotary tile cleaner on patterned tile"),("kitchen","Clean tile kitchen floor"),("vans","Truck-mounted cleaning vans at a condo building"),("living","Open living area with polished tile"),("tile-clean","Clean tile floor with fresh grout")]

def gallery():
    h = head(f"Gallery | {NAME}", "Photos of carpet, upholstery, tile and grout cleaning work by Gulf Coast Carpet and Upholstery Cleaning in Fort Myers.", "gallery.html", "img/cushions-clean.webp")
    h += nav("gallery.html")
    h += phero(None, "", "Gallery", "Real work, real results.", "Carpet, cushions, tile and grout from our jobs around Fort Myers.", "var(--sand)")
    items = "".join(f'<button type="button" data-full="img/{k}.webp" class="rv"><img src="img/{k}-600.webp" alt="{a}" loading="lazy" width="600" height="450"></button>' for k,a in GAL)
    h += f'''<section class="sec sec-sand"><div class="wrap"><div class="gal">{items}</div></div></section>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">&times;</button><button class="pv" aria-label="Previous">&#8249;</button><img src="" alt=""><button class="nx" aria-label="Next">&#8250;</button></div>
<section class="sec sec-sun"><div class="wrap" style="text-align:center"><h2 class="rv">Want your home to look like this?</h2><a class="btn btn-deep rv" href="{TEL}">Call {PHONE}</a></div></section>
'''
    return h + footer()

IC_PHONE = '<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z" fill="none" stroke="#1b2a12" stroke-width="2" stroke-linejoin="round"/></svg>'
IC_PIN = '<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z" fill="none" stroke="#1b2a12" stroke-width="2"/><circle cx="12" cy="10" r="2.5" fill="none" stroke="#1b2a12" stroke-width="2"/></svg>'
IC_MAIL = '<svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="#1b2a12" stroke-width="2"/><path d="M3 7l9 6 9-6" fill="none" stroke="#1b2a12" stroke-width="2"/></svg>'
IC_CLOCK = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="#1b2a12" stroke-width="2"/><path d="M12 7v5l3 2" fill="none" stroke="#1b2a12" stroke-width="2" stroke-linecap="round"/></svg>'

def contact():
    h = head(f"Contact | {NAME}", f"Call {PHONE} to schedule carpet, upholstery, tile and grout cleaning in Fort Myers. 24-hour appointment scheduling.", "contact.html", "img/vans.webp")
    h += nav("contact.html")
    h += phero("vans", "Gulf Coast cleaning vans with hoses at a condo building", "Contact", "Let's get it cleaned.", "Call or email and we'll respond promptly. Scheduling is available 24 hours a day.", "var(--sand)")
    h += f'''<section class="sec sec-sand"><div class="wrap ct">
<div class="panel rv"><h3>Reach us</h3><div class="info">
<div class="row"><span class="ic">{IC_PHONE}</span><div><b>Phone</b><a href="{TEL}">{PHONE}</a></div></div>
<div class="row"><span class="ic">{IC_MAIL}</span><div><b>Email</b><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:Kelly@GulfCoastCarpetCleaning.net">Kelly@GulfCoastCarpetCleaning.net</a></div></div>
<div class="row"><span class="ic">{IC_PIN}</span><div><b>Office</b><a href="{CID}" target="_blank" rel="noopener">13300-56 S Cleveland Ave #218<br>Fort Myers, FL 33907</a></div></div>
<div class="row"><span class="ic">{IC_CLOCK}</span><div><b>Scheduling</b>Call anytime, day or night, to schedule an appointment time convenient for you.</div></div>
<div class="row"><span class="ic">{IC_PIN}</span><div><b>Service area</b>Fort Myers, Lee County and Collier County &middot; Residential &amp; Commercial</div></div>
</div></div>
{ticket()}
</div></section>
<section class="sec sec-deep" style="padding-top:90px"><div class="wrap" style="display:grid;grid-template-columns:1fr 1.2fr;gap:40px;align-items:center" id="mapwrap">
<div class="rv"><span class="eyebrow">Find us</span><h2>Fort Myers, Florida</h2><p style="opacity:.88">13300 S Cleveland Ave, Fort Myers, FL 33907, in Cypress Trace.</p><a class="btn btn-sun" href="{CID}" target="_blank" rel="noopener">Open in Google Maps</a></div>
<div class="map rv d1"><iframe title="Map showing Gulf Coast Carpet and Upholstery Cleaning in Fort Myers" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q=26.548929,-81.8751273&z=15&output=embed"></iframe></div>
</div></section>
<section class="sec sec-sand2"><div class="wrap split rev"><div class="ph rv">{img("living","Open living area with polished tile floors")}</div>
<div class="rv d1"><span class="eyebrow">Why neighbors call us</span><h2>Most of our business comes through referrals.</h2><p>We want you to be a repeat customer, and we will assist you with any question about your flooring needs.</p><ul class="checks"><li>Family owned and operated</li><li>Fully licensed and insured</li><li>Free deodorizer with every cleaning</li></ul></div></div></section>
'''
    h = h.replace('id="mapwrap"', 'id="mapwrap" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:40px;align-items:center"')
    return h + footer()

def nf():
    h = head(f"Page not found | {NAME}", "Page not found.", "404.html")
    h = h.replace('href="assets/', f'href="/{REPO}/assets/').replace('src="assets/', f'src="/{REPO}/assets/').replace('href="img/', f'href="/{REPO}/img/')
    links = "".join(f'<a href="/{REPO}/{hh}">{t}</a>' for hh,t in NAV)
    h += f'''<header class="nav solid"><div class="wrap">
<a class="brand" href="/{REPO}/index.html"><span class="mark">{MARK}</span><span><b>Gulf Coast</b><small>Carpet &amp; Upholstery Cleaning</small></span></a>
<nav class="links" aria-label="Main">{links}<a class="call" href="{TEL}">Call {PHONE}</a></nav>
<button class="burger" aria-label="Menu" aria-expanded="false"><span></span></button>
</div></header>
<section class="nf"><div class="bubbles" aria-hidden="true"></div><div class="wrap" style="position:relative;z-index:2">
<span class="eyebrow" style="color:var(--sun)">404</span><h1>This spot's already clean.</h1><p style="opacity:.88">The page you're looking for isn't here.</p>
<div class="hero-cta" style="justify-content:center"><a class="btn btn-sun" href="/{REPO}/index.html">Back to home</a><a class="btn btn-ghost" href="{TEL}">Call {PHONE}</a></div></div></section>
'''
    f = footer().replace('href="index.html"', f'href="/{REPO}/index.html"').replace('src="assets/', f'src="/{REPO}/assets/')
    for hh,_ in NAV: f = f.replace(f'href="{hh}"', f'href="/{REPO}/{hh}"')
    return h + f

os.makedirs(OUT, exist_ok=True)
pages = {"index.html":index(),"services.html":services(),"gallery.html":gallery(),"contact.html":contact(),"404.html":nf()}
for k,v in pages.items(): open(os.path.join(OUT,k),"w").write(v)
open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(OUT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{'' if p=='index.html' else p}</loc></url>\n" for p in ["index.html","services.html","gallery.html","contact.html"]) + "</urlset>\n")
open(os.path.join(OUT,"llms.txt"),"w").write(f"""# {NAME}

Family-owned carpet, upholstery, tile and grout cleaning company in Fort Myers, Florida, owned by Chris and Kelly Hildenbrand. Carpet cleaning since 2004. Serves Fort Myers, Lee County and Collier County, residential and commercial.

## Contact
- Phone: {PHONE}
- Email: {EMAIL}
- Address: 13300-56 S Cleveland Ave #218, Fort Myers, FL 33907
- Scheduling: 24-hour appointment scheduling
- Google: {CID}

## Services
- Carpet and area rug cleaning (hot water extraction, truck-mounted)
- Carpet repair and stretching
- Upholstery and fabric cleaning
- Mattress cleaning
- Carpet and upholstery protectant (Scotch Guard)
- Stain, pet odor and spot removal; wax and gum removal; deodorizing
- Tile and grout cleaning (ceramic, porcelain, natural stone, marble) and grout sealing
- Home watch service for vacant homes

## Pages
- {BASE}
- {BASE}services.html
- {BASE}gallery.html
- {BASE}contact.html
""")
open(os.path.join(OUT,"assets","favicon.svg"),"w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><circle cx="24" cy="24" r="23" fill="#f6c445"/>' + MARK.replace(' aria-hidden="true"','') + '</svg>')
open(os.path.join(OUT,".nojekyll"),"w").write("")
print("built", list(pages))
