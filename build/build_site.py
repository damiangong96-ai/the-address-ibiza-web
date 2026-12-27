import json, html, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import props as B            # properties edited from the panel (content/properties)
E=html.escape
PROPS=B.load(); P={p['slug']:p for p in PROPS}
ROOT=os.path.join(B.REPO,'v2')
PHONE=B.PHONE; TEL=B.TEL; MAIL=B.MAIL
NUM=['No','One','Two','Three','Four','Five','Six','Seven','Eight','Nine','Ten','Eleven','Twelve']
def word(n): return NUM[n] if n<len(NUM) else str(n)
def hero(p): return '../'+p['hero_src']
def im(slug,n): return f'../img/{slug}/{slug}-{n:02d}.jpg'
ROMAN=['I','II','III','IV','V']

FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,400;6..96,500&family=Jost:wght@300;400&display=swap" rel="stylesheet">'

def head(title,desc,search):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(search)}">
<meta name="description" content="{E(desc)}">
{FONTS}
<link rel="icon" href="../brand/favicon.png">
<link rel="stylesheet" href="site.css">
</head>
<body>'''

def chrome(home=True):
    h='' if home else 'index.html'
    return f'''
<header class="hdr">
  <button class="mbtn" aria-expanded="false" aria-controls="menu"><i><b></b><b></b></i><span>Menu</span></button>
  <a class="logo" href="index.html" aria-label="The Address Ibiza, home"><span class="lg"></span></a>
  <a class="enq" href="#enquire">Enquire</a>
</header>
<div class="menu" id="menu">
  <nav aria-label="Main">
    <span class="lbl" style="color:var(--cream-3);margin-bottom:24px">Explore</span>
    <a href="index.html#top"><small>01</small>Home</a>
    <a href="{h}#properties"><small>02</small>Properties</a>
    <a href="{h}#services"><small>03</small>Services</a>
    <a href="{h}#developers"><small>04</small>Developers</a>
    <a href="{h}#concierge"><small>05</small>Concierge</a>
    <a href="{h}#about"><small>06</small>About us</a>
    <a href="#enquire"><small>07</small>Enquire</a>
  </nav>
  <aside>
    <div><p class="lbl">Visit</p><span>Ibiza &amp; Madrid</span><br><span>By appointment only</span></div>
    <div><p class="lbl">Write</p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{MAIL}">{MAIL}</a></div>
    <div class="soc"><a href="https://www.instagram.com/mafe_theaddressibiza/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor" stroke="none"/></svg></a><a href="https://www.facebook.com/theaddressibiza/" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4V10.4H7.8v3h2.6V21h3.1Z"/></svg></a></div>
  </aside>
</div>'''

def footer(selected=None):
    opts=['Not decided yet','Buying a property','Selling a property','Renting a property','Investment and off-market','Private Office']+[p['name']+' · '+p['zone'] for p in PROPS]
    o=''.join(f'<option{" selected" if x==selected else ""}>{E(x)}</option>' for x in opts)
    return f'''
<section class="news" id="subscribe">
  <div class="rv">
    <h2>Off-market, first.<br>Always in confidence.</h2>
    <p>Hear about off-market properties before anyone else, or talk to us privately about buying or selling.</p>
    <form class="nf" novalidate>
      <label class="sr" for="n-email">Email address</label>
      <input id="n-email" name="email" type="email" autocomplete="email" placeholder="Your email address">
      <button type="submit">Subscribe</button>
      <label class="ok"><input type="checkbox" id="n-ok"> I agree to the privacy policy and to The Address Ibiza contacting me about my enquiry.</label>
      <p class="nmsg" role="status"></p>
    </form>
  </div>
