# ITESA website

Static site (HTML/CSS/JS, no build step) for itesa.com.au. It repositions ITESA as the hardware, deployment and support arm behind Place Performance.

## Pages
| File | Purpose |
|---|---|
| `index.html` | Home: positioning, platform + hardware, GD-300/GD-500, lighting, use cases, how we work |
| `towers.html` | GD-300 and GD-500 detail, comparison table, what's included |
| `lighting.html` | Battery LED lighting hire and sales |
| `power.html` | Battery power stations, coming soon / register interest |
| `place-performance.html` | How the hardware connects to the Place Performance platform |
| `about.html` | Company direction, G-COMIN distribution, Australian support |
| `contact.html` | Enquiry form (pre-selects a product from `?interest=`) |
| `industries.html` | Industries hub: links to the 8 industry pages |
| `industries-*.html` | Retail, Hospitality, Universities, Libraries & Community, Parks & Open Spaces, Trails & Cycling, Streets & Precincts, Events. Generated, see below |

The shared header, footer and product illustrations live in `js/main.js`. All styling is in `css/styles.css`.

## Build step (SEO / AEO)
`tools/build.py` writes these into every page as plain HTML that search engines and AI crawlers can read:
- the `<head>` SEO block: title, meta description, canonical, Open Graph / Twitter tags and JSON-LD (Organization + LocalBusiness, WebSite, WebPage, BreadcrumbList, FAQPage; Product on Towers; Service on Lighting and Place Performance)
- the header, footer, event-logo strip and partner logos
- the "In short" answer block and the FAQ section. Visible FAQ text and FAQPage schema come from the same data, so they always match.
- `sitemap.xml` and `robots.txt`

The header has three dropdown menus (Hardware, Software, Industries). They're set in `MENUS` in `tools/build.py`.

The industry pages are generated in full from `tools/industries.py` (copy, images, FAQs). Edit that file, never the `industries*.html` files, because each build overwrites them.

Edit the other pages' titles, descriptions, answers and FAQs in `tools/build.py` (the `PAGES` dict), then run:
```
python tools/build.py
```
Don't hand-edit anything between `<!-- build:... -->` markers, because the next build overwrites it.

## Run locally
```
python -m http.server 5520
```
Then open http://localhost:5520.

## Images
All photos and logos in `assets/img/` were taken from the current itesa.com.au site:
- `itesa-logo.svg`: the real ITESA logo. The site's teal is matched to it (#00a6b6).
- `events/`: the 11 event logos from the current "Projects and Deployments" carousel.
- `partners/`: the 4 technology-partner logos (Viscando, Rayven, SensMax, FootfallCam). G-COMIN is shown as text until we have its logo.
- `photos/`: real deployment photos, plus the Clayton Festival live-report screenshot (City of Monash, 25 Feb 2024: 7,101 entries, 6,349 exits, 752 people on site when the screenshot was taken).
- `trail-detection.jpg`, `event-crowd.jpg` and `traffic-flow.jpg` appear to be stock or partner images. They're only used as general use-case backgrounds, never captioned as ITESA jobs.

## Before go-live
- **URLs**: canonicals and the sitemap assume pages live at `https://itesa.com.au/towers.html` etc. If the host uses different paths, change `SITE` / `url()` in `tools/build.py`. Also set up 301 redirects from the old WordPress URLs (e.g. `/event-crowd-counting/`, `/trails/`, `/exhibitions/`) so existing Google rankings carry over.
- **Search Console**: submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools, and run each page through Google's Rich Results Test.
- **FAQ answers**: check them for accuracy, especially runtimes, services and coverage.
- **Product images**: `assets/img/products/` holds GD-300 and GD-500 images from co-ming.com. They're manufacturer renders and composite scenes, not ITESA photos. Confirm as distributor that ITESA may use them, and ask G-COMIN for high-res originals. The light tower (Lighting page) and power station (Power page) are still SVG drawings. Swap in photos of our own deployed units when we have them.
- **Client permission**: confirm we're happy to name the City of Monash / Clayton Festival result and show the event logos.
- **Brand name**: the manufacturer's site brands itself "G-COMIN" (co-ming.com), while the brief says "C-Coming". The site uses G-COMIN. Confirm with the client.
- **Contact form**: there's no backend yet, so it opens the visitor's email app. Connect it to HubSpot, Formspree or similar.
- **Place Performance**: linked to https://placeperformance.ai/ from the Software menu and the Place Performance page.
- **Industry pages**: Universities and Libraries use Place Performance demo screenshots as hero images, and Trails uses a stock image. Swap in real ITESA photos of those deployments when available. Old site's `/our-services/` should 301 to `/industries.html`.
- **Specs**: GD-300 (9.0 kg, 3.1 m, 6–150+ hrs) and GD-500 (5.0 m, 3 × D24-500, solar-assisted) are taken from co-ming.com. Recheck them before launch.
