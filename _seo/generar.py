"""Genera páginas estáticas de servicios y enlaza las portadas existentes."""

import json
import posixpath
import re
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import urlencode
from xml.etree import ElementTree

from contenido import BUDGET_GUIDES, PROJECTS, SECOND_HOME_GUIDES, SERVICES

from costa import COAST, COVERAGE, NEARBY, NEARBY_LABEL

from construccion import CONSTRUCTION, NEW_BUILD

SERVICES = {
    language: {**services, "coast": COAST[language], "construction": CONSTRUCTION[language]}
    for language, services in SERVICES.items()
}

ROOT = Path(__file__).resolve().parent.parent
DOMAIN = "https://mrsalas.es/"
BUSINESS_ID = f"{DOMAIN}#empresa"
BUSINESS_NAME = "Construcciones y Reformas M.R. Salas"
SERVICES_WITH_CALL = {"construction", "integral", "kitchen", "bathroom"}
LANGUAGES = {
    "es": "Español", "ca": "Català", "fr": "Français",
    "en": "English", "de": "Deutsch", "nl": "Nederlands",
}
SERVICE_DIRECTORIES = {
    "es": "servicios", "ca": "ca/serveis", "fr": "fr/services",
    "en": "en/services", "de": "de/leistungen", "nl": "nl/diensten",
}
PHOTOS = {
    "integral": ("09", 700, 525), "kitchen": ("10", 700, 525),
    "bathroom": ("06", 650, 487), "facade": ("04", 700, 523),
    "terrace": ("02", 700, 525), "coast": ("09", 700, 525),
    "construction": ("04", 700, 523),
}
BEGIN = "<!-- Inicio de enlaces a servicios -->"
END = "<!-- Fin de enlaces a servicios -->"
PROJECT_FILES = {
    key: {lang: story.file for lang, (_, story) in project.translations.items()}
    for key, project in PROJECTS.items()
}


@dataclass(frozen=True)
class Labels:
    home: str
    language: str
    skip: str
    works: str
    contact: str
    intro: str
    scope: str
    areas: str
    other: str
    photo: str
    whatsapp: str
    call: str
    message: str


