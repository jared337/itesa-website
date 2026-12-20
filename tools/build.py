"""
ITESA site builder.

Keeps shared, crawlable HTML in sync across every page:
  - <head> SEO block: title, description, canonical, Open Graph, Twitter, JSON-LD
  - header / footer / event logos / partner logos
  - "In short" answer block (AEO) and FAQ section, with matching FAQPage schema

Usage (from the project folder):
    python tools/build.py

Each page holds marker comments such as <!-- build:header --> ... <!-- /build:header -->.
Everything between a pair of markers is regenerated on each run, so edit the content
in this file (PAGES, FAQS, partials) rather than inside the markers.
"""

import html
import json
import re
from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from industries import HUB, INDUSTRIES  # noqa: E402
from products import PRODUCT_PAGES  # noqa: E402
from posts import NEWS, POSTS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://itesa.com.au"
PHONE_DISPLAY = "1300 418 637"
PHONE_INTL = "+61-1300-418-637"
EMAIL = "info@itesa.com.au"
ADDRESS = {
    "postOfficeBoxNumber": "PO Box 408",
    "addressLocality": "Gisborne",
    "addressRegion": "VIC",
    "postalCode": "3437",
    "addressCountry": "AU",
}
POSTAL = "PO Box 408, Gisborne Post Office, Gisborne VIC 3437"
ASSET_VERSION = "17"

e = html.escape


def url(path):
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    return SITE + "/" + path


# --------------------------------------------------------------------------
# Page content
# --------------------------------------------------------------------------

