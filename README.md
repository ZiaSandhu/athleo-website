# Athleo product site (V1)

The website for Athleo, the sports academy app from OptimaVentures. This folder is its own project, with its own git repository and Docker setup. It sits next to `optimaventures_v2` (the company site) and `optima-crm-website`. It follows the Optima CRM V4 site's approach:
- Ask Optima's counterpart, the **AI Assistant**, is the main selling point.
- The home page is general; the detail is on the Features page.
- Benefits are told in words, with sports photos and drawings, and **no app screens anywhere** (competitors copy what they can see).

## Pages
| Page | Address | What is on it |
|---|---|---|
| Home | `/` | Hero ("Just ask. Athleo does the admin."), sports, AI Assistant, the drag comparison, one month hand to hand, what it does, roles, apps, getting started, questions |
| Features | `/features/` | Every part as a drawing with four short points: players and families, fees, schedules and messages, attendance, progress and MVP awards, tournaments, court booking, the academy shop, promotions, and the dashboard with branches and brand. The full detail for each part sits in a folded "Everything in ..." panel |
| Book a demo | `/book-a-demo/` | Demo form, what happens next, how pricing works (`#pricing`), WhatsApp, email, office |
| Privacy Policy | `/privacy-policy/` | How Athleo handles academy, player and parent data |
| Terms and Conditions | `/terms/` | The terms for using Athleo |
| Delete your account | `/delete-account/` | How to delete an Athleo account, and what is kept (the address Google Play asks for) |
| Page not found | `404.html` | Shown by the server for any address that does not exist |

## Build
```
cd src
python3 build.py      # writes ../dist (the live site) and ../preview (one file preview with its assets)
```
- **`src/content.py`:** every word on the site, with its sources at the top.
- **`src/build.py`:** the pages, the "Sound familiar?" drawings and the build.
- **`src/feature_art.py`:** the ten Features page drawings (SVG, drawn in code, never screenshots). Each one plays once as it scrolls into view.
- **`src/tools/hero_reel.py`:** crops and darkens the hero reel photos.
- **`src/legal.py`:** the words of the Privacy, Terms, Delete account and 404 pages. The same file is in `optimaventures_v2/legal/legal.py` and `optima-crm-website/src/legal.py`. When you change one, copy it to the other two so the three sites stay in step.
- **`src/css/athleo.css`, `src/js/athleo.js`:** the look and the behaviour.

The build warns about dashes used as connectors and about buzzwords.

## Adding text for search engines (Features page)
The Features page leads with drawings, and keeps the reading text out of the way. Search engines still read all of it.
- **For one part (fees, schedules and so on):** in `src/content.py`, find that part in `AREAS` and add sentences to its `seo` list. For example: `seo=['Athleo handles monthly fees for sports academies in Dubai ...']`.
  - They appear first in that part's "Everything in ..." panel, above "How it goes" and "What it includes".
  - The panel is closed until a visitor opens it. Google reads folded text like this.
- **For the whole page:** fill `FEATURES_SEO` in `src/content.py` with a heading (`h2`) and paragraphs (`paras`). It shows as a short text section before the "Book a demo" band.
- **To publish:** rebuild with `python3 build.py`. Keep to the site's rules: plain words, no dashes as connectors, and only features that are live.

## Where the words come from
Nothing else is used:
- **The Athleo page on optimaventures.ae** (`src/parts/40_athleo.html` in the `optimaventures_v2` project), the approved wording.
- **goathleo.com**, the old product site, read on 17 Dec 2026.
- **The Athleo feature list, December 2026** (sent by Ali on 18 Dec 2026): every feature built and in the product today, in eight areas (players and families, training and coaching, fees and money, the academy shop, venue and court booking, communication, the AI Assistant, running the academy) and six apps and portals (web admin, admin app, coach app, parent app, player app, booking page). Ali asked for the site to match it, with nothing marked as new.
  - **The AI Assistant**, as the list describes it: it answers questions in plain words from the academy's own live data, in the web admin and the admin app; it only sees what the person asking is allowed to see; and personal connections let outside AI apps read the academy's data securely.
  - Ali's 17 Dec answers also said it changes records, sends broadcasts and reminders, writes development reviews and runs in the coach app. The list does not, and it is the newer source, so the site follows it (Ali, 18 Dec: "you decide").
  - **Arabic:** the whole platform is in English and Arabic, with a right to left layout, so the build no longer flags the word.
- **Ali's answers on 17 Dec 2026:**
  - **Live features:** court booking, promotions, MVP awards and white label are all live.
  - **Screens:** none.
  - **WhatsApp:** +971 50 875 0960.