LABELS = {
    "es": Labels(
        home="Inicio", language="Idioma", skip="Saltar al contenido",
        works="Obras reales", contact="Contacto", intro="Explora nuestras reformas",
        scope="Qué revisamos en la primera visita",
        areas="Trabajamos desde Roses. Si tu vivienda está en otro municipio de la provincia de Girona, indica dónde está para confirmar el desplazamiento.",
        other="Otras reformas", photo="Foto de la galería de obras reales",
        whatsapp="Consultar por WhatsApp", call="Llamar a Manolo",
        message="Hola, Manolo. Te escribo desde tu web. Me interesa el servicio de {service}. La vivienda está en ",
    ),
    "ca": Labels(
        home="Inici", language="Idioma", skip="Ves al contingut",
        works="Obres reals", contact="Contacte", intro="Coneix les nostres reformes",
        scope="Què revisem a la primera visita",
        areas="Treballem des de Roses. Si l’habitatge és en un altre municipi de la província de Girona, digues-nos on és per confirmar el desplaçament.",
        other="Altres reformes", photo="Foto de la galeria d’obres reals",
        whatsapp="Consulta per WhatsApp", call="Truca a en Manolo",
        message="Hola, Manolo. T’escric des del teu web. M’interessa el servei de {service}. L’habitatge és a ",
    ),
    "fr": Labels(
        home="Accueil", language="Langue", skip="Aller au contenu",
        works="Réalisations", contact="Contact", intro="Découvrez nos travaux de rénovation",
        scope="Ce que nous vérifions lors de la première visite",
        areas="Nous travaillons depuis Roses. Si votre logement se trouve dans une autre commune de la province de Gérone, indiquez-la pour confirmer le déplacement.",
        other="Autres travaux de rénovation", photo="Photo issue de notre galerie de réalisations",
        whatsapp="Écrire sur WhatsApp", call="Appeler Manolo",
        message="Bonjour Manolo. Je vous écris depuis votre site. Je m’intéresse à votre service de {service}. Le logement se trouve à ",
    ),
    "en": Labels(
        home="Home", language="Language", skip="Skip to content",
        works="Completed work", contact="Contact", intro="Explore our renovation services",
        scope="What we check at the first visit",
        areas="We work from Roses. If your property is in another town in Girona province, tell us where it is so we can confirm whether we can travel there.",
        other="Other renovation services", photo="Photo from our completed projects",
        whatsapp="Ask on WhatsApp", call="Call Manolo",
        message="Hi Manolo. I’m writing from your website. I’d like to ask about {service}. The property is in ",
    ),
    "de": Labels(
        home="Start", language="Sprache", skip="Zum Inhalt springen",
        works="Abgeschlossene Projekte", contact="Kontakt", intro="Unsere Renovierungsleistungen",
        scope="Was wir beim ersten Termin prüfen",
        areas="Wir arbeiten von Roses aus. Liegt Ihre Immobilie in einem anderen Ort in der Provinz Girona? Nennen Sie uns den Ort, damit wir die Anfahrt klären können.",
        other="Weitere Renovierungsleistungen", photo="Foto aus unserer Projektgalerie",
        whatsapp="Per WhatsApp anfragen", call="Manolo anrufen",
        message="Hallo Manolo, ich schreibe über Ihre Website. Ich interessiere mich für {service}. Die Immobilie befindet sich in ",
    ),
    "nl": Labels(
        home="Home", language="Taal", skip="Naar de inhoud",
        works="Echte projecten", contact="Contact", intro="Bekijk onze renovatiediensten",
        scope="Wat we tijdens het eerste bezoek bekijken",
        areas="Wij werken vanuit Roses. Staat je woning ergens anders in de provincie Girona? Geef de plaats door, dan bevestigen we of we langs kunnen komen.",
        other="Andere renovatiediensten", photo="Foto uit onze projectgalerij",
        whatsapp="Vraag het via WhatsApp", call="Bel Manolo",
        message="Hallo Manolo, ik schrijf via je website. Ik wil graag meer weten over {service}. De woning staat in ",
    ),
}


def home_file(language):
    return "index.html" if language == "es" else f"{language}.html"


def home_url(language):
    return DOMAIN if language == "es" else DOMAIN + home_file(language)


def service_file(language, key):
    return f"{SERVICE_DIRECTORIES[language]}/{SERVICES[language][key].slug}.html"


def relative(target, source):
    return posixpath.relpath(target, posixpath.dirname(source) or ".")


def alternates(pages):
    links = [
        f'<link rel="alternate" hreflang="{lang}" href="{DOMAIN}{file}">'
        for lang, file in pages.items()
    ]
    links.append(f'<link rel="alternate" hreflang="x-default" href="{DOMAIN}{pages["es"]}">')
    return "\n".join(links)


def service_links(language, source, current=None):
    result = []
    for key, service in SERVICES[language].items():
        if key != current:
            href = relative(service_file(language, key), source)
            label = escape(service.link_label or service.nav)
            result.append(f'      <li><a href="{href}">{label} <span aria-hidden="true">↗</span></a></li>')
    return "\n".join(result)


def stylesheet_url(name, source):
    revision = sha256((ROOT / name).read_bytes()).hexdigest()[:12]
    return f"{relative(name, source)}?v={revision}"


def fragment(pattern, homepage):
    matches = re.findall(pattern, homepage, re.DOTALL)
    if len(matches) != 1:
        raise ValueError(f"Expected exactly one fragment for {pattern}")
    return matches[0]


def project_image(project, file, sizes, alt, loading):
    thumb = relative(project.thumbnail, file)
    original = relative(project.original, file)
    responsive = ""
    if project.thumb_width < project.width:
        responsive = f' srcset="{thumb} {project.thumb_width}w, {original} {project.width}w" sizes="{sizes}"'
    return (
        f'<img src="{thumb}"{responsive} width="{project.width}" height="{project.height}" '
        f'alt="{escape(alt)}" {loading} decoding="async">'
    )


