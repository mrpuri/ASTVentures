#!/usr/bin/env python3
"""Assemble the AST Ventures static site from shared shell + page bodies."""
import html as htmllib, json, os, re

import info_pages as info

SITE = "AST Ventures"
BASE_URL = "https://www.astventures.in"   # the host the live site redirects to
EMAIL = "harman@astventures.in"
PHONE = "+91 78887 03873"
ADDRESS = "Jalandhar (HQ) · Morinda · Ludhiana"
INSTAGRAM = "https://www.instagram.com/schoolofai_2026/"

# Every form on the site posts here: the Apps Script web app on the Webinar-responses sheet
# (integrations/leads-to-sheet.gs). Leave it empty and forms fall back to WhatsApp / a thank-you note.
SHEET_URL = "https://script.google.com/macros/s/AKfycbzWII4mlxOafRj2Q-DKgkx9hRegAD8zaxQMGwQ8yRylNpz8Kr4B034bQZvpN7r09_Bj/exec"

NAV = [
    ("trainings.html", "Trainings"),
    ("Education", [
        ("schools.html", "Schools", "AI labs, curriculum and teachers"),
        ("colleges.html", "Colleges", "FDPs, incubation and industry links"),
        ("universities.html", "Universities", "NEP credit courses, FDPs and incubation"),
        ("programs.html", "Students &amp; Parents", "Trainings, webinars and career programs"),
    ]),
    ("intellistudio.html", "Intellistudio"),
    ("gcc.html", "GCCs in Punjab"),
    ("Information", "info"),          # 3 x 3 menu, content in info_pages.py
    ("about.html", "About"),
    ("contact.html", "Contact"),
]

