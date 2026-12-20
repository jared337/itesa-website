"""
News posts. Each post is published at the same address it had on the old WordPress
site, so search rankings carry over. Edit here, then run:  python tools/build.py

Body text is simple HTML: <p>, <h2>, <ul>/<li>, <ol>/<li>, <strong>.
"""

NEWS = {
    "file": "news/index.html",
    "title": "News & Guides | People Counting Technology | ITESA",
    "description": "People counting news, product updates and plain-English guides to 3D, mmWave and WiFi counting technology from ITESA.",
    "image": "assets/img/products/counters/footfallcam-pro2.png",
    "answer": {
        "q": "What does the ITESA news section cover?",
        "a": [
            "Product updates on the people counters ITESA supplies, and plain-English guides to the technology behind people, cyclist and vehicle counting.",
            "Each guide explains how a technology works, where it fits, and what to consider before installing it.",
        ],
        "facts": [
            ("Topics", "People counting technology, product updates"),
            ("Technologies", "3D stereo vision, mmWave radar, WiFi and Bluetooth"),
            ("Written by", "The ITESA team"),
        ],
    },
    "faqs": [
        ("Can ITESA help me choose a people counting technology?",
         "Yes. ITESA assesses your site, including entrances, ceiling heights, lighting, power and connectivity, and recommends the technology that suits it."),
        ("Does ITESA install and support the counters it writes about?",
         "Yes. ITESA supplies, installs, commissions and supports people counters across Australia, and connects them to Place Performance for reporting."),
    ],
}