def integral_work(language, file, whatsapp):
    project = PROJECTS["integral"]
    case, story = project.translations[language]
    original = relative(project.original, file)
    link = relative(story.file, file)
    image = project_image(project, file, "(max-width: 44rem) 90vw, 50vw", case.image_alt, 'loading="lazy"')
    return f"""
  <section class="service-work" id="obra-real" aria-labelledby="obra-real-titulo">
    <div class="service-work__copy">
      <p class="service-work__label">{escape(LABELS[language].works)}</p>
      <h2 id="obra-real-titulo">{escape(case.title)}</h2>
      <p>{escape(case.result)}</p>
      <p>{escape(case.approach)}</p>
      <div class="service-work__actions">
        <a class="action action--main" href="{link}">{escape(story.link)} <span aria-hidden="true">↗</span></a>
        <a class="project-link" href="{escape(whatsapp)}">{escape(case.cta)}</a>
      </div>
    </div>
    <figure>
      <a href="{original}">
        {image}
      </a>
      <figcaption>{escape(case.caption)}</figcaption>
    </figure>
  </section>"""


def second_home_section(language, phone):
    guide = SECOND_HOME_GUIDES[language]
    steps = "\n".join(
        f"      <div><h3>{escape(heading)}</h3><p>{escape(detail)}</p></div>"
        for heading, detail in guide.steps
    )
    whatsapp = f"https://wa.me/{phone}?{urlencode({'text': guide.message})}"
    return f"""
  <section class="second-home" id="segunda-residencia" aria-labelledby="segunda-residencia-titulo">
    <h2 id="segunda-residencia-titulo">{escape(guide.title)}</h2>
    <p class="second-home__intro">{escape(guide.intro)}</p>
    <div class="second-home__steps">
{steps}
    </div>
    <a class="action action--main" href="{escape(whatsapp)}">{escape(guide.cta)}</a>
  </section>"""