The names and numbers in the examples (Adam, the under 12 group, pitch 2) are examples, not client data.

## Photos and fonts
- **Photos:** from Unsplash (Unsplash License), with no faces and no brand marks. See `src/assets/photos/CREDITS.md`.
  - The hero sky was recoloured to Athleo navy.
  - The hockey photo was cropped to remove advertising boards.
- **Fonts:** Outfit (Athleo's own font) and Inter, both under the SIL Open Font License.
- **Logo:** the Athleo "A" mark, taken from goathleo.com's icon.

## Demo requests
The same mechanism as optimaventures.ae. The form posts to `/api/lead` on our own server (`server/server.js`), which adds the Optima CRM user (it never reaches the browser) and sends the lead to Optima CRM as a Quick Lead:
- **Lead text:** "Demo of Athleo (sport)", with the academy name, the number of players, the location and the message.
- **Source value:** `athleo-website` (optimaventures.ae uses `ov-website`). Set by `CRM_SOURCE`.
- **`e_meta`:** source, form (`athleo-demo`), interest (`Athleo`), module (the sport), page, company, team_size and location.
- **Safeguards:** only requests from `ALLOWED_ORIGINS`, and 5 per visitor every 10 minutes.
- **Honeypot:** the hidden website field. If it is filled, nothing is sent.
- **If sending fails:** the details stay in the form, and WhatsApp opens with a prepared message.
- **The preview never sends anything.**

Tested on 17 Dec 2026 against a local stand-in for the CRM: the lead arrived with the right fields, the honeypot sent nothing, and the failure state kept the details.

## Search engines

What the build and the server already do:
- Every page has its own title, description, canonical address, social preview (Open Graph and Twitter) and structured data (organisation, website and product, plus the questions on pages that have them). The page not found is marked noindex.
- `sitemap.xml` lists every page with the date it last changed. `src/lastmod.json` remembers those dates, so a page's date only moves when that page changes: commit it with the site.
- `robots.txt` lets every search engine in and points to the sitemap.
- Every photo carries its width and height, and has alt text or is marked as decoration.
- The server sends pages, styles and scripts compressed, sends `www.goathleo.com` to `goathleo.com` with a permanent redirect, and adds the missing slash to page addresses.

Once the site is live:
1. Add it to Google Search Console and verify it. The simplest way is a Domain property, verified with a DNS record at your domain provider.
2. In Search Console, submit `https://goathleo.com/sitemap.xml`.
3. In Bing Webmaster Tools, import the site from Search Console.

Files that must sit at the site's root as they are (a Google or Bing verification file) go in `src/root/`. The build copies them into `dist/`.

## Going live
The site runs in its own small container: `server/server.js` serves `dist/` and sends demo requests to Optima CRM.

**First time, on the server:**
```
git clone <this repository> athleo-website
cd athleo-website
cp server/.env.example server/.env    # fill in CRM_USER and CRM_URL (the same values as optimaventures_v2/server/.env)
docker compose up -d --build
```
Then point Nginx for the Athleo domain at `127.0.0.1:3109`. `server/nginx.conf.example` is ready to copy.

**Each update:** on your computer, rebuild (`cd src && python3 build.py`), then `git add . && git commit && git push`. On the server: `git pull && docker compose up -d --build`.

**Settings** (in a `.env` file next to `docker-compose.yml`, only if a default is wrong):
- `SITE_ORIGINS` (default `https://goathleo.com,https://www.goathleo.com`): the addresses the form may be sent from.
- `CRM_SOURCE` (default `athleo-website`): how the demo requests are marked in Optima CRM.
- `WEB_PORT` (default `3109`): the port Nginx talks to.

**Domain:** the canonical address and sitemap use `https://goathleo.com`. Change it with `SITE_DOMAIN` when building if the site goes elsewhere.

**goathleo.com today:** it serves the old site, with the app at `app.goathleo.com`. The new site replaces only the marketing pages.

**Never committed:** `server/.env` (it holds the Optima CRM user). `.gitignore` keeps it out.

## Open
- Confirm the domain, and whether this replaces goathleo.com.
- Confirm the lead source value in the CRM.
- Add the App Store link; only the Google Play link is known.
- Have a lawyer read the Privacy, Terms and Delete account pages.
- Update the Ath-leo Google Play listing: privacy address `https://goathleo.com/privacy-policy/`, deletion address `https://goathleo.com/delete-account/`.
- Client logos and quotes, when approved.
