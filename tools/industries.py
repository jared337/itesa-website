"""
Industry pages for the ITESA site. Used by tools/build.py.

Each entry becomes industries-<slug>.html. The industry list matches
https://itesa.com.au/our-services/ (Retail, Hospitality, Universities, Libraries &
Community Facilities, Parks & Open Spaces, Trails & Cycling, Streets & Precincts, Events).

Keep claims to what ITESA can stand behind: no prices, accuracy figures or named clients
beyond those already on the site.
"""

PHONE = "1300 418 637"

HUB = {
    "title": "Industries | People Counting & Place Data for Every Place | ITESA",
    "description": "People, cyclist and vehicle counting for retail, hospitality, universities, libraries, parks, trails, streets and events across Australia.",
    "image": "assets/img/photos/park-festival-crowd.jpg",
    "answer": {
        "eyebrow": "In short",
        "q": "Which industries does ITESA work with?",
        "a": [
            "ITESA measures activity in eight kinds of places: retail, hospitality, universities, libraries and community facilities, parks and open spaces, trails and cycling paths, streets and precincts, and events.",
            "The goal is the same everywhere: count people, cyclists or vehicles reliably, then use Place Performance to turn those counts into visitor volumes, peak periods, occupancy and utilisation that teams can act on.",
        ],
        "facts": [
            ("Indoor places", "Retail, hospitality, universities, libraries"),
            ("Outdoor places", "Parks, trails, streets, precincts"),
            ("Temporary places", "Events, festivals, activations"),
            ("Measures", "People, cyclists, vehicles, occupancy"),
            ("Platform", "Place Performance"),
            ("Coverage", "Australia-wide"),
        ],
    },
    "faq_title": "Questions about industries.",
    "faqs": [
        ("Does ITESA only work at events?",
         "No. Events are one of eight areas. ITESA also measures retail stores, hospitality venues, university campuses, libraries and community facilities, parks, trails, streets and precincts."),
        ("Can one platform cover different kinds of places?",
         "Yes. Place Performance brings every site into one view, from a single building to a portfolio of sites, whether the data comes from an indoor door counter, an outdoor sensor or a portable tower."),
        ("What if my place has no power or internet?",
         "Battery-powered towers such as the G-COMIN GD-300 and the solar-assisted GD-500 run sensors where there is no mains power, so parks, trails and temporary sites can still be measured."),
        ("My industry isn't listed. Can ITESA still help?",
         f"Probably. If people, cyclists or vehicles move through it, it can usually be measured. Call {PHONE} or send us a note about your site."),
    ],
}