</section>
<footer class="ftr" id="enquire">
  <div class="top">
    <div>
      <h2 class="caps rv"><span class="scr">Begin a</span>conversation</h2>
      <form class="f rv" novalidate>
        <div class="fl"><label for="f-name">Name</label><input id="f-name" name="name" autocomplete="name"></div>
        <div class="fl"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email"></div>
        <div class="fl"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="fl"><label for="f-int">Interested in</label><select id="f-int" name="interest">{o}</select></div>
        <div class="fl full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" placeholder="Area, type of property, budget, timing"></textarea></div>
        <div class="end"><label class="ok"><input type="checkbox" id="f-ok"> I agree to be contacted as set out in the privacy policy.</label><button class="btn" type="submit">Request an introduction</button></div>
        <p class="msg" role="status"></p>
      </form>
    </div>
    <div class="cols rv">
      <div class="ex"><p class="lbl">Explore</p><a href="index.html#top"><small>01</small>Home</a><a href="index.html#properties"><small>02</small>Properties</a><a href="index.html#services"><small>03</small>Services</a><a href="index.html#developers"><small>04</small>Developers</a><a href="index.html#concierge"><small>05</small>Concierge</a><a href="index.html#about"><small>06</small>About us</a><a href="#enquire"><small>07</small>Enquire</a></div>
      <div><p class="lbl">Visit</p><span>Ibiza · Madrid</span><span>By appointment only</span></div>
      <div><p class="lbl">Write</p><a href="tel:{TEL}">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="https://wa.me/{TEL[1:]}" target="_blank" rel="noopener">WhatsApp</a><div class="soc"><a href="https://www.instagram.com/mafe_theaddressibiza/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.3" cy="6.7" r=".9" fill="currentColor" stroke="none"/></svg></a><a href="https://www.facebook.com/theaddressibiza/" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.6h2.6l.4-3h-3V8.5c0-.9.3-1.5 1.5-1.5h1.6V4.3c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4V10.4H7.8v3h2.6V21h3.1Z"/></svg></a></div><span style="margin-top:14px">María Fernanda Forero</span><span style="font-size:13px;color:var(--cream-3)">Private Real Estate &amp; Investment Advisor</span></div>
    </div>
  </div>
  <div class="sigrow" aria-hidden="true"><span class="lg"></span></div>
  <div class="legal"><span>© 2026 The Address Ibiza. All rights reserved. Prices subject to change; taxes and purchase costs not included.</span><span>Designed by Neris Studio</span><a href="#top">Back to top ↑</a></div>
</footer>
<a class="wa" href="https://wa.me/{TEL[1:]}" target="_blank" rel="noopener" aria-label="Message us on WhatsApp">{B.WA_SVG}</a>'''

def home():
    hero_props=[p['slug'] for p in PROPS if p['hero_src']][:4]
    hc_imgs=''.join(f'<img src="{hero(P[s])}" alt="">' for s in hero_props)
    hc_names=''.join(f'<span>{E(P[s]["name"])}</span>' for s in hero_props)
    o=head('The Address Ibiza · Luxury Real Estate & Private Advisory in Ibiza',
           'Independent luxury real estate advisory in Ibiza and Madrid. Villas, fincas and apartments for sale and long-term rent, off-market opportunities, developer advisory and tailor-made concierge in Ibiza.',
           'Cinematic one-page website for a luxury real estate advisory in Ibiza, with a dark video hero, script and capital serif headlines, a horizontal scroll through a day at a finca, a portfolio of cards that flip, a map of the island and an enquiry form. Quiet luxury real estate site, editorial, scroll storytelling.')
    o+=chrome(True)
    o+='<script type="application/ld+json">{"@context":"https://schema.org","@type":"RealEstateAgent","name":"The Address Ibiza","description":"Independent luxury real estate advisory in Ibiza and Madrid: villas, fincas and apartments for sale and long-term rent, off-market opportunities, developer advisory and tailor-made concierge.","founder":{"@type":"Person","name":"María Fernanda Forero","jobTitle":"CEO & Founder"},"telephone":"+34 697 698 609","email":"mafe@theaddressibiza.com","areaServed":["Ibiza","Madrid","Spain"],"address":{"@type":"PostalAddress","addressLocality":"Ibiza","addressRegion":"Illes Balears","addressCountry":"ES"},"sameAs":["https://www.instagram.com/mafe_theaddressibiza/","https://www.facebook.com/theaddressibiza/"]}</script>'
    o+=f'''
<main id="top">
<section class="hero">
  <img src="{hero(PROPS[0])}" alt="{E(PROPS[0]['name'])}" fetchpriority="high">
  <div class="copy">
    <h1><span class="ln"><span class="scr">The art of the</span></span><span class="ln"><span class="caps">private address</span></span></h1>
  </div>
  <span class="hscroll"><i></i>Scroll</span>
  <div class="hcard" aria-hidden="true"><div class="fr">{hc_imgs}</div><p>{hc_names}</p></div>