POSTS = [
    {
        "file": "2025/06/product-update-3dpro2-2025/index.html",
        "date": "2025-06-24",
        "name": "Product Update: 3DPro2 2025",
        "h1": "Product update: FootfallCam 3D Pro2 (2025 edition)",
        "title": "FootfallCam 3D Pro2 2025: Product Update | ITESA",
        "description": "The 2025 edition of the FootfallCam 3D Pro2 people counter adds more processing power, AI video analytics and WiFi/Bluetooth metrics. Supplied and installed by ITESA.",
        "image": "assets/img/products/counters/footfallcam-pro2.png",
        "summary": "The newest edition of the 3D Pro2 brings more processing power and AI analytics to the counter at your entrance.",
        "body": """
<p>The FootfallCam 3D Pro2 has been ITESA's most popular entrance counter for retail stores, venues, libraries and offices. The 2025 edition is now available, and it's a meaningful step up.</p>
<h2>What's new</h2>
<ul>
<li><strong>More processing power.</strong> A quad-core CPU with a GPU runs the stereo-vision counting and AI video analytics on the device itself.</li>
<li><strong>High accuracy in difficult conditions.</strong> FootfallCam quotes accuracy of up to 99.5%, including in challenging light and busy entrances.</li>
<li><strong>Automatic staff exclusion.</strong> AI re-identification can leave staff out of visitor counts without badges, tags or uniforms.</li>
<li><strong>Wide coverage.</strong> A 160-degree dual fisheye lens covers wider entrances, so fewer counters are needed.</li>
<li><strong>Flexible mounting.</strong> One lens suits ceiling heights from about 2.1 m to 4.5 m.</li>
<li><strong>WiFi and Bluetooth metrics.</strong> Outside traffic, visit duration, returning visitors and traffic flow, alongside the 3D counts.</li>
</ul>
<h2>What it measures</h2>
<p>Visitor counts in and out, real-time occupancy, returning visitors, visit duration, outside (passing) traffic, group counting and turn-in rate, the share of passers-by who come inside.</p>
<h2>Who it suits</h2>
<p>Any site that needs reliable counts at an entrance: shops and shopping centres, libraries and community centres, university buildings, galleries, offices and hospitality venues.</p>
<h2>Supply, installation and reporting</h2>
<p>ITESA is an authorised FootfallCam reseller. We assess each entrance, install and calibrate the counter, and connect it to Place Performance for live occupancy, trends and scheduled reports. See the full range on our <a href="people-counters.html">People Counters</a> page.</p>
""",
        "faqs": [
            ("How accurate is the 3D Pro2 2025?",
             "FootfallCam quotes accuracy of up to 99.5%. Real-world accuracy depends on correct mounting and calibration, which ITESA handles at installation."),
            ("Can the 3D Pro2 exclude staff from the count?",
             "Yes. The 2025 edition can use AI re-identification to exclude staff without needing tags or special uniforms."),
            ("What ceiling height does the 3D Pro2 need?",
             "It suits ceiling heights from about 2.1 m to 4.5 m with a single lens type."),
        ],
    },
    {
        "file": "2024/06/guide-to-people-counting-technology-what-is-wifi-counting/index.html",
        "date": "2024-06-27",
        "name": "What is WiFi Counting?",
        "h1": "Guide to people counting technology: what is WiFi counting?",
        "title": "What is WiFi Counting? People Counting Technology Guide | ITESA",
        "description": "How WiFi and Bluetooth counting works, what it measures, how it's combined with 3D counting for accuracy, and how privacy is protected.",
        "image": "assets/img/photos/venue-entrance.jpg",
        "summary": "WiFi and Bluetooth counting adds metrics a door counter can't capture on its own, like passing traffic and visit duration.",
        "body": """
<p>Most people carry a smartphone, and phones with WiFi or Bluetooth switched on regularly send out short signals as they look for networks and devices nearby. WiFi counting listens for those signals. It doesn't connect to the phone or need any app.</p>
<p>3D people counters that add WiFi and Bluetooth sensing are often described as the fourth generation of people counting technology, because they combine accurate entrance counts with a wider view of how people move.</p>
<h2>What WiFi counting measures</h2>
<ul>
<li><strong>Outside traffic.</strong> How many people pass the entrance, not just those who come in.</li>
<li><strong>Turn-in rate.</strong> The share of passers-by who enter.</li>
<li><strong>Visit duration.</strong> How long visitors stay.</li>
<li><strong>Returning visitors.</strong> How often people come back.</li>
<li><strong>Traffic flow.</strong> How people move between areas or sites.</li>
</ul>
<h2>Why it's paired with 3D counting</h2>
<p>Not everyone carries a phone, and not every phone has WiFi or Bluetooth on, so WiFi data is a sample rather than a full count. Counters like the FootfallCam 3D Pro2 solve this by combining it with accurate 3D stereo-vision counts at the door. The 3D count gives the true number, and the WiFi sample is scaled against it, so the extra metrics stay reliable. Because each phone signal is distinct, the same person isn't counted twice within a visit.</p>
<h2>Privacy</h2>
<p>WiFi counting measures patterns, not people. Device identifiers are processed on the counter and aren't uploaded as raw data, so no one is identified and no personal details are collected. Sites can also display signage so visitors know counting is in place.</p>
<h2>When to use it</h2>
<p>WiFi counting is most useful where you want to understand behaviour as well as volume: retail turn-in rates, dwell time in libraries or galleries, and repeat visitation across a precinct. ITESA can advise whether it suits your site. See our <a href="people-counters.html">People Counters</a> range.</p>
""",
        "faqs": [
            ("Does WiFi counting need people to connect to WiFi?",
             "No. It detects the signals phones send out automatically when WiFi or Bluetooth is switched on. No connection or app is needed."),
            ("Is WiFi counting accurate?",
             "On its own it's a sample, because not everyone carries a phone with WiFi on. Combined with a 3D entrance counter, it's scaled against the true count, which keeps the metrics reliable."),
            ("Does WiFi counting identify people?",
             "No. It measures patterns such as dwell time and return visits. Device identifiers are processed on the counter and aren't uploaded as raw data."),
        ],
    },
    {
        "file": "2024/05/10-reasons-to-install-a-footfall-cam-system/index.html",
        "date": "2024-05-02",
        "name": "10 Reasons to Install a FootfallCam System",
        "h1": "10 reasons to install a FootfallCam system",
        "title": "10 Reasons to Install a FootfallCam People Counter | ITESA",
        "description": "Ten practical reasons businesses, councils and venues install FootfallCam people counters, from staffing and marketing to layout and occupancy.",
        "image": "assets/img/products/counters/footfallcam-pro2.png",
        "summary": "From rostering to marketing, here's what accurate visitor counts help you do.",
        "body": """
<p>FootfallCam makes people counters and analytics for retail and public places. ITESA is an authorised reseller in Australia. Here are ten reasons sites install one.</p>
<ol>
<li><strong>Accurate visitor counts.</strong> 3D sensors count people in and out of your entrances precisely, so decisions rest on real numbers.</li>
<li><strong>Better staff rostering.</strong> See your busiest hours and days, and roster staff to match.</li>
<li><strong>Measure marketing.</strong> Compare foot traffic before, during and after a campaign or promotion to see what actually worked.</li>
<li><strong>Improve layout.</strong> Understand how visitors move through your space and adjust displays, signage and layout.</li>
<li><strong>Sales conversion.</strong> Combine visitor counts with sales to see what share of visitors buy.</li>
<li><strong>Compare sites.</strong> Benchmark stores, branches or facilities against each other on a like-for-like basis.</li>
<li><strong>Manage occupancy.</strong> Track how many people are inside in real time for safety, comfort and capacity limits.</li>
<li><strong>Plan opening hours.</strong> Use visitation patterns to set hours that suit your visitors.</li>
<li><strong>Justify investment.</strong> Give councils, landlords and funding bodies hard evidence of visitation.</li>
<li><strong>Spot trends early.</strong> Watch visitation change over weeks and seasons, and act before small shifts become big ones.</li>
</ol>
<h2>Getting started</h2>
<p>ITESA assesses your entrances, supplies and installs the counters, and connects them to Place Performance for dashboards and reports. See our <a href="people-counters.html">People Counters</a> page or <a href="contact.html?interest=People%20counting">ask for a quote</a>.</p>
""",
        "faqs": [
            ("Who installs FootfallCam counters in Australia?",
             "ITESA is an authorised FootfallCam reseller and supplies, installs and supports FootfallCam counters across Australia."),
            ("Where do I see the counting data?",
             "ITESA connects the counters to Place Performance, which provides live occupancy, trends and scheduled reports."),
        ],
    },
    {
        "file": "2024/04/using-mmwave-technology-on-people-counting/index.html",
        "date": "2024-04-26",
        "name": "Using mmWave Technology for People Counting",
        "h1": "Using mmWave technology for people counting",
        "title": "mmWave People Counting: How It Works | ITESA",
        "description": "How mmWave radar counts and tracks people without cameras, why it protects privacy, and where it works best, from trails to smart city streets.",
        "image": "assets/img/photos/rail-trail.jpg",
        "summary": "mmWave radar counts and tracks people without capturing images, which makes it a strong fit where privacy matters.",
        "body": """
<p>mmWave (millimetre wave) sensors use high-frequency radio waves, typically between 30 and 300 GHz, to detect and track movement. They're widely used in cars and industrial safety, and they've become a powerful option for people counting.</p>
<h2>How it works</h2>
<p>The sensor sends out a continuous radio signal and reads the reflections that come back. When people move through its coverage area, the reflections change. The sensor processes those changes to work out how many people are present, where they are and which way they're moving.</p>
<h2>What it can do</h2>
<ul>
<li><strong>Count and track.</strong> Detect individuals and follow their path through an area, including direction of travel.</li>
<li><strong>Separate people from bikes and vehicles.</strong> Movement patterns and speed help tell pedestrians, cyclists and vehicles apart.</li>
<li><strong>Work in any light.</strong> Radar doesn't need light, so it works day and night.</li>
<li><strong>Handle the outdoors.</strong> It copes with rain, dust and fog better than cameras.</li>
</ul>
<h2>Privacy by design</h2>
<p>Unlike cameras, mmWave sensors don't capture images or any personally identifiable information. They see movement, not faces, which makes them well suited to public spaces where privacy is a priority.</p>
<h2>Where it fits</h2>
<p>mmWave works well on trails and shared paths, streets and precincts, parks, building entrances and anywhere a camera isn't appropriate. Paired with solar power and cellular connectivity, it can run in remote, off-grid locations.</p>
<h2>Integration</h2>
<p>Counts are processed on the device and sent to Place Performance, where they sit alongside data from other counters for reporting and comparison. See how this applies to <a href="industries-trails-cycling.html">trails and cycling</a> and <a href="industries-streets-precincts.html">streets and precincts</a>.</p>
""",
        "faqs": [
            ("Does mmWave people counting use cameras?",
             "No. mmWave sensors use radio waves and don't capture images or personally identifiable information."),
            ("Can mmWave tell pedestrians and cyclists apart?",
             "Yes. Speed and movement patterns help the sensor classify pedestrians, cyclists and vehicles."),
            ("Does mmWave work outdoors and at night?",
             "Yes. Radar doesn't need light and copes well with rain, dust and fog, so it suits outdoor and 24-hour counting."),
        ],
    },
]