ICONS = {
    "school": '<path d="M3 9.5 12 4l9 5.5-9 5.5-9-5.5Z"/><path d="M7 12.4V17c0 1.2 2.2 2.4 5 2.4s5-1.2 5-2.4v-4.6"/><path d="M21 9.5V15"/>',
    "campus": '<path d="M4 20V9.6L12 5l8 4.6V20"/><path d="M9.5 20v-5.2h5V20"/><path d="M2.5 20h19"/>',
    "student": '<path d="M12 3 2.8 7.8 12 12.6l9.2-4.8L12 3Z"/><path d="M6.4 10.2v4.6c0 1.7 2.5 3.1 5.6 3.1s5.6-1.4 5.6-3.1v-4.6"/><path d="M21.2 7.8v5.4"/>',
    "college": '<path d="M12 3.2 3.4 7.6h17.2L12 3.2Z"/><path d="M6 10.4v6.4M10 10.4v6.4M14 10.4v6.4M18 10.4v6.4"/><path d="M4.2 16.8h15.6M2.8 20.4h18.4"/>',
    "project": '<path d="M4.5 6.4A1.9 1.9 0 0 1 6.4 4.5h3.1l1.7 2.4h6.4a1.9 1.9 0 0 1 1.9 1.9v8.7a1.9 1.9 0 0 1-1.9 1.9H6.4a1.9 1.9 0 0 1-1.9-1.9V6.4Z"/><path d="m9.6 13.4 1.9 1.9 3.4-3.9"/>',
    "chain": '<path d="M10.1 13.9a3.6 3.6 0 0 0 5.4.4l2.4-2.4a3.6 3.6 0 0 0-5.1-5.1l-1.4 1.4"/><path d="M13.9 10.1a3.6 3.6 0 0 0-5.4-.4l-2.4 2.4a3.6 3.6 0 0 0 5.1 5.1l1.4-1.4"/>',
    "factory": '<path d="M3 20.5V10.2l5 3v-3l5 3v-3l5 3V4h3v16.5H3Z"/><path d="M6.5 17h2M11 17h2M15.5 17h2"/>',
    "truck": '<path d="M2.8 6.2h10.6v10.2H2.8z"/><path d="M13.4 9.6h4.2l3.4 3.4v3.4h-7.6"/><circle cx="6.6" cy="17.6" r="1.9"/><circle cx="17" cy="17.6" r="1.9"/>',
    "rupee": '<path d="M7 4.5h10M7 9h10"/><path d="M7 4.5h3.6a4.5 4.5 0 0 1 0 9H7l7.6 7"/>',
    "receipt": '<path d="M6 3.5h12v17l-2.4-1.6-2.4 1.6-2.4-1.6-2.4 1.6L6 20.5v-17Z"/><path d="M9 8h6M9 11.5h6M9 15h3.6"/>',
    "chat": '<path d="M4.5 5.5h15v10.2h-8.4L6.8 19.5v-3.8H4.5V5.5Z"/><path d="M8.5 9.6h7M8.5 12.3h4.5"/>',
    "chip": '<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
    "book": '<path d="M4 5.2A2.2 2.2 0 0 1 6.2 3H19v14.6H6.2A2.2 2.2 0 0 0 4 19.8V5.2Z"/><path d="M4 19.8A2.2 2.2 0 0 0 6.2 22H19"/>',
    "teacher": '<circle cx="12" cy="7.5" r="3.4"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/>',
    "spark": '<path d="M12 3.2 13.9 9l5.9 1.9-5.9 1.9L12 18.7l-1.9-5.9L4.2 10.9 10.1 9 12 3.2Z"/><path d="M18.6 3v3.4M20.3 4.7h-3.4"/>',
    "shield": '<path d="M12 3.2 20 6v6.1c0 4.4-3.2 7.4-8 8.7-4.8-1.3-8-4.3-8-8.7V6l8-2.8Z"/><path d="m9 12 2.2 2.2L15.4 10"/>',
    "network": '<circle cx="6" cy="7" r="2.6"/><circle cx="18" cy="7" r="2.6"/><circle cx="12" cy="18" r="2.6"/><path d="M7.9 8.9 10.6 16M16.1 8.9 13.4 16M8.6 7h6.8"/>',
    "growth": '<path d="M4 19.5h16"/><path d="M6.5 19.5V13M11 19.5V8.4M15.5 19.5v-4.6M20 19.5V4.5"/>',
    "globe": '<circle cx="12" cy="12" r="8.6"/><path d="M3.6 12h16.8M12 3.4c2.3 2.4 3.5 5.4 3.5 8.6S14.3 18.2 12 20.6c-2.3-2.4-3.5-5.4-3.5-8.6S9.7 5.8 12 3.4Z"/>',
    "clock": '<circle cx="12" cy="12" r="8.6"/><path d="M12 7.3V12l3.2 2"/>',
    "insta": '<rect x="3.6" y="3.6" width="16.8" height="16.8" rx="4.8"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".6" fill="currentColor"/>',
    "pin": '<path d="M12 21s-6.5-5.6-6.5-11a6.5 6.5 0 0 1 13 0c0 5.4-6.5 11-6.5 11Z"/><circle cx="12" cy="10" r="2.4"/>',
    "hand": '<path d="M12 21c-4.4 0-7.5-2.7-7.5-6.6V9.2a1.6 1.6 0 0 1 3.2 0V6.1a1.6 1.6 0 0 1 3.2 0V4.8a1.6 1.6 0 0 1 3.2 0v1.7a1.6 1.6 0 0 1 3.2 0v6.1c0 4.8-2 8.4-5.3 8.4Z"/>',
}


def icon(name):
    return f'<span class="ico"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg></span>'


def esc(t):
    return htmllib.escape(t, quote=False)


def plain(t):
    """Tags out, entities decoded: the text version used in JSON-LD."""
    return re.sub(r"\s+", " ", htmllib.unescape(re.sub(r"<[^>]+>", "", t))).strip()


def url(page):
    return BASE_URL + "/" + ("" if page == "index.html" else page)


