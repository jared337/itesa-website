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
| `about.html` | Who ITESA is, direction, technology partners, Australian support |
| `people-counters.html`, `iot-sensors.html` | Generated from `tools/products.py` (FootfallCam, Milesight VS125, Milesight EM300) |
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

The industry pages are generated in full from `tools/industries.py` and the People Counters and IoT Sensors pages from `tools/products.py`. Edit those files, never the generated `.html` files, because each build overwrites them.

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
Rule: only images ITESA owns, a partner/manufacturer supplied, or that carry a free licence allowing commercial use. **No stock photos without a licence ITESA can show** (ITESA has no Shutterstock licence).

| File / folder | Source | Status |
|---|---|---|
| `itesa-logo.svg` | ITESA's own logo | OK. Site teal matched to it (#00a6b6). |
| `photos/park-festival-day.jpg`, `festival-grandstand.jpg`, `festival-crowd-day.jpg`, `concert-crowd-night.jpg`, `festival-sensor-tripod.jpg`, `precinct-sensor-pole.jpg`, `exhibition-hall.jpg`, `venue-entrance.jpg` | ITESA's own iPhone photos from itesa.com.au uploads (EXIF: Apple). Re-saved, which strips camera/location metadata. | OK (ITESA-owned). |
| `place-performance/` | Place Performance screenshots (demonstration data) | OK. Used instead of any City of Monash material. |
| `photos/rail-trail.jpg` | "Angaston Rail Trail, Nuriootpa" by RegionVisitor90, Wikimedia Commons, **CC0 (public domain)** | OK. No credit required. |
| `photos/traffic-flow.jpg` | Viscando partner marketing image (on itesa.com.au as `Viscando-Traffic-Flow.jpg`) | Confirm with Viscando that ITESA may use it as a reseller. |
| `events/` | Event logos from itesa.com.au's projects carousel | Confirm clients are happy to be shown. |
| `partners/` | Partner logos (Viscando, Rayven, SensMax, FootfallCam) | Normal reseller use; confirm if unsure. |
| `products/` (towers), `products/lighting/` | G-COMIN images from co-ming.com | Confirm with G-COMIN (technology partner) that ITESA may use them; ask for high-res originals. |
| `products/counters/`, `products/iot/` | FootfallCam and Milesight images from their websites | Confirm reseller use with FootfallCam and Milesight. |
| `partners/milesight.png` | Milesight logo from milesight.com | Normal partner use. |
| `place-performance/` | Place Performance screenshots (demo data) | OK (same group). |

Removed on 12 Dec 2026 because they weren't licensed or couldn't be verified: `park-festival-crowd.jpg` (**Shutterstock**, © Adam Calaitzis, embedded in the file), `event-crowd.jpg`, `trail-detection.jpg`, `trail-counter.jpg`, `entrance-detection.jpg`. The old itesa.com.au also has two Shutterstock files in its media library (`events.jpg`, `Streets2.jpg`, plus `shutterstock_*.jpg` and `istockphoto-*.jpg`). Those should come down from the old site too unless ITESA has licences.

## Before go-live
- **URLs**: canonicals and the sitemap assume pages live at `https://itesa.com.au/towers.html` etc. If the host uses different paths, change `SITE` / `url()` in `tools/build.py`. Also set up 301 redirects from the old WordPress URLs (e.g. `/event-crowd-counting/`, `/trails/`, `/exhibitions/`) so existing Google rankings carry over.
- **Search Console**: submit `sitemap.xml` in Google Search Console and Bing Webmaster Tools, and run each page through Google's Rich Results Test.
- **FAQ answers**: check them for accuracy, especially runtimes, services and coverage.
- **Product images**: towers, lighting, counters and IoT sensors use manufacturer images (G-COMIN, FootfallCam, Milesight). Confirm each partner is happy for ITESA to use them.
- **Client permission**: City of Monash content and logos were removed on request (Dec 2026). Confirm the remaining event organisers are happy for their logos to be shown.
- **Address**: ITESA now operates from its warehouse in Gisborne. Postal: PO Box 408, Gisborne Post Office, Gisborne VIC 3437. The structured data uses `Organization` (not `LocalBusiness`) because a PO box isn't a storefront.
- **Brand name**: the manufacturer's site brands itself "G-COMIN" (co-ming.com), while the brief says "C-Coming". The site uses G-COMIN. Confirm with the client.
- **Contact form**: sends through Web3Forms (web3forms.com). The `access_key` in `contact.html` is Kevin's account (main recipient). The form's `data-copy-keys` holds Jared's key, so a separate copy goes to him. Change recipients by changing the email on those Web3Forms accounts or swapping keys.
- **Place Performance**: linked to https://placeperformance.ai/ from the Software menu and the Place Performance page.
- **Industry pages**: Universities and Libraries use Place Performance demo screenshots as hero images, and Trails uses a CC0 rail trail photo. Swap in real ITESA photos of those deployments when available. Old site's `/our-services/` should 301 to `/industries.html`.
- **Specs**: GD-300 (9.0 kg, 3.1 m, 6–150+ hrs) and GD-500 (5.0 m, 3 × D24-500, solar-assisted) are taken from co-ming.com. Recheck them before launch.