</section>

<section class="open" data-lt>
  <p class="lbl rv">The Address Ibiza</p>
  <h2 class="caps fill">Few in number<br>chosen with care<span class="scr">known by private introduction</span></h2>
  <div class="grow">
    <figure class="a"><img src="{im('can-san-rafael-1',7)}" alt="Can San Rafael 1 entrance" loading="lazy"></figure>
    <figure class="b"><img src="{im('can-san-rafael-1',9)}" alt="Can San Rafael 1 living room" loading="lazy"></figure>
    <figure class="c"><img src="{im('can-benimusa-1',19)}" alt="Can Benimusa 1 porch" loading="lazy"></figure>
  </div>
</section>

<section class="estate" data-lt>
  <div class="est">
    <div class="img"><img data-par="-120" src="{im('can-benimusa-1',21)}" alt="Arched porch at Can Benimusa 1" loading="lazy"></div>
    <div class="rv">
      <p class="lbl">The consultancy</p>
      <h2 class="caps">Twenty years<br>in real estate</h2>
      <span class="scr">and hospitality</span>
      <p class="p">THE ADDRESS IBIZA is an independent consultancy for representation, brokerage and advisory in Ibiza and Madrid. We work with private owners, family offices, developers, architects, law firms and wealth managers.</p>
    </div>
  </div>
  <div class="pair">
    <figure class="l"><img data-par="80" src="{im('can-benimusa-1',26)}" alt="Stone dining room at Can Benimusa 1" loading="lazy"></figure>
    <figure class="r"><img data-par="-60" src="{im('can-sunset',2)}" alt="Can Sunset pool" loading="lazy"></figure>
  </div>
</section>

<section class="bleed">
  <img src="{im('can-benimusa-1',33)}" alt="Aerial view of Can Benimusa 1" loading="lazy">
  <div class="t rv"><p class="lbl">The island</p><h2 class="caps">Where Ibiza<br>falls quiet</h2><span class="scr">a private world, by introduction</span></div>
</section>

<section class="philo dark">
  <p class="lbl">Philosophy</p>
  <div class="g">
    <h2 class="caps"><span class="ln">We do not list</span><span class="ln">every home.</span><span class="ln">We represent the few</span><span class="ln">worth keeping.</span></h2>
    <div>
      <figure><img data-par="-70" src="{im('can-san-rafael-1',25)}" alt="Can San Rafael 1 pool at dusk" loading="lazy"></figure>
      <p class="p rv">We guide our clients from start to finish: from identifying opportunities and shaping the marketing strategy to negotiation and closing. Many of our deals never reach the portals.</p>
      <p class="sig rv">— The Address</p>
    </div>
  </div>
</section>

<section class="heir">
  <img src="{im('can-benimusa-1',22)}" alt="" loading="lazy">
  <div class="t rv"><p class="lbl">Held in confidence,<br>from first call to signature</p><span class="scr">Discretion</span></div>
</section>
'''
    RENT=('rent','long-term','holiday')
    def grp(cat,rent): return [p for p in PROPS if p['category']==cat and (p['op'] in RENT)==rent]
    KD=[('Villas for sale','Fincas and villas on generous land, with sabina beams, white walls and room to breathe.',grp('villa',False),im('can-benimusa-1',1)),
        ('Villas for rent','Villas to rent long term or for the season, with a pool of their own and the sunset in view.',grp('villa',True),im('can-sunset',1)),
        ('Apartments','Homes by the harbour and the beach, minutes from Ibiza Town, Dalt Vila and Talamanca.',[p for p in PROPS if p['category']=='apartment'],im('sa-marina',1))]
    kinds=[(t,d,' · '.join(p['name'] for p in ps) if ps else 'Ask us about current listings',src) for t,d,ps,src in KD]
    cards=''.join(f'''<article class="tcard"><div class="face front"><div class="im"><img src="{src}" alt="" loading="lazy"></div><div class="tx"><h3><span class="scr">{ROMAN[i]}</span>{t}</h3><p>{E(d)}</p><small>{E(n)}</small></div></div><div class="face back"><div><span class="scr">{ROMAN[i]}</span><span class="lbl">The Address</span></div></div></article>''' for i,(t,d,n,src) in enumerate(kinds))
    o+=f'''