CBSE = "cbse-ai-curriculum-punjab-schools.html"   # guide for principals, linked from schools.html
ORG_ID = BASE_URL + "/#organization"
ORG = {
    "@type": "EducationalOrganization", "@id": ORG_ID, "name": SITE, "url": BASE_URL + "/",
    "logo": BASE_URL + "/assets/logo.png", "email": EMAIL, "telephone": PHONE.replace(" ", ""),
    "description": "AST Ventures trains students and teachers in AI and works with schools, colleges and universities in Punjab, India.",
    "address": {"@type": "PostalAddress", "streetAddress": "SCO-6, Second Floor, Gaba Building, Opposite Bus Stand", "addressLocality": "Jalandhar", "addressRegion": "Punjab", "postalCode": "144001", "addressCountry": "IN"},
    "location": [
        {"@type": "Place", "name": "AST Ventures, Jalandhar", "address": {"@type": "PostalAddress", "streetAddress": "SCO-6, Second Floor, Gaba Building, Opposite Bus Stand", "addressLocality": "Jalandhar", "addressRegion": "Punjab", "postalCode": "144001", "addressCountry": "IN"}},
        {"@type": "Place", "name": "AST Ventures, Morinda", "address": {"@type": "PostalAddress", "streetAddress": "SCO 67, Opp. Darpan Enclave, near Morinda-Chunni Bypass", "addressLocality": "Morinda", "addressRegion": "Punjab", "addressCountry": "IN"}},
        {"@type": "Place", "name": "AST Ventures, Ludhiana", "address": {"@type": "PostalAddress", "addressLocality": "Ludhiana", "addressRegion": "Punjab", "addressCountry": "IN"}},
    ],
    "founder": [
        {"@type": "Person", "name": "Dr. Harmanpreet Singh Puri", "alternateName": "Harman Puri", "@id": "https://www.harmanpuri.com/#person", "url": "https://www.harmanpuri.com/", "jobTitle": "Director & Co-founder"},
        {"@type": "Person", "name": "Adv. Manpreet Singh Gaba", "jobTitle": "Director & Co-founder", "sameAs": "https://www.linkedin.com/in/manpreet-singh-gaba/"},
    ],
    "sameAs": [INSTAGRAM],
}
COURSES = {
    "30": {
        "@type": "Course", "name": "AST 30-Day AI Course", "url": url("webinar.html"),
        "description": "A 60-hour, project-first AI course with two tracks: Generative and Agentic AI, or Full Stack with AI. Four deployed projects.",
        "provider": {"@id": ORG_ID},
        "offers": [{"@type": "Offer", "category": "Paid", "name": "Online", "price": 7999, "priceCurrency": "INR"},
                   {"@type": "Offer", "category": "Paid", "name": "In person, Morinda", "price": 13500, "priceCurrency": "INR"}],
        "hasCourseInstance": [{"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": "PT60H"},
                              {"@type": "CourseInstance", "courseMode": "Onsite", "courseWorkload": "PT60H", "location": "Morinda, Punjab"}],
    },
    "career": {
        "@type": "Course", "name": "AI Career Program", "url": url("programs.html"),
        "description": "A six-month, full-time program for graduates: Python, machine learning, generative AI, a capstone and placement support.",
        "provider": {"@id": ORG_ID},
        "hasCourseInstance": [{"@type": "CourseInstance", "courseMode": "Onsite", "duration": "P6M", "location": "Jalandhar, Morinda and Ludhiana, Punjab"}],
    },
}


def json_ld(page, title, desc):
    """Organization on the home page; Article + FAQPage + breadcrumbs (+ Course) on the information pages."""
    if page == "index.html":
        graph = [ORG, {"@type": "WebSite", "@id": BASE_URL + "/#website", "url": BASE_URL + "/", "name": SITE, "publisher": {"@id": ORG_ID}}]
    elif page in info.BY_FILE:
        p = info.BY_FILE[page]
        graph = [
            ORG,
            {"@type": "Article", "headline": plain(p["h1"]), "description": plain(desc), "mainEntityOfPage": url(page), "inLanguage": "en-IN",
             "datePublished": info.PUBLISHED, "dateModified": info.UPDATED, "image": BASE_URL + "/assets/sessions/gulzar-ggi.jpg",
             "author": {"@id": ORG_ID}, "publisher": {"@id": ORG_ID},
             **({"citation": [info.SRC[k][1] for k in p["sources"]]} if p["sources"] else {})},
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": plain(q), "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in p["faqs"]]},
            {"@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE_URL + "/"},
                {"@type": "ListItem", "position": 2, "name": plain(p["nav"]), "item": url(page)}]},
        ] + [COURSES[c] for c in p["courses"]]
    elif page == CBSE:
        graph = [ORG, {"@type": "Article", "headline": "CBSE's AI curriculum for Classes 3 to 8: what schools in Punjab need to plan",
                       "description": plain(desc), "mainEntityOfPage": url(page), "inLanguage": "en-IN",
                       "datePublished": "2026-12-27", "dateModified": "2026-12-27", "image": BASE_URL + "/assets/sessions/ckd-fdp.jpg",
                       "author": {"@id": "https://www.harmanpuri.com/#person"}, "publisher": {"@id": ORG_ID}}]
    else:
        return ""
    data = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{data}</script>\n'