# measure: (title, text). hardware: (title, text, href).
INDUSTRIES = [
    {
        "slug": "retail",
        "name": "Retail",
        "menu": "Visitor volumes, entrances and peaks",
        "title": "Retail People Counting & Foot Traffic Analytics | ITESA",
        "description": "People counting for retail stores and shopping centres. Measure visitor volumes, entrance activity, peak periods and utilisation with Place Performance.",
        "h1": "Retail people counting that shows <span class=\"grad\">when shoppers really come.</span>",
        "lead": "Measure visitor volumes, entrance activity, peak periods and utilisation across one store or a whole network, and plan staffing, layout and campaigns from real numbers.",
        "image": "assets/img/photos/entrance-detection.jpg",
        "image_alt": "Sensor view counting people walking through an entrance",
        "image_pos": "50% 50%",
        "caption": "Entrance counting: every visit, in and out",
        "measure": [
            ("Visitor volumes", "How many people visit each store, every hour, day and week."),
            ("Entrance activity", "Entries and exits by door, so you know which entrances work hardest."),
            ("Peak periods", "When the rush really happens, so rosters match demand."),
            ("Utilisation", "Live occupancy and dwell time across the floor."),
        ],
        "uses": [
            "Roster staff to real peaks instead of guesses",
            "Compare stores, centres and regions in one view",
            "See whether a campaign or window change brought more people in",
            "Compare visitation with your sales figures",
        ],
        "hardware": [
            ("Entrance people counters", "Overhead sensors at each doorway count entries and exits. Privacy mode keeps images on the device.", "contact.html?interest=Place%20Performance"),
            ("GD-300 portable towers", "Count pop-ups, car parks, markets and outdoor malls where there's nothing to mount to.", "towers.html#gd-300"),
            ("Place Performance", "Every store in one portfolio, with live occupancy, peak periods and scheduled reports.", "place-performance.html"),
        ],
        "answer": {
            "q": "How does people counting work in retail?",
            "a": [
                "Sensors above each entrance count people walking in and out. Place Performance turns those counts into visitor volumes, peak periods, live occupancy and dwell time for each store.",
                "Retailers use the data to roster staff to real demand, compare stores, and measure whether campaigns and changes bring more people through the door.",
            ],
            "facts": [
                ("Measures", "Visits, entries, exits, occupancy, dwell"),
                ("Typical sites", "Stores, shopping centres, pop-ups"),
                ("Hardware", "Entrance counters, GD-300 towers"),
                ("Privacy", "Counts only, no personal data"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can you count stores with more than one entrance?",
             "Yes. Each entrance gets its own sensor, and Place Performance adds them together so you see total visits for the store as well as activity at each door."),
            ("Do retail people counters identify shoppers?",
             "No. The sensors count movement. Privacy mode keeps images on the device, and Place Performance reports totals, not individuals."),
            ("Can I start with one store?",
             "Yes. Start with a single store, then add more. Place Performance rolls every site into a portfolio view, so comparisons are ready as you grow."),
            ("Can you count pop-up stores and outdoor markets?",
             "Yes. Battery-powered GD-300 towers hold sensors where there is no wall or ceiling to mount to, and move with the pop-up."),
        ],
    },
    {
        "slug": "hospitality",
        "name": "Hospitality",
        "menu": "Visitor activity and venue utilisation",
        "title": "Hospitality Venue Occupancy & Visitor Counting | ITESA",
        "description": "Visitor counting and live occupancy for pubs, clubs, hotels and venues. See busy times and venue utilisation with ITESA and Place Performance.",
        "h1": "Know how busy your venue is, <span class=\"grad\">right now and every night.</span>",
        "lead": "Measure visitor activity and venue utilisation, see live occupancy against capacity, and light outdoor areas and functions without cables or generators.",
        "image": "assets/img/photos/concert-crowd-night.jpg",
        "image_alt": "Crowd at a night-time concert under stage lights",
        "image_pos": "50% 50%",
        "caption": "Live occupancy for busy nights",
        "measure": [
            ("Visitor activity", "How many guests arrive, and when, across every trading session."),
            ("Live occupancy", "How many people are inside right now, against your capacity."),
            ("Venue utilisation", "Which rooms, terraces and spaces are used, and which sit empty."),
            ("Busy times", "Peak hours and days, so staffing and service keep up."),
        ],
        "uses": [
            "Staff the floor, bar and kitchen to real demand",
            "Watch live numbers against capacity on busy nights",
            "See which spaces earn their keep",
            "Light beer gardens, car parks and outdoor functions with battery towers",
        ],
        "hardware": [
            ("Entrance people counters", "Count guests in and out at each door, with live occupancy for the whole venue.", "contact.html?interest=Place%20Performance"),
            ("Battery event lighting", "Silent, low-emission LED light towers for outdoor areas and functions, for hire or purchase.", "lighting.html"),
            ("Place Performance", "Live occupancy, peak periods and reports across one venue or a group.", "place-performance.html"),
        ],
        "answer": {
            "q": "How can hospitality venues measure occupancy?",
            "a": [
                "People counters at each entrance track guests coming and going. Place Performance shows live occupancy against the venue's capacity, plus busy times and utilisation by space.",
                "Venues use it to staff to demand, manage capacity on busy nights and see which spaces are used. ITESA also supplies battery LED lighting for outdoor areas and functions.",
            ],
            "facts": [
                ("Measures", "Guests, occupancy, busy times, utilisation"),
                ("Typical sites", "Pubs, clubs, hotels, function venues"),
                ("Hardware", "Entrance counters, battery lighting"),
                ("Live view", "Occupancy against capacity"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can I see live occupancy on my phone?",
             "Yes. Place Performance shows live occupancy in the browser, including on a phone, so managers can check numbers from the floor."),
            ("Can you measure separate rooms or outdoor areas?",
             "Yes. Spaces can be counted separately, so you can see how a terrace, dining room or function space is used on its own."),
            ("Can I hire lighting for an outdoor function?",
             "Yes. ITESA hires and sells battery-powered LED light towers that are quiet enough to sit near guests and need no generator."),
        ],
    },
    {
        "slug": "universities",
        "name": "Universities",
        "menu": "Building and campus utilisation",
        "title": "University Campus & Building Utilisation Counting | ITESA",
        "description": "Measure building and campus utilisation across multiple locations. People and cyclist counting for universities with ITESA and Place Performance.",
        "h1": "Campus utilisation, <span class=\"grad\">building by building.</span>",
        "lead": "Measure how buildings, study spaces and campus paths are used across multiple locations, and plan space, services and investment on evidence.",
        "image": "assets/img/place-performance/report.jpg",
        "image_alt": "Place Performance weekly visitation summary across all sites",
        "image_pos": "0% 0%",
        "caption": "Weekly visitation across every site (demo data)",
        "measure": [
            ("Building utilisation", "Entries, exits and occupancy for each building and floor."),
            ("Study spaces", "How libraries, hubs and study areas are used through the semester."),
            ("Campus movement", "Pedestrian and cyclist activity on paths and between buildings."),
            ("Campus events", "Attendance at open days, orientation and graduations."),
        ],
        "uses": [
            "Compare utilisation across buildings and campuses",
            "Find under-used space before building more",
            "Plan cleaning, security and services around real use",
            "Measure open days and orientation week",
        ],
        "hardware": [
            ("Building people counters", "Overhead counters at entrances and key spaces, with privacy mode on.", "contact.html?interest=Place%20Performance"),
            ("GD-300 portable towers", "Temporary counting for open days, orientation and outdoor campus events.", "towers.html#gd-300"),
            ("Place Performance", "Every building and campus in one portfolio, from site down to floor and zone.", "place-performance.html"),
        ],
        "answer": {
            "q": "How can universities measure campus utilisation?",
            "a": [
                "Sensors count people entering buildings, study spaces and key areas, and outdoor sensors count pedestrians and cyclists on campus paths. Place Performance rolls the data up from zone to floor, building and campus.",
                "Universities use it to compare buildings, find under-used space, plan services and measure events such as open days.",
            ],
            "facts": [
                ("Measures", "Entries, occupancy, utilisation, movement"),
                ("Scale", "Multiple buildings and campuses"),
                ("Hardware", "Building counters, outdoor sensors, GD-300"),
                ("Reporting", "Weekly summaries, PDF and CSV"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can you compare buildings across several campuses?",
             "Yes. Place Performance shows a portfolio of sites, so buildings and campuses can be compared side by side and drilled into floor by floor."),
            ("Do the sensors identify students or staff?",
             "No. The sensors count movement, not people's identities. Privacy mode keeps images on the device."),
            ("Can we measure open days and orientation?",
             "Yes. Portable GD-300 towers set up in minutes for temporary counting at campus events, then pack away."),
        ],
    },
    {
        "slug": "libraries-community",
        "name": "Libraries & Community Facilities",
        "short": "Libraries & Community",
        "menu": "Visitor volumes and changing demand",
        "title": "Library & Community Centre Visitor Counting | ITESA",
        "description": "Visitor counting for libraries, community centres and council facilities. Track visitor volumes, occupancy and changing demand with Place Performance.",
        "h1": "Show the value of your library <span class=\"grad\">and community spaces.</span>",
        "lead": "Measure visitor volumes and changing demand across libraries, community centres and council facilities, floor by floor and zone by zone.",
        "image": "assets/img/place-performance/device.jpg",
        "image_alt": "Place Performance floorplan of a library ground floor showing sensor locations in the reading room, collections, children's area and café",
        "image_pos": "100% 0%",
        "caption": "Sensors mapped to a library floorplan (demo data)",
        "measure": [
            ("Visitor volumes", "Daily, weekly and seasonal visits to each facility."),
            ("Occupancy by floor", "How full each floor and zone is, live and over time."),
            ("Dwell time", "How long people stay, and how that changes."),
            ("Changing demand", "Trends that show where opening hours and programs should shift."),
        ],
        "uses": [
            "Report visitation to council and funders with scheduled reports",
            "Set opening hours and staffing from real demand",
            "See which zones and programs draw people in",
            "Compare libraries and centres across a council area",
        ],
        "hardware": [
            ("Entrance and zone counters", "Overhead counters at doors and key zones, privacy mode on, health checked daily.", "contact.html?interest=Place%20Performance"),
            ("Place Performance", "Floorplans, live occupancy, dwell and weekly visitation reports.", "place-performance.html"),
            ("GD-300 portable towers", "Count outdoor programs, festivals and pop-up libraries.", "towers.html#gd-300"),
        ],
        "answer": {
            "q": "How do libraries count visitors?",
            "a": [
                "People counters above entrances, and in key zones, count visitors in and out. Place Performance shows visits, live occupancy by floor, dwell time and trends, with weekly visitation reports.",
                "Libraries and community facilities use the data to report to council, set opening hours and staffing, and show which spaces and programs people value.",
            ],
            "facts": [
                ("Measures", "Visits, occupancy, dwell, trends"),
                ("Typical sites", "Libraries, community centres, council facilities"),
                ("Detail", "Site, floor and zone"),
                ("Reporting", "Weekly summaries, PDF, CSV, scheduled"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can visitation reports be sent to council automatically?",
             "Yes. Place Performance can schedule reports such as a weekly visitation summary and export them as PDF or CSV."),
            ("Can you count individual floors or zones?",
             "Yes. Sensors can be placed at floor and zone level, and Place Performance shows each one on the floorplan."),
            ("What happens if a counter stops working?",
             "Every device reports its health. Place Performance flags a device that stops reporting, so it can be fixed before data is lost."),
        ],
    },
    {
        "slug": "parks-open-spaces",
        "name": "Parks & Open Spaces",
        "short": "Parks & Open Spaces",
        "menu": "Pedestrian activity and utilisation",
        "title": "Park & Open Space Visitor Counting | ITESA",
        "description": "Pedestrian counting for parks, reserves, foreshores and plazas. Measure park visitation and utilisation with battery-powered sensors and Place Performance.",
        "h1": "Measure how parks are used, <span class=\"grad\">no power required.</span>",
        "lead": "Count pedestrian activity and utilisation across parks, reserves, foreshores and plazas, with battery-powered sensors that go where there's no mains power.",
        "image": "assets/img/photos/park-festival-crowd.jpg",
        "image_alt": "People gathered in a city park with the skyline behind",
        "image_pos": "55% 50%",
        "caption": "Parks and open spaces, measured live",
        "measure": [
            ("Pedestrian activity", "How many people use each park, path and entry point."),
            ("Utilisation", "Which areas, such as playgrounds, lawns or foreshores, are busiest."),
            ("Peak periods", "Weekday versus weekend, summer versus winter."),
            ("Impact of change", "Before-and-after counts around upgrades and activations."),
        ],
        "uses": [
            "Plan maintenance, cleaning and bins around real use",
            "Build the evidence for upgrades and funding",
            "Measure events and activations held in parks",
            "Compare reserves across a council area",
        ],
        "hardware": [
            ("GD-300 portable towers", "Battery-powered masts hold sensors anywhere, with no trenching or mains power.", "towers.html#gd-300"),
            ("GD-500 power masts", "Solar-assisted masts up to 5 m for longer deployments and wider views.", "towers.html#gd-500"),
            ("Place Performance", "Visitation, peaks and trends across every park in one view.", "place-performance.html"),
        ],
        "answer": {
            "q": "How do you count visitors in a park?",
            "a": [
                "Sensors at paths and entry points count pedestrians moving through the park. Where there's no pole or power, a battery-powered tower such as the GD-300 or solar-assisted GD-500 holds the sensor.",
                "Place Performance turns the counts into visitation, peak periods and trends, so councils can plan maintenance, upgrades and events.",
            ],
            "facts": [
                ("Measures", "Pedestrians, utilisation, peaks, trends"),
                ("Typical sites", "Parks, reserves, foreshores, plazas"),
                ("Power", "Battery and solar-assisted"),
                ("Hardware", "GD-300, GD-500, outdoor sensors"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Do park counters need mains power?",
             "No. Battery-powered GD-300 towers and solar-assisted GD-500 masts run sensors without mains power or trenching."),
            ("Can you measure the effect of a park upgrade?",
             "Yes. Counting before and after an upgrade or activation shows the change in visitation, which helps justify future investment."),
            ("Are park visitors identified?",
             "No. Sensors count movement. Privacy mode keeps images on the device, and reports show totals only."),
        ],
    },
    {
        "slug": "trails-cycling",
        "name": "Trails & Cycling",
        "menu": "Cyclist and pedestrian volumes",
        "title": "Trail & Cycle Path Counters | Cyclist & Pedestrian Counting | ITESA",
        "description": "Count cyclists and pedestrians on trails, shared paths and cycleways, including remote sites, with battery-powered sensors and Place Performance.",
        "h1": "Trail counters for walkers <span class=\"grad\">and riders.</span>",
        "lead": "Count cyclist and pedestrian volumes on trails, shared paths and cycleways, separately and by direction, even at remote sites far from power.",
        "image": "assets/img/photos/trail-detection.jpg",
        "image_alt": "Sensor detection zone over a walking trail",
        "image_pos": "50% 50%",
        "caption": "Pedestrians and cyclists, counted separately",
        "measure": [
            ("Cyclist volumes", "How many riders use each path, by hour, day and season."),
            ("Pedestrian volumes", "Walkers and runners counted separately from bikes."),
            ("Direction of travel", "Which way people move along the trail."),
            ("Seasonal trends", "How use changes through the year and after improvements."),
        ],
        "uses": [
            "Build the case for trail and cycleway funding",
            "Plan maintenance where use is highest",
            "Measure the effect of new links and upgrades",
            "Report usage to funding bodies and the community",
        ],
        "hardware": [
            ("Outdoor trail sensors", "Count and separate pedestrians and cyclists on paths and trails.", "contact.html?interest=Place%20Performance"),
            ("GD-300 portable towers", "Battery-powered mounting for remote sections with no poles or power.", "towers.html#gd-300"),
            ("Place Performance", "Volumes by mode, direction and time, with reports for funders.", "place-performance.html"),
        ],
        "answer": {
            "q": "How do trail counters work?",
            "a": [
                "A sensor beside or above the trail detects people passing and separates pedestrians from cyclists. At remote sites it runs on battery power, mounted on a portable tower if there's nothing to fix it to.",
                "Place Performance reports volumes by mode, direction and time, giving trail managers the evidence they need for funding, maintenance and planning.",
            ],
            "facts": [
                ("Measures", "Cyclists, pedestrians, direction, trends"),
                ("Typical sites", "Trails, shared paths, cycleways"),
                ("Power", "Battery, for remote sites"),
                ("Hardware", "Outdoor sensors, GD-300"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can trail counters tell cyclists from pedestrians?",
             "Yes. The sensors ITESA uses on trails count pedestrians and cyclists separately, so each can be reported on its own."),
            ("Can you count trails in remote areas?",
             "Yes. Battery-powered sensors and towers run where there is no mains power, so remote trail sections can still be measured."),
            ("Can the data support a funding application?",
             "Yes. Place Performance reports show usage by mode, time and season, which is the evidence most trail and cycleway funding applications ask for."),
        ],
    },
    {
        "slug": "streets-precincts",
        "name": "Streets & Precincts",
        "menu": "Pedestrian, cyclist and vehicle movement",
        "title": "Street & Precinct Counting | Pedestrian, Cyclist & Vehicle | ITESA",
        "description": "Measure pedestrian, cyclist and vehicle movement in streets, town centres and precincts with ITESA sensors, portable towers and Place Performance.",
        "h1": "See how people move <span class=\"grad\">through your streets.</span>",
        "lead": "Measure pedestrian, cyclist and vehicle movement in high streets, town centres and precincts, and understand how activations, works and changes affect activity.",
        "image": "assets/img/photos/precinct-sensor-pole.jpg",
        "image_alt": "People counting sensor mounted on a pole in a public precinct",
        "image_pos": "50% 50%",
        "caption": "Pole-mounted sensor in a public precinct",
        "measure": [
            ("Pedestrian movement", "Footfall along streets, laneways and plazas."),
            ("Cyclists", "Bike volumes on roads and shared paths."),
            ("Vehicles", "Traffic volumes at key points."),
            ("Before and after", "How activations, roadworks and streetscape changes shift activity."),
        ],
        "uses": [
            "Measure the impact of streetscape and transport changes",
            "Show traders and stakeholders how a precinct is performing",
            "Plan events, activations and night-time activity",
            "Run temporary studies with portable towers",
        ],
        "hardware": [
            ("Pole-mounted sensors", "Count pedestrians, cyclists and vehicles from existing street poles.", "contact.html?interest=Place%20Performance"),
            ("GD-300 & GD-500 towers", "Portable, battery-powered mounting for short studies and roadworks.", "towers.html"),
            ("Place Performance", "Movement by mode across the precinct, with trends and reports.", "place-performance.html"),
        ],
        "answer": {
            "q": "How do you measure pedestrian, cyclist and vehicle movement in a precinct?",
            "a": [
                "Sensors mounted on street poles, or on portable battery towers, detect pedestrians, cyclists and vehicles. Place Performance combines the counts so the whole precinct can be seen at once.",
                "Councils and precinct managers use it to measure the effect of streetscape changes, events and works, and to report performance to traders and stakeholders.",
            ],
            "facts": [
                ("Measures", "Pedestrians, cyclists, vehicles"),
                ("Typical sites", "High streets, town centres, precincts"),
                ("Hardware", "Pole sensors, GD-300, GD-500"),
                ("Studies", "Permanent or temporary"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can one sensor count pedestrians, cyclists and vehicles?",
             "Some sensors can tell these apart in the same view. ITESA recommends the right sensor for each location after looking at what you need to measure."),
            ("Can you run a short before-and-after study?",
             "Yes. Portable GD-300 and GD-500 towers make temporary studies quick to set up, with no need to install on council poles."),
            ("Is street counting privacy-safe?",
             "Yes. Sensors count movement and keep images on the device. Reports show totals by mode, not individuals."),
        ],
    },
    {
        "slug": "events",
        "name": "Events",
        "menu": "Attendance, entry, exit and occupancy",
        "title": "Event Crowd Counting & Attendance Measurement | ITESA",
        "description": "Crowd counting for festivals and events: attendance, entries, exits and live occupancy, plus battery lighting and towers. Proven at events across Australia.",
        "h1": "Event crowd counting, <span class=\"grad\">live from the gate.</span>",
        "lead": "Measure attendance, entries, exits and live occupancy at festivals and events, and light and power the site with battery equipment instead of diesel.",
        "image": "assets/img/photos/festival-sensor-tripod.jpg",
        "image_alt": "ITESA people counting sensor on a tripod at a festival entry",
        "image_pos": "50% 50%",
        "caption": "ITESA sensor at a festival entry",
        "measure": [
            ("Attendance", "Total visitors across the whole event, and each day."),
            ("Entries and exits", "Counts at every gate, so you see how people arrive and leave."),
            ("Live occupancy", "How many people are on site right now, on your phone."),
            ("Peak arrivals", "When the gates get busy, for staffing and safety."),
        ],
        "uses": [
            "Report accurate attendance to sponsors, funders and council",
            "Manage crowd levels with live occupancy",
            "Plan gates, staff and transport for next year",
            "Light and power the site with battery equipment",
        ],
        "hardware": [
            ("GD-300 sensor towers", "Battery towers that hold counting sensors at every gate, set up in minutes.", "towers.html#gd-300"),
            ("Battery event lighting", "Silent LED light towers your team can deploy, for hire or purchase.", "lighting.html"),
            ("Place Performance", "Live attendance and occupancy on mobile, with post-event reports.", "place-performance.html"),
        ],
        "proof": True,
        "answer": {
            "q": "How does event crowd counting work?",
            "a": [
                "Sensors at each gate, usually on battery-powered towers, count people entering and leaving. Place Performance adds the gates together to show total attendance and live occupancy on a phone.",
                "At Clayton Festival for the City of Monash, ITESA counted 7,101 entries and 6,349 exits, with live occupancy available throughout the day.",
            ],
            "facts": [
                ("Measures", "Attendance, entries, exits, occupancy"),
                ("Typical sites", "Festivals, markets, carols, community events"),
                ("Hardware", "GD-300 towers, battery lighting"),
                ("Example", "Clayton Festival: 7,101 entries"),
                ("Platform", "Place Performance"),
            ],
        },
        "faqs": [
            ("Can I see live attendance during the event?",
             "Yes. Place Performance shows live occupancy and gate counts on a phone, so organisers can see numbers as the event happens."),
            ("How long does it take to set up counting at an event?",
             "GD-300 towers are light enough to carry and set up at a gate quickly, with no trenching or mains power."),
            ("Do event counters identify attendees?",
             "No. The sensors count movement only. Privacy mode keeps images on the device, and reports show totals."),
            ("Can ITESA also supply lighting for the event?",
             "Yes. ITESA hires and sells battery-powered LED light towers that event teams can deploy themselves, reducing labour and generator use."),
        ],
    },
]

for _i in INDUSTRIES:
    _i.setdefault("short", _i["name"])
    _i["file"] = f"industries-{_i['slug']}.html"


# --------------------------------------------------------------------------
# SEO / AEO depth: question headings, "why" copy, key terms and extra FAQs
# --------------------------------------------------------------------------

EXTRA = {
    "retail": {
        "keyword": "Retail people counting",
        "measure_q": "What can you measure in a retail store?",
        "uses_q": "How do retailers use foot traffic data?",
        "cta": "Count your stores properly.",
        "install": "above each entrance",
        "why": {
            "q": "Why measure foot traffic in retail?",
            "a": [
                "Sales figures tell you what was bought, not how many people walked in. Foot traffic data fills that gap. It shows whether a quiet day was caused by fewer visitors or fewer of them buying, and whether a campaign, window display or refit brought more people through the door.",
                "Counting also takes the guesswork out of rostering. When staff hours follow the real hourly pattern of visits, stores avoid being short-staffed in the rush and over-staffed in the lull. Across a network, the same measure lets you compare stores, centres and regions fairly.",
            ],
        },
        "terms": [
            ("Foot traffic (footfall)", "The number of people who enter a store or centre over a period of time."),
            ("Conversion rate", "The share of visitors who make a purchase: transactions divided by visitors."),
            ("Dwell time", "How long visitors stay inside the store or a zone of it."),
        ],
        "more_faqs": [
            ("What is the difference between foot traffic and conversion?",
             "Foot traffic is how many people visit. Conversion is the share of those visitors who buy. You need accurate foot traffic to work out conversion from your sales figures."),
            ("Can people counting help with staff rostering?",
             "Yes. Place Performance shows visits by hour and day, so rosters can follow the real pattern of demand instead of habit."),
            ("Do staff get counted as shoppers?",
             "Staff movements can affect totals. ITESA discusses entrance layout and staff access during the site assessment so the counts reflect customers as closely as possible."),
        ],
    },
    "hospitality": {
        "keyword": "Venue occupancy counting",
        "measure_q": "What can hospitality venues measure?",
        "uses_q": "How do venues use occupancy data?",
        "cta": "Know your numbers on the busiest night.",
        "install": "above each guest entrance",
        "why": {
            "q": "Why measure occupancy in a hospitality venue?",
            "a": [
                "On a busy night, managers need to know how many guests are inside without counting by hand. Live occupancy shows the number against the venue's capacity, so decisions about the door, the floor and the bar are based on facts.",
                "Over weeks and months, the same counts reveal the real busy times and which rooms, terraces and function spaces are used. That helps with rosters, opening hours, promotions and decisions about where to invest in the venue.",
            ],
        },
        "terms": [
            ("Live occupancy", "The number of people inside a venue right now: entries minus exits."),
            ("Capacity", "The maximum number of people a venue or space is set up to hold."),
            ("Utilisation", "How much a space is used compared with how much it could be used."),
        ],
        "more_faqs": [
            ("How is live occupancy calculated?",
             "Sensors count everyone who enters and leaves. Live occupancy is entries minus exits, updated continuously and shown against the venue's capacity."),
            ("Can a venue group compare sites?",
             "Yes. Place Performance shows a portfolio of venues side by side, then lets managers drill into each site, floor and space."),
        ],
    },
    "universities": {
        "keyword": "Campus utilisation counting",
        "measure_q": "What can universities measure on campus?",
        "uses_q": "How do universities use utilisation data?",
        "cta": "See how your campus is really used.",
        "install": "at building entrances and key spaces",
        "why": {
            "q": "Why measure campus and building utilisation?",
            "a": [
                "Space is one of a university's largest costs, yet timetables and bookings rarely show how buildings are actually used. Counting people at entrances and in key spaces shows real utilisation, floor by floor and building by building.",
                "With that evidence, estates and facilities teams can find under-used space before building more, plan cleaning and security around real demand, and show how libraries and study spaces are used across the semester.",
            ],
        },
        "terms": [
            ("Space utilisation", "How much a building or room is used compared with its available capacity and hours."),
            ("Occupancy", "The number of people in a building or space at a given moment."),
            ("Portfolio view", "One view of every building and campus, with the option to drill into each site."),
        ],
        "more_faqs": [
            ("Is bookings data enough to measure utilisation?",
             "Bookings show what was planned, not who turned up. People counting measures actual use, which is often quite different from the booking record."),
            ("Can you count study spaces as well as whole buildings?",
             "Yes. Sensors can be placed at building, floor and zone level, so libraries, hubs and study areas are measured on their own."),
        ],
    },
    "libraries-community": {
        "keyword": "Library visitor counting",
        "measure_q": "What can libraries and community facilities measure?",
        "uses_q": "How do libraries and councils use visitor data?",
        "cta": "Show the value of your community spaces.",
        "install": "above entrances and in key zones",
        "why": {
            "q": "Why count visitors at libraries and community facilities?",
            "a": [
                "Libraries and community centres are judged on how well they serve their communities, and visitor numbers are often the first figure councils and funders ask for. Reliable counts replace manual tallies and turnstile estimates with consistent data.",
                "Beyond the headline number, counts by floor and zone show which spaces and programs people value, how demand changes through the day and year, and where opening hours and staffing should change.",
            ],
        },
        "terms": [
            ("Visitation", "The number of visits to a facility over a period, usually counted at the entrance."),
            ("Zone", "A defined area inside a building, such as a reading room or children's area, counted on its own."),
            ("Dwell time", "How long visitors stay in the building or a zone."),
        ],
        "more_faqs": [
            ("Can visitor counts be broken down by floor or area?",
             "Yes. Place Performance shows each floor and zone on the floorplan, with live occupancy and trends for each."),
            ("Can we compare several libraries across a council area?",
             "Yes. Every facility sits in one portfolio view, so branches and centres can be compared side by side."),
        ],
    },
    "parks-open-spaces": {
        "keyword": "Park visitor counting",
        "measure_q": "What can you measure in parks and open spaces?",
        "uses_q": "How do councils use park visitation data?",
        "cta": "Measure your parks and open spaces.",
        "install": "at paths and entry points",
        "why": {
            "q": "Why count visitors in parks and open spaces?",
            "a": [
                "Parks are among the most used public assets, but they're often the least measured. Without counts, decisions about maintenance, upgrades and events rely on complaints and anecdotes.",
                "Pedestrian counts show how many people use each park, when, and which areas they favour. Before-and-after counts also show the effect of an upgrade or activation, which is strong evidence for future funding.",
            ],
        },
        "terms": [
            ("Pedestrian count", "The number of people passing a point, such as a path or park entrance."),
            ("Visitation", "Total visits to a park or open space over a period."),
            ("Before-and-after study", "Counting before and after a change to measure its effect."),
        ],
        "more_faqs": [
            ("How long can a battery-powered park counter run?",
             "It depends on the sensor's power draw and the battery set-up. The GD-300 is rated at roughly 6 to 150+ hours depending on load, and the GD-500 adds solar-assisted charging for longer deployments."),
            ("Can you count events held in parks?",
             "Yes. The same portable towers count entries and exits at park events, alongside everyday visitation."),
        ],
    },
    "trails-cycling": {
        "keyword": "Trail and cycle counting",
        "measure_q": "What can trail counters measure?",
        "uses_q": "How do trail managers use counter data?",
        "cta": "Count your trails and cycleways.",
        "install": "beside or above the trail",
        "why": {
            "q": "Why count cyclists and pedestrians on trails?",
            "a": [
                "Trails, shared paths and cycleways compete for funding with every other kind of infrastructure. Usage counts are the clearest evidence of their value, and funding bodies increasingly expect them.",
                "Separate counts for walkers and riders, by direction and time, also guide maintenance, signage and safety decisions, and show how use grows after new links or upgrades open.",
            ],
        },
        "terms": [
            ("Trail counter", "A sensor that counts people passing a point on a trail or path."),
            ("Mode split", "The share of trail users who walk compared with those who cycle."),
            ("Directional count", "Counts that record which way each person is travelling."),
        ],
        "more_faqs": [
            ("Can counts be reported by direction?",
             "Yes. Trail sensors can record the direction of travel, and Place Performance reports each direction separately."),
            ("Can you count a trail temporarily?",
             "Yes. Portable battery towers suit short counting campaigns, for example before and after a trail upgrade."),
        ],
    },
    "streets-precincts": {
        "keyword": "Street and precinct counting",
        "measure_q": "What can you measure in streets and precincts?",
        "uses_q": "How do councils and precinct managers use movement data?",
        "cta": "Measure movement through your precinct.",
        "install": "on street poles or portable towers",
        "why": {
            "q": "Why measure pedestrian, cyclist and vehicle movement?",
            "a": [
                "Streets and town centres change constantly, with new streetscapes, bike lanes, events and roadworks. Movement counts show what those changes actually do to activity, instead of relying on opinion.",
                "For traders and precinct associations, footfall is the measure of a healthy high street. Ongoing counts show trends over time, and short studies answer specific questions quickly.",
            ],
        },
        "terms": [
            ("Footfall", "The number of pedestrians passing a point in a street or precinct."),
            ("Multimodal counting", "Counting pedestrians, cyclists and vehicles separately from the same location."),
            ("Movement study", "A counting campaign that measures how people and vehicles use a street over a set period."),
        ],
        "more_faqs": [
            ("Can you measure the impact of a new bike lane or streetscape?",
             "Yes. Counting before and after the change shows how pedestrian, cyclist and vehicle numbers shifted."),
            ("Can portable towers be used at roadworks?",
             "Yes. The GD-500 can carry signage, cameras and warning devices at roadworks, as well as counting sensors."),
        ],
    },
    "events": {
        "keyword": "Event crowd counting",
        "measure_q": "What can you measure at an event?",
        "uses_q": "How do event organisers use crowd counting data?",
        "cta": "Count your next event.",
        "install": "at every gate, usually on portable towers",
        "why": {
            "q": "Why use crowd counting at events?",
            "a": [
                "Sponsors, funders and councils want to know how many people came. Gate counts give a defensible attendance figure instead of an estimate, and they record how people arrived and left through the day.",
                "During the event, live occupancy helps organisers manage crowd levels and respond quickly. Afterwards, the data shapes next year's gates, staffing, transport and site layout.",
            ],
        },
        "terms": [
            ("Attendance", "The total number of people who came to an event, based on entries counted at the gates."),
            ("Live occupancy", "How many people are on site right now: entries minus exits."),
            ("Peak arrival", "The busiest period at the gates, when entry numbers are highest."),
        ],
        "more_faqs": [
            ("How is event attendance different from occupancy?",
             "Attendance is the total number of entries over the event. Occupancy is how many people are on site at one moment. Both come from the same gate counts."),
            ("Can you count multi-day events?",
             "Yes. Place Performance reports each day separately and compares days, so multi-day festivals see daily and total figures."),
        ],
    },
}

SHARED_FAQS = [
    ("How much does {kw} cost?",
     "It depends on how many entrances or locations you need to count, the type of sensor, and whether you buy, hire or choose a managed deployment. ITESA quotes each project after a short conversation about your site. Call " + PHONE + " or request a quote."),
    ("Can I buy or hire the equipment?",
     "Both. Sensors, towers and lighting can be purchased outright or hired, and ITESA also offers fully managed deployments where we supply, install and support everything."),
]

STEPS = [
    ("Assess the site", "We start with what you need to measure, then look at coverage, power, connectivity and privacy at your site."),
    ("Install the sensors", "ITESA supplies and installs sensors {install}, using portable battery towers where there's nothing to mount to or no power."),
    ("Connect Place Performance", "Counts flow into Place Performance, where you see live occupancy, trends and reports for every site."),
    ("Support and monitor", "Device health is monitored, and ITESA supports the hardware so the data keeps flowing."),
]

for _i in INDUSTRIES:
    _x = EXTRA[_i["slug"]]
    _i.update(_x)
    _i["faqs"] = _i["faqs"] + _x["more_faqs"] + [(q.format(kw=_x["keyword"].lower()), a) for q, a in SHARED_FAQS]
    _i["steps"] = [(a, b.format(install=_x["install"])) for a, b in STEPS]