def page_frame(language, homepage, pages, home, *, heading, description, photo, image_alt,
               schema, content, with_call=False, meta_description=""):
    text = LABELS[language]
    file = pages[language]
    url = DOMAIN + file
    title = f"{heading} | M.R. Salas"
    brand = fragment(r'<a href="#inicio" class="brand".*?</a>', homepage)
    brand = brand.replace('href="#inicio"', f'href="{home}"', 1)
    footer = fragment(r'<footer class="footer">.*?</footer>', homepage)
    footer = re.sub(r'href="([^"/#:]+\.html)"', lambda m: f'href="{relative(m[1], file)}"', footer)
    favicon = fragment(r'<link rel="icon" [^\n]+', homepage)
    locale_options = []
    for lang, name in LANGUAGES.items():
        switch = relative(pages[lang], file)
        current = ' aria-current="page"' if lang == language else ""
        locale_options.append(f'          <li><a href="{switch}" lang="{lang}" hreflang="{lang}"{current}>{name}</a></li>')
    options = "\n".join(locale_options)
    contact_style = ""
    if with_call:
        href = stylesheet_url("servicios-contacto.css", file)
        contact_style = f'<link rel="stylesheet" href="{href}">\n'
    structured_data = json.dumps(schema, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    return f"""<!doctype html>
<html lang="{language}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(meta_description or description)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#182b3e">
<link rel="canonical" href="{url}">
{alternates(pages)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{escape(BUSINESS_NAME)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}{photo}">
<meta property="og:image:alt" content="{escape(image_alt)}">
<meta name="twitter:card" content="summary_large_image">
{favicon}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&amp;family=Young+Serif&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{relative('style.css', file)}">
<link rel="stylesheet" href="{relative('idiomas.css', file)}">
<link rel="stylesheet" href="{stylesheet_url('servicios-seo.css', file)}">
{contact_style}<script type="application/ld+json">
{structured_data}
</script>
</head>
<body class="service-page">
<a class="skip" href="#contenido">{text.skip}</a>
<header class="nav">
  <div class="container nav__inner">
    {brand}
    <div class="nav__tools">
      <a class="service-page__contact" href="{home}#contacto">{text.contact}</a>
      <details class="lang-menu">
        <summary aria-label="{language.upper()} · {text.language} · {LANGUAGES[language]}">{language.upper()}</summary>
        <ul class="lang-menu__options">
{options}
        </ul>
      </details>
    </div>
  </div>
</header>
<main id="contenido" class="container">
{content}
</main>
{footer}
</body>
</html>
"""


def budget_section(language, key, whatsapp):
    guide = BUDGET_GUIDES[language][key]
    cards = "\n".join(
        f"      <div><h3>{escape(title)}</h3><p>{escape(detail)}</p></div>"
        for title, detail in guide.factors
    )
    return f"""
  <section class="second-home" id="presupuesto" aria-labelledby="presupuesto-titulo">
    <h2 id="presupuesto-titulo">{escape(guide.title)}</h2>
    <div class="second-home__steps">
{cards}
    </div>
    <a class="action action--main" href="{escape(whatsapp)}">{LABELS[language].whatsapp}</a>
  </section>"""


def service_page(language, key, homepage):
    copy = SERVICES[language][key]
    text = LABELS[language]
    pages = {lang: service_file(lang, key) for lang in LANGUAGES}
    file = pages[language]
    home = "../" if language == "es" else relative(home_file(language), file)
    photo_id, width, height = PHOTOS[key]
    photo = f"images/obras-reales/{photo_id}-mini.webp"
    photo_caption = text.photo
    image_alt = copy.image_alt
    if key in PROJECTS and key != "integral":
        project = PROJECTS[key]
        case, story = project.translations[language]
        if project.detail_photo:
            photo = project.thumbnail
            width = project.thumb_width
            height = round(width * project.height / project.width)
            image_alt = case.image_alt
        project_link = relative(story.file, file)
        photo_caption = escape(case.caption)
        if key != "construction":
            photo_caption += f' <a class="project-link" href="{project_link}">{escape(story.link)}</a>'
    new_build = ""
    if key == "construction":
        heading, detail = NEW_BUILD[language]
        new_build = f"""
  <section class="service-page__scope" aria-labelledby="obra-nueva">
    <h2 id="obra-nueva">{escape(heading)}</h2>
    <div>
      <p>{escape(detail)}</p>
      <p><a class="project-link" href="{project_link}">{escape(story.link)}</a></p>
    </div>
  </section>"""
    phone = fragment(r'href="tel:\+(\d+)" class="brief__call"', homepage)
    service_name = copy.nav if language == "de" else copy.nav[0].lower() + copy.nav[1:]
    message = text.message.format(service=service_name)
    whatsapp = f"https://wa.me/{phone}?{urlencode({'text': message})}"
    with_call = key in SERVICES_WITH_CALL
    actions = f'<a class="action action--main" href="{escape(whatsapp)}">{escape(text.whatsapp)}</a>'
    if with_call:
        actions = f"""<div class="service-contact">
        <a class="action action--main" href="tel:+{phone}">{escape(text.call)}</a>
        <a class="action service-contact__whatsapp" href="{escape(whatsapp)}">{escape(text.whatsapp)}</a>
      </div>"""
    work = ""
    if key == "integral":
        work = integral_work(language, file, whatsapp)
        examples = coverage_projects(language, file)
        work = work.replace("\n  </section>", f"\n    {examples}\n  </section>", 1)
    second_home = second_home_section(language, phone) if key == "integral" else ""
    budget = budget_section(language, key, whatsapp) if key in BUDGET_GUIDES[language] else ""
    scope = "\n".join(f"        <li>{escape(point)}</li>" for point in copy.points)
    schema = {
        "@context": "https://schema.org",
        "@type": "Service",
        "name": copy.heading,
        "description": copy.summary,
        "url": DOMAIN + file,
        "image": DOMAIN + photo,
        "areaServed": ([{"@type": "Place", "name": place} for place in
                        ("Costa Brava", *NEARBY, "Begur")]
                       if key == "coast" else {"@type": "AdministrativeArea", "name": "Provincia de Girona"}),
        "provider": {
            "@type": "HomeAndConstructionBusiness",
            "@id": BUSINESS_ID,
            "name": BUSINESS_NAME,
            "url": DOMAIN,
            "telephone": f"+{phone}",
        },
    }
    coverage = f"<p>{escape(text.areas)}</p>"
    if language in ("es", "ca") and key in ("bathroom", "integral", "construction"):
        coverage += coverage_nearby(language)
    area_class = "service-page__area"
    if key == "coast":
        area_class += " service-page__area--coast"
        coverage = f"""<div class="service-page__coverage">
      {coverage_nearby(language)}
    </div>
    {coverage_projects(language, file, keys=("construction", "kitchen", "bathroom"))}"""
    if language == "es" and key == "integral":
        coverage += ('<p>Si buscas una reforma en estos pueblos, cuéntanos qué quieres cambiar y cuándo podemos visitar la vivienda. '
                     'Para una segunda residencia, acordamos contigo cómo organizar la visita y el seguimiento de la obra.</p>')
    if language == "en" and key == "facade":
        coverage = ('<div><p>We work from Roses and cover nearby towns including Cadaqués, Empuriabrava, El Port de la Selva and L’Escala. '
                    'If your property is elsewhere in Girona province, tell us where it is so we can confirm whether we can travel there.</p>'
                    '<p>For a first assessment of a building façade, send Manolo the town and photographs showing the affected areas. '
                    'If you are also planning interior work, see our <a href="renovations-costa-brava.html">home renovation service on the Costa Brava</a>.</p></div>')
    if language == "en" and key == "coast":
        coverage = coverage.replace('</div>', '<p>Tell us where your home is and what you would like to renovate so we can arrange the first visit. '
                                    'For exterior work, see our <a href="facade-restoration-girona.html">façade restoration service in Girona</a>.</p></div>', 1)
    content = f"""  <a class="service-page__back" href="{home}#tipos-de-reforma"><span aria-hidden="true">←</span> {text.home}</a>
  <section class="service-page__hero" aria-labelledby="servicio">
    <div class="service-page__lead">
      <h1 id="servicio">{escape(copy.heading)}</h1>
      <p>{escape(copy.summary)}</p>
      {actions}
    </div>
    <figure>
      <img src="{relative(photo, file)}" width="{width}" height="{height}" alt="{escape(image_alt)}" fetchpriority="high">
      <figcaption>{photo_caption}</figcaption>
    </figure>
  </section>{new_build}
  <section class="service-page__scope" aria-labelledby="revision">
    <h2 id="revision">{text.scope}</h2>
    <div>
      <ul>
{scope}
      </ul>
      <details>
        <summary>{escape(copy.question)}</summary>
        <p>{escape(copy.answer)}</p>
      </details>
    </div>
  </section>{budget}{second_home}{work}
  <div class="{area_class}">
    {coverage}
    <div class="service-page__actions">
      <a href="{home}#obras-reales">{text.works}</a>
      <a href="{home}#contacto">{text.contact}</a>
    </div>
  </div>
  <nav class="service-directory" aria-labelledby="otras-reformas">
    <h2 id="otras-reformas">{text.other}</h2>
    <ul>
{service_links(language, file, current=key)}
    </ul>
  </nav>"""
    return page_frame(
        language, homepage, pages, home, heading=copy.heading, description=copy.summary,
        photo=photo, image_alt=image_alt, schema=schema, content=content, with_call=with_call,
    )


def project_page(language, key, homepage):
    text = LABELS[language]
    project = PROJECTS[key]
    case, story = project.translations[language]
    home = "../" if language == "es" else relative(home_file(language), story.file)
    service = relative(service_file(language, key), story.file)
    original = relative(project.original, story.file)
    image = project_image(
        project, story.file, "(max-width: 44rem) 94vw, (max-width: 78rem) 58vw, 46rem",
        case.image_alt, 'fetchpriority="high"',
    )
    phone = fragment(r'href="tel:\+(\d+)" class="brief__call"', homepage)
    whatsapp = f"https://wa.me/{phone}?{urlencode({'text': story.message})}"
    schema = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": case.title,
        "description": case.result,
        "url": DOMAIN + story.file,
        "inLanguage": language,
        "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": DOMAIN + project.original},
        "publisher": {"@id": BUSINESS_ID, "name": BUSINESS_NAME},
    }
    if project.location:
        schema["contentLocation"] = {"@type": "Place", "name": project.location}
    if project.detail_photo:
        detail_path, detail_width, detail_height = project.detail_photo
        detail_src = relative(detail_path, story.file)
        details = f"""      <div class="project-story">
        <figure class="project-story__photo">
          <a href="{detail_src}"><img src="{detail_src}" alt="{escape(story.first_detail)}" width="{detail_width}" height="{detail_height}" loading="lazy" decoding="async"></a>
          <figcaption>{escape(story.first_detail)}</figcaption>
        </figure>
        <p>{escape(story.second_detail)}</p>
      </div>"""
    else:
        first_crop, second_crop = project.crops
        first_alt = escape(story.first_detail) if language == "es" else ""
        second_alt = escape(story.second_detail) if language == "es" else ""
        details = f"""      <div class="project-story__views">
        <figure>
          <div class="project-story__crop project-story__crop--{first_crop}">
            <img src="{original}" alt="{first_alt}" width="{project.width}" height="{project.height}" loading="lazy" decoding="async">
          </div>
          <figcaption>{escape(story.first_detail)}</figcaption>
        </figure>
        <figure>
          <div class="project-story__crop project-story__crop--{second_crop}">
            <img src="{original}" alt="{second_alt}" width="{project.width}" height="{project.height}" loading="lazy" decoding="async">
          </div>
          <figcaption>{escape(story.second_detail)}</figcaption>
        </figure>
      </div>"""
    actions = f"""<div class="service-contact">
        <a class="action action--main" href="tel:+{phone}">{escape(text.call)}</a>
        <a class="action service-contact__whatsapp" href="{escape(whatsapp)}">{escape(text.whatsapp)}</a>
      </div>"""
    coast_link = ""
    if project.detail_photo:
        coast = relative(service_file(language, "coast"), story.file)
        coast_link = f'\n    <a class="project-link" href="{coast}">{escape(SERVICES[language]["coast"].heading)}</a>'
    content = f"""  <a class="service-page__back" href="{home}#obras-reales"><span aria-hidden="true">←</span> {escape(text.works)}</a>
  <article class="project-story" aria-labelledby="proyecto">
    <header class="project-story__intro">
      <h1 id="proyecto">{escape(case.title)}</h1>
      <p>{escape(case.result)}</p>
    </header>
    <figure class="project-story__photo">
      {image}
      <figcaption><a class="project-link" href="{original}">{escape(story.photo)} <span aria-hidden="true">↗</span></a></figcaption>
    </figure>
    <section class="project-story__details" aria-labelledby="detalles">
      <h2 id="detalles">{escape(story.details)}</h2>
{details}
    </section>
    <section class="service-page__area project-story__contact" aria-labelledby="consulta">
      <div>
        <h2 id="consulta">{escape(story.cta)}</h2>
        <p>{escape(case.approach)}</p>
      </div>
      {actions}
    </section>
  </article>
  <section class="service-directory" aria-labelledby="otras-obras">
    <h2 id="otras-obras">{escape(text.works)}</h2>
    {coverage_projects(language, story.file, keys=tuple(project_key for project_key in ("integral", "kitchen", "bathroom", "construction") if project_key != key))}
  </section>
  <nav class="project-story__links" aria-label="{escape(text.other)}">
    <a class="project-link" href="{service}">{escape(SERVICES[language][key].heading)}</a>{coast_link}
    <a class="project-link" href="{home}#obras-reales">{escape(text.works)}</a>
  </nav>"""
    return page_frame(
        language, homepage, PROJECT_FILES[key], home, heading=case.title, description=case.result,
        photo=project.original, image_alt=case.image_alt, schema=schema, content=content,
        with_call=True, meta_description=case.meta_description,
    )