def info_body(p):
    """One information page: answer first, facts, question sections, FAQ, sources, next steps."""
    ids = [re.sub(r"[^a-z0-9]+", "-", plain(q).lower()).strip("-") for q, _, _ in p["sections"]]
    updated = "{2} {1} {0}".format(info.UPDATED[:4], MONTHS[int(info.UPDATED[5:7])], int(info.UPDATED[8:]))
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["facts"])
    toc = "".join(f'<li><a href="#{i}">{q}</a></li>' for i, (q, _, _) in zip(ids, p["sections"]))
    secs = "".join(f'<section class="info-sec anchor" id="{i}"><h2>{q}</h2><p class="info-a">{a}</p>{body}</section>'
                   for i, (q, a, body) in zip(ids, p["sections"]))
    faqs = "".join(f'<details{" open" if n == 0 else ""}><summary>{q}</summary><div class="body"><p>{a}</p></div></details>' for n, (q, a) in enumerate(p["faqs"]))
    sources = ""
    if p["sources"]:
        items = "".join(f'<li><a href="{info.SRC[k][1]}" target="_blank" rel="noopener">{info.SRC[k][0]}</a></li>' for k in p["sources"])
        sources = f'<section class="info-sec info-src anchor" id="sources"><h2>Sources</h2><p>Each source was opened and checked on {updated}.</p><ul>{items}</ul></section>'
    rel = "".join(f'<a class="info-next" href="{f}">{icon(info.BY_FILE[f]["icon"])}<b>{esc(info.BY_FILE[f]["nav"])}</b><span>{esc(info.BY_FILE[f]["blurb"])}</span></a>' for f in p["related"])
    return f"""<section class="pagehero info-hero">
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a> &nbsp;/&nbsp; Information &nbsp;/&nbsp; {esc(p["nav"])}</nav>
    <h1>{p["h1"]}</h1>
    <p class="info-answer">{p["answer"]}</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="{info.SEAT}">Apply for a seat <span class="arrow">&rarr;</span></a>
      <a class="btn btn-ghost" href="{info.WEB}">Try the &#8377;499 webinar</a>
    </div>
    <p class="info-meta">By AST Ventures, Jalandhar &middot; Updated <time datetime="{info.UPDATED}">{updated}</time></p>
  </div>
</section>
<div class="wrap info-wrap">
  <aside class="info-side">
    <nav aria-label="On this page"><h2>On this page</h2><ol>{toc}<li><a href="#faq">Common questions</a></li></ol></nav>
  </aside>
  <article class="info-main">
    <dl class="info-facts" aria-label="Key facts">{facts}</dl>
    {secs}
    <section class="info-sec anchor" id="faq"><h2>Common questions</h2><div class="faq">{faqs}</div></section>
    {sources}
  </article>
</div>
<section class="section section--tight section--sky-solid">
  <div class="wrap">
    <h2 class="info-rel-h">Read next</h2>
    <div class="info-rel">{rel}</div>
    <div class="info-cta">
      <div><b>Not sure which course fits?</b><span>Tell us what you study or do, and we will suggest one. We reply within two working days.</span></div>
      <a class="btn btn-light" href="https://wa.me/917888703873" target="_blank" rel="noopener">WhatsApp us</a>
      <a class="btn btn-outline-light" href="contact.html#enquiry">Send a message</a>
    </div>
  </div>
</section>
"""