<section class="pf dark" id="portfolio">
  <div class="stick">
    <div class="head"><p class="lbl">The portfolio</p><h2 class="caps">Three ways to live</h2><span class="scr">each one, a private world</span></div>
    <div class="deck">{cards}</div>
  </div>
</section>

<section class="thr">
  <div class="stick">
    <img src="{im('can-san-rafael-1',26)}" alt="">
    <div class="ttl"><span class="scr">and now,</span><span class="caps">Step inside</span></div>
    <svg class="orbits" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><ellipse cx="500" cy="300" rx="430" ry="150" transform="rotate(-12 500 300)"/><ellipse cx="500" cy="300" rx="360" ry="230" transform="rotate(18 500 300)"/><circle cx="160" cy="250" r="3"/><circle cx="840" cy="390" r="3"/></svg>
    <div class="invite"><div class="arch"><img src="{im('can-benimusa-1',5)}" alt=""></div><span class="scr">one day at</span><p class="caps" style="font-size:40px">Can Benimusa 1</p><p>From first light to the last, a single day lived inside a finca in Sant Josep.</p></div>
  </div>
</section>
'''
    o+=f'''
<section class="day" aria-label="A day at Can Benimusa 1">
  <div class="stick">
    <div class="track">
      <div class="pan full" data-bg="#EEE4DA" data-tone="d"><img src="{im('can-benimusa-1',5)}" alt="Morning light through the arches at Can Benimusa 1" loading="lazy"><div class="ov"><span class="scr">it begins with</span><span class="caps">First light</span></div></div>
      <div class="pan p-arr" data-bg="#EEE4DA" data-tone="l">
        <div><span class="scr">and then, the</span><span class="caps">Arrival</span><p class="p">A long drive through the pines of Sant Josep. By the time the gate closes behind you, the island has gone quiet.</p><div class="stat"><b>55,600</b><span>m² of countryside</span></div></div>
        <div class="col"><div><img src="{im('can-benimusa-1',2)}" alt="" loading="lazy"><img src="{im('can-benimusa-1',28)}" alt="" loading="lazy"><img src="{im('can-benimusa-1',27)}" alt="" loading="lazy"></div></div>
        <div class="col"><div><img src="{im('can-benimusa-1',3)}" alt="" loading="lazy"><img src="{im('can-benimusa-1',4)}" alt="" loading="lazy"><img src="{im('can-benimusa-1',30)}" alt="" loading="lazy"></div></div>
        <div class="big"><img src="{im('can-benimusa-1',34)}" alt="The valley around Can Benimusa 1" loading="lazy"></div>
      </div>
      <div class="pan full" data-bg="#EEE4DA" data-tone="d"><img src="{im('can-benimusa-1',32)}" alt="Pool and hills at Can Benimusa 1" loading="lazy"><div class="ov"><span class="scr">by nine, the haze lifts on</span><span class="caps">Five bedrooms</span><small>and a valley of pine</small></div></div>
      <div class="pan p-stone" data-bg="#E8DCCD" data-tone="l">
        <div><h3>Stone</h3><span class="scr">morning finds it first</span><p class="p">Sabina beams, lime-washed walls, dry-stone terraces and a freestanding copper bathtub. A house built in the island’s own materials.</p></div>
        <div class="sw"><figure><img src="{im('can-benimusa-1',10)}" alt="" loading="lazy"><figcaption>sabina</figcaption></figure><figure><img src="../img/v2/stone.jpg" alt="" loading="lazy"><figcaption>stone</figcaption></figure><figure><img src="{im('can-benimusa-1',14)}" alt="" loading="lazy"><figcaption>lime</figcaption></figure><figure><img src="{im('can-benimusa-1',15)}" alt="" loading="lazy"><figcaption>linen</figcaption></figure></div>
      </div>
      <div class="pan p-rooms" data-bg="#D8C4AC" data-tone="l">
        <div><span class="caps">The rooms</span><span class="scr">where the afternoon is spent</span><div class="ph"><img src="{im('can-benimusa-1',6)}" alt="Living room at Can Benimusa 1" loading="lazy"><img src="{im('can-benimusa-1',16)}" alt="" loading="lazy"></div></div>
        <svg class="plan" viewBox="0 0 300 300" aria-hidden="true"><rect x="10" y="10" width="280" height="280"/><path d="M10 120H150V10M150 120V200H290M150 200V290M80 120V200H10M220 200V290"/><text x="50" y="70">salon</text><text x="195" y="70">kitchen</text><text x="20" y="165">study</text><text x="200" y="160">dining</text><text x="40" y="250">suite</text><text x="165" y="250">bath</text><text x="232" y="250">suite</text></svg>
        <div class="nums"><div><b>5</b><span>bedrooms</span></div><div><b>380</b><span>m² of living</span></div><div><b>2</b><span>floors</span></div><p class="p" style="margin-top:14px;color:var(--ink-2)">Several bedrooms have their own entrance, and the living spaces open onto terraces and the pool.</p></div>
      </div>
      <div class="pan p-gold" data-bg="#5a141a" data-tone="d"><div class="circ"><img src="../img/v2/golden.jpg" alt="Golden hour over the Sant Josep hills" loading="lazy"></div><div class="ov"><span class="scr">and then, slowly,</span><span class="caps">Golden hour</span></div></div>
      <div class="pan p-ter" data-bg="#C8A49F" data-tone="l">
        <figure><img src="{im('can-benimusa-1',29)}" alt="Outdoor dining at Can Benimusa 1" loading="lazy"></figure>
        <div><span class="caps">The terrace</span><span class="scr">and the evening is yours</span><p class="p">A long table under the porch, a natural pool that holds the last of the sun, and the hills turning gold. The house was drawn around these hours.</p></div>
      </div>
      <div class="pan p-mk" data-bg="#4D0E13" data-tone="d">
        <div><span class="scr">for</span><span class="caps">Twenty</span><span class="scr" style="margin-top:6px">years, the advisors</span><p class="p">An independent consultancy in Ibiza and Madrid, with a network of planning lawyers, tax advisers, architects and project managers.</p></div>
        <div class="nums"><div><b>20</b><span>years</span></div><div><b>2</b><span>offices</span></div><div><b>{len(PROPS)}</b><span>addresses in Ibiza</span></div></div>
      </div>
      <div class="pan p-night" data-bg="#3A0A0F" data-tone="d"><div class="moon"><div><span class="scr">goodnight.</span><small>until tomorrow</small></div></div></div>
    </div>
    <div class="arc" aria-hidden="true"><svg preserveAspectRatio="none"><path class="base"/><path class="prog"/><circle r="4"/><text>dawn</text><text>morning</text><text>afternoon</text><text>evening</text><text>night</text></svg></div>
  </div>