def label_business(html):
    source = fragment(r'<script type="application/ld\+json">\n(.*?)\n</script>', html)
    original = source
    record = json.loads(source)
    if record["@type"] != "HomeAndConstructionBusiness" or record["url"] != DOMAIN:
        raise ValueError("Expected the business entity for mrsalas.es")
    fields = {
        "name": BUSINESS_NAME,
        "@id": BUSINESS_ID,
        "alternateName": "M.R. Salas",
    }
    for key, value in fields.items():
        line = f'  "{key}": {json.dumps(value, ensure_ascii=False)},'
        if key in record:
            previous = f'  "{key}": {json.dumps(record[key], ensure_ascii=False)},'
            source = source.replace(previous, line, 1)
        else:
            insert_at = source.index('\n  "description":')
            source = source[:insert_at] + "\n" + line + source[insert_at:]
    if any(json.loads(source).get(key) != value for key, value in fields.items()):
        raise ValueError("The business identity could not be updated")
    return html.replace(original, source, 1)


def coverage_nearby(language):
    places = ", ".join(NEARBY[1:])
    return (f'<p data-coverage-nearby="">'
            f'{escape(NEARBY_LABEL[language])} <strong>{escape(places)}</strong>.</p>')


def coverage_projects(language, source, keys=("kitchen", "bathroom")):
    links = []
    for key in keys:
        project = PROJECTS[key]
        case, story = project.translations[language]
        href = relative(story.file, source)
        thumbnail = relative(project.thumbnail, source)
        alt = escape(case.image_alt) if language == "es" else ""
        hidden = ' aria-hidden="true"' if alt else ""
        links.append(
            f'<li><a href="{href}"><img src="{thumbnail}" width="80" height="60" alt="{alt}"{hidden} '
            f'loading="lazy" decoding="async"><span>{escape(case.title)}</span>'
            '<span aria-hidden="true">↗</span></a></li>'
        )
    return '<ul class="coverage-projects" data-coverage-projects="">\n  ' + "\n  ".join(links) + "\n</ul>"


