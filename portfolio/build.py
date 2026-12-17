"""Render both static editions. Run with python3 portfolio/build.py."""
import json
import re
from html import escape
from pathlib import Path
from urllib.parse import quote

from content import EN, ID

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://mronaldo09.github.io/me/"
START = "2021-01"
CONTACT = json.loads((ROOT / "portfolio/contact.json").read_text(encoding="utf-8"))
PROJECTS = [
    ("kapal", "KA", "WordPress · CSS", "https://kapalapi.com/"),
    ("hr", "HR", "Laravel · Vue.js · MySQL", "https://www.linkedin.com/company/humancareconsulting/"),
]
SKILLS = [
    "Vue.js · Next.js · JavaScript · HTML · CSS · Bootstrap · Tailwind CSS",
    "Laravel · PHP · Python",
    "MySQL · API",
    "Git/GitHub · Trello · VS Code",
    "Azure · Docker · WordPress",
    "Python · Lua · Roblox Studio · Code review",
]
COMPANIES = [
    ("Human Care Consulting", "https://www.linkedin.com/company/humancareconsulting/"),
    ("Kodland", "https://www.kodland.org/"),
    ("Kodland", "https://www.kodland.org/"),
]
ICONS = {
    "arrow-up-right": '<path d="M6 18 18 6M8 6h10v10"/>',
    "arrow-down": '<path d="M12 4v15m-6-6 6 6 6-6"/>',
    "arrow-up": '<path d="M12 20V5m-6 6 6-6 6 6"/>',
    "pin": '<path d="M20 10c0 5-8 10-8 10S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
    "site": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 13h4m-4 3h8"/>',
    "app": '<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11m3-7h5m-5 3h5"/>',
    "maintenance": '<path d="M14 6a5 5 0 0 0-6 6L3.8 16.2a2.8 2.8 0 0 0 4 4L12 16a5 5 0 0 0 6-6l-3 3-4-4Z"/>',
    "integration": '<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/><path d="M6 9v6a3 3 0 0 0 3 3h6m-2-12h5v5"/>',
    "code": '<path d="m8 6-6 6 6 6m8-12 6 6-6 6M14 4l-4 16"/>',
    "email": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    "chat": '<path d="M20 11a8 8 0 0 1-8 8 8 8 0 0 1-2.5-.4L4 20l1.4-5.5A8 8 0 1 1 20 11Z"/><path d="M8.5 11h7"/>',
}


def icon(name):
    return (
        '<svg class="icon" aria-hidden="true" focusable="false" viewBox="0 0 24 24" '
        'fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" '
        f'stroke-linejoin="round">{ICONS[name]}</svg>'
    )


ARROW = icon("arrow-up-right")
DOWN = icon("arrow-down")


def section_head(label, heading, description=""):
    introduction = f'<p class="section-intro">{description}</p>' if description else ""
    return f'<header class="section-head"><p class="eyebrow">{label}</p><h2>{heading}</h2>{introduction}</header>'


def accordion(label, body):
    return f'<details><summary>{label}<span class="plus" aria-hidden="true"></span></summary>{body}</details>'


def project_card(project, infrastructure, copy):
    category, company, title, overview, challenge, solution, result, link_label = project
    slug, monogram, technologies, url = infrastructure
    fields = "".join(
        f"<dt>{label}</dt><dd>{value}</dd>"
        for label, value in zip(copy["case_labels"], (challenge, solution))
        if value
    )
    body = f'<dl class="case-body">{fields}</dl>'
    outcome = f'\n                <p class="outcome"><strong>{copy["case_labels"][2]}</strong> {result}</p>' if result else ""
    layers = "".join(f'<i style="--i:{i}"></i>' for i in range(12))
    return f"""
        <article class="project reveal">
            <div class="project-art art-{slug}" data-parallax aria-hidden="true">
                <span class="art-caption">{company}</span>
                <span class="sculpture">{layers}</span>
                <span class="art-monogram">{monogram}</span>
            </div>
            <div class="project-content">
                <p class="eyebrow">{category}</p>
                <h3>{title}</h3>
                <p>{overview}</p>{outcome}
                <p class="stack">{technologies}</p>
                {accordion(copy["case"], body)}
                <a class="text-link" href="{escape(url, quote=True)}">{link_label} {ARROW}</a>
            </div>
        </article>"""