</section>
'''
    SVC=[('The sale','We represent owners and buyers in the sale of exclusive villas, fincas and apartments, with a tailored strategy for every property.',im('can-benimusa-1',3)),
         ('The rental','Long-term rentals of villas and apartments, from the first viewing to the signed contract.',im('can-sunset',2)),
         ('The private office','Confidential advice on high-value transactions and long-term investment and portfolio strategies.',im('can-san-rafael-1',12)),
         ('Off-market','Opportunities that never reach the portals, in Ibiza and other selected markets.',im('can-san-rafael-1',14)),
         ('The advisory','Planning lawyers, tax advisers, architects and project managers: the right specialist at every stage.',im('can-benimusa-1',23)),
         ('The concierge','Personalised concierge and hospitality for Spanish and international clients.',im('sa-marina',2))]
    lis=''.join(f'<li data-d="{E(d)}">{E(t)}</li>' for t,d,_ in SVC)
    figs=''.join(f'<figure><img src="{s}" alt="" loading="lazy"></figure>' for _,_,s in SVC)
    o+=f'''
<section class="priv dark" id="services" style="height:{len(SVC)*70+100}vh">
  <div class="stick">
    <div>
      <span class="scr">six services, one point of contact</span>
      <h2 class="caps">Kept for the few</h2>
      <div class="plist"><ul>{lis}</ul></div>
      <p class="pdesc"></p>
    </div>
    <div class="stack"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><ellipse cx="50" cy="50" rx="46" ry="28" transform="rotate(-18 50 50)"/><ellipse cx="50" cy="50" rx="40" ry="44"/></svg>{figs}</div>
  </div>