def link_from_home(language, html):
    file = home_file(language)
    html = label_business(html)
    text = LABELS[language]
    html = re.sub(rf"  {BEGIN}.*?{END}\n\n", "", html, count=1, flags=re.DOTALL)
    for name in ("servicios-seo.css", "zona-de-trabajo.css"):
        url = stylesheet_url(name, file)
        pattern = rf'href="{re.escape(name)}(?:\?v=[a-f0-9]+)?"'
        html, count = re.subn(pattern, f'href="{url}"', html, count=1)
        if not count:
            stylesheet = f'<link rel="stylesheet" href="{url}">\n'
            html = html.replace("</head>", stylesheet + "</head>", 1)
    marker = '  <section class="real-works page-section" id="obras-reales"'
    if html.count(marker) != 1:
        raise ValueError(f"Cannot add service links to {file}")
    directory = f"""  {BEGIN}
  <nav class="service-directory container" id="tipos-de-reforma" aria-labelledby="tipos-title">
    <h2 id="tipos-title">{text.intro}</h2>
    <ul>
{service_links(language, file)}
    </ul>
  </nav>
  {END}

"""
    for key in ("integral", "kitchen", "bathroom"):
        project = PROJECTS[key]
        _, story = project.translations[language]
        project_link = f'href="{story.file}"'
        if project_link in html:
            continue
        original = re.escape(project.original)
        card = fragment(rf'<a class="real-works__card" href="{original}".*?</a>', html)
        updated_card = re.sub(r' data-works-photo aria-label="[^"]+"', "", card, count=1)
        updated_card = updated_card.replace(f'href="{project.original}"', project_link, 1)
        updated_card = re.sub(r'(<img [^>]*?alt=")[^"]+(")', r'\1\2', updated_card, count=1)
        updated_card = re.sub(
            r'(<span class="real-works__open">)[^<]+',
            lambda match: match[1] + escape(story.link),
            updated_card,
            count=1,
        )
        html = html.replace(card, updated_card, 1)
    title, summary, link, faq = COVERAGE[language]
    html = html.replace('<p class="salas-place">Roses · Alt Empordà</p>',
                        '<p class="salas-place">Roses · Costa Brava</p>', 1)
    area = fragment(r'<h2 id="service-area-title">.*?</h2>\s*<p>.*?</p>', html)
    href = service_file(language, "coast")
    new_area = (f'<h2 id="service-area-title">{escape(title)}</h2>\n'
                f'        <p>{escape(summary)}</p>\n'
                f'        {coverage_nearby(language)}\n'
                f'        <p><a class="project-link" href="{href}">{escape(link)} '
                '<span aria-hidden="true">↗</span></a></p>\n'
                f'        {coverage_projects(language, file)}')
    area_pattern = (r'<h2 id="service-area-title">.*?</h2>\s*<p>.*?</p>'
                    r'(?:\s*<p data-coverage-nearby="">.*?</p>)?'
                    rf'(?:\s*<p><a class="project-link" href="{re.escape(href)}">.*?</a></p>)?'
                    r'(?:\s*<ul (?:class="coverage-projects" )?data-coverage-projects="">.*?</ul>)?')
    html = re.sub(area_pattern, lambda match: new_area, html, count=1, flags=re.DOTALL)
    faq_pattern = r'(<details><summary>[^<]+</summary><p>)[^<]*(</p></details>\n  </section>\n\n  <section class="service-area")'
    html, updated = re.subn(faq_pattern, lambda m: m[1]+escape(faq)+m[2], html, count=1)
    if updated != 1 or not area:
        raise ValueError(f"Cannot update coverage for {file}")
    return html.replace(marker, directory + marker, 1)