def edition(lang, c):
    is_english = lang == "en"
    base = "../" if is_english else "./"
    other = "../index.html" if is_english else "./en/index.html"
    alternate = "id" if is_english else "en"
    canonical = SITE + ("en/" if is_english else "")
    title = "Ronaldo — Full-Stack Developer"
    mail = f'mailto:{CONTACT["email"]}?subject={quote(c["email_subject"])}&amp;body={quote(c["message"])}'
    number = CONTACT["whatsapp"]
    if number and not re.fullmatch(r"[1-9]\d{6,14}", number):
        raise ValueError("Use an international WhatsApp number, digits only.")
    primary_target = f'https://wa.me/{number}?text={quote(c["message"])}' if number else mail
    primary_text = c["whatsapp"] if number else c["email"]
    services_label, work_label, about_label, _ = c["nav"]
    nav = "".join(
        f'<a href="#{key}">{value}</a>'
        for key, value in (("projects", work_label), ("services", services_label), ("about", about_label))
    )
    trust = "".join(
        f'<div><dt>{label}</dt>{value}<dd>{caption}</dd></div>'
        for value, label, caption in zip(
            (f'<dd class="metric-value" data-start="{START}">5+</dd>', f'<dd class="metric-value">{len(PROJECTS):02}</dd>', f'<dd class="metric-value" aria-hidden="true">{icon("code")}</dd>'),
            c["trust"], c["trust_caption"]
        )
    )
    services = "".join(
        f'<li class="service reveal"><span class="service-icon" aria-hidden="true">{icon(symbol)}</span><h3>{heading}</h3><p>{body}</p></li>'
        for symbol, (heading, body) in zip(("site", "app", "maintenance", "integration"), c["services"])
    )
    projects = "".join(project_card(project, tech, c) for project, tech in zip(c["projects"], PROJECTS))
    about = "".join(f"<p>{paragraph}</p>" for paragraph in c["about"])
    skills = "".join(f"<div><dt>{label}</dt><dd>{stack}</dd></div>" for label, stack in zip(c["skills"], SKILLS))
    roles = "".join(
        f'<li class="reveal"><p class="eyebrow">{date}</p><div><h3>{role}</h3><a class="text-link" href="{url}">{company} {ARROW}</a><p>{body}</p></div></li>'
        for (role, date, body), (company, url) in zip(c["roles"], COMPANIES)
    )
    steps = "".join(f'<li class="reveal"><h3>{step}</h3><p>{body}</p></li>' for step, body in c["steps"])
    faq = "".join(accordion(question, f"<p>{answer}</p>") for question, answer in c["faq"])
    socials = "".join(f'<a class="text-link" href="{CONTACT[network.lower()]}">{network} {ARROW}</a>' for network in ("LinkedIn", "GitHub", "Instagram"))

    return f"""<!doctype html>
<html lang="{lang}">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="theme-color" content="#e6e9ef">
    <title>{title}</title>
    <meta name="description" content="{c['description']}">
    <link rel="canonical" href="{canonical}">
    <link rel="alternate" hreflang="id" href="{SITE}">
    <link rel="alternate" hreflang="en" href="{SITE}en/">
    <link rel="alternate" hreflang="x-default" href="{SITE}">
    <meta property="og:type" content="website">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{c['description']}">
    <meta property="og:url" content="{canonical}">
    <meta property="og:locale" content="{'en_US' if is_english else 'id_ID'}">
    <meta property="og:image" content="{SITE}img/me.JPG">
    <meta property="og:image:width" content="912">
    <meta property="og:image:height" content="1115">
    <meta property="og:image:alt" content="Ronaldo">
    <meta name="twitter:card" content="summary">
    <link rel="icon" href="{base}img/mark.svg" type="image/svg+xml">
    <link rel="stylesheet" href="{base}styles/style.css">
    <script src="{base}scripts/script.js" defer></script>
</head>
<body id="home" data-preferred-edition="{other}">
    <a class="skip-link" href="#main">{c['skip']}</a>
    <header class="site-header">
        <div class="shell nav-bar">
            <a class="brand" href="#home" aria-label="R · Ronaldo"><span class="brand-mark" aria-hidden="true">R<span>.</span></span><span>Ronaldo</span></a>
            <nav class="main-nav" aria-label="{c['nav'][0]} / {c['nav'][1]} / {c['nav'][2]}">{nav}</nav>
            <div class="nav-actions">
                <div class="languages" aria-label="{c['language']}" role="group">
                    <span aria-current="page">{lang.upper()}</span>
                    <a data-language="{alternate}" href="{other}" lang="{alternate}" hreflang="{alternate}" aria-label="{'EN – English' if alternate == 'en' else 'ID – Bahasa Indonesia'}">{alternate.upper()}</a>
                </div>
                <a class="button nav-contact" href="#contact">{c['nav'][3]} {ARROW}</a>
            </div>
        </div>
    </header>
    <main id="main" tabindex="-1">
        <section class="hero-stage" aria-labelledby="hero-title">
            <div class="shell hero">
                <div class="hero-content">
                    <p class="location"><span>{icon("pin")} {c['location']}</span><span>{c['remote']}</span></p>
                    <h1 id="hero-title">Ronaldo<span class="name-period" aria-hidden="true">.</span></h1>
                    <p class="hero-role">{c['role']}</p>
                    <p class="hero-intro">{c['intro']}</p>
                    <div class="hero-actions">
                        <a class="button primary" href="#contact">{c['cta']} {ARROW}</a>
                        <a class="button secondary" href="#projects">{c['work_cta']} {DOWN}</a>
                    </div>
                    <p class="eyebrow availability"><span></span>{c['status']}</p>
                </div>
                <figure class="portrait">
                    <svg width="0" height="0" class="portrait-mask" aria-hidden="true">
                        <defs>
                            <!-- Silhouette traced against the 327 × 400 preview of me.JPG. -->
                            <clipPath id="portrait-outline" clipPathUnits="objectBoundingBox">
                                <path transform="scale(.0030581 .0025)" d="M59 400 L65 354 Q44 351 41 346 Q35 332 36 306 Q34 288 42 260 L49 235 54 209 Q57 202 57 184 Q58 176 68 176 L77 175 101 167 Q106 162 123 158 L132 148 Q125 137 124 126 L120 125 120 118 Q110 95 118 96 L122 100 120 78 118 65 Q120 47 127 39 L141 27 Q152 20 165 25 L180 29 200 39 Q214 49 211 70 L204 101 Q213 94 211 104 L207 121 Q206 130 199 128 L194 148 201 155 Q214 161 221 170 L251 176 Q261 178 260 193 L264 205 268 224 269 249 Q279 269 275 295 L275 315 Q269 342 257 347 L264 372 268 400 Z"/>
                            </clipPath>
                        </defs>
                    </svg>
                    <div class="portrait-window" data-parallax>
                        <img src="{base}img/portrait.webp" srcset="{base}img/portrait-small.webp 420w, {base}img/portrait.webp 840w" sizes="(min-width: 1400px) 560px, (min-width: 820px) 41vw, (min-width: 600px) 500px, 90vw" width="840" height="1027" alt="Ronaldo" fetchpriority="high">
                    </div>
                </figure>
            </div>
        </section>
        <dl class="shell trust">{trust}</dl>
        <section id="projects" class="project-section">
            <div class="shell section">
                {section_head(c['projects_label'], c['projects_heading'])}
                <div class="project-list">{projects}</div>
                <a class="text-link projects-cta" href="#contact">{c['cta']} {ARROW}</a>
            </div>
        </section>
        <section id="services" class="shell section">
            {section_head(c['nav'][0], c['services_heading'])}
            <ul class="service-grid">{services}</ul>
        </section>
        <section id="about" class="shell section about">
            {section_head(c['nav'][2], c['about_heading'])}
            <div class="about-content reveal">{about}<a class="text-link" href="#experience">{c['experience_heading']} {DOWN}</a></div>
            <div id="skills" class="expertise"><h3>{c['skills_heading']}</h3><dl>{skills}</dl></div>
        </section>
        <section id="experience" class="shell section experience">
            <h2>{c['experience_heading']}</h2>
            <ol class="timeline">{roles}</ol>
        </section>
        <section class="process-section">
            <div class="shell section">
                <h2>{c['process_heading']}</h2>
                <ol class="steps">{steps}</ol>
            </div>
        </section>
        <section class="shell section faq">
            <h2>{c['faq_heading']}</h2>
            <div class="faq-list">{faq}</div>
        </section>
        <section id="contact" class="contact-section">
            <div class="shell section contact">
                <div>
                    {section_head(c['nav'][3], c['contact_heading'], c['contact_intro'])}
                    <a class="button primary" href="{primary_target}">{primary_text} {icon("chat" if number else "email")}</a>
                </div>
                <div class="contact-links">
                    <a class="email-address text-link" href="{mail}">{CONTACT['email']} {ARROW}</a>
                    <div class="socials">{socials}</div>
                </div>
            </div>
        </section>
    </main>
    <footer class="shell footer"><span>© Ronaldo</span><a class="text-link" href="#home">{c['top']} {icon("arrow-up")}</a></footer>
    <div class="welcome" hidden>
        <p class="welcome-name" aria-hidden="true">Ronaldo<span>.</span></p>
        <p class="welcome-greeting" aria-hidden="true"><span class="welcome-word"></span></p>
        <button type="button" class="welcome-skip">{c['intro_skip']} {ARROW}</button>
    </div>
</body>
</html>
"""


if __name__ == "__main__":
    for language, content, path in (("id", ID, "index.html"), ("en", EN, "en/index.html")):
        destination = ROOT / path
        destination.parent.mkdir(exist_ok=True)
        destination.write_text(edition(language, content), encoding="utf-8")