</section>
'''
    pins=[(p['slug'],p['x'],p['y'],p['kind'],p['short'],p['coords']) for p in PROPS]
    PINS=[dict(x=x,y=y,zone=P[s]['zone'],name=P[s]['name'],k=f"{k} · {P[s]['opl'].lower()}",d=d,price=P[s]['price'] or 'Price on request',href=f"{s}.html",c=c) for s,x,y,k,d,c in pins]
    pinh=''.join(f'<span class="mpin" style="left:{p["x"]}%;top:{p["y"]}%"><i></i>{E(p["zone"])}</span>' for p in PINS)
    mimgs=''.join(f'<img src="{hero(P[s])}" alt="">' for s,*_ in pins)
    o+=f'''
<section class="set" style="height:{len(PINS)*90+160}vh" aria-label="The setting">
  <div class="stick">
    <div class="map"><div class="grid"></div><div class="isl"><img src="../img/ibiza-map.png" alt="Map of Ibiza">{pinh}</div></div>
    <div class="intro"><div><span class="scr">and where it all is,</span><span class="caps">The setting</span></div></div>
    <div class="mcard"><div class="im">{mimgs}</div><div class="bd"><span class="n">I</span><div class="sw2"><p class="k"></p><p class="z"></p><h3></h3><p></p><div class="ft"><b></b><a href="#">View</a></div></div></div></div>
    <p class="coords" id="coords"></p>
  </div>
</section>
<script>window.PINS={json.dumps(PINS)};</script>

<section class="about" id="about" data-lt>
  <div class="ab-g">
    <div class="rv">
      <p class="lbl">About us</p>
      <h2 class="caps">The people<br>behind the address</h2>
      <span class="scr">an independent real estate advisory in Ibiza and Madrid</span>
      <div class="ab-tx">
        <p>THE ADDRESS IBIZA is an independent luxury real estate advisory founded by María Fernanda Forero. With twenty years of experience in real estate and hospitality, we represent owners, buyers and investors in the sale and rental of exclusive villas, fincas and apartments in Ibiza, and in selected opportunities in Madrid and beyond.</p>
        <p>We work as a small, coordinated team, supported by a trusted network of external collaborators and specialists. It lets us offer a complete service and connect every client with the right expert for each transaction or project, always with independence, discretion and transparency.</p>
      </div>
    </div>
    <div class="rv">
      <ul class="team">
        <li><span class="mono">MF</span><div><b>María Fernanda Forero</b><small>CEO &amp; Founder</small></div></li>
        <li><span class="mono">RC</span><div><b>Roy Cohen</b><small>Hospitality &amp; management</small></div></li>
        <li><span class="mono">ML</span><div><b>María Lupotto</b><small>Hospitality &amp; management</small></div></li>
      </ul>
      <p class="lbl" style="margin:46px 0 16px;color:var(--ink-3)">What we do</p>
      <ul class="tags">
        <li>Private Advisor</li><li>Luxury Real Estate Broker</li><li>Property Sales &amp; Rentals</li><li>Real Estate Investments</li><li>Exclusive Properties</li><li>Off-Market Opportunities</li><li>Private Office</li><li>Property &amp; Project Advisory</li><li>Concierge &amp; Hospitality</li>
      </ul>
    </div>
  </div>
</section>

<section class="dev dark" id="developers">
  <div class="dv-hd">
    <div class="rv"><p class="lbl">Developers</p><h2 class="caps">From the first idea<br>to the last stone</h2></div>
    <div class="rv"><p class="p">We advise developers, investors and landowners on real estate projects in Ibiza, from origin through development and execution. Our network of specialists connects each project with the opportunity, the financing and the professionals it needs, and we stay alongside you through every phase.</p><a class="btn" href="#enquire">Discuss a project</a></div>
  </div>
  <ol class="net rv">
    <li><b>Private banking &amp; financing</b><span>Funding structures for acquisition and development.</span></li>
    <li><b>Developers &amp; builders</b><span>Trusted construction partners on the island.</span></li>
    <li><b>Architects &amp; surveyors</b><span>Design, technical projects and site supervision.</span></li>
    <li><b>Interior designers</b><span>Interiors that raise the value of every home.</span></li>
    <li><b>Engineers &amp; specialists</b><span>Structures, installations and sustainability.</span></li>
    <li><b>Lawyers &amp; notaries</b><span>Planning, due diligence and secure completion.</span></li>
    <li><b>Town halls &amp; authorities</b><span>Licences and administrative procedures.</span></li>
    <li><b>Other specialists</b><span>Whatever each project requires, coordinated by us.</span></li>
  </ol>