PAGES = {
    "index.html": {
        "key": "home",
        "name": "Home",
        "title": "ITESA | Sensor Towers, People Counting & Event Lighting",
        "description": "ITESA supplies portable sensor towers, people counting, battery event lighting and diesel-free power across Australia, connected to Place Performance.",
        "image": "assets/img/photos/park-festival-day.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "What does ITESA do?",
            "a": [
                "ITESA is a Melbourne-based company operating Australia-wide, specialising in the supply, deployment and support of technology for smarter places and events.",
                "We provide portable sensor towers, people, cyclist and vehicle counting systems, battery-powered event lighting and portable power solutions. From temporary event installations to permanent infrastructure, we deliver the hardware, integration and on-the-ground support needed to make it work.",
                "Through Place Performance, collected data is transformed into live information, reporting and actionable insights for councils, venues, businesses and event organisers.",
                "We bring the hardware, technology and intelligence together to help places perform better.",
            ],
            "facts": [
                ("Based in", "Melbourne region, warehouse in Gisborne VIC"),
                ("Coverage", "Supply, installation and support Australia-wide"),
                ("Hardware", "Sensor towers, people counters, IoT sensors, light towers, portable power"),
                ("Measures", "People, cyclists, vehicles, occupancy and movement"),
                ("Options", "Purchase, hire or fully managed deployment"),
                ("Platform", "Place Performance analytics"),
            ],
        },
        "faq_title": "Frequently asked questions",
        "faqs": [
            ("What does ITESA do?",
             "ITESA supplies, deploys and supports the technology that makes places and events smarter, more efficient and greener. That includes portable sensor towers, people, cyclist and vehicle counting systems, IoT sensors, battery-powered event lighting and portable power. Data from ITESA hardware flows into the Place Performance platform for live reporting and insights."),
            ("What is Place Performance and how does it relate to ITESA?",
             "Place Performance is the software and analytics platform that helps organisations see, understand and manage their places. ITESA provides the hardware and infrastructure underneath it: the towers, sensors, lighting and power. Together they give you one connected path from sensor to insight."),
            ("Can I buy ITESA's sensor towers outright?",
             "Yes. The G-COMIN GD-300 and GD-500 towers that ITESA uses at its own events are available to purchase. You can buy a tower on its own or as a package with configured sensors, batteries and Place Performance."),
            ("Does ITESA hire equipment for events?",
             "Yes. ITESA offers short-term hire of counting systems, sensor towers and battery lighting for events, exhibitions and pop-ups. We can install and run the equipment, or train your team to deploy it."),
            ("What can ITESA measure?",
             "ITESA measures people, cyclists and vehicles, including counts, occupancy, direction and movement. We work in buildings, venues, parks, trails, streets and public spaces, choosing the sensing technology to suit each environment."),
            ("Does ITESA identify individual people?",
             "No. ITESA's approach is to measure the place, not the person. Solutions are designed to count activity rather than identify individuals. Where the technology supports it, data is processed at the edge to minimise collection."),
            ("Do the towers need mains power or cabling?",
             "No. The towers run on swappable battery packs, and the GD-500 adds solar-assisted charging. There's no need for trenching, fixed poles or a generator, so they can go up in minutes at temporary or remote sites."),
            ("Where does ITESA operate?",
             "ITESA is a Melbourne-based company with its warehouse in Gisborne, Victoria. We supply, install and support equipment Australia-wide."),
            ("Which events has ITESA worked on?",
             "ITESA has counted and measured attendance at festivals, council events, carols nights and community gatherings across Australia, including Sustainable BNE Festival, The Man from Snowy River Bush Festival, Sunshine Lunar New Year, Spudfest, Ballarat Heritage Festival and Ballarat Begonia Festival."),
        ],
    },
    "towers.html": {
        "key": "towers",
        "name": "Sensor Towers",
        "title": "GD-300 & GD-500 Portable Sensor Towers | ITESA",
        "description": "Buy or hire G-COMIN GD-300 and GD-500 battery sensor towers in Australia. Masts up to 5 m for radar, people counting and cameras.",
        "image": "assets/img/photos/festival-sensor-tripod.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "What is a portable sensor tower?",
            "a": [
                "A portable sensor tower is a free-standing, battery-powered mast that holds sensors such as radar, people counters or cameras at height. It needs no fixed pole, trenching or mains power.",
                "ITESA supplies two G-COMIN models. The 9 kg GD-300 reaches up to 3.1 m and suits radar and counting. The GD-500 reaches up to 5 m and adds solar-assisted charging and three battery packs for longer and remote deployments.",
            ],
            "facts": [
                ("GD-300 weight", "9.0 kg"),
                ("GD-300 height", "Up to 3.1 m"),
                ("GD-300 batteries", "Up to 2 packs"),
                ("Runtime", "About 6–150+ hours, depending on load"),
                ("GD-500 height", "Up to 5.0 m"),
                ("GD-500 power", "3 × D24-500 packs, solar-assisted"),
            ],
        },
        "faq_title": "Sensor tower FAQs",
        "faqs": [
            ("What's the difference between the GD-300 and the GD-500?",
             "The GD-300 is a 9 kg, three-section mast that reaches up to 3.1 m and takes up to two battery packs. It's ideal for radar, gates and paths. The GD-500 reaches up to 5 m, carries three D24-500 battery packs and adds solar-assisted charging. That makes it better for wide-area coverage, multiple devices and long or remote deployments."),
            ("How long does the battery last?",
             "Runtime ranges from about 6 hours to more than 150 hours. It depends on what's mounted on the tower and how many battery packs it carries. Low-draw sensors such as counters and radar run longest. The GD-500's solar-assisted charging extends runtime further on remote sites."),
            ("What can I mount on a tower?",
             "The towers support compatible DC-powered devices, including radar units, people and vehicle counters, cameras, warning signs and speakers. ITESA confirms compatibility and configures the mounting for your devices before delivery."),
            ("How tall are the towers?",
             "The GD-300 mast adjusts up to 3.1 metres. The GD-500 mast adjusts up to 5.0 metres."),
            ("Can one person set up a GD-300?",
             "Yes. The GD-300 weighs 9 kg and folds into a single unit, so it's designed to be carried and set up by one person."),
            ("Can I hire a tower instead of buying one?",
             "Yes. Both towers are available to purchase or hire. ITESA can also deliver a fully managed deployment, where we install, run and collect the equipment for you."),
            ("Do the towers work with Place Performance?",
             "Yes. When supplied with ITESA sensors, towers are configured to report into Place Performance, so counts and occupancy appear in dashboards and live mobile reports from day one."),
            ("Who makes the GD-300 and GD-500?",
             "Both towers are part of the MateGo series made by G-COMIN, one of ITESA's technology partners. ITESA provides local supply, deployment and support in Australia."),
            ("Do you install and support the towers?",
             "Yes. ITESA offers site assessment, installation, commissioning, training and ongoing local support Australia-wide."),
        ],
    },
    "lighting.html": {
        "key": "lighting",
        "name": "Light Towers",
        "title": "Battery Light Towers: TL-600, TL-500 Hire & Sales | ITESA",
        "description": "Hire or buy G-COMIN TL-600 and TL-500 battery light towers and TL-300 and PL-300 work lights in Australia. Silent, diesel-free event lighting.",
        "image": "assets/img/photos/concert-crowd-night.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "Why use battery light towers instead of diesel?",
            "a": [
                "Battery LED light towers run silently, with no exhaust and no refuelling, so they suit residential areas, parks and night events.",
                "ITESA stocks the G-COMIN TL-600 and TL-500 mobile light towers and the TL-300 and PL-300 work lights. They're compact enough for event teams to deploy themselves, which cuts labour and delivery costs. Other G-COMIN models can be supplied on request.",
            ],
            "facts": [
                ("Options", "Hire or purchase"),
                ("Fuel", "None, battery-powered"),
                ("Noise", "No engine noise"),
                ("Stocked", "TL-600, TL-500 light towers; TL-300, PL-300 work lights"),
                ("On request", "TL-400, TL-200, TL-100, PL-200, PS-200, PTZ lights"),
                ("Batteries", "Interchangeable across G-COMIN equipment"),
                ("Deployment", "Self-deploy or ITESA-installed"),
            ],
        },
        "faq_title": "Light tower FAQs",
        "faqs": [
            ("Which light towers does ITESA offer?",
             "ITESA stocks the G-COMIN TL-600 (70V, up to 105,000 lm and a 6.0 m mast) and TL-500 (24V, up to 65,000 lm and a 5.3 m mast) mobile light towers, plus the TL-300 and PL-300 portable work lights. The TL-400, TL-200, TL-100, PL-200, PS-200 and PTZ lights can be supplied on request."),
            ("Can I hire battery light towers for a single event?",
             "Yes. ITESA hires battery LED light towers and work lights for single events, multi-day festivals and seasonal programs. Units arrive charged and ready to deploy."),
            ("Can our own event team set up the lights?",
             "Yes. The units are compact and portable, so event crews can deploy and pack them down without a specialist operator. ITESA gives your team a quick handover and is on call if you need help."),
            ("How long do battery light towers run?",
             "Runtime depends on the model, the light output you use and the battery configuration. ITESA sizes batteries to your event hours and can supply spare packs, so lights can be kept running by swapping packs."),
            ("Are battery lights suitable for residential areas and parks?",
             "Yes. With no engine noise or exhaust, battery lighting suits residential streets, parks, foreshores and late-night operations, where diesel towers can cause complaints."),
            ("Can the same batteries run lighting and sensor towers?",
             "Yes. G-COMIN uses an interchangeable battery system across its towers, lights and work lights. One charged pack can do either job, so you need fewer chargers and spares."),
            ("Can I buy lighting rather than hire it?",
             "Yes. Venues, councils and event companies with repeat programs can buy a fleet of G-COMIN lighting and batteries from ITESA."),
            ("What information do you need for a lighting quote?",
             "Send us the event date, location, hours of operation and a site plan showing the areas to light, such as entries, paths, car parks and back-of-house. We'll recommend units, positions and battery quantities."),
        ],
    },
    "power.html": {
        "key": "power",
        "name": "Event Power",
        "title": "Event Power: Battery Alternative to Diesel Generators | ITESA",
        "description": "Portable battery power for events: quieter, no exhaust at the point of use and no refuelling. ITESA's solution is coming soon. Register your interest.",
        "image": "assets/img/photos/festival-crowd-day.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "Can battery power replace a diesel generator at events?",
            "a": [
                "For many event applications, yes. Stalls, information booths, ticketing systems, small PA setups and event lighting can often operate using portable battery power instead of traditional diesel generators.",
                "The result is quieter operation, no exhaust emissions at the point of use and no need for regular fuel deliveries or refuelling.",
                "ITESA is currently finalising its portable battery power solution with its manufacturing partner. We're inviting councils, event organisers and equipment operators to register their interest ahead of its release.",
                "Interested in a cleaner way to power your next event? Get in touch with ITESA to register your interest.",
            ],
            "facts": [
                ("Status", "Coming soon"),
                ("For", "Events, markets, activations, temporary sites"),
                ("Benefits", "Silent, no fuel, no on-site emissions"),
                ("Register", f"{EMAIL} or {PHONE_DISPLAY}"),
            ],
        },
        "faq_title": "Event power FAQs",
        "faqs": [
            ("When will ITESA's battery power stations be available?",
             "ITESA has chosen the device and is in final discussions with the manufacturer. Register your interest and you'll be among the first to receive specifications, pricing and availability."),
            ("What can a battery power station run at an event?",
             "Typical uses include food and market stalls, information booths, ticketing, PA and audio, lighting, site offices and monitoring equipment. Tell us your loads and hours, and we'll confirm what the system can support once specifications are released."),
            ("Will battery power replace every generator?",
             "Not always. It depends on the size of the load and how long it runs. ITESA will assess your power plan and identify where battery power can replace diesel, and where a hybrid approach makes more sense."),
            ("Why choose battery power over a diesel generator?",
             "Battery power is silent, produces no exhaust at the point of use and needs no fuel deliveries or refuelling. That makes it safer and more pleasant near crowds, and it supports council and organiser sustainability goals."),
            ("How do I register my interest?",
             f"Use the contact form, email {EMAIL} or call {PHONE_DISPLAY}. Let us know how you use generators today, and we'll contact you first when the product is ready."),
        ],
    },
    "place-performance.html": {
        "key": "platform",
        "name": "Place Performance",
        "title": "Place Performance: Place Intelligence Analytics | ITESA",
        "description": "Place Performance turns people, cyclist and vehicle counts into live dashboards, occupancy and insights for councils, venues and events.",
        "image": "assets/img/place-performance/place-site.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "What is Place Performance?",
            "a": [
                "Place Performance is the software and analytics platform that helps organisations see, understand and manage their places.",
                "It turns counts from ITESA sensors into live dashboards, mobile reports and trend insights. Those counts cover people, cyclists, vehicles and occupancy. Councils, venues and event organisers use them to plan, operate and invest based on measured evidence.",
            ],
            "facts": [
                ("Data", "Counts, occupancy, movement, peaks, trends"),
                ("Views", "Dashboards and live mobile reports"),
                ("Privacy", "Measures activity, not identities"),
                ("Hardware", "ITESA towers and sensors"),
                ("Reports", "PDF, CSV and scheduled reports"),
                ("Devices", "Status, uptime and alerts per sensor"),
            ],
        },
        "faq_title": "Place Performance FAQs",
        "faqs": [
            ("What is place intelligence?",
             "Place intelligence is understanding how a place is actually used: how many people, cyclists and vehicles pass through, when it's busiest, how spaces are occupied and how this changes over time. It's built from measured data rather than estimates."),
            ("Does Place Performance identify people?",
             "No. Place Performance is built around measuring activity, not identifying individuals. Where the sensing technology supports it, data is processed at the edge, so only the counts and movement data needed are collected."),
            ("Can I see live data during an event?",
             "Yes. Event staff can watch entries, exits and current occupancy update live on a mobile report, so they can manage capacity as the day unfolds."),
            ("What insights does Place Performance provide?",
             "It shows patterns and recurring activity, peak periods, space utilisation, movement through spaces and changes over time. That supports planning, operations, investment decisions and place management."),
            ("Which hardware works with Place Performance?",
             "ITESA's sensor towers and counting sensors are configured to report into Place Performance. ITESA selects the sensing technology, such as 3D vision, radar or traffic detection, to suit each environment."),
            ("Can I export and schedule reports?",
             "Yes. Place Performance produces reports such as a weekly visitation summary covering visitors, daily averages, occupancy, dwell time, peak periods and week-on-week change. Reports can be exported as PDF or CSV, or scheduled to arrive automatically."),
            ("How do I know my sensors are working?",
             "Every device has its own record showing status, last report, location on the floorplan, 30-day uptime history and configuration. Alerts flag a device that stops reporting, so problems are fixed before data is lost."),
            ("Can I ask questions about my data?",
             "Yes. Place Performance includes Ask AI, so you can ask questions about your places in plain English instead of building reports by hand."),
            ("Who uses Place Performance?",
             "Councils, event organisers, venues, universities, libraries and community facilities, and managers of parks, trails, streets and precincts."),
            ("How do I get started?",
             f"Book a demo through the contact page or call {PHONE_DISPLAY}, or visit placeperformance.ai. We'll look at what you need to understand and recommend the right hardware and set-up."),
        ],
    },
    "about.html": {
        "key": "about",
        "name": "About",
        "title": "About ITESA | Technology for Smarter Places, Melbourne",
        "description": "ITESA is a Melbourne-based technology and infrastructure company supplying people counting, sensor towers, event lighting and portable power Australia-wide.",
        "image": "assets/img/photos/park-festival-day.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "Who is ITESA?",
            "a": [
                "ITESA is an Australian technology and infrastructure company based in Melbourne, servicing customers Australia-wide.",
                "We design, supply, install and support technology and infrastructure that help places operate smarter, more efficiently and sustainably. Our solutions include people, cyclist and vehicle counting, portable sensor towers, battery-powered event lighting and clean portable power.",
                "ITESA is technology independent, working with a range of specialist technology partners to deliver the right solution for each application. Our technology ecosystem includes Rayven, Viscando, SensMax, G-COMIN, FootfallCam and Milesight.",
                "We also work alongside Place Performance, connecting sensing technology and physical infrastructure with live data, analytics and actionable insights.",
            ],
            "facts": [
                ("Warehouse", "Gisborne, Victoria"),
                ("Postal", "PO Box 408, Gisborne VIC 3437"),
                ("Coverage", "Australia-wide"),
                ("Sectors", "Councils, events, venues, retail, universities, libraries"),
                ("Outdoors", "Parks, trails, streets and precincts"),
                ("Partners", "Rayven, Viscando, SensMax, G-COMIN, FootfallCam, Milesight"),
            ],
        },
        "faq_title": "About ITESA FAQs",
        "faqs": [
            ("Where is ITESA based?",
             f"ITESA is a Melbourne-based company with its warehouse in Gisborne, Victoria. Our postal address is {POSTAL}. We supply, install and support projects across Australia. Call {PHONE_DISPLAY} or email {EMAIL}."),
            ("Which industries does ITESA work with?",
             "ITESA works with local councils, event organisers, retail, hospitality, universities, libraries and community facilities, and the managers of parks, open spaces, trails, cycling routes, streets and precincts."),
            ("Is ITESA tied to one technology brand?",
             "No. ITESA is technology independent. We start with what you need to understand and select the sensing technology to suit the environment, working with specialist partners including Rayven, Viscando, SensMax, G-COMIN, FootfallCam and Milesight."),
            ("Can I buy ITESA's equipment outright?",
             "Yes. By moving to standardised, modular sensor towers and hardware, ITESA now offers equipment to purchase, own and operate yourself. You can also engage ITESA for deployment and support, and connect to Place Performance for ongoing analytics and reporting."),
            ("What support does ITESA provide after installation?",
             "ITESA provides commissioning, training, maintenance, servicing and ongoing local technical support. As your needs change, systems can be expanded or adjusted without starting again."),
        ],
    },
    "contact.html": {
        "key": "contact",
        "name": "Contact",
        "title": "Contact ITESA | Quotes for Towers, Counting & Lighting",
        "description": f"Contact ITESA on {PHONE_DISPLAY} or {EMAIL} for quotes on sensor towers, people counting, event lighting hire and battery power anywhere in Australia.",
        "image": "assets/img/photos/park-festival-day.jpg",
        "answer": {
            "eyebrow": "In short",
            "q": "How do I get a quote from ITESA?",
            "a": [
                f"Call {PHONE_DISPLAY}, email {EMAIL} or use the form on this page.",
                "Tell us the location, the dates, what you need to measure, light or power, and whether you want to buy, hire or have ITESA run it. We'll come back with recommended hardware and pricing options.",
            ],
            "facts": [
                ("Phone", PHONE_DISPLAY),
                ("Email", EMAIL),
                ("Warehouse", "Gisborne, Victoria"),
                ("Postal", "PO Box 408, Gisborne VIC 3437"),
                ("Coverage", "Australia-wide"),
            ],
        },
        "faq_title": "Enquiry FAQs",
        "faqs": [
            ("What should I include in my enquiry?",
             "Include the site or event location, dates and hours, the number of entries or areas, what you want to measure, light or power, and whether you'd prefer to buy, hire or have ITESA manage it. A site plan helps us quote accurately."),
            ("Can I hire equipment for a single event?",
             "Yes. Sensor towers, counting systems and battery lighting are all available for short-term hire, including one-day events."),
            ("Does ITESA work outside Victoria?",
             "Yes. ITESA is based in Melbourne and supplies, installs and supports projects Australia-wide."),
            ("Can ITESA assess my site before quoting?",
             "Yes. We start by understanding what you need to measure. Then we look at coverage, power, connectivity and privacy at your site before recommending hardware."),
        ],
    },
}

