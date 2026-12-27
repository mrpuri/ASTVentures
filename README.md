# AST Ventures — website

Static multi-page site for **AST Ventures (AI Skills & Training)**, Punjab — HQ in Jalandhar, campuses in Morinda and Ludhiana.
No build step, no dependencies. Upload the folder to any web host and it runs.

## Pages

| File | Purpose |
|---|---|
| `index.html` | Home — education (schools, colleges, universities) → Intellistudio → GCCs in Punjab → projects (CKD FDP, partners, 750 certified), sessions, media + Instagram, FAQ |
| `schools.html` | AI Campus-in-a-Box (CBSE 2026–27 mandate) + school enquiry form |
| `cbse-ai-curriculum-punjab-schools.html` | Guide for principals: CBSE AI curriculum, Classes 3 to 8 |
| `colleges.html` | NEP-aligned AI & blockchain courses for colleges + enquiry form |
| `universities.html` | Centre for Applied AI + campus enquiry form |
| `trainings.html` | **Trainings** (first in the nav) — industrial and job-skill training in Agentic & Generative AI, Full Stack with AI, Cybersecurity and Blockchain; PTU-aligned; career counselling and personality development; centres (Jalandhar opp. bus stand, near Chandigarh University, on campus); limited seats, first come first served; **"Apply for a seat" popup** (name, university, phone, track, preferred location → ₹500 booking QR + WhatsApp screenshot; seat confirmed once the booking amount is verified) |
| `programs.html` | AI Career Program & Young AI Innovators + application form |
| `webinar.html` | Ad landing page — Agentic & Generative AI live webinar, ₹499 via UPI QR, booking on WhatsApp |
| `intellistudio.html` | Intellistudio — AST's own AI platform (knowledge brain, agents, document intelligence, workflow automation), with a savings estimator + walkthrough form |
| `gcc.html` | Start a GCC in Punjab — for companies opening a capability centre + feasibility form |
| `about.html` | The thesis, convictions, partnerships |
| `contact.html` | Contact details + general enquiry form |

### Information pages (SEO and AI search)

The **Information** menu is a 3 x 3 grid of nine search-focused pages. Their text lives in `info_pages.py`, not in `parts/`.

| Courses in Jalandhar | Find your fit | Guides |
|---|---|---|
| `ai-course-in-jalandhar.html` | `ai-course-after-12th-bca-btech-mba.html` | `ai-vs-machine-learning-vs-data-science.html` |
| `machine-learning-data-science-course-jalandhar.html` | `learn-ai-without-coding.html` | `is-an-ai-course-worth-it.html` |
| `generative-ai-course-jalandhar.html` | `ai-course-fees-punjab.html` | `ai-jobs-salary-india.html` |

- Each section opens with a 30–60 word answer; outside figures carry a source link.
- `python3 build_site.py` renders them with matching JSON-LD (Article, FAQPage, Course, BreadcrumbList, organisation) and writes `sitemap.xml` and `robots.txt`.
- Every 90 days: re-check fees, the AmbitionBox salary table and the source links, then change `UPDATED` in `info_pages.py` and rebuild. Only change the date when the content was really reviewed.
- Canonical host is `https://www.astventures.in` (`BASE_URL` in `build_site.py`).

The site tells one story, in this order:

1. **AI enablement for education** — schools, colleges and universities (plus career programs for students). These sit under the *Education* menu.
2. **Practical implementation** — Intellistudio, our AI platform, running real operations for businesses.
3. **GCCs in Punjab** — capability centres built on a build–operate–transfer basis.

The thesis lives on `about.html` only; the home page does not repeat it.

## Assets

```
assets/
  logo.svg                  horizontal lockup — navy (primary logo, site header)
  logo-white.svg            horizontal lockup — reversed, for dark backgrounds (footer)
  logo-stacked.svg          stacked lockup — for square placements
  logo-stacked-white.svg    stacked lockup, reversed
  logo-mark.svg             the steel AST tile (app icon, social avatar)
  logo-wordmark.svg         AST on its own, black
  logo-wordmark-steel.svg   AST on its own, steel
  favicon.svg               browser favicon
  *.png                     transparent raster exports (see Logo below)
  styles.css          the whole design system
  site.js             nav, scroll reveals, count-ups, photo fallbacks, form handling
  fonts/              self-hosted Plus Jakarta Sans + Inter (woff2)
  people/             program-team and speaker photos (see below)
  sessions/           photos from delivered sessions (see below)
```

### Photos — just drop the files in

Every photo slot on the site already has a placeholder that disappears the moment
the real file exists. Nothing to edit, no rebuild needed: **add the file at the exact
path below and reload.** A missing file shows an initials disc (people) or a captioned
navy tile (sessions) instead of a broken image.