def sitemap():
    root = ElementTree.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    urls = [home_url(lang) for lang in LANGUAGES]
    urls.extend(DOMAIN + service_file(lang, key) for lang in LANGUAGES for key in PHOTOS)
    urls.extend(DOMAIN + pages[lang] for pages in PROJECT_FILES.values() for lang in LANGUAGES)
    for url in urls:
        ElementTree.SubElement(ElementTree.SubElement(root, "url"), "loc").text = url
    ElementTree.indent(root, space="  ")
    return '<?xml version="1.0" encoding="UTF-8"?>\n' + ElementTree.tostring(root, encoding="unicode") + "\n"


def main():
    if set(SERVICES) != set(LANGUAGES) or any(set(rows) != set(PHOTOS) for rows in SERVICES.values()):
        raise ValueError("Every language must have the same set of services")
    if any(key not in PHOTOS or set(project.translations) != set(LANGUAGES) for key, project in PROJECTS.items()):
        raise ValueError("Every project must match a service and have all languages")
    outputs = {ROOT / "sitemap.xml": sitemap()}
    for language in LANGUAGES:
        path = ROOT / home_file(language)
        homepage = path.read_text(encoding="utf-8")
        outputs[path] = link_from_home(language, homepage)
        for key, pages in PROJECT_FILES.items():
            outputs[ROOT / pages[language]] = project_page(language, key, homepage)
        for key in PHOTOS:
            page = ROOT / service_file(language, key)
            outputs[page] = service_page(language, key, homepage)

    for path, content in outputs.items():
        if path.suffix == ".html" and '<script src="/clics-contacto.js?v=1" defer></script>' not in content:
            outputs[path] = content.replace("</body>", "\n" + '<script src="/clics-contacto.js?v=1" defer></script>' + "\n</body>", 1)

    analytics = '<link rel="stylesheet" href="/visitas-analytics.css">\n<script src="/visitas-config.js" defer></script>\n<script src="/visitas-analytics.js" defer></script>\n'
    for path, content in outputs.items():
        if path.suffix == ".html" and "/visitas-config.js" not in content:
            outputs[path] = content.replace("</head>", analytics + "</head>", 1)

    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        previous = path.read_text(encoding="utf-8") if path.is_file() else None
        if content != previous:
            path.write_text(content, encoding="utf-8")
    print(f"{len(LANGUAGES) * len(PHOTOS)} páginas de servicios, {len(LANGUAGES)} portadas y {len(LANGUAGES) * len(PROJECT_FILES)} fichas de obra generadas.")


if __name__ == "__main__":
    main()