</section>

<section class="conc" id="concierge" data-lt>
  <div class="cc-g">
    <div class="rv">
      <p class="lbl">Tailor-made concierge</p>
      <h2 class="caps">Simply relax<br>and enjoy</h2>
      <div class="ab-tx">
        <p>From private chefs to personal trainers, private tutors, tennis coaches, nannies, beauty therapists and yoga teachers, we take care of every part of an exclusive lifestyle in Ibiza, so our clients can simply relax and enjoy.</p>
        <p>From entertainment to wellbeing, fine dining and sport, we open the door to carefully chosen experiences and private services, tailored to the expectations of each client.</p>
      </div>
      <a class="btn" href="#enquire">Request a service</a>
    </div>
    <div class="cc-list rv">
      <div><h3>On the water &amp; on the road</h3><ul><li>Yacht &amp; boat charter</li><li>Luxury car rental</li><li>Private drivers &amp; transfers</li><li>Private security</li></ul></div>
      <div><h3>Stays &amp; evenings</h3><ul><li>Hotel &amp; villa reservations</li><li>Nightclubs &amp; beach clubs</li><li>Restaurants &amp; chiringuitos</li><li>Private chefs</li></ul></div>
      <div><h3>Beauty &amp; wellbeing</h3><ul><li>Hair &amp; beauty at home</li><li>Manicure &amp; pedicure</li><li>Wellness, yoga &amp; on-demand services</li></ul></div>
      <div><h3>Sport &amp; family</h3><ul><li>Personal trainers &amp; sports</li><li>Tennis coaches</li><li>Nannies &amp; private tutors</li></ul></div>
    </div>
  </div>
</section>

<section class="words" data-lt>
  <div class="g">
    <div class="rv">
      <div class="q" aria-hidden="true">“</div>
      <blockquote>We accompany our clients from start to finish, with independence, discretion and transparency. That is <em>the address.</em></blockquote>
      <p class="sig">The Address Ibiza</p>
      <p class="who">Private Office · Ibiza &amp; Madrid</p>
    </div>
    <div class="coll"><figure class="x"><img src="{im('sa-marina',7)}" alt="" loading="lazy"></figure><figure class="y"><img src="{im('can-benimusa-1',9)}" alt="" loading="lazy"></figure><span class="roman">I</span></div>
  </div>
</section>
'''
    def jc(p): return f'''<a class="jc rv" href="{p['slug']}.html"><div class="im"><img src="{hero(p)}" alt="{E(p['name'])}" loading="lazy"></div><div class="tp"><span class="scr">{E(p['zone'])}</span><span>{E(p['price'] or 'Price on request')}</span></div><h3>{E(p['name'])}</h3><p>{E(p['lead'])}</p><span class="more">View the property</span></a>'''
    groups=[('Villas for sale','villas-sale',grp('villa',False)),('Villas for rent','villas-rent',grp('villa',True)),('Apartments for sale','apartments-sale',grp('apartment',False)),('Apartments for rent','apartments-rent',grp('apartment',True))]
    gh=''.join(f'''<div class="grp" id="{gid}"><div class="gh rv"><h3 class="caps">{t}</h3><span>{len(ps)}</span></div><div class="cards">{''.join(jc(p) for p in ps)}</div></div>''' for t,gid,ps in groups if ps)
    nav=''.join(f'<a href="#{gid}">{t}</a>' for t,gid,ps in groups if ps)
    o+=f'''
<section class="jr" id="properties" data-lt>
  <div class="head"><div><p class="lbl rv">The properties</p><h2 class="caps rv">{word(len(PROPS))} address{'es' if len(PROPS)!=1 else ''}<br>in Ibiza</h2><span class="scr rv">for sale &amp; rent</span></div><div><p class="p rv">A selection of villas and apartments. Some deals are handled privately only: ask us about off-market opportunities.</p><nav class="gnav rv">{nav}</nav></div></div>
  {gh}