| Drop the file at | Shows as |
|---|---|
| `assets/people/manpreet-singh-gaba.jpg` | Adv. Manpreet Singh Gaba — Director & Co-founder (About page) — in place |
| `assets/people/palakpreet-singh.jpg` | Palakpreet Singh — Chief Coordinator, Atria project |
| `assets/people/prakash-shelar.jpg` | Prakash Shelar — Trainer, Atria project |
| `assets/sessions/nift-panchkula.jpg` | AI & Blockchain teacher training, NIFT Panchkula |
| `assets/sessions/gna-university.jpg` | AI in fraud detection, GNA University |
| `assets/sessions/lpu.jpg` | Blockchain for beginners, LPU |
| `assets/sessions/nit-patna.jpg` | First global FDP on Blockchain, NIT Patna |

Already in place: `assets/sessions/gulzar-ggi.jpg` (Gulzar, the home page spotlight session),
`assets/sessions/ckd-fdp.jpg` (Chief Khalsa Diwan teacher FDP — home page projects and the colleges page)
and `assets/gcc/invest-punjab-roundtable.jpg` (Invest Punjab GCC roundtable at NASSCOM — GCC page hero).

People photos: **square**, around 600×600, face centred. Session photos: **landscape
4:3**, around 1200×800. JPG or PNG (keep the `.jpg` filename or update the `src` in
`parts/index.html`).

## Outbound links and video

The **From the field** cards each link to the post about that session, and the
**Talks & media** section (`#media` on the home page) carries the videos (TEDx talk first),
the book, the BRICS CCI keynote, a LinkedIn card and the Instagram follow band
(`@schoolofai_2026`, also in the footer and on the contact page). All of it lives in `parts/index.html`.
The TEDx talk (*The Pincode Tax*, TEDx St Pauls College, `data-yt="LPOseQBzSNI"`) is the featured block, using `assets/media/tedx-harman.jpg`; the LinkedIn card links to the profile.

Videos are **click-to-play**: the page shows a YouTube thumbnail and builds the player
only when a visitor clicks it, using `youtube-nocookie.com`. Nothing is requested from
YouTube's player before that. To swap a video, change `data-yt="<video id>"` on the
`.video` block and the two `i.ytimg.com` thumbnail URLs inside it. If you would rather
not hotlink Google's thumbnails, save them locally and point the `src` at your own file —
the fallback tile appears if a thumbnail ever fails to load.

### Brand

Logo palette (from the brand pack):

- **Logo navy** `#1d2d3d` — the lockup
- **Steel** `#5980a6` — the icon tile

Site palette (the UI, unchanged):

- **Navy** `#0A2145` — headings, footer
- **Blue** `#1F6FEB` — primary actions, links, accents
- **Blue light** `#3B86F7` / **Blue dark** `#123A8F` — gradients
- **Sky** `#EAF2FE` / `#F5F8FF` — section backgrounds
- **Type**: Plus Jakarta Sans (headings, wordmark), Inter (body)

> The logo and the UI are currently on two slightly different blues — the logo's steel
> `#5980a6` is muted next to the interface's vivid `#1F6FEB`. Nothing looks broken, but
> if you want them unified, retune the `--blue` / `--navy` tokens at the top of
> `assets/styles.css` (and `theme-color` in `build_site.py`) to the pack's colours.

### Logo

The lockup is **AST | VENTURES** over **AI SKILLS & TRAINING**, set in Plus Jakarta Sans.

The lettering is stored as **outlines, not `<text>`** — deliberately. An SVG loaded through
`<img>` cannot reach the page's fonts, so a `<text>` logo with no `font-family` falls back
to the browser's default serif (it renders as Times). Everything is generated:

```bash
python3 build_logo.py   # SVGs — outlines the type with fontTools (needs fontTools + brotli)
python3 build_png.py    # transparent PNG exports (macOS only — uses qlmanage + Pillow)
```

Never hand-edit the SVGs in `assets/`; change `build_logo.py` and re-run both. Geometry is
computed from real glyph widths, so the divider rule and the right-hand column stay aligned
if the type ever changes. Minimum clear space around the lockup = the height of the "A".

## Before you publish — replace these placeholders

1. **Addresses** — Jalandhar HQ (144001), Morinda (SCO 67, Opp. Darpan Enclave) and Ludhiana; add the full Ludhiana and Jalandhar street addresses on the contact page
2. **Forms** — all connected to the Google Sheet (see *Where form submissions go* below).
3. **NASSCOM wording** — the site says certification is available "in select areas under a
   signed memorandum of understanding". Confirm this matches the executed MoU before
   going live.
4. **Fees** — deliberately not stated anywhere; all pages say "shared on enquiry".
5. **Photos** — six of the slots listed above still show placeholders.
6. **Numbers** — 750 certified students, 100 CKD teachers from 19 schools; update in `parts/index.html`, `about.html` and `programs.html` as they grow.
7. **Founder attribution** — the Talks & media section credits "our founder, Harman
    Puri". Correct the wording if that is not the right title.