CHEVRON = '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'

# (label, id, page keys that mark it active, columns, items[(href, title, text)], footer link or None)
MENUS = [
    ("Hardware", "hardware", {"towers", "lighting", "power", "counters", "iot"}, 2, [
        ("towers.html", "Sensor Towers", "GD-300 and GD-500 portable battery masts"),
        ("people-counters.html", "People Counters", "FootfallCam and Milesight 3D counters"),
        ("lighting.html", "Light Towers", "TL-600, TL-500 and work lights for hire or sale"),
        ("iot-sensors.html", "IoT Sensors", "Milesight EM300 LoRaWAN sensors"),
        ("power.html", "Event Power", "Battery power for events. Coming soon"),
    ], ("towers.html#compare", "Compare GD-300 and GD-500")),
    ("Software", "software", {"platform"}, 1, [
        ("place-performance.html", "Place Performance", "The platform to see, understand and manage places"),
        ("place-performance.html#inside", "Dashboards &amp; reports", "Live occupancy, visitation reports and device health"),
        ("https://placeperformance.ai/", "placeperformance.ai ↗", "Visit the Place Performance website"),
    ], None),
    ("Industries", "industries", {"industries"}, 2,
        [(i["file"], i["short"], i["menu"]) for i in INDUSTRIES],
        ("industries.html", "All industries")),
]