</section>

<section class="pv">
  <div class="stick">
    <figure><img src="{im('can-san-rafael-1',14)}" alt="" loading="lazy"></figure>
    <div class="t"><span class="lbl">By appointment only</span><span class="scr" style="margin-top:18px">a</span><span class="caps">Private viewing</span><p>Walk the rooms at your own pace, with the people who know them best.</p><a class="btn" href="#enquire">Arrange a viewing</a></div>
  </div>
</section>
</main>'''
    o+=footer()+'\n<script src="site.js"></script>\n</body>\n</html>'
    open(f'{ROOT}/index.html','w').write(o)

def page(pr):
    files=['']+pr['gallery']
    o=head(f"{pr['name']} · {pr['kind']} {pr['opl'].lower()} in {pr['zone']}, Ibiza · The Address Ibiza", pr['lead'],
           f"Property page for a luxury {pr['kind'].lower()} in {pr['zone']}, Ibiza: dark cinematic hero, key figures, photo gallery that opens full screen, features and an enquiry form. Quiet luxury real estate listing.")
    o+=chrome(False)
    media=f'<video src="../{pr["video"]}" poster="{hero(pr)}" autoplay muted loop playsinline aria-hidden="true"></video>' if pr.get('video') else f'<img src="{hero(pr)}" alt="">'
    paras=''.join(f'<p>{E(t)}</p>' for t in pr['text'])
    facts=''.join(f'<div><b>{E(v)}</b><span>{E(l)}</span></div>' for v,l in pr['facts'])
    note=f'<p class="note2">{E(pr["note"])}</p>' if pr.get('note') else ''
    gal=''.join(f'<button type="button" aria-label="Enlarge photo {i+1}"><img src="../{f}" alt="{E(pr["name"])}, photo {i+1}" loading="lazy"></button>' for i,f in enumerate(files[1:]))
    rows=''.join(f'<div><dt>{E(a)}</dt><dd>{E(b)}</dd></div>' for a,b in pr['specs'])
    o+=f'''
<main id="top">
<section class="ph-hero">
  {media}
  <div class="copy">
    <h1><span class="ln"><span class="scr">{E(pr['kind'])} in {E(pr['zone'])}</span></span><span class="ln"><span class="caps">{E(pr['name'])}</span></span></h1>
    <div class="pr"><b>{E(pr['price'] or 'Price on request')}</b><span>{E(pr['opl'])}</span></div>
  </div>
</section>
<section class="intro2" data-lt>
  <div class="g">
    <div class="rv"><p class="lbl">{E(pr['area'])}</p><h2 class="caps">{E(pr['title'])}</h2></div>
    <div class="tx rv">{paras}{note}</div>
  </div>
  <div class="facts2 rv">{facts}</div>
</section>
<section class="gal2" data-lt>
  <div class="hd"><span class="caps">The house</span><span class="scr">{len(files)-1} photographs</span></div>
  <div class="mas">{gal}</div>
</section>
<section class="spec2">
  <div class="g">
    <div class="rv"><p class="lbl">Features</p><h2 class="caps">What is included</h2><p class="p">{E(pr['loc'])}</p><a class="btn" href="#enquire">Arrange a viewing</a></div>
    <dl class="rv">{rows}</dl>
  </div>
</section>
</main>
<div class="lb" role="dialog" aria-modal="true" aria-label="Gallery"><button class="x" aria-label="Close">✕</button><button class="pv2" aria-label="Previous">←</button><img id="lbImg" alt=""><button class="nx" aria-label="Next">→</button><div class="cnt" id="lbCnt"></div></div>'''
    o+=footer(pr['name']+' · '+pr['zone'])+'\n<script src="site.js"></script>\n</body>\n</html>'
    open(f"{ROOT}/{pr['slug']}.html",'w').write(o)

import glob
for f in glob.glob(os.path.join(ROOT,'*.html')):
    if os.path.basename(f)!='index.html': os.remove(f)   # removed or unpublished properties disappear
home()
for p in PROPS: page(p)
print('Built', len(PROPS), 'properties')
print('v2 ok')