8. **Intellistudio claims** — the product page describes capabilities in general terms
    (connects to "accounting, ERP, spreadsheets, email and messaging"). Name specific
    integrations, add customer names or real case-study figures once they are cleared.
9. **Savings estimator assumptions** — defaults are 10 staff, 15 h/week, ₹35,000/month,
    40% automated, ₹50 lakh billing, 5 days faster. Tune them in `parts/intellistudio.html`
    (slider `value`s) and keep the home page's worked example in step — it quotes the
    same defaults.

## Webinar page and lead popup

**`webinar.html`** — ad landing page for the regular ₹499 webinar (no fixed date; usual slots 12 PM / 8 PM IST — the date is sent on WhatsApp after reserving), built from
*AST 30-Day AI Course: Master Reference (Dec 2026)*. The config block is at the top of
`parts/webinar.html`:

- **Payment QR** — `assets/webinar/payment-qr.png`, cropped and straightened from the HDFC
  PayZapp stand. It decodes to
  `upi://pay?pa=Vyapar.179019257404@hdfcbank&pn=Default&mc=8999&tr=STQU179019257404&cu=INR`.
  `data-upi-uri` on `#webinar-pay` holds that link; the one-tap "Pay with UPI app" button adds
  `am=499`. The UPI ID is printed under the QR.
- **Dates** — none on the page. To run a dated campaign again, add the date to the hero pill
  and the slot cards.
- **Speaker photo** — `assets/people/harman-puri.jpg`, cropped from the webinar poster (also used on the home page).
- Items the master reference lists as still open — coach names, 1:1 session counts,
  mock-interview terms, refund and recording policy, the NASSCOM option, competitor prices —
  are deliberately not on the page. Add them once they are confirmed.
- WhatsApp **+91 97116 68999** is for screenshots only; the page says so in three places.

## Where form submissions go

Every form on the site writes a row to the **Webinar-responses** Google Sheet through the Apps
Script in `integrations/leads-to-sheet.gs`. The web-app URL lives in one place — `SHEET_URL` in
`build_site.py` — and is put on every page's `<body data-sheet>`.

| Form | Page | Sheet tab |
|---|---|---|
| Course enquiry popup (name, mobile, course) | `index.html` | **Leads** |
| Webinar step 1 — *Reserve your seat* (name, mobile, slot) | `webinar.html` | **Leads** — notes say "Seat reserved · slot · payment not yet checked" |
| School enquiry | `schools.html` | **Schools** |
| College enquiry | `colleges.html` | **Colleges** |
| University enquiry | `universities.html` | **Universities** |
| Student application | `programs.html` | **Student applications** |
| Training seat booking (popup) | `trainings.html` | **Training applications** (Follow-up notes: "Seat booking ₹500 · payment not yet checked") |
| Intellistudio walkthrough | `intellistudio.html` | **Intellistudio** |
| GCC feasibility note | `gcc.html` | **GCC enquiries** |
| Contact form | `contact.html` | **Contact** |

Every row also records the page and the ad that brought the visitor (`utm_source` /
`utm_campaign`, remembered from the first page they landed on) and starts with Status **New**.
The **Summary** tab counts leads by day, course and status, and enquiries per form.
Don't rename the tabs — the script writes to them by name (it recreates a missing one).

Webinar payments still happen by QR + WhatsApp screenshot; the reserve step just captures the
student's number first, so anyone who doesn't finish paying can be called back.

Spam and safety: every form carries a hidden honeypot field, the script validates names, mobile
numbers and emails, and neutralises anything a spreadsheet would run as a formula.

**Updating the script** — paste the new `integrations/leads-to-sheet.gs` into the sheet's
Extensions → Apps Script, Save, then Deploy → Manage deployments → pencil → Version: *New
version* → Deploy. The `/exec` URL stays the same. Visiting the URL shows
`{"ok":true,"service":"AST leads endpoint","version":2}` once version 2 is live. A brand-new
deployment (new URL) means updating `SHEET_URL` in `build_site.py`, rebuilding and pushing.
If `SHEET_URL` is empty, the popup falls back to WhatsApp and other forms only show a thank-you note.

New rows show the time as dd/mm/yyyy hh:mm:ss — that is Apps Script's own date style for
`appendRow`, and it is in IST.

## Editing

Pages are generated from `parts/*.html` (body content only) wrapped by the shared
header/footer in `build_site.py`. Edit a file in `parts/`, then:

```bash
python3 build_site.py      # regenerates the ten HTML files
python3 build_logo.py      # regenerates the logo SVGs (needs fontTools + brotli)
```

You can also edit the generated `.html` files directly if you prefer — just remember the
header and footer are duplicated across all ten.

## Local preview

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Use a server rather than opening the files directly — the self-hosted fonts are blocked
by the browser under `file://`.