NAV_AFTER = [
    ("news/", "News", "news"),
    ("about.html", "About", "about"),
]

EVENTS = [
    ("sustainable-bne-festival.jpg", "Sustainable BNE Festival", "contain"),
    ("man-from-snowy-river.png", "The Man from Snowy River Bush Festival", "contain"),
    ("sunshine-lunar-new-year.png", "Sunshine Lunar New Year", ""),
    ("spudfest.webp", "Spudfest", ""),
    ("ballarat-heritage-festival.jpg", "Ballarat Heritage Festival", "contain"),
    ("ballarat-begonia-festival.jpg", "Ballarat Begonia Festival", ""),
    ("halloween-2024.jpg", "Halloween 2024", ""),
    ("be-bold-2025.jpg", "Be Bold 2025", ""),
]

PARTNERS = [
    ("https://www.co-ming.com/", None, "G-COMIN"),
    ("https://www.rayven.io/", "rayven.webp", "Rayven"),
    ("https://viscando.com/", "viscando.png", "Viscando"),
    ("https://sensmax.eu/", "sensmax.png", "SensMax"),
    ("https://www.footfallcam.com/", "footfallcam.svg", "FootfallCam"),
    ("https://www.milesight.com/", "milesight.png", "Milesight"),
]

PRODUCTS = [
    {
        "id": "gd-300",
        "name": "G-COMIN GD-300 Portable Sensor Tower",
        "description": "Lightweight, battery-powered three-section equipment mast for radar, people counting and other DC-powered field devices. 9.0 kg, up to 3.1 m, up to two battery packs, approx. 6–150+ hours runtime depending on load.",
        "image": "assets/img/products/gd-300.webp",
        "mpn": "GD-300",
        "props": [("Net weight", "9.0 kg"), ("Maximum mast height", "3.1 m"), ("Battery packs", "Up to 2"), ("Runtime", "6–150+ hours depending on load")],
    },
    {
        "id": "gd-500",
        "name": "G-COMIN GD-500 Portable Power Mast",
        "description": "Portable power and equipment mast with solar-assisted charging and three D24-500 battery packs, reaching up to 5.0 m for wide-area monitoring, sensing and communications.",
        "image": "assets/img/products/gd-500.webp",
        "mpn": "GD-500",
        "props": [("Maximum mast height", "5.0 m"), ("Battery packs", "3 × D24-500"), ("Charging", "Solar-assisted")],
    },
]


# --------------------------------------------------------------------------
# Partials
# --------------------------------------------------------------------------

def head_block(file, p):
    canonical = url(file)
    img = SITE + "/" + p["image"]
    org = {
        "@type": "Organization",
        "@id": SITE + "/#org",
        "name": "ITESA",
        "url": SITE + "/",
        "logo": SITE + "/assets/img/itesa-logo.svg",
        "image": SITE + "/assets/img/photos/park-festival-day.jpg",
        "description": "ITESA supplies, deploys and supports portable sensor towers, people, cyclist and vehicle counting, battery event lighting and clean portable power, connected to the Place Performance platform.",
        "telephone": PHONE_INTL,
        "email": EMAIL,
        "address": {"@type": "PostalAddress", **ADDRESS},
        "areaServed": {"@type": "Country", "name": "Australia"},
        "knowsAbout": ["People counting", "Crowd counting", "Pedestrian and cyclist counting", "Vehicle counting",
                       "Portable sensor towers", "Battery LED light towers", "Place intelligence", "Event attendance measurement"],
    }
    graph = [
        org,
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "ITESA", "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-AU"},
        {"@type": "WebPage", "@id": canonical + "#webpage", "url": canonical, "name": p["title"], "description": p["description"],
         "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#org"}, "inLanguage": "en-AU",
         "dateModified": date.today().isoformat(),
         "primaryImageOfPage": {"@type": "ImageObject", "url": img}},
    ]
    if file != "index.html":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        ] + ([{"@type": "ListItem", "position": 2, "name": p["parent"][1], "item": url(p["parent"][0])}] if p.get("parent") else []) + [
            {"@type": "ListItem", "position": 3 if p.get("parent") else 2, "name": p["name"], "item": canonical},
        ]})
    graph.append({"@type": "FAQPage", "@id": canonical + "#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]
    ]})
    if file == "towers.html":
        for pr in PRODUCTS:
            graph.append({
                "@type": "Product", "@id": canonical + "#" + pr["id"], "name": pr["name"], "description": pr["description"],
                "image": SITE + "/" + pr["image"], "mpn": pr["mpn"], "brand": {"@type": "Brand", "name": "G-COMIN"},
                "additionalProperty": [{"@type": "PropertyValue", "name": n, "value": v} for n, v in pr["props"]],
            })
    if file == "industries.html":
        graph.append({"@type": "ItemList", "name": "Industries ITESA serves", "itemListElement": [
            {"@type": "ListItem", "position": n + 1, "name": i["name"], "url": url(i["file"])} for n, i in enumerate(INDUSTRIES)
        ]})
    if p.get("industry"):
        i = p["industry"]
        graph.append({"@type": "Service", "@id": canonical + "#service", "name": i["keyword"], "serviceType": i["keyword"],
                      "description": p["description"], "url": canonical,
                      "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "Australia"},
                      "audience": {"@type": "Audience", "audienceType": i["name"]},
                      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Hardware and software", "itemListElement": [
                          {"@type": "Offer", "itemOffered": {"@type": "Thing", "name": a, "description": b}} for a, b, _ in i["hardware"]]}})
        graph.append({"@type": "HowTo", "@id": canonical + "#how-it-works", "name": f"How ITESA sets up {i['keyword'].lower()}",
                      "step": [{"@type": "HowToStep", "position": n + 1, "name": a, "text": b, "url": canonical + "#how-it-works"}
                               for n, (a, b) in enumerate(i["steps"])]})
        graph.append({"@type": "DefinedTermSet", "@id": canonical + "#terms", "name": f"{i['name']} key terms",
                      "hasDefinedTerm": [{"@type": "DefinedTerm", "name": a, "description": b} for a, b in i["terms"]]})
    if p.get("product_page"):
        pp = p["product_page"]
        folder = "counters" if pp["key"] == "counters" else "iot"
        for b in pp["brands"]:
            brand = "FootfallCam" if "FootfallCam" in b["name"] else "Milesight"
            for img, alt, tag, name, desc, specs in b["products"]:
                graph.append({"@type": "Product", "name": f"{brand} {name}", "description": desc,
                              "image": f"{SITE}/assets/img/products/{folder}/{img}", "brand": {"@type": "Brand", "name": brand},
                              "category": html.unescape(tag)})
    if p.get("post"):
        po = p["post"]
        graph.append({"@type": "BlogPosting", "@id": canonical + "#article", "headline": po["h1"],
                      "description": p["description"], "datePublished": po["date"], "dateModified": po["date"],
                      "image": img, "url": canonical, "mainEntityOfPage": {"@id": canonical + "#webpage"},
                      "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-AU"})
    if file == NEWS["file"]:
        graph.append({"@type": "ItemList", "name": "ITESA news and guides", "itemListElement": [
            {"@type": "ListItem", "position": n + 1, "name": po["h1"], "url": url(po["file"])} for n, po in enumerate(POSTS)]})
    if file == "lighting.html":
        graph.append({"@type": "Service", "name": "Battery LED event lighting hire and sales", "serviceType": "Event lighting hire",
                      "provider": {"@id": SITE + "/#org"}, "areaServed": {"@type": "Country", "name": "Australia"}})
    if file == "place-performance.html":
        graph.append({"@type": "Service", "name": "Place Performance place intelligence and people counting analytics",
                      "serviceType": "People counting analytics", "provider": {"@id": SITE + "/#org"},
                      "areaServed": {"@type": "Country", "name": "Australia"}})

    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    return f"""
  <title>{e(p["title"])}</title>
  <meta name="description" content="{e(p["description"])}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#07090a">
  <link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="ITESA">
  <meta property="og:locale" content="en_AU">
  <meta property="og:title" content="{e(p["title"])}">
  <meta property="og:description" content="{e(p["description"])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{img}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(p["title"])}">
  <meta name="twitter:description" content="{e(p["description"])}">
  <meta name="twitter:image" content="{img}">
  <script type="application/ld+json">
{ld}
  </script>
  """


