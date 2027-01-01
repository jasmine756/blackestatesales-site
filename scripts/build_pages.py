#!/usr/bin/env python3
"""Writes the city pages, family-help.html, submit-a-sale.html and sitemap.xml.

To add a city: add an entry to CITIES, run `python3 scripts/build_pages.py`,
then add its link to the city buttons in index.html.
City pages never list sales. Sales go in the paid weekly list on Substack.
"""
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://blackestatesales.com"

CITIES = [
    dict(slug="atlanta", name="Atlanta", value="Atlanta, GA",
         intro="Atlanta homes can hold decades of college, church and civil rights history. Here's how to find the estate sales where it turns up.",
         areas=["Collier Heights", "Cascade Heights", "West End", "Southwest Atlanta", "East Point", "Decatur", "Stone Mountain"],
         look="Yearbooks and papers from Morehouse, Spelman, Clark Atlanta and Morris Brown, church anniversary books, and soul and gospel records.",
         photos=[("baldwin-leroi-jones-atlanta.jpg", "Paperbacks by LeRoi Jones and James Baldwin, a typed Atlanta University paper and a cassette on a trunk", "Baldwin, LeRoi Jones and an Atlanta University paper"),
                 ("earth-wind-fire-atlanta.jpg", "A table of records including Earth, Wind and Fire, Michael Jackson's Off the Wall and Marvin Gaye", "a table of Earth, Wind & Fire")]),
    dict(slug="chicago", name="Chicago", value="Chicago, IL",
         intro="Chicago was home to Ebony and Jet, and many South Side families kept their copies. Here's how to find the estate sales where that history turns up.",
         areas=["Bronzeville", "Chatham", "South Shore", "Pill Hill", "Hyde Park", "Morgan Park"],
         look="Runs of Ebony and Jet, social club and charm school programs, political buttons and signs, and blues, gospel and house records.",
         photos=[("charm-school-programs-chicago.jpg", "Programs from the Cari Scott School of Modeling and Charm graduation shows, 1959 to 1966", "charm school programs, 1959 to 1966"),
                 ("history-library-chicago.jpg", "A sideboard of Black history books, an Obama for Illinois sign and satin jackets on a staircase", "a Black history library, with a campaign sign")]),
    dict(slug="new-york", name="New York", value="New York, NY",
         intro="From Harlem brownstones to houses in southeast Queens, New York homes hold art, books and music. Here's how to find the estate sales where they turn up.",
         areas=["Harlem", "Bedford-Stuyvesant", "Crown Heights", "St. Albans", "Jamaica", "Mount Vernon"],
         look="Playbills and concert programs, jazz records, signed books, prints by Black artists, and church and lodge papers.",
         photos=[("marvin-gaye-print-corner-shelf.jpg", "A framed Marvin Gaye print, a corner shelf of figurines and a painting of a woman in a white lace top and red skirt", "a Marvin Gaye print, figurines and a painting", "New York City")]),
    dict(slug="newark", name="Newark", value="Newark, NJ",
         intro="Newark has deep roots in jazz, Black poetry and Negro Leagues baseball. Here's how to find the estate sales where that history turns up.",
         areas=["South Ward", "Weequahic", "Vailsburg", "East Orange", "Orange", "Irvington"],
         look="Jazz and gospel records, including Newark's Savoy label, Newark Eagles baseball items, poetry and Black arts books, and church programs.",
         photos=[("portrait-wall-baseball-jazz.jpg", "A wood-paneled wall of framed portraits and prints, with photos of a saxophone player and two baseball players", "a wall of portraits, jazz and baseball")]),
    dict(slug="detroit", name="Detroit", value="Detroit, MI",
         intro="Detroit homes can hold Motown, union and Black press history in one living room. Here's how to find the estate sales where it turns up.",
         areas=["Boston-Edison", "Russell Woods", "Conant Gardens", "Palmer Woods", "Sherwood Forest", "Southfield"],
         look="Motown and gospel records, auto union papers and pins, Black newspapers, and church fans and programs.",
         photos=[("black-panther-1977-detroit.jpg", "A July 23, 1977 issue of The Black Panther newspaper among costume jewelry at a Detroit estate sale", "The Black Panther, July 23, 1977")]),
    dict(slug="washington-dc", name="Washington, DC", value="Washington, DC",
         intro="The DC area includes Howard University and Prince George's County, and many homes hold school, church and government career papers. Here's how to find the estate sales where they turn up.",
         areas=["LeDroit Park", "Brookland", "Petworth", "Shepherd Park", "Mitchellville", "Fort Washington"],
         look="Howard yearbooks and programs, sorority and fraternity items, go-go and soul records, and inauguration and march souvenirs.",
         photos=[("diana-ross-tavares-dc.jpg", "A box of records with Diana Ross's The Boss and Tavares' Supercharged", "Diana Ross and Tavares in a box")]),
    dict(slug="los-angeles", name="Los Angeles", value="Los Angeles, CA",
         intro="Los Angeles families kept art, film and music history at home. Here's how to find the estate sales where it turns up.",
         areas=["Leimert Park", "View Park-Windsor Hills", "Baldwin Hills", "West Adams", "Inglewood", "Compton"],
         look="Framed prints and paintings by Black artists, Golden State Mutual calendars and papers, film and music memorabilia, and Ebony and Jet.",
         photos=[("living-room-prints-los-angeles.jpg", "Two framed prints of Black women and children leaning on a living room sofa", "the living room prints")]),
    dict(slug="oakland", name="Oakland", value="Oakland, CA",
         intro="Oakland is where the Black Panther Party began, and where many railroad porters and shipyard workers made their homes. Here's how to find the estate sales where that history turns up.",
         areas=["West Oakland", "East Oakland", "North Oakland", "Maxwell Park", "South Berkeley", "Richmond"],
         look="Black Panther newspapers and posters, Pullman porter and union papers, blues, funk and gospel records, and Black studies books.",
         photos=[("living-room-oakland.jpg", "A wood-paneled living room at an estate sale with a turntable and stereo, a framed print, art glass, pottery, books and a red patterned rug", "a living room of art glass, pottery, books and a stereo")]),
    dict(slug="dallas", name="Dallas", value="Dallas, TX",
         intro="Dallas has deep roots in blues, Black colleges and church life. Here's how to find the estate sales where that history turns up.",
         areas=["South Dallas", "Oak Cliff", "Hamilton Park", "Highland Hills", "DeSoto", "Cedar Hill"],
         look="Yearbooks and papers from Bishop College and Paul Quinn College, blues and gospel records, Juneteenth programs, and church anniversary books.",
         photos=[("gloria-lynne-salsa-disco-dallas.jpg", "Two record albums leaning on a wall: Gloria Lynne's Go! Go! Go! and The Best of Salsa Disco", "Gloria Lynne and Salsa Disco on vinyl")]),
    dict(slug="houston", name="Houston", value="Houston, TX",
         intro="Houston is home to Freedmen's Town and Texas Southern University, and many families kept the art, music and papers that came with that history. Here's how to find the estate sales where they turn up.",
         areas=["Third Ward", "Fifth Ward", "Riverside Terrace", "Acres Homes", "Sunnyside", "Missouri City"],
         look="Texas Southern yearbooks, John Biggers prints, records on Houston's Duke and Peacock labels, and Juneteenth and church programs.",
         photos=[("the-tiger-1948-yearbook-houston.jpg", "The gray leather-look cover of The Tiger, the 1948 yearbook of Texas State University for Negroes, now Texas Southern University, with a raised maroon tiger", "The Tiger, 1948, from Texas State University for Negroes, now Texas Southern University")]),
    dict(slug="nashville", name="Nashville", value="Nashville, TN",
         intro="Nashville is home to Fisk, Meharry and Tennessee State, and Jefferson Street was a center of Black music. Here's how to find the estate sales where that history turns up.",
         areas=["North Nashville", "Jefferson Street", "Bordeaux", "Haynes Heights", "Whites Creek", "Antioch"],
         look="Yearbooks and papers from Fisk, Meharry and Tennessee State, Fisk Jubilee Singers programs, R&B and gospel records, and Baptist hymnals and church books.",
         photos=[("romare-bearden-print-nashville.jpg", "A framed Romare Bearden museum print of an ark on blue and green waves", "a framed Romare Bearden print")]),
    dict(slug="new-orleans", name="New Orleans", value="New Orleans, LA",
         intro="New Orleans families kept jazz, Carnival and Creole history at home. Here's how to find the estate sales where it turns up.",
         areas=["Tremé", "Seventh Ward", "Gentilly", "Pontchartrain Park", "Algiers", "New Orleans East"],
         look="Jazz and brass band records, Zulu and other Carnival keepsakes, Dillard and Xavier yearbooks, and social aid and pleasure club items.",
         photos=[("great-negroes-past-and-present-new-orleans.jpg", "A paperback copy of Great Negroes Past and Present in front of a shelf of books", "a copy of Great Negroes Past and Present")]),
]

