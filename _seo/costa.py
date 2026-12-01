"""Coverage and regional service copy for the six M.R. Salas locales."""

from contenido import Service


NEARBY = ("Roses", "Empuriabrava", "Castelló d’Empúries", "Palau-saverdera", "Vilajuïga")
NEARBY_LABEL = {
    "es": "También trabajamos habitualmente en",
    "ca": "També treballem habitualment a",
    "fr": "Nous intervenons aussi régulièrement à",
    "en": "We also regularly work in",
    "de": "Wir arbeiten auch regelmäßig in",
    "nl": "We werken ook regelmatig in",
}


# Heading, area text, link, and the reply to the existing coverage question.
COVERAGE = {
    "es": ("Costa Brava y provincia de Girona",
           "Desde Roses hacemos reformas en L’Escala, El Port de la Selva y otros municipios de la costa. También nos desplazamos hasta Begur según la obra. Dinos dónde está la vivienda y hablamos del proyecto.",
           "Ver reformas en la Costa Brava",
           "Sí. Desde Roses trabajo en L’Escala y El Port de la Selva, y puedo desplazarme hasta Begur según el proyecto."),
    "ca": ("Costa Brava i província de Girona",
           "Des de Roses fem reformes a l’Escala, el Port de la Selva i altres municipis de la costa. També ens desplacem fins a Begur segons l’obra. Digues-nos on és l’habitatge i en parlem.",
           "Veure reformes a la Costa Brava",
           "Sí. Des de Roses treballo a l’Escala i el Port de la Selva, i em puc desplaçar fins a Begur segons l’obra."),
    "fr": ("Costa Brava et province de Gérone",
           "Depuis Roses, nous intervenons à L’Escala, à El Port de la Selva et dans d’autres communes du littoral. Selon le chantier, nous nous déplaçons jusqu’à Begur. Indiquez-nous où se trouve votre logement pour discuter du projet.",
           "Voir les rénovations sur la Costa Brava",
           "Oui. Basé à Roses, j’interviens à L’Escala et à El Port de la Selva, et je peux me déplacer jusqu’à Begur selon le projet."),
    "en": ("Costa Brava and the province of Girona",
           "From our base in Roses we carry out renovations in L’Escala, El Port de la Selva and other coastal towns. We can travel as far as Begur, depending on the project. Tell us where your home is so we can discuss the work.",
           "See Costa Brava renovations",
           "Yes. I’m based in Roses and work in L’Escala and El Port de la Selva. I can travel as far as Begur depending on the project."),
    "de": ("Costa Brava und Provinz Girona",
           "Von Roses aus übernehmen wir Renovierungen in L’Escala, El Port de la Selva und weiteren Küstenorten. Je nach Projekt fahren wir bis nach Begur. Sagen Sie uns, wo Ihre Immobilie liegt, dann besprechen wir die Arbeiten.",
           "Renovierungen an der Costa Brava ansehen",
           "Ja. Von Roses aus arbeite ich in L’Escala und El Port de la Selva. Je nach Projekt komme ich auch bis nach Begur."),
    "nl": ("Costa Brava en de provincie Girona",
           "Vanuit Roses voeren we renovaties uit in L’Escala, El Port de la Selva en andere kustplaatsen. Afhankelijk van het project komen we ook tot in Begur. Vertel ons waar uw woning ligt, dan bespreken we de werkzaamheden.",
           "Bekijk renovaties aan de Costa Brava",
           "Ja. Vanuit Roses werk ik in L’Escala en El Port de la Selva. Afhankelijk van het project kom ik ook tot in Begur."),
}