def header_block(p):
    parts = []
    for label, mid, keys, cols, items, foot in MENUS:
        active = p["key"] in keys
        links = "".join(
            f'\n              <a class="menu-link" href="{h}"'
            + (' target="_blank" rel="noopener"' if h.startswith("http") else "")
            + f'><b>{title}</b><span>{text}</span></a>'
            for h, title, text in items
        )
        footer = f'\n            <a class="menu-foot" href="{foot[0]}">{foot[1]} <span class="arrow">→</span></a>' if foot else ""
        parts.append(f"""
          <div class="nav-item has-menu{' active' if active else ''}">
            <button class="nav-link" type="button" aria-expanded="false" aria-controls="menu-{mid}">{label}{CHEVRON}</button>
            <div class="menu cols-{cols}" id="menu-{mid}">
              <div class="menu-grid">{links}
              </div>{footer}
            </div>
          </div>""")
    for h, label, k in NAV_AFTER:
        parts.append(f'\n          <a class="nav-link" href="{h}"' + (' aria-current="page"' if k == p["key"] else "") + f">{e(label)}</a>")
    links = "".join(parts)
    return f"""
  <div class="topbar">
    <div class="container">
      <span class="hide-sm">Sensor towers, people counting, lighting and portable power, Australia-wide</span>
      <div class="links">
        <a href="tel:1300418637">{PHONE_DISPLAY}</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
  </div>
  <header class="site-header">
    <div class="container">
      <a class="logo" href="index.html" aria-label="ITESA home"><img src="assets/img/itesa-logo.svg" alt="ITESA" width="132" height="30"></a>
      <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="site-nav">
        <span></span><span></span><span></span>
      </button>
      <nav class="nav" id="site-nav" aria-label="Main">{links}
          <a class="btn btn-primary" href="contact.html">Get a quote <span class="arrow">→</span></a>
      </nav>
    </div>
  </header>
  """


def footer_block():
    return f"""
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <a class="logo" href="index.html" aria-label="ITESA home"><img src="assets/img/itesa-logo.svg" alt="ITESA" width="148" height="34"></a>
          <p class="tagline">The hardware and infrastructure that make places smarter, more efficient and greener. Powering the Place Performance platform.</p>
        </div>
        <div>
          <h4>Hardware</h4>
          <ul>
            <li><a href="towers.html#gd-300">GD-300 Sensor Tower</a></li>
            <li><a href="towers.html#gd-500">GD-500 Power Mast</a></li>
            <li><a href="people-counters.html">People Counters</a></li>
            <li><a href="iot-sensors.html">IoT Sensors</a></li>
            <li><a href="lighting.html">Light Towers</a></li>
            <li><a href="power.html">Event Power</a></li>
          </ul>
        </div>
        <div>
          <h4>Industries</h4>
          <ul>{"".join(f'<li><a href="{i["file"]}">{e(i["short"])}</a></li>' for i in INDUSTRIES)}</ul>
        </div>
        <div>
          <h4>Company</h4>
          <ul>
            <li><a href="place-performance.html">Place Performance</a></li>
            <li><a href="about.html">About ITESA</a></li>
            <li><a href="news/">News &amp; guides</a></li>
            <li><a href="contact.html">Contact &amp; quotes</a></li>
          </ul>
        </div>
        <div>
          <h4>Contact</h4>
          <address>
            <ul>
              <li><a href="tel:1300418637">{PHONE_DISPLAY}</a></li>
              <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
              <li>PO Box 408<br>Gisborne VIC 3437</li>
            </ul>
          </address>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© {date.today().year} ITESA. All rights reserved.</span>
        <span>Supply · Deployment · Support, Australia-wide</span>
      </div>
    </div>
  </footer>
  """


def events_block():
    def tiles(hidden):
        return "".join(
            f'<div class="event-logo{" " + fit if fit else ""}"><img src="assets/img/events/{f}" alt="{"" if hidden else e(alt)}" loading="lazy"></div>'
            for f, alt, fit in EVENTS
        )
    return f"""
      <div class="marquee"><div class="marquee-track">{tiles(False)}<div style="display:contents" aria-hidden="true">{tiles(True)}</div></div></div>
      """