ICON = """<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='10' fill='%231F3FBF'/%3E%3Ctext x='32' y='45' font-family='Impact,sans-serif' font-size='34' fill='%23fff' text-anchor='middle'%3EBES%3C/text%3E%3C/svg%3E">"""


def page(slug, title, desc, image, main):
    url = f"{SITE}/{slug}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Black Estate Sales">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/{image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1F3FBF">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&family=Courier+Prime:wght@400;700&display=swap" rel="stylesheet">
{ICON}
<link rel="stylesheet" href="/site.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <div class="brand"><a class="logo" href="/">BLACK ESTATE SALES</a><span class="sub">a Safekeeping project</span></div>
    <nav aria-label="Main">
      <a href="/#cities">Find sales</a>
      <a href="/family-help">Family help</a>
      <a href="/#past">Past sales</a>
      <a href="/#alerts">Weekly list</a>
    </nav>
  </div>
</header>

<main>
{main}
</main>

<footer>Running an estate sale? <a href="/submit-a-sale">Submit it for the weekly list</a><br><br>Black Estate Sales is a Safekeeping project · <a href="https://safekeepingirl.com">safekeepingirl.com</a></footer>
<script src="/site.js" defer></script>
</body>
</html>
"""


def place(c, photo):
    """A photo's caption uses the page's city unless the photo names its own."""
    return photo[3] if len(photo) > 3 else c["name"]


def city_page(c):
    n = escape(c["name"])
    help_url = "/family-help?city=" + quote(c["value"])
    first = c["photos"][0] if c["photos"] else None
    hero_fig = rest = ""
    if first:
        hero_fig = f"""
    <figure>
      <img src="/assets/{first[0]}" alt="{escape(first[1])}" fetchpriority="high">
      <figcaption><b>{escape(place(c, first))}</b> · {escape(first[2])}</figcaption>
    </figure>"""
    if len(c["photos"]) > 1:
        rest = '\n    <div class="grid">' + "".join(
            f'<figure><img loading="lazy" src="/assets/{p[0]}" alt="{escape(p[1])}"><figcaption><b>{escape(place(c, p))}</b> · {escape(p[2])}</figcaption></figure>'
            for p in c["photos"][1:]) + "</div>"
    others = "\n".join(f'      <li><a href="/{o["slug"]}">{escape(o["name"])}</a></li>' for o in CITIES if o is not c)
    main = f"""  <section class="wrap hero">
    <div class="text">
      <h1 class="display">Black estate sales in {n}</h1>
      <p>{escape(c["intro"])}</p>
      <a class="btn dark" href="#alerts">Sign up</a>
    </div>{hero_fig}
  </section>

  <div class="band"><section class="wrap section">
    <h2 class="display">Where to find them in {n}</h2>
    <p>Few sales are advertised as Black estate sales, so you have to read the listings closely.</p>
    <ul>
      <li><b>Search by neighborhood.</b> Try {escape(", ".join(c["areas"][:-1]))} and {escape(c["areas"][-1])}.</li>
      <li><b>Study the photos.</b> Bookshelves, record crates and what's on the walls tell you more than the title does.</li>
      <li><b>Know what to look for.</b> {escape(c["look"])}</li>
      <li><b>Check on Thursday.</b> Many weekend sales are posted only a few days ahead.</li>
    </ul>{rest}
  </section></div>

  <section class="wrap section">
    <h2 class="display">How the weekly list works</h2>
    <p>We do that searching for you. Our weekly list, also called Black Estate Sales, comes out every Thursday on Substack, before the weekend.</p>
    <p>Some weeks there aren't many Black estate sales. So the list also carries The Edits: regular estate sales picked with a particular eye.</p>
  </section>

  <section id="alerts" class="wrap alerts" style="padding-top:0">
    <div class="box">
      <div class="text">
        <h2 class="display">Never miss a sale near you</h2>
        <p>Tell us where you shop so we know where to look. You'll go to Substack next, where you can choose the weekly list.</p>
        <div class="gift">
          <img src="/assets/sale-day-checklist.jpg" alt="Cover of The Sale Day Checklist" width="390" height="844" loading="lazy">
          <div><b>Subscribe and get The Sale Day Checklist.</b> What to bring, where to look and how to shop a family's home with care. Your welcome email has the link.</div>
        </div>
      </div>
      <form id="alertForm" data-source="blackestatesales.com/{c["slug"]}" novalidate>
        <label>Email<input type="email" name="email" autocomplete="email" required maxlength="254"></label>
        <label>Your city<input type="text" name="city" value="{escape(c["value"])}" autocomplete="address-level2" required maxlength="80"></label>
        <label class="hp" aria-hidden="true">Leave this empty<input type="text" name="company" tabindex="-1" autocomplete="off"></label>
        <button class="btn blue" type="submit">Sign up</button>
        <div class="msg" id="alertMsg" role="status" aria-live="polite"></div>
        <div class="fine">You'll finish subscribing on Substack next. We may also email you about sales in your city, including labeled sales from partner estate sale companies. Unsubscribe anytime.</div>
      </form>
    </div>
  </section>

  <div class="band dark"><section class="wrap section">
    <h2 class="display">Clearing a family home in {n}?</h2>
    <p>Tell us about the home and what's in it. We'll look for a company or organization that respects the history, and we won't share your details until you say yes to a named one.</p>
    <a class="btn blue" href="{help_url}">Get help with an estate</a>
  </section></div>

  <section class="wrap section">
    <h2 class="display">Other cities</h2>
    <ul class="cities">
{others}
    </ul>
  </section>"""
    return page(c["slug"], f'Black Estate Sales in {c["value"]} | Weekly List & Alerts',
                f'How to find Black estate sales in {c["name"]}: where to look, what turns up, the weekly list, and help for families clearing a home.',
                first[0] if first else "black-panther-1977-detroit.jpg", main)


def options(items):
    return '<option value="">Choose one</option>' + "".join(f"<option>{escape(i)}</option>" for i in items)


def help_page():
    kinds = "".join(f'<label class="check"><input type="checkbox" name="kind" value="{k}">{k}</label>' for k in
                    ["Books", "Art", "Furniture", "Family papers and photos", "Church and community history", "Records and music"])
    goals = "".join(f'<label class="check"><input type="radio" name="goal" value="{v}">{t}</label>' for v, t in [
        ("sale", "Hold an estate sale"), ("buyout", "Sell everything to one buyer"),
        ("donation", "Get guidance on donating"), ("not_sure", "I'm not sure yet")])
    cities = "".join(f'<option value="{escape(c["value"])}">' for c in CITIES)
    main = f"""  <section class="wrap hero" style="padding-bottom:0">
    <div class="text">
      <h1 class="display">Get help with a family estate</h1>
      <p>Tell us about the home and what's in it. We'll look for a company or organization that will treat it with care.</p>
    </div>
  </section>

  <section class="wrap alerts intake">
    <div class="box">
      <div class="text">
        <h2 class="display">What happens next</h2>
        <p><b>1. We read your request ourselves.</b> Nothing is sent out automatically.</p>
        <p><b>2. We look for a fit</b> and email you the name of the company or organization.</p>
        <p><b>3. You decide.</b> We share your details only if you say yes to that name.</p>
        <p>We can't promise a match in every city. If we don't find one, we'll tell you.</p>
        <p>Not ready yet? <a href="https://safekeepingirl.com/cultural-custody/">Start at Home</a> is a guide to recording family stories and caring for what's in the house.</p>
      </div>
      <form id="helpForm" data-consent-version="2026-12-29" novalidate>
        <label>City the home is in<input type="text" name="city" list="cityList" autocomplete="off" placeholder="e.g. Los Angeles, CA" required maxlength="80"></label>
        <datalist id="cityList">{cities}</datalist>
        <label>When does it need to happen?<select name="timeline">{options(["Within 2 weeks", "Within 1 to 2 months", "In 3 months or more", "No date yet"])}</select></label>
        <label>Size of the home<select name="house_size">{options(["Apartment or condo", "House, 1 to 2 bedrooms", "House, 3 to 4 bedrooms", "House, 5 or more bedrooms", "Storage unit or a few rooms"])}</select></label>
        <fieldset><legend>What's in it? Tick all that apply.</legend>{kinds}</fieldset>
        <label>Anything else we should know about what's there? (optional)<textarea name="details" maxlength="2000"></textarea></label>
        <fieldset><legend>What would you like to happen?</legend>{goals}</fieldset>
        <label>Your name (optional)<input type="text" name="contact_name" autocomplete="name" maxlength="120"></label>
        <label>Email<input type="email" name="email" autocomplete="email" required maxlength="254"></label>
        <label>Phone (optional)<input type="tel" name="phone" autocomplete="tel" maxlength="40"></label>
        <label class="hp" aria-hidden="true">Leave this empty<input type="text" name="company" tabindex="-1" autocomplete="off"></label>
        <label class="check"><input type="checkbox" name="consent" required><span>Black Estate Sales can use these details to look for a company or organization to help me, and contact me about it. My details won't be shared until I say yes to a named one.</span></label>
        <button class="btn blue" type="submit">Send my request</button>
        <div class="msg" id="helpMsg" role="status" aria-live="polite"></div>
      </form>
      <form name="family-request-alert" method="post" data-netlify="true" hidden>
        <input type="hidden" name="subject" value="New family estate help request">
        <input type="hidden" name="city"><input type="hidden" name="timeline"><input type="hidden" name="note">
      </form>
    </div>
  </section>"""
    return page("family-help", "Help With a Family Estate | Black Estate Sales",
                "Clearing a family home? Tell us what's in it and we'll look for an estate sale company, buyer or donation guidance that respects the history.",
                "living-room-prints-los-angeles.jpg", main)


def submit_page():
    kinds = "".join(f'<label class="check"><input type="checkbox" name="kind" value="{k}">{k}</label>' for k in
                    ["Books", "Records and music", "Black art and prints", "Family papers and photos", "Church and community history", "Yearbooks and magazines", "Furniture and housewares", "Clothing and jewelry"])
    family = "".join(f'<label class="check"><input type="radio" name="family" value="{v}">{t}</label>' for v, t in [
        ("yes_can_say", "Yes, and the family is fine with the list saying so"),
        ("yes_private", "Yes, but please don't say so"),
        ("no", "No"), ("not_sure", "I'm not sure")])
    address = "".join(f'<label class="check"><input type="radio" name="address_rule" value="{v}">{t}</label>' for v, t in [
        ("publish", "Put the address in the list"),
        ("area_only", "Give the neighborhood only")])
    cities = "".join(f'<option value="{escape(c["value"])}">' for c in CITIES)
    main = f"""  <section class="wrap hero" style="padding-bottom:0">
    <div class="text">
      <h1 class="display">Submit an estate sale</h1>
      <p>Families and estate sale companies can send us a sale for the weekly list, even one you only posted on social media.</p>
    </div>
  </section>

  <section class="wrap alerts intake">
    <div class="box">
      <div class="text">
        <h2 class="display">How it works</h2>
        <p><b>1. Send your sale by Tuesday night.</b> We start looking on Wednesday, and the list comes out every Thursday on Substack, before the weekend.</p>
        <p><b>2. We read every one.</b> We look for Black estate sales first. Other good sales may fit The Edits, our picks from regular estate sales.</p>
        <p><b>3. We choose what runs.</b> Submitting a sale doesn't mean it will be part of the list.</p>
        <p>We only call a sale a Black estate sale if you tell us the family is fine with that.</p>
        <p>Still looking for someone to run your family's sale? <a href="/family-help">Get help with a family estate</a>.</p>
      </div>
      <form id="saleForm" name="sale-submission" method="post" data-netlify="true" netlify-honeypot="company" data-consent-version="2026-12-31" novalidate>
        <input type="hidden" name="subject" value="New estate sale submitted for the weekly list">
        <fieldset><legend>Who's sending this sale?</legend><label class="check"><input type="radio" name="submitter" value="company">An estate sale company</label><label class="check"><input type="radio" name="submitter" value="family">The family</label></fieldset>
        <label id="companyRow">Company name<input type="text" name="company_name" autocomplete="organization" maxlength="120"></label>
        <label>Your name<input type="text" name="contact_name" autocomplete="name" required maxlength="120"></label>
        <label>Email<input type="email" name="email" autocomplete="email" required maxlength="254"></label>
        <label>City<input type="text" name="city" list="saleCities" autocomplete="off" placeholder="e.g. Atlanta, GA" required maxlength="80"></label>
        <datalist id="saleCities">{cities}</datalist>
        <label>Neighborhood<input type="text" name="neighborhood" placeholder="e.g. Cascade Heights" required maxlength="80"></label>
        <label>First day<input type="date" name="starts_on" required></label>
        <label>Last day<input type="date" name="ends_on" required></label>
        <label>Hours<input type="text" name="hours" placeholder="e.g. Fri and Sat 9 to 3, Sun 10 to 2" required maxlength="200"></label>
        <label>Street address<input type="text" name="address" autocomplete="off" required maxlength="200"></label>
        <fieldset><legend>Can we share the address?</legend>{address}</fieldset>
        <fieldset><legend>What's in the home? Tick all that apply.</legend>{kinds}</fieldset>
        <label>Tell us about the best pieces (optional)<textarea name="details" maxlength="2000"></textarea></label>
        <label><span id="linkLabel">Link to the sale or your social post</span><input type="url" name="link" placeholder="https://" maxlength="500"></label>
        <label>Link to more photos (optional)<input type="url" name="photos_link" placeholder="https://" maxlength="500"></label>
        <fieldset><legend>Is this a Black family's estate?</legend>{family}</fieldset>
        <label class="hp" aria-hidden="true">Leave this empty<input type="text" name="company" tabindex="-1" autocomplete="off"></label>
        <label class="check"><input type="checkbox" name="consent" required><span>I'm allowed to share this sale and its photos, and Black Estate Sales can use them in the weekly list. I know that submitting it doesn't mean it will be part of the list.</span></label>
        <button class="btn blue" type="submit">Submit this sale</button>
        <div class="msg" id="saleMsg" role="status" aria-live="polite"></div>
      </form>
    </div>
  </section>"""
    return page("submit-a-sale", "Submit an Estate Sale | Black Estate Sales",
                "Families and estate sale companies can send an upcoming sale to be considered for the Black Estate Sales weekly list.",
                "living-room-oakland.jpg", main)


for c in CITIES:
    (ROOT / f'{c["slug"]}.html').write_text(city_page(c))
(ROOT / "family-help.html").write_text(help_page())
(ROOT / "submit-a-sale.html").write_text(submit_page())
urls = [""] + ["family-help", "submit-a-sale"] + [c["slug"] for c in CITIES]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