COAST = {
    "es": Service(
        "reformas-costa-brava", "Reformas en la Costa Brava", "Reformas y rehabilitación en la Costa Brava",
        "Reformas de viviendas y segundas residencias con Manolo Rodríguez. Trabajamos desde Roses, entre L’Escala y El Port de la Selva, y podemos desplazarnos hasta Begur según la obra.",
        ("Cuéntanos qué quieres reformar y en qué municipio está la vivienda. Con fotos y medidas aproximadas podemos orientar la primera visita.",
         "En la casa revisamos la distribución, las instalaciones y los acabados. Si hay humedad o partes deterioradas, valoramos su origen antes de decidir los remates.",
         "Si vienes solo por temporadas, acordamos el acceso y qué decisiones conviene tomar antes de empezar."),
        "¿Puedo consultar una reforma si vivo fuera?",
        "Sí. Envíame el municipio, lo que quieres cambiar y algunas fotos. Indicaremos qué conviene revisar en persona y cómo organizar la visita.",
        "Salón con chimenea de la galería de obras de M.R. Salas"),
    "ca": Service(
        "reformes-costa-brava", "Reformes a la Costa Brava", "Reformes i rehabilitació a la Costa Brava",
        "Reformes d’habitatges i segones residències amb en Manolo Rodríguez. Treballem des de Roses, entre l’Escala i el Port de la Selva, i ens podem desplaçar fins a Begur segons l’obra.",
        ("Explica’ns què vols reformar i en quin municipi és l’habitatge. Les fotos i les mides aproximades ens ajuden a preparar la primera visita.",
         "A l’habitatge revisem la distribució, les instal·lacions i els acabats. Si hi ha humitats o parts deteriorades, en valorem l’origen abans de decidir els acabats.",
         "Si només hi vens per temporades, acordem com accedir-hi i quines decisions convé prendre abans de començar."),
        "Puc consultar una reforma si visc fora?",
        "Sí. Envia’m el municipi, què vols canviar i unes quantes fotos. Et diré què cal veure en persona i com podem organitzar la visita.",
        "Sala amb llar de foc de la galeria d’obres de M.R. Salas"),
    "fr": Service(
        "renovation-costa-brava", "Rénovation sur la Costa Brava", "Rénovation et réhabilitation sur la Costa Brava",
        "Manolo Rodríguez rénove maisons, appartements et résidences secondaires. Basés à Roses, nous intervenons entre L’Escala et El Port de la Selva, et jusqu’à Begur selon le chantier.",
        ("Indiquez le type de travaux et la commune. Quelques photos et des dimensions approximatives nous aident à préparer la première visite.",
         "Sur place, nous examinons l’agencement, les installations et les finitions. En cas d’humidité ou de dégradation, nous cherchons d’abord à en comprendre la cause.",
         "Si vous occupez le logement par intermittence, nous convenons de l’accès et des décisions à prendre avant le début des travaux."),
        "Puis-je préparer un projet de rénovation à distance ?",
        "Oui. Envoyez-moi la commune, vos besoins et quelques photos. Nous verrons ce qui doit être examiné sur place et comment organiser la visite.",
        "Salon avec cheminée de la galerie de réalisations de M.R. Salas"),
    "en": Service(
        "renovations-costa-brava", "Renovations on the Costa Brava", "Home renovations on the Costa Brava",
        "Renovations for homes and second homes with Manolo Rodríguez. From Roses we cover L’Escala and El Port de la Selva, and can travel as far as Begur depending on the project.",
        ("Tell us what you want to change and where the property is. Photos and approximate measurements help us prepare for the first visit.",
         "On site we look at the layout, services and finishes. If we find damp or deterioration, we look into the cause before deciding how to finish the work.",
         "If you only visit seasonally, we agree how to access the property and which decisions are needed before work starts."),
        "Can I plan a renovation if I live elsewhere?",
        "Yes. Send the town, details of what you want to change and a few photos. I’ll tell you what we need to see in person and how we can arrange the visit.",
        "Living room with a fireplace from the M.R. Salas project gallery"),
    "de": Service(
        "sanierung-costa-brava", "Renovierungen an der Costa Brava", "Renovierung und Sanierung an der Costa Brava",
        "Manolo Rodríguez renoviert Häuser, Wohnungen und Ferienimmobilien. Von Roses aus arbeiten wir zwischen L’Escala und El Port de la Selva, je nach Projekt auch bis nach Begur.",
        ("Nennen Sie uns den Ort und die geplanten Arbeiten. Fotos und ungefähre Maße helfen uns bei der Vorbereitung des ersten Termins.",
         "Vor Ort prüfen wir Raumaufteilung, Installationen und Oberflächen. Feuchtigkeit oder Schäden sehen wir uns an, bevor wir die Ausführung besprechen.",
         "Wenn Sie nur zeitweise vor Ort sind, klären wir den Zugang und welche Entscheidungen vor Beginn der Arbeiten anstehen."),
        "Kann ich eine Renovierung aus der Ferne vorbereiten?",
        "Ja. Schicken Sie mir den Ort, Ihre Wünsche und einige Fotos. Ich sage Ihnen, was vor Ort geprüft werden sollte und wie wir den Termin organisieren können.",
        "Wohnzimmer mit Kamin aus der Projektgalerie von M.R. Salas"),
    "nl": Service(
        "renovatie-costa-brava", "Renovaties aan de Costa Brava", "Woningrenovatie aan de Costa Brava",
        "Manolo Rodríguez renoveert huizen, appartementen en tweede woningen. Vanuit Roses werken we tussen L’Escala en El Port de la Selva, en afhankelijk van het project ook tot in Begur.",
        ("Vertel ons wat u wilt renoveren en in welke gemeente de woning ligt. Foto’s en geschatte afmetingen helpen bij de voorbereiding van het eerste bezoek.",
         "Ter plaatse bekijken we de indeling, installaties en afwerking. Bij vocht of schade zoeken we eerst uit wat de oorzaak kan zijn.",
         "Als u er alleen tijdens bepaalde seizoenen bent, spreken we af hoe we binnen kunnen en welke keuzes vóór de start nodig zijn."),
        "Kan ik een renovatie op afstand voorbereiden?",
        "Ja. Stuur me de gemeente, wat u wilt veranderen en enkele foto’s. Ik geef aan wat ter plaatse bekeken moet worden en hoe we het bezoek kunnen inplannen.",
        "Woonkamer met haard uit de projectgalerij van M.R. Salas"),
}