def partners_block():
    items = "".join(
        f'<a href="{h}" target="_blank" rel="noopener" aria-label="{e(n)}">'
        + (f'<img src="assets/img/partners/{img}" alt="{e(n)}" loading="lazy">' if img else f'<span class="gcomin">{e(n)}</span>')
        + "</a>"
        for h, img, n in PARTNERS
    )
    return f'\n          <div class="partners">{items}</div>\n          '


def answer_block(p):
    a = p["answer"]
    paras = "".join(f"\n            <p>{e(x)}</p>" for x in a["a"])
    facts = "".join(f"\n              <div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in a["facts"])
    return f"""
    <section class="answer" aria-labelledby="answer-title">
      <div class="container answer-grid">
        <div class="reveal">
          <div class="eyebrow">{e(a["eyebrow"])}</div>
          <h2 id="answer-title">{e(a["q"])}</h2>{paras}
        </div>
        <div class="facts reveal">
          <h3>Key facts</h3>
          <dl>{facts}
          </dl>
        </div>
      </div>
    </section>
    """


def faq_block(p):
    items = "".join(
        f"""
          <details class="faq-item"{" open" if i == 0 else ""}>
            <summary><h3>{e(q)}</h3><span class="faq-icon" aria-hidden="true"></span></summary>
            <div class="faq-answer"><p>{e(a)}</p></div>
          </details>"""
        for i, (q, a) in enumerate(p["faqs"])
    )
    return f"""
    <section class="faq-section" id="faq" aria-labelledby="faq-title">
      <div class="container faq-grid">
        <div class="faq-intro reveal">
          <div class="eyebrow">FAQ</div>
          <h2 id="faq-title">{e(p["faq_title"])}</h2>
          <p>Can't find your answer? Call <a href="tel:1300418637">{PHONE_DISPLAY}</a> or <a href="contact.html">send us your question</a>.</p>
        </div>
        <div class="faq-list reveal">{items}
        </div>
      </div>
    </section>
    """



# --------------------------------------------------------------------------
# Generated pages: industries hub + one page per industry
# --------------------------------------------------------------------------

PAGE_TOP = """<!DOCTYPE html>
<html lang="en-AU">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
<!-- build:head --><!-- /build:head -->  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css?v=4">
</head>
<body data-page="industries">
  <!-- generated by tools/build.py from tools/industries.py: edit there, not here -->
  <!-- build:header --><!-- /build:header -->

  <main>
"""

PAGE_BOTTOM = """
    <!-- build:faq --><!-- /build:faq -->

    <section>
      <div class="container">
        <div class="callout reveal">
          <div>
            <h2>{cta_h}</h2>
            <p>{cta_p}</p>
          </div>
          <div class="actions">
            <a class="btn btn-primary" href="contact.html?interest=People%20counting">Talk to us <span class="arrow">→</span></a>
            <a class="btn btn-ghost" href="tel:1300418637">Call {phone}</a>
          </div>
        </div>
      </div>
    </section>
  </main>

  <!-- build:footer --><!-- /build:footer -->

  <script src="js/main.js?v=4"></script>
</body>
</html>
"""


def other_industries(current=None):
    links = "".join(
        f'<a href="{i["file"]}"{' aria-current="page"' if i is current else ""}>{e(i["short"])}</a>'
        for i in INDUSTRIES
    )
    return f"""
    <section class="industry-links-band">
      <div class="container">
        <div class="label">{"Other industries" if current else "Industries"}</div>
        <div class="industry-links">{links}<a href="industries.html">All industries →</a></div>
      </div>
    </section>
"""


def industry_page(i):
    measure = "".join(
        f"""
          <div class="measure reveal"><span class="num">{n + 1:02d}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>"""
        for n, (a, b) in enumerate(i["measure"])
    )
    uses = "".join(f"\n            <li>{e(u)}</li>" for u in i["uses"])
    kit = "".join(
        f"""
            <a class="kit-card" href="{h}"><b>{e(a)}</b><span>{e(b)}</span><span class="arrow" aria-hidden="true">→</span></a>"""
        for a, b, h in i["hardware"]
    )
    why = "".join(f"\n          <p>{e(x)}</p>" for x in i["why"]["a"])
    terms = "".join(f"\n            <div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in i["terms"])
    steps = "".join(f"\n          <li class=\"step\"><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in i["steps"])
    proof = ""
    if i.get("proof"):
        proof = """
    <section class="dark" style="padding-top:0">
      <div class="container">
        <div class="section-head reveal">
          <div class="eyebrow">Proven in the field</div>
          <h2>Years of real-world event deployments.</h2>
          <p>ITESA has counted gates at festivals, council events, carols nights and community gatherings, giving organisers live occupancy on their phones throughout the day.</p>
        </div>
        <div class="stats reveal">
          <div class="stat"><b>Live</b><span>Entries, exits and occupancy on mobile</span></div>
          <div class="stat"><b>In &amp; out</b><span>Every gate counted in both directions</span></div>
          <div class="stat"><b>Any site</b><span>Towers, tripods, fences and poles</span></div>
          <div class="stat"><b>8<em>+</em></b><span>Festivals and events shown below</span></div>
        </div>
      </div>
    </section>

    <div class="logo-band">
      <div class="label">Measuring places, venues and events across Australia</div>
      <div data-events></div>
    </div>
"""
    body = f"""
    <section class="hero page-hero">
      <div class="grid-bg"></div>
      <div class="container">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="industries.html">Industries</a><span>/</span><span aria-current="page">{e(i["name"])}</span></nav>
          <h1>{i["h1"]}</h1>
          <p class="lead">{e(i["lead"])}</p>
          <div class="actions">
            <a class="btn btn-primary" href="contact.html?interest=People%20counting">Get a quote <span class="arrow">→</span></a>
            <a class="btn btn-ghost" href="place-performance.html">See Place Performance</a>
          </div>
          <p class="updated">Updated <time datetime="{date.today().isoformat()}">{date.today():%B %Y}</time></p>
        </div>
        <div class="photo-stage">
          <img src="{i["image"]}" alt="{e(i["image_alt"])}" style="object-position:{i["image_pos"]}" width="1200" height="1000" fetchpriority="high">
          <div class="cap">{e(i["caption"])}</div>
        </div>
      </div>
    </section>

    <!-- build:answer --><!-- /build:answer -->

    <section class="paper">
      <div class="container">
        <div class="section-head reveal">
          <div class="eyebrow">What you can measure</div>
          <h2>{e(i["measure_q"])}</h2>
        </div>
        <div class="measure-grid">{measure}
        </div>
      </div>
    </section>

    <section>
      <div class="container why-grid">
        <div class="reveal">
          <div class="eyebrow">Why it matters</div>
          <h2>{e(i["why"]["q"])}</h2>{why}
        </div>
        <div class="facts terms reveal">
          <h3>Key terms</h3>
          <dl>{terms}
          </dl>
        </div>
      </div>
    </section>

    <section class="dark">
      <div class="container split">
        <div class="reveal">
          <div class="eyebrow">How it's used</div>
          <h2>{e(i["uses_q"])}</h2>
          <ul class="checklist">{uses}
          </ul>
        </div>
        <div class="reveal">
          <div class="eyebrow">The right kit</div>
          <h3 class="kit-title">What hardware do you need?</h3>
          <div class="kit">{kit}
          </div>
        </div>
      </div>
    </section>

    <section id="how-it-works">
      <div class="container">
        <div class="section-head reveal">
          <div class="eyebrow">How it works</div>
          <h2>How does ITESA set up {e(i["keyword"].lower())}?</h2>
        </div>
        <ol class="steps reveal">{steps}
        </ol>
      </div>
    </section>
{proof}{other_industries(i)}"""
    return PAGE_TOP + body + PAGE_BOTTOM.format(
        cta_h=e(i["cta"]),
        cta_p="Tell us what you need to understand. We'll recommend the right sensors, towers and set-up.",
        phone=PHONE_DISPLAY)


def hub_page():
    cards = "".join(
        f"""
          <a class="use has-photo reveal" href="{i["file"]}">
            <img class="bg" src="{i["image"]}" alt="" loading="lazy" style="object-position:{i["image_pos"]}">
            <h3>{e(i["name"])}</h3>
            <p>{e(i["menu"])}.</p>
            <span class="use-more">Explore <span class="arrow">→</span></span>
          </a>"""
        for i in INDUSTRIES
    )
    body = f"""
    <section class="hero page-hero simple">
      <div class="grid-bg"></div>
      <div class="container">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">Industries</span></nav>
          <h1>Solutions for <span class="grad">different places.</span></h1>
          <p class="lead">From shop doors to remote trails, ITESA measures how people, cyclists and vehicles use places, and Place Performance turns the counts into decisions.</p>
        </div>
      </div>
    </section>

    <section class="paper">
      <div class="container">
        <div class="uses industries-grid">{cards}
        </div>
      </div>
    </section>

    <!-- build:answer --><!-- /build:answer -->

    <div class="logo-band">
      <div class="label">Measuring places, venues and events across Australia</div>
      <div data-events></div>
    </div>
"""
    return PAGE_TOP + body + PAGE_BOTTOM.format(
        cta_h="Not sure where to start?",
        cta_p="Tell us about your place. We'll recommend what to measure and the right hardware to do it.",
        phone=PHONE_DISPLAY)



def product_page(pp):
    def card(folder, img, alt, tag, name, desc, specs):
        li = "".join(f"<li>{e(s)}</li>" for s in specs)
        return f"""
          <article class="pcard reveal">
            <div class="pimg"><img src="assets/img/products/{folder}/{img}" alt="{e(alt)}" loading="lazy"></div>
            <div class="pbody">
              <div class="ptag">{tag}</div>
              <h3>{e(name)}</h3>
              <p>{e(desc)}</p>
              <ul>{li}</ul>
            </div>
          </article>"""
    folder = "counters" if pp["key"] == "counters" else "iot"
    brands = "".join(
        f"""
        <div class="brand-row reveal"><img src="{b['logo']}" alt="{e(b['name'])}"><p>{e(b['intro'])}</p></div>
        <div class="pgrid">{"".join(card(folder, *x) for x in b["products"])}
        </div>"""
        for b in pp["brands"]
    )
    steps = "".join(f"\n          <li class=\"step\"><h3>{e(a)}</h3><p>{e(b)}</p></li>" for a, b in pp["steps"])
    interest = pp["interest"].replace(" ", "%20")
    body = f"""
    <section class="hero page-hero">
      <div class="grid-bg"></div>
      <div class="container">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">{e(pp["name"])}</span></nav>
          <div class="eyebrow">{e(pp["eyebrow"])}</div>
          <h1>{pp["h1"]}</h1>
          <p class="lead">{e(pp["lead"])}</p>
          <div class="actions">
            <a class="btn btn-primary" href="contact.html?interest={interest}">Get a quote <span class="arrow">→</span></a>
            <a class="btn btn-ghost" href="#range">See the range</a>
          </div>
        </div>
        <div class="illo-panel product-shot"><img src="{pp["hero_img"]}" alt="{e(pp["hero_alt"])}" fetchpriority="high"></div>
      </div>
    </section>

    <!-- build:answer --><!-- /build:answer -->

    <section id="range" class="paper">
      <div class="container">
        <div class="section-head reveal">
          <div class="eyebrow">The range</div>
          <h2>{e(pp["name"])} we supply.</h2>
        </div>{brands}
        <p class="form-note" style="margin-top:22px">{e(pp["note"])}</p>
      </div>
    </section>

    <section id="how-it-works">
      <div class="container">
        <div class="section-head reveal">
          <div class="eyebrow">How it works</div>
          <h2>From site assessment to live data.</h2>
        </div>
        <ol class="steps reveal">{steps}
        </ol>
      </div>
    </section>
"""
    top = PAGE_TOP.replace('data-page="industries"', 'data-page="hardware"').replace(
        "generated by tools/build.py from tools/industries.py", "generated by tools/build.py from tools/products.py")
    bottom = PAGE_BOTTOM.format(cta_h=e(pp["cta"]),
                                cta_p="Tell us about your site and we'll recommend the right hardware and set-up.",
                                phone=PHONE_DISPLAY).replace("interest=People%20counting", f"interest={interest}")
    return top + body + bottom


def fmt_date(d):
    y, m, dd = d.split("-")
    months = ["January", "February", "March", "April", "May", "June", "July", "August",
              "September", "October", "November", "December"]
    return f"{int(dd)} {months[int(m) - 1]} {y}"


def post_top(kind):
    # Posts live in sub-folders; <base> keeps the site's relative links working.
    return PAGE_TOP.replace('<meta name="viewport" content="width=device-width, initial-scale=1">',
                            '<meta name="viewport" content="width=device-width, initial-scale=1">\n  <base href="/">').replace(
        'data-page="industries"', 'data-page="news"').replace(
        "generated by tools/build.py from tools/industries.py", f"generated by tools/build.py from tools/posts.py ({kind})")


def post_page(po):
    body = f"""
    <section class="hero page-hero simple">
      <div class="grid-bg"></div>
      <div class="container">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="news/">News</a><span>/</span><span aria-current="page">{e(po["name"])}</span></nav>
          <div class="eyebrow">ITESA · {fmt_date(po["date"])}</div>
          <h1>{e(po["h1"])}</h1>
          <p class="lead">{e(po["summary"])}</p>
        </div>
      </div>
    </section>

    <section class="paper">
      <div class="container">
        <article class="post-body reveal">{po["body"]}
          <p class="post-back"><a href="news/">← All news and guides</a></p>
        </article>
      </div>
    </section>
"""
    return post_top("post") + body + PAGE_BOTTOM.format(
        cta_h="Want to count people at your site?",
        cta_p="Tell us about your place and we'll recommend the right technology.",
        phone=PHONE_DISPLAY)


def news_page():
    cards = "".join(f"""
          <a class="post-card reveal" href="{po["file"][:-len("index.html")]}">
            <span class="post-date">{fmt_date(po["date"])}</span>
            <h2>{e(po["h1"])}</h2>
            <p>{e(po["summary"])}</p>
            <span class="use-more">Read more <span class="arrow">→</span></span>
          </a>""" for po in sorted(POSTS, key=lambda x: x["date"], reverse=True))
    body = f"""
    <section class="hero page-hero simple">
      <div class="grid-bg"></div>
      <div class="container">
        <div>
          <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><span aria-current="page">News</span></nav>
          <h1>News and <span class="grad">guides.</span></h1>
          <p class="lead">Product updates and plain-English guides to people counting technology.</p>
        </div>
      </div>
    </section>

    <section class="paper">
      <div class="container">
        <div class="post-list">{cards}
        </div>
      </div>
    </section>
"""
    return post_top("news") + body + PAGE_BOTTOM.format(
        cta_h="Not sure which technology suits your site?",
        cta_p="Tell us about your place and we'll recommend what to measure and how.",
        phone=PHONE_DISPLAY)


def generate_posts():
    (ROOT / NEWS["file"]).parent.mkdir(parents=True, exist_ok=True)
    (ROOT / NEWS["file"]).write_text(news_page(), encoding="utf-8", newline="")
    PAGES[NEWS["file"]] = {"key": "news", "name": "News", "title": NEWS["title"], "description": NEWS["description"],
                           "image": NEWS["image"], "answer": {"eyebrow": "In short", **NEWS["answer"]},
                           "faq_title": "News FAQs", "faqs": NEWS["faqs"]}
    for po in POSTS:
        f = ROOT / po["file"]
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(post_page(po), encoding="utf-8", newline="")
        PAGES[po["file"]] = {
            "key": "news", "name": po["name"], "parent": (NEWS["file"], "News"),
            "title": po["title"], "description": po["description"], "image": po["image"],
            "answer": {"eyebrow": "In short", "q": po["h1"], "a": [po["summary"]],
                       "facts": [("Published", fmt_date(po["date"])), ("By", "ITESA")]},
            "faq_title": "Common questions", "faqs": po["faqs"], "post": po,
        }


def generate_pages():
    """Write the industry pages and register them in PAGES."""
    (ROOT / "industries.html").write_text(hub_page(), encoding="utf-8", newline="")
    PAGES["industries.html"] = {"key": "industries", "name": "Industries", **HUB}
    for i in INDUSTRIES:
        (ROOT / i["file"]).write_text(industry_page(i), encoding="utf-8", newline="")
        PAGES[i["file"]] = {
            "key": "industries", "name": i["name"], "parent": ("industries.html", "Industries"),
            "title": i["title"], "description": i["description"], "image": i["image"],
            "answer": {"eyebrow": "In short", **i["answer"]},
            "faq_title": f"{i['keyword']} FAQs", "faqs": i["faqs"], "industry": i,
        }
    for pp in PRODUCT_PAGES:
        (ROOT / pp["file"]).write_text(product_page(pp), encoding="utf-8", newline="")
        PAGES[pp["file"]] = {
            "key": pp["key"], "name": pp["name"], "title": pp["title"], "description": pp["description"],
            "image": pp["image"], "answer": {"eyebrow": "In short", **pp["answer"]},
            "faq_title": pp["faq_title"], "faqs": pp["faqs"], "product_page": pp,
        }
    generate_posts()


# --------------------------------------------------------------------------
# Marker handling
# --------------------------------------------------------------------------

def put(t, name, content, first_time_anchor=None, mode="replace"):
    """Replace the content between <!-- build:name --> markers.
    On first run, insert the markers by replacing (or inserting before) an anchor string."""
    start, end = f"<!-- build:{name} -->", f"<!-- /build:{name} -->"
    block = start + content + end
    if start in t:
        return re.sub(re.escape(start) + r".*?" + re.escape(end), lambda _: block, t, count=1, flags=re.S)
    if first_time_anchor is None or first_time_anchor not in t:
        raise SystemExit(f"Cannot place '{name}': anchor not found")
    if mode == "replace":
        return t.replace(first_time_anchor, block, 1)
    if mode == "before":
        return t.replace(first_time_anchor, block + "\n\n" + first_time_anchor, 1)
    if mode == "after":
        return t.replace(first_time_anchor, first_time_anchor + "\n" + block, 1)
    raise ValueError(mode)


def head_anchor(t):
    m = re.search(r"  <title>.*?</title>\n  <meta name=\"description\"[^>]*>\n", t, flags=re.S)
    return m.group(0) if m else None


def build():
    generate_pages()
    for file, p in PAGES.items():
        path = ROOT / file
        t = path.read_text(encoding="utf-8")
        t = put(t, "head", head_block(file, p), head_anchor(t))
        t = put(t, "header", header_block(p), '<div id="header"></div>')
        t = put(t, "footer", footer_block(), '<div id="footer"></div>')
        if "<div data-events></div>" in t or "<!-- build:events -->" in t:
            # a page can show the strip more than once; regenerate every copy
            t = re.sub(r"<div data-events></div>", "<!-- build:events --><!-- /build:events -->", t)
            t = re.sub(r"<!-- build:events -->.*?<!-- /build:events -->",
                       lambda _: "<!-- build:events -->" + events_block() + "<!-- /build:events -->", t, flags=re.S)
        if "<div data-partners></div>" in t or "<!-- build:partners -->" in t:
            t = re.sub(r"<div data-partners></div>", "<!-- build:partners --><!-- /build:partners -->", t)
            t = re.sub(r"<!-- build:partners -->.*?<!-- /build:partners -->",
                       lambda _: "<!-- build:partners -->" + partners_block() + "<!-- /build:partners -->", t, flags=re.S)
        # Answer block goes straight after the hero (first </section>)
        if "<!-- build:answer -->" not in t:
            if "    <!-- What we do -->" in t:  # home: after the hero, strip and logo band
                i = t.index("    <!-- What we do -->")
            else:
                i = t.index("    </section>\n", t.index("<main>")) + len("    </section>\n")
            t = t[:i] + "\n    <!-- build:answer --><!-- /build:answer -->\n" + t[i:]
        t = put(t, "answer", answer_block(p))
        # FAQ goes before the closing call-to-action, or before </main>
        if "<!-- build:faq -->" not in t:
            cta = t.rfind('    <section>\n      <div class="container">\n        <div class="callout')
            if cta == -1:
                cta = t.rfind('    <section style="padding-top:0">')
            if cta == -1:
                cta = t.rfind("  </main>")
            t = t[:cta] + "    <!-- build:faq --><!-- /build:faq -->\n\n" + t[cta:]
        t = put(t, "faq", faq_block(p))
        t = re.sub(r'(css/styles\.css|js/main\.js)\?v=\d+', lambda m: f"{m.group(1)}?v={ASSET_VERSION}", t)
        path.write_text(t, encoding="utf-8", newline="")
        print("built", file)

    # sitemap.xml + robots.txt
    today = date.today().isoformat()
    urls = "".join(
        f"\n  <url><loc>{url(f)}</loc><lastmod>{today}</lastmod><priority>{'1.0' if f == 'index.html' else '0.8'}</priority></url>"
        for f in PAGES
    )
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}\n</urlset>\n',
        encoding="utf-8", newline="\n")
    (ROOT / "robots.txt").write_text(
        f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8", newline="\n")
    print("built sitemap.xml, robots.txt")


if __name__ == "__main__":
    build()