MONTHS = ["", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def head(title, desc, page):
    navlinks, mnavlinks = [], []
    for item in NAV:
        if item[1] == "info":
            cols = ""
            for key, heading in info.GROUPS:
                links = "".join(f'<a href="{p["file"]}">{icon(p["icon"])}<span class="mega-t"><b>{esc(p["nav"])}</b><span>{esc(p["blurb"])}</span></span></a>'
                                for p in info.PAGES if p["group"] == key)
                cols += f'<div class="mega-col"><span class="mega-h">{heading}</span>{links}</div>'
            navlinks.append(
                f'<div class="nav-group nav-group--mega"><button class="nav-trigger" type="button" aria-expanded="false">'
                f'{item[0]}<span class="caret" aria-hidden="true"></span></button>'
                f'<div class="nav-menu nav-mega">{cols}</div></div>')
            mnavlinks.append(f'<details class="mnav-more"><summary>{item[0]}</summary>' +
                             "".join(f'<a class="mnav-sub" href="{p["file"]}">{esc(p["nav"])}</a>' for p in info.PAGES) + '</details>')
        elif isinstance(item[1], list):
            label, children = item
            menu = "".join(f'<a href="{h}"><b>{t}</b><span>{d}</span></a>' for h, t, d in children)
            navlinks.append(
                f'<div class="nav-group"><button class="nav-trigger" type="button" aria-expanded="false">'
                f'{label}<span class="caret" aria-hidden="true"></span></button>'
                f'<div class="nav-menu">{menu}</div></div>')
            mnavlinks.append(f'<span class="mnav-label">{label}</span>' +
                             "".join(f'<a class="mnav-sub" href="{h}">{t}</a>' for h, t, _ in children))
        else:
            h, t = item
            navlinks.append(f'<a href="{h}">{t}</a>')
            mnavlinks.append(f'<a href="{h}">{t}</a>')
    navlinks, mnavlinks = "".join(navlinks), "".join(mnavlinks)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{'article' if page in info.BY_FILE or page == CBSE else 'website'}">
<meta property="og:url" content="{url(page)}">
<meta property="og:site_name" content="{SITE}">
<meta property="og:image" content="{BASE_URL}/assets/sessions/gulzar-ggi.jpg">
<link rel="canonical" href="{url(page)}">
<meta name="theme-color" content="#1F6FEB">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/logo-mark.png">
<link rel="preload" href="assets/fonts/plus-jakarta-sans-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/styles.css">
{json_ld(page, title, desc)}</head>
<body data-sheet="{SHEET_URL}">
<header class="header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="AST Ventures home"><img src="assets/logo.svg" alt="AST Ventures — AI Skills &amp; Training"></a>
    <nav class="nav">{navlinks}</nav>
    <div class="header-cta">
      <a class="btn btn-primary btn-sm" href="contact.html#enquiry">Talk to us</a>
      <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-nav">{mnavlinks}<a class="btn btn-primary" href="contact.html#enquiry">Talk to us</a></div>
<main>
"""


FOOTER = f"""</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <img class="flogo" src="assets/logo-white.svg" alt="AST Ventures">
        <p class="desc">AI Skills &amp; Training. Certified AI programmes for students, faculty development for teachers, and AI partnerships for schools, colleges and universities across Punjab.</p>
        <a class="fsocial" href="{INSTAGRAM}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS["insta"]}</svg>Daily AI updates &middot; @schoolofai_2026</a>
      </div>
      <div>
        <h5>Education</h5>
        <a href="schools.html">Schools</a>
        <a href="cbse-ai-curriculum-punjab-schools.html">CBSE AI curriculum guide</a>
        <a href="colleges.html">Colleges</a>
        <a href="universities.html">Universities</a>
        <a href="programs.html">Students &amp; Parents</a>
        <a href="trainings.html">Trainings &middot; limited seats</a>
        <a href="webinar.html">Live webinar &middot; &#8377;499</a>
      </div>
      <div>
        <h5>Industry</h5>
        <a href="intellistudio.html">Intellistudio &middot; our AI platform</a>
        <a href="intellistudio.html#estimate">Savings estimator</a>
        <a href="gcc.html">GCCs in Punjab</a>
        <a href="gcc.html#how">Build&ndash;operate&ndash;transfer</a>
      </div>
      <div>
        <h5>Company</h5>
        <a href="about.html">About AST</a>
        <a href="index.html#projects">Active projects</a>
        <a href="index.html#media">Talks &amp; media</a>
        <a href="contact.html">Contact</a>
      </div>
      <div>
        <h5>Reach us</h5>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="tel:+917888703873">{PHONE}</a>
        <a href="contact.html#campuses">{ADDRESS}</a>
        <a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram &middot; @schoolofai_2026</a>
      </div>
    </div>
    <nav class="footer-info" aria-label="Information"><h5>Information</h5>{"".join(f'<a href="{p["file"]}">{esc(p["nav"])}</a>' for p in info.PAGES)}</nav>
    <div class="footer-bottom">
      <span>&copy; 2026 AST Ventures. AI Skills &amp; Training. All rights reserved.</span>
      <span>Campuses in Jalandhar, Morinda and Ludhiana, Punjab.</span>
    </div>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
"""


PAGES = [
    ("index.html", "AST Ventures — AI training for students, teachers and institutions in Punjab",
     "AST Ventures trains Punjab's students and teachers in AI: certified student programmes, faculty development, and AI partnerships with schools, colleges and universities. Campuses in Jalandhar, Morinda and Ludhiana."),
    ("trainings.html", "Industrial Training in AI, Full Stack, Cybersecurity &amp; Blockchain | AST Ventures",
     "Industry-focused training for students: Agentic &amp; Generative AI, Full Stack with AI, Cybersecurity and Blockchain. PTU-aligned industrial training, career counselling and personality development. Centres in Jalandhar, near Chandigarh University, or on your campus. Limited seats."),
    ("schools.html", "AI Campus-in-a-Box for Schools | AST Ventures",
     "Meet the CBSE AI mandate properly. AST Ventures installs the lab, the curriculum and the trained teachers, run on our platform — for schools across Punjab."),
    ("colleges.html", "Faculty development, incubation and industry links for Colleges | AST Ventures",
     "AI faculty development programmes, incubation centres and an industry–academia bridge for degree colleges and polytechnics — delivered by AST Ventures."),
    ("universities.html", "NEP credit courses, FDPs and incubation for Universities | AST Ventures",
     "NEP credit-bearing AI courses, faculty development programmes, incubation support and entrepreneurship programmes for universities — delivered by AST Ventures."),
    ("programs.html", "AI Career Program &amp; Young AI Innovators | AST Ventures",
     "Learn on campus in Jalandhar, Morinda or Ludhiana: a 6-month AI Career Program for graduates and Young AI Innovators weekend batches for school students."),
    (CBSE, "CBSE AI Curriculum for Classes 3 to 8: Guide for Schools",
     "What CBSE's AI curriculum asks of Classes 3 to 8: hours, who teaches it, what equipment you need, and four things a school can do this term."),
    ("webinar.html", "Agentic &amp; Generative AI Live Webinar — ₹499 | AST Ventures",
     "Live webinars on Agentic and Generative AI for BTech and BCA students, held regularly at 12 PM or 8 PM IST. ₹499, credited in full to the AST 30-Day AI Course: 60 hours, 4 deployed projects, two tracks."),
    ("intellistudio.html", "Intellistudio — the AI platform by AST Ventures",
     "Intellistudio is AST Ventures' AI platform: a company knowledge brain, AI agents and workflow automation that run real operations — from manufacturing to sales, finance and billing. Estimate what it would save your team."),
    ("gcc.html", "Start a GCC in Punjab | AST Ventures",
     "Open a Global Capability Centre in Punjab. AST builds and trains the team — feasibility, hiring from partner campuses, pre-hire bootcamps on your stack, launch support and handover."),
    ("about.html", "About AST Ventures | AI Skills &amp; Training, Punjab",
     "AST Ventures trains students and teachers in AI, partners with schools, colleges and universities, and builds AI for industry. Headquartered in Jalandhar, with campuses in Morinda and Ludhiana."),
    ("contact.html", "Contact AST Ventures | Jalandhar · Morinda · Ludhiana",
     "Talk to the AST Ventures team about AI training for students, faculty development, college and university partnerships, Intellistudio or a GCC in Punjab."),
]


def render(body):
    def sub(m):
        return icon(m.group(1))
    return re.sub(r"\{\{icon:([a-z]+)\}\}", sub, body)


def write(filename, title, desc, body):
    html = head(title, desc, filename) + body + FOOTER
    with open(filename, "w") as f:
        f.write(html)
    print("wrote", filename, f"{len(html)/1024:.1f} KB")


def main():
    for filename, title, desc in PAGES:
        with open(os.path.join("parts", filename)) as f:
            write(filename, title, desc, render(f.read()))
    for p in info.PAGES:
        write(p["file"], p["title"], p["desc"], info_body(p))

    rows = [f"  <url><loc>{url(f)}</loc></url>" for f, _, _ in PAGES]
    rows += [f"  <url><loc>{url(p['file'])}</loc><lastmod>{info.UPDATED}</lastmod></url>" for p in info.PAGES]
    with open("sitemap.xml", "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(rows) + "\n</urlset>\n")
    with open("robots.txt", "w") as f:   # source fragments and the one-file preview are duplicates of real pages
        f.write(f"User-agent: *\nAllow: /\nDisallow: /parts/\nDisallow: /ast-ventures-preview.html\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
