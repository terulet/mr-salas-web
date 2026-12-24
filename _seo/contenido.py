"""Textos de servicio y términos de búsqueda de M.R. Salas."""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class Service:
    slug: str
    nav: str
    heading: str
    summary: str
    points: tuple
    question: str
    answer: str
    image_alt: str
    link_label: str = ""


SERVICES = {
    "es": {
        "integral": Service(
            slug="reformas-integrales-roses", nav="Reformas integrales",
            heading="Reformas en Roses para casas y pisos",
            summary="Reformas integrales de casas, pisos y segundas residencias en Roses. Visitamos la vivienda para valorar la distribución, las instalaciones y los acabados.",
            points=(
                "Vemos contigo qué distribución, almacenamiento y acabados necesita la vivienda. Si la reforma incluye cocina y baño, valoramos cómo encajan en el conjunto.",
                "Decidimos qué instalaciones se pueden conservar y qué conviene renovar antes de cerrar paredes y suelos.",
                "Si la vivienda se usa por temporadas, hablamos de cuándo podrás acceder a ella y qué partes de la obra conviene hacer juntas.",
            ),
            question="¿Puedo reformar el piso por fases?",
            answer="Lo hablamos en la primera visita. Empezar por una estancia tiene sentido si se puede separar del resto. Si varios espacios comparten instalaciones o pavimento, conviene valorar esas dependencias antes de decidir el orden.",
            image_alt="Salón con chimenea de una vivienda en la galería de M.R. Salas",
            link_label="Reformas en Roses",
        ),
        "kitchen": Service(
            slug="reforma-cocinas-roses", nav="Reforma de cocinas",
            heading="Reformas de cocinas en Roses",
            summary="Reformamos cocinas en Roses. Manolo visita tu vivienda para revisar la distribución, las instalaciones y los acabados antes de planificar la obra.",
            points=(
                "Tomamos como punto de partida el paso entre encimera, fregadero y zona de cocción, además del espacio para abrir muebles y electrodomésticos.",
                "Antes de mover el fregadero o abrir la cocina al salón, revisamos tomas, desagüe, ventilación y condiciones del tabique.",
                "Planificamos el orden de revestimientos, encimera y mobiliario para que los encuentros queden resueltos antes del montaje.",
            ),
            question="¿Se puede abrir la cocina al salón?",
            answer="Depende del tabique y de las instalaciones que pasen por él. Vemos primero el alcance en la vivienda para saber qué comprobaciones hacen falta.",
            image_alt="Cocina abierta de la galería de trabajos reales de M.R. Salas",
            link_label="Reformas de cocinas en Roses",
        ),
        "bathroom": Service(
            slug="reforma-banos-roses", nav="Reforma de baños",
            heading="Reformas de baños en Roses",
            summary="Reformamos baños en Roses, desde cambiar la bañera por una ducha hasta renovar toda la estancia. Manolo revisa contigo la distribución y los acabados.",
            points=(
                "Comprobamos la altura disponible y el desagüe para decidir cómo colocar el plato de ducha y cómo rematar la entrada.",
                "Revisamos la impermeabilización y los encuentros con paredes, suelo y mampara, especialmente donde cae el agua.",
                "Si se cambia todo el baño, acordamos la posición de sanitarios, lavabo y muebles antes de elegir revestimientos.",
            ),
            question="¿Tengo que cambiar todos los azulejos si retiro la bañera?",
            answer="A veces basta con rehacer la zona afectada. Revisamos si el revestimiento existente se puede conservar y cómo quedarán la unión y las piezas de remate.",
            image_alt="Baño con doble lavabo en una obra de M.R. Salas",
            link_label="Reformas de baños en Roses",
        ),
        "facade": Service(
            slug="rehabilitacion-fachadas-girona", nav="Rehabilitación de fachadas",
            heading="Rehabilitación de fachadas en Girona",
            summary="Desde Roses, M.R. Salas revisa fachadas con revoco deteriorado, fisuras o humedad. Indica el municipio y qué has observado para valorar el alcance.",
            points=(
                "Observamos dónde se desprende el revestimiento, cómo es el soporte y si las marcas aparecen también cerca de ventanas o balcones.",
                "Revisamos entradas de agua y remates antes de decidir si procede una reparación localizada o una intervención más amplia.",
                "La altura, el acceso y el estado del revestimiento condicionan la forma de trabajar. Los valoramos antes de definir el presupuesto.",
            ),
            question="¿Puedo pintar directamente sobre una fachada con humedad?",
            answer="Primero hay que averiguar de dónde viene la humedad y cómo está el soporte. Con eso se decide qué reparación y qué revestimiento tienen sentido.",
            image_alt="Fachada de piedra de la galería de obras de M.R. Salas",
        ),
        "terrace": Service(
            slug="reforma-terrazas-porches-roses", nav="Terrazas y porches",
            heading="Reforma de terrazas y porches en Roses",
            summary="Si el suelo exterior se mueve, se encharca o deja pasar agua, Manolo revisa la terraza o el porche para valorar el pavimento, las pendientes y el desagüe.",
            points=(
                "Comprobamos por dónde sale el agua y qué ocurre cerca de la puerta, las juntas, el sumidero y el remate contra los muros.",
                "Antes de elegir un pavimento, revisamos el soporte y qué hay debajo de la terraza, sobre todo cuando cubre una estancia.",
                "Buscamos un acabado adecuado al uso del espacio y a su exposición a la intemperie, tanto para una terraza abierta como para un porche.",
            ),
            question="¿Se puede colocar un pavimento nuevo encima del antiguo?",
            answer="Depende del soporte, de las pendientes y de la altura que quede en puertas y desagües. Ver la terraza permite decidir si se puede conservar el pavimento o si conviene levantarlo.",
            image_alt="Vivienda con terrazas en la galería de obras de M.R. Salas",
        ),
    },
    "ca": {
        "integral": Service(
            slug="reformes-integrals-roses", nav="Reformes integrals",
            heading="Reformes a Roses per a cases i pisos",
            summary="Reformes integrals de cases, pisos i segones residències a Roses. Visitem l’habitatge per valorar la distribució, les instal·lacions i els acabats.",
            points=(
                "Parlem de com fas servir l’habitatge i de quines estances necessiten una altra distribució, més espai per desar o uns acabats nous.",
                "Decidim quines instal·lacions es poden aprofitar i quines convé renovar abans de tancar parets i paviments.",
                "Si hi vens per temporades, acordem quan tindràs accés a l’habitatge i quins treballs té sentit agrupar.",
            ),
            question="Puc reformar el pis per fases?",
            answer="Ho valorem a la primera visita. Es pot començar per una estança si es pot separar de la resta. Si diferents espais comparteixen instal·lacions o paviment, cal tenir-ho en compte a l’hora d’ordenar els treballs.",
            image_alt="Sala d’estar amb llar de foc, de la galeria d’obres de M.R. Salas",
            link_label="Reformes a Roses",
        ),
        "kitchen": Service(
            slug="reforma-cuines-roses", nav="Reforma de cuines",
            heading="Reforma de cuines a Roses",
            summary="Renova la cuina perquè et sigui còmoda cada dia. Amb en Manolo revisem la distribució, els acabats i les peces que val la pena aprofitar.",
            points=(
                "Mirem el recorregut entre el taulell, l’aigüera i la zona de cocció, i l’espai per obrir mobles i electrodomèstics.",
                "Per moure l’aigüera o obrir la cuina al menjador, primer revisem les preses, el desguàs, la ventilació i l’envà.",
                "Acordem l’ordre dels revestiments, el taulell i els mobles perquè els punts d’unió quedin resolts abans del muntatge.",
            ),
            question="Es pot obrir la cuina al menjador?",
            answer="Depèn de l’envà i de les instal·lacions que hi passin. Primer veiem l’habitatge i determinem què s’ha de comprovar.",
            image_alt="Cuina oberta de la galeria d’obres reals de M.R. Salas",
        ),
        "bathroom": Service(
            slug="reforma-banys-roses", nav="Reforma de banys",
            heading="Reforma de banys a Roses",
            summary="Canvia la banyera per una dutxa o reforma tot el bany. En Manolo revisa amb tu el desguàs, els revestiments i la distribució.",
            points=(
                "Comprovem l’alçada disponible i el desguàs per decidir com col·locar el plat de dutxa i resoldre l’accés.",
                "Revisem la impermeabilització i les unions amb el terra, les parets i la mampara, sobretot on cau l’aigua.",
                "Si es reforma tot el bany, acordem on van els sanitaris, la pica i els mobles abans de triar les rajoles.",
            ),
            question="Cal canviar totes les rajoles si trec la banyera?",
            answer="De vegades es pot intervenir només a la zona afectada. Comprovem si es poden aprofitar les rajoles existents i com quedaran la unió i els remats.",
            image_alt="Bany amb doble pica en una obra de M.R. Salas",
        ),
        "facade": Service(
            slug="rehabilitacio-facanes-girona", nav="Rehabilitació de façanes",
            heading="Rehabilitació de façanes a Girona",
            summary="Des de Roses, M.R. Salas revisa façanes amb arrebossat deteriorat, fissures o humitat. Explica’ns què hi veus i en quin municipi és la finca.",
            points=(
                "Mirem on es desprèn el revestiment i com és el suport, especialment a prop de balcons i finestres.",
                "Revisem les entrades d’aigua i els remats abans de decidir si cal una reparació puntual o una actuació més àmplia.",
                "L’alçada, l’accés i l’estat del revestiment influeixen en la manera de treballar i s’han de valorar abans de fer pressupost.",
            ),
            question="Puc pintar directament sobre una façana amb humitat?",
            answer="Primer cal saber d’on ve la humitat i en quin estat es troba el suport. Això permet escollir la reparació i l’acabat adequats.",
            image_alt="Façana de pedra de la galeria d’obres de M.R. Salas",
        ),
        "terrace": Service(
            slug="reforma-terrasses-porxos-roses", nav="Terrasses i porxos",
            heading="Reforma de terrasses i porxos a Roses",
            summary="Si es mou el paviment, s’hi formen bassals o hi passa aigua, en Manolo revisa la terrassa o el porxo, els pendents i el desguàs.",
            points=(
                "Comprovem per on surt l’aigua, sobretot als embornals, les juntes i les trobades amb portes i murs.",
                "Revisem el suport i què hi ha sota la terrassa abans de triar un paviment, especialment si hi ha una estança a sota.",
                "Busquem un acabat adequat a l’ús de l’espai i a l’exposició a la intempèrie, tant en un porxo com en una terrassa oberta.",
            ),
            question="Es pot posar un paviment nou sobre l’antic?",
            answer="Depèn de l’estat del suport, els pendents i l’alçada lliure a portes i desguassos. A la visita veiem si es pot conservar o si s’ha d’aixecar.",
            image_alt="Habitatge amb terrasses de la galeria d’obres de M.R. Salas",
        ),
    },
    "fr": {
        "integral": Service(
            slug="renovation-maison-roses", nav="Rénovation complète",
            heading="Rénovation de maison à Roses, en Espagne",
            summary="Vous souhaitez rénover une maison, un appartement ou une résidence secondaire à Roses ? Faites le point avec Manolo Rodríguez lors d’une première visite.",
            points=(
                "On examine l’usage des pièces avant de choisir ce qu’il faut redistribuer, conserver ou remettre en état.",
                "On repère les réseaux à reprendre avant de refermer les cloisons ou de finir les sols.",
                "Si vous venez à Roses par périodes, on parle des dates d’accès au logement et des travaux à regrouper.",
            ),
            question="Peut-on rénover l’appartement pièce par pièce ?",
            answer="La visite permet de voir si une pièce peut être traitée séparément. Si plusieurs pièces partagent des réseaux ou un même revêtement de sol, il faut en tenir compte pour organiser les travaux.",
            image_alt="Séjour avec cheminée, issu de la galerie de réalisations de M.R. Salas",
        ),
        "kitchen": Service(
            slug="renovation-cuisine-roses", nav="Rénovation de cuisine",
            heading="Rénovation de cuisine à Roses",
            summary="Réorganisez votre cuisine à Roses avec Manolo. Lors de la visite, on examine les passages, les équipements et les finitions à garder ou à remplacer.",
            points=(
                "On vérifie la circulation entre le plan de travail, l’évier et la cuisson ainsi que le dégagement des meubles et des appareils.",
                "Avant de déplacer l’évier ou d’ouvrir sur le séjour, on examine les arrivées, l’évacuation, la ventilation et la cloison.",
                "On fixe l’ordre des revêtements, du plan de travail et du mobilier pour traiter les raccords avant la pose.",
            ),
            question="Peut-on ouvrir la cuisine sur le séjour ?",
            answer="Cela dépend de la cloison et des réseaux qui la traversent. La visite sert à préciser les vérifications à faire avant d’arrêter le projet.",
            image_alt="Cuisine ouverte de la galerie des réalisations de M.R. Salas",
        ),
        "bathroom": Service(
            slug="renovation-salle-de-bain-roses", nav="Rénovation de salle de bains",
            heading="Rénovation de salle de bains à Roses",
            summary="Remplacez la baignoire par une douche ou refaites toute la salle de bains. Manolo examine avec vous l’évacuation, l’agencement et les revêtements.",
            points=(
                "On vérifie la hauteur disponible et l’évacuation pour positionner le receveur et prévoir l’accès à la douche.",
                "On examine l’étanchéité et les raccords autour de la douche, notamment aux jonctions entre le sol et les parois.",
                "Pour une rénovation complète, on choisit l’emplacement des sanitaires, de la vasque et des meubles avant le carrelage.",
            ),
            question="Faut-il changer tout le carrelage après avoir retiré la baignoire ?",
            answer="Dans certains cas, on peut reprendre uniquement la zone concernée. On examine l’état du carrelage existant et la façon de raccorder les nouvelles finitions.",
            image_alt="Salle de bains avec double vasque, réalisée par M.R. Salas",
        ),
        "facade": Service(
            slug="renovation-facade-gerone", nav="Rénovation de façade",
            heading="Rénovation de façade dans la province de Gérone",
            summary="Basée à Roses, M.R. Salas examine les enduits dégradés, fissures et traces d’humidité. Indiquez-nous la commune et ce que vous avez remarqué.",
            points=(
                "On repère les zones où l’enduit se détache et on observe le support près des balcons et des fenêtres.",
                "On recherche les entrées d’eau et les raccords mal protégés avant de décider s’il faut une reprise locale ou plus étendue.",
                "La hauteur, l’accès et l’état de la façade déterminent la façon dont la réparation peut être organisée.",
            ),
            question="Peut-on repeindre une façade marquée par l’humidité ?",
            answer="On commence par identifier l’origine de l’humidité et vérifier le support. La réparation et la finition dépendent ensuite de ces constats.",
            image_alt="Façade en pierre, issue de la galerie de réalisations de M.R. Salas",
        ),
        "terrace": Service(
            slug="renovation-terrasse-roses", nav="Terrasses et porches",
            heading="Rénovation de terrasse à Roses",
            summary="Un revêtement qui bouge, des flaques ou une infiltration sur votre terrasse ? Manolo inspecte la pente, l’évacuation et les raccords avant de définir les travaux.",
            points=(
                "On observe l’écoulement près des portes, des joints, des évacuations et des raccords avec les murs.",
                "On examine le support avant de choisir un revêtement, surtout si la terrasse couvre une pièce habitable.",
                "On tient compte de l’usage et de l’exposition aux intempéries pour choisir une finition adaptée à l’espace.",
            ),
            question="Peut-on poser un carrelage neuf sur l’ancien ?",
            answer="Cela dépend du support, des pentes et de la hauteur disponible aux seuils et aux évacuations. La visite permet de voir si l’ancien revêtement peut être conservé.",
            image_alt="Maison avec terrasses de la galerie de réalisations de M.R. Salas",
        ),
    },
    "en": {
        "integral": Service(
            slug="home-renovations-roses", nav="Full home renovations",
            heading="Home renovations in Roses, Spain",
            summary="Renovating a house, flat or holiday home in Roses? Walk through the property with Manolo Rodríguez to decide what to keep, repair or change.",
            points=(
                "We look at how you use each room before discussing changes to the layout, storage and finishes.",
                "We check which existing services can stay and which need attention before walls and floors are closed up.",
                "If you use the property seasonally, we discuss access dates and which parts of the work make sense to do together.",
            ),
            question="Can I renovate my flat in stages?",
            answer="We discuss this at the first visit. Some rooms can be handled separately. If work in different rooms shares plumbing, wiring or flooring, we consider those connections before agreeing the order.",
            image_alt="Living room with a fireplace from the M.R. Salas project gallery",
        ),
        "kitchen": Service(
            slug="kitchen-renovation-roses", nav="Kitchen renovation",
            heading="Kitchen renovation in Roses",
            summary="Plan a kitchen that works for you every day. At the property, Manolo reviews the layout, finishes and which existing features you could keep.",
            points=(
                "We look at the route between the worktop, sink and hob and leave enough room for cupboards and appliances to open.",
                "Before moving the sink or opening the kitchen to the living area, we check the plumbing, drainage, ventilation and wall.",
                "We agree the order for wall finishes, worktops and cabinetry so the junctions are ready before fitting.",
            ),
            question="Can I open my kitchen into the living room?",
            answer="It depends on the wall and the services that run through it. A site visit helps identify the checks needed before changing the layout.",
            image_alt="Open-plan kitchen from the M.R. Salas project gallery",
        ),
        "bathroom": Service(
            slug="bathroom-renovation-roses", nav="Bathroom renovation",
            heading="Bathroom renovation in Roses",
            summary="Replace a bath with a shower or remodel the whole bathroom. Manolo reviews the drainage, layout and finishes with you before agreeing the work.",
            points=(
                "We check the available floor depth and drainage to work out how to fit the shower tray and finish the entrance.",
                "We look at waterproofing and the junctions between the floor, walls and screen, especially around the shower.",
                "For a full refit, we agree where the basin, toilet and storage will go before choosing the tiles.",
            ),
            question="Will I need to replace all the tiles when I remove the bath?",
            answer="Sometimes only the area around the bath needs to be retiled. We look at the condition of the existing tiles and how the new finish will meet them.",
            image_alt="Bathroom with twin basins from the M.R. Salas project gallery",
        ),
        "facade": Service(
            slug="facade-restoration-girona", nav="Façade restoration",
            heading="Façade restoration in Girona province",
            summary="From Roses, M.R. Salas assesses façades with damaged render, cracks or signs of damp. Tell us where the property is and what you have noticed.",
            points=(
                "We check where render is coming away and examine the surface around windows and balconies.",
                "We look at potential paths for water and at exposed junctions before deciding between a local repair and wider work.",
                "Height, access and the condition of the surface affect how the job can be carried out and how it should be priced.",
            ),
            question="Can I paint straight over damp patches on a façade?",
            answer="First identify the source of the damp and check the condition of the underlying surface. Those findings determine which repair and finish are suitable.",
            image_alt="Stone façade from the M.R. Salas project gallery",
        ),
        "terrace": Service(
            slug="terrace-renovation-roses", nav="Terraces and porches",
            heading="Terrace and porch renovation in Roses",
            summary="If the paving lifts, water pools or a terrace leaks, Manolo can inspect the surface, slopes and drainage before agreeing what to repair.",
            points=(
                "We check how water drains near the door, joints, outlets and the places where paving meets the walls.",
                "We look at the base and what lies beneath it before choosing the paving, especially if the terrace covers a room.",
                "We choose finishes to suit how you use the space and how exposed it is to the weather.",
            ),
            question="Can new outdoor tiles go over the old ones?",
            answer="It depends on the base, the slope and the room available at thresholds and outlets. Inspecting those details helps determine whether the old surface can stay.",
            image_alt="House with terraces from the M.R. Salas project gallery",
        ),
    },
    "de": {
        "integral": Service(
            slug="haussanierung-roses", nav="Komplettsanierung",
            heading="Haus und Wohnung renovieren in Roses",
            summary="Sie möchten ein Haus, eine Wohnung oder ein Ferienhaus in Roses sanieren? Besprechen Sie mit Manolo Rodríguez vor Ort, was bleiben kann und was erneuert werden soll.",
            points=(
                "Wir besprechen, wie Sie die Räume nutzen und wo ein anderer Grundriss, mehr Stauraum oder neue Oberflächen helfen.",
                "Wir prüfen, welche Leitungen bleiben können und welche vor dem Schließen der Wände und Böden erneuert werden sollten.",
                "Wenn Sie das Objekt nur zeitweise nutzen, besprechen wir den Zugang und welche Arbeiten sich sinnvoll zusammenfassen lassen.",
            ),
            question="Kann ich meine Wohnung in Etappen renovieren?",
            answer="Beim ersten Termin klären wir, ob einzelne Räume getrennt bearbeitet werden können. Gemeinsame Leitungen und durchgehende Böden spielen bei der Reihenfolge eine Rolle.",
            image_alt="Wohnzimmer mit Kamin aus der Projektgalerie von M.R. Salas",
        ),
        "kitchen": Service(
            slug="kuechenrenovierung-roses", nav="Küchenrenovierung",
            heading="Küchenrenovierung in Roses",
            summary="Planen Sie eine Küche, die im Alltag zu Ihnen passt. Manolo schaut mit Ihnen auf den Grundriss, die Oberflächen und die vorhandene Ausstattung.",
            points=(
                "Wir prüfen die Wege zwischen Arbeitsplatte, Spüle und Kochfeld sowie den Platz zum Öffnen von Schränken und Geräten.",
                "Vor dem Versetzen der Spüle oder dem Öffnen zum Wohnraum prüfen wir Anschlüsse, Abfluss, Lüftung und Wand.",
                "Wir stimmen die Reihenfolge von Wandbelag, Arbeitsplatte und Schränken so ab, dass die Anschlüsse vor dem Einbau geklärt sind.",
            ),
            question="Lässt sich die Küche zum Wohnzimmer öffnen?",
            answer="Das hängt von der Wand und den darin verlaufenden Leitungen ab. Vor Ort lässt sich klären, welche Prüfungen für den Umbau nötig sind.",
            image_alt="Offene Küche aus der Projektgalerie von M.R. Salas",
        ),
        "bathroom": Service(
            slug="badsanierung-roses", nav="Badsanierung",
            heading="Badsanierung in Roses",
            summary="Tauschen Sie die Badewanne gegen eine Dusche oder sanieren Sie das ganze Bad. Manolo bespricht mit Ihnen Abfluss, Aufteilung und Oberflächen.",
            points=(
                "Wir prüfen die vorhandene Aufbauhöhe und den Abfluss, bevor wir die Position der Duschwanne und den Einstieg festlegen.",
                "Wir achten auf die Abdichtung und die Anschlüsse zwischen Boden, Wand und Abtrennung, besonders im Duschbereich.",
                "Bei einer Komplettsanierung klären wir die Position von Waschbecken, WC und Schränken vor der Fliesenauswahl.",
            ),
            question="Müssen beim Ausbau der Badewanne alle Fliesen erneuert werden?",
            answer="Oft kommt eine Reparatur im betroffenen Bereich infrage. Entscheidend sind der Zustand der alten Fliesen und der Übergang zur neuen Oberfläche.",
            image_alt="Bad mit zwei Waschbecken aus der Projektgalerie von M.R. Salas",
        ),
        "facade": Service(
            slug="fassadensanierung-girona", nav="Fassadensanierung",
            heading="Fassadensanierung in der Provinz Girona",
            summary="Von Roses aus prüft M.R. Salas Fassaden mit losem Putz, Rissen und Feuchtigkeit. Nennen Sie uns den Ort und was Ihnen aufgefallen ist.",
            points=(
                "Wir schauen, wo Putz abblättert und wie der Untergrund an Fenstern und Balkonen aussieht.",
                "Wir prüfen mögliche Eintrittsstellen für Wasser und die Anschlüsse, bevor wir den Umfang der Reparatur besprechen.",
                "Höhe, Zugang und Zustand der Oberfläche bestimmen, wie die Arbeiten organisiert und kalkuliert werden können.",
            ),
            question="Kann man feuchte Stellen an der Fassade einfach überstreichen?",
            answer="Zuerst klären wir die Ursache der Feuchtigkeit und den Zustand des Untergrunds. Daraus ergibt sich, welche Reparatur und welche Oberfläche infrage kommen.",
            image_alt="Natursteinfassade aus der Projektgalerie von M.R. Salas",
        ),
        "terrace": Service(
            slug="terrassensanierung-roses", nav="Terrassen und Veranden",
            heading="Terrassensanierung in Roses",
            summary="Lose Fliesen, Pfützen oder Wasser im Innenraum? Manolo begutachtet auf Ihrer Terrasse Belag, Gefälle und Entwässerung.",
            points=(
                "Wir prüfen den Wasserablauf an Türen, Fugen, Abläufen und Wandanschlüssen.",
                "Vor der Auswahl des Belags prüfen wir den Untergrund, besonders wenn unter der Terrasse ein Raum liegt.",
                "Für eine offene Terrasse oder einen überdachten Sitzplatz berücksichtigen wir die Nutzung und den Schutz vor Witterung.",
            ),
            question="Kann man neue Terrassenfliesen auf die alten legen?",
            answer="Das hängt vom Untergrund, vom Gefälle und von den Höhen an Türen und Abläufen ab. Vor Ort lässt sich beurteilen, ob der vorhandene Belag bleiben kann.",
            image_alt="Haus mit Terrassen aus der Projektgalerie von M.R. Salas",
        ),
    },
    "nl": {
        "integral": Service(
            slug="woning-renoveren-roses", nav="Volledige woningrenovatie",
            heading="Woning renoveren in Roses, Spanje",
            summary="Wil je een huis, appartement of tweede woning in Roses renoveren? Loop samen met Manolo Rodríguez door het huis en bespreek wat kan blijven en wat moet veranderen.",
            points=(
                "We bespreken hoe je de ruimtes gebruikt en waar een andere indeling, extra opbergruimte of nieuwe afwerking helpt.",
                "We bekijken welke installaties goed zijn en welke je beter vernieuwt voordat wanden en vloeren worden afgewerkt.",
                "Gebruik je de woning alleen in bepaalde periodes? Dan bespreken we wanneer de woning toegankelijk is en welke werkzaamheden samen kunnen.",
            ),
            question="Kan ik mijn appartement in fases renoveren?",
            answer="Tijdens het eerste bezoek kijken we of een ruimte apart kan worden aangepakt. Gedeelde leidingen en doorlopende vloeren spelen mee bij het bepalen van de volgorde.",
            image_alt="Woonkamer met open haard uit de projectgalerij van M.R. Salas",
        ),
        "kitchen": Service(
            slug="keukenrenovatie-roses", nav="Keukenrenovatie",
            heading="Keukenrenovatie in Roses",
            summary="Maak van je keuken een ruimte die praktisch werkt. Ter plaatse bespreekt Manolo de indeling, afwerking en welke onderdelen je kunt behouden.",
            points=(
                "We bekijken de loopruimte tussen het werkblad, de spoelbak en de kookplaat, ook met kastdeuren en apparatuur open.",
                "Voor we de spoelbak verplaatsen of de keuken bij de woonkamer trekken, controleren we leidingen, afvoer, ventilatie en wand.",
                "We stemmen de volgorde van wandafwerking, werkblad en kasten af zodat de aansluitingen kloppen bij de montage.",
            ),
            question="Kan mijn keuken open naar de woonkamer?",
            answer="Dat hangt af van het type wand en de leidingen die erdoor lopen. Tijdens een bezoek bepalen we wat er moet worden gecontroleerd voordat de indeling verandert.",
            image_alt="Open keuken uit de projectgalerij van M.R. Salas",
        ),
        "bathroom": Service(
            slug="badkamerrenovatie-roses", nav="Badkamerrenovatie",
            heading="Badkamerrenovatie in Roses",
            summary="Vervang het bad door een douche of vernieuw de hele badkamer. Manolo bekijkt samen met jou de afvoer, indeling en afwerking.",
            points=(
                "We controleren de beschikbare vloerhoogte en de afvoer voor de plaatsing van de douchebak en de instap.",
                "We letten op de waterdichting en de aansluitingen tussen vloer, wand en scherm, vooral op plekken die nat worden.",
                "Bij een complete renovatie bepalen we eerst waar toilet, wastafel en meubels komen en daarna welke tegels passen.",
            ),
            question="Moeten alle tegels eruit als ik het bad weghaal?",
            answer="Soms hoeft alleen het deel rond het oude bad opnieuw te worden afgewerkt. We bekijken of de bestaande tegels kunnen blijven en hoe de nieuwe afwerking erop aansluit.",
            image_alt="Badkamer met dubbele wastafel uit de projectgalerij van M.R. Salas",
        ),
        "facade": Service(
            slug="gevelrenovatie-girona", nav="Gevelrenovatie",
            heading="Gevelrenovatie in de provincie Girona",
            summary="Vanuit Roses bekijkt M.R. Salas gevels met los pleisterwerk, scheuren of vochtplekken. Vertel ons in welke plaats de woning staat en wat je ziet.",
            points=(
                "We bekijken waar de gevelafwerking loslaat en hoe de ondergrond rond ramen en balkons eraan toe is.",
                "We controleren waar water binnen kan komen en hoe aansluitingen zijn afgewerkt voordat we de omvang van het herstel bepalen.",
                "Hoogte, bereikbaarheid en de staat van de gevel bepalen hoe het werk kan worden uitgevoerd en begroot.",
            ),
            question="Kan ik een gevel met vochtplekken gewoon overschilderen?",
            answer="Eerst moet duidelijk zijn waar het vocht vandaan komt en in welke staat de ondergrond is. Daarna kiezen we een passende reparatie en afwerking.",
            image_alt="Natuurstenen gevel uit de projectgalerij van M.R. Salas",
        ),
        "terrace": Service(
            slug="terrasrenovatie-roses", nav="Terrassen en veranda’s",
            heading="Terrasrenovatie in Roses",
            summary="Ligt de bestrating los, blijft er water staan of lekt je terras? Manolo bekijkt de vloer, de afwatering en de aansluitingen voordat het werk begint.",
            points=(
                "We bekijken hoe water wegloopt bij deuren, voegen, afvoerpunten en de aansluitingen aan de muur.",
                "We controleren de ondergrond vóór de keuze van de tegels, vooral als er een kamer onder het terras ligt.",
                "De afwerking moet passen bij het gebruik en bij de blootstelling aan regen en buitenlucht, met of zonder overkapping.",
            ),
            question="Kunnen nieuwe terrastegels over de oude heen?",
            answer="Dat hangt af van de ondergrond, het afschot en de ruimte bij deuren en afvoeren. Ter plaatse kunnen we bepalen of de bestaande tegels kunnen blijven.",
            image_alt="Woning met terrassen uit de projectgalerij van M.R. Salas",
        ),
    },
}


@dataclass(frozen=True)
class CompletedWork:
    title: str
    result: str
    approach: str
    image_alt: str
    caption: str
    cta: str = ""
    meta_description: str = ""


INTEGRAL_WORK = {
    "es": CompletedWork(
        title="Un salón alrededor de la chimenea",
        result="La chimenea ocupa el centro de este salón. Las vigas vistas y el pavimento claro acompañan el acabado de la estancia.",
        approach="Si quieres renovar un salón parecido, en la primera visita Manolo revisa contigo qué merece la pena conservar y cómo encajar los nuevos acabados.",
        image_alt="Detalle del salón terminado con chimenea blanca y vigas de madera vistas",
        caption="Detalle de la chimenea y las vigas del salón terminado.",
        cta="Cuéntame qué quieres reformar",
    ),
    "ca": CompletedWork(
        title="Una sala d’estar al voltant de la llar de foc",
        result="La llar de foc ocupa el centre d’aquesta sala d’estar. Les bigues vistes i el paviment clar acompanyen els acabats de l’estança.",
        approach="Si vols reformar una sala semblant, a la primera visita en Manolo revisa amb tu què val la pena conservar i com encaixar-hi els nous acabats.",
        image_alt="Detall de la sala acabada amb llar de foc blanca i bigues de fusta vistes",
        caption="Detall de la llar de foc i les bigues de la sala acabada.",
        cta="Explica’m què vols reformar",
    ),
    "fr": CompletedWork(
        title="Un salon organisé autour de la cheminée",
        result="La cheminée est au centre de ce salon. Les poutres apparentes et le sol clair complètent les finitions de la pièce.",
        approach="Vous souhaitez rénover un salon similaire ? Lors de la première visite, Manolo voit avec vous ce qui mérite d’être conservé et comment intégrer les nouvelles finitions.",
        image_alt="Détail du salon terminé avec une cheminée blanche et des poutres en bois apparentes",
        caption="Détail de la cheminée et des poutres du salon terminé.",
        cta="Parlez-moi de votre rénovation",
    ),
    "en": CompletedWork(
        title="A living room centred on the fireplace",
        result="The fireplace is the focal point of this living room. Exposed beams and a light floor complement the room’s finishes.",
        approach="If you are renovating a similar room, Manolo can help you decide what to keep and how to fit in the new finishes during the first visit.",
        image_alt="Detail of the finished living room with a white fireplace and exposed timber beams",
        caption="A closer look at the fireplace and beams in the finished living room.",
        cta="Tell me what you want to renovate",
    ),
    "de": CompletedWork(
        title="Ein Wohnzimmer mit Kamin im Mittelpunkt",
        result="Der Kamin steht im Mittelpunkt dieses Wohnzimmers. Sichtbare Holzbalken und ein heller Boden ergänzen die Gestaltung des Raums.",
        approach="Sie möchten einen ähnlichen Raum renovieren? Beim ersten Besuch bespricht Manolo mit Ihnen, was bleiben kann und wie sich neue Oberflächen einfügen.",
        image_alt="Detail des fertigen Wohnzimmers mit weißem Kamin und sichtbaren Holzbalken",
        caption="Kamin und Holzbalken im fertiggestellten Wohnzimmer.",
        cta="Erzählen Sie mir von Ihrem Vorhaben",
    ),
    "nl": CompletedWork(
        title="Een woonkamer met de haard als middelpunt",
        result="De haard staat centraal in deze woonkamer. Zichtbare houten balken en een lichte vloer maken de ruimte af.",
        approach="Wil je een vergelijkbare woonkamer renoveren? Tijdens het eerste bezoek bekijkt Manolo samen met jou wat kan blijven en hoe je de nieuwe afwerking laat aansluiten.",
        image_alt="Detail van de afgewerkte woonkamer met een witte haard en zichtbare houten balken",
        caption="Detail van de haard en de balken in de afgewerkte woonkamer.",
        cta="Vertel me wat je wilt renoveren",
    ),
}


@dataclass(frozen=True)
class ProjectStory:
    file: str
    link: str
    photo: str
    details: str
    first_detail: str
    second_detail: str
    cta: str
    message: str


FIREPLACE_PROJECT = {
    "es": ProjectStory(
        "proyectos/salon-con-chimenea.html", "Ver la obra", "Ampliar foto",
        "Detalles del salón", "Chimenea blanca con huecos para la leña",
        "Vigas de madera vistas sobre el salón", "Quiero hacer algo parecido",
        "Hola, Manolo. He visto el salón de la chimenea en tu web y quiero hacer algo parecido. Mi vivienda está en ",
    ),
    "ca": ProjectStory(
        "ca/projectes/sala-amb-llar-de-foc.html", "Veure l’obra", "Amplia la foto",
        "Detalls de la sala", "Llar de foc blanca amb espais per a la llenya",
        "Bigues de fusta vistes a la sala", "Vull fer una cosa semblant",
        "Hola, Manolo. He vist la sala amb llar de foc al teu web i voldria fer una cosa semblant. El meu habitatge és a ",
    ),
    "fr": ProjectStory(
        "fr/realisations/salon-avec-cheminee.html", "Voir la réalisation", "Agrandir la photo",
        "Détails du salon", "Cheminée blanche avec niches à bûches",
        "Poutres en bois apparentes au plafond", "J’aimerais un projet similaire",
        "Bonjour Manolo. J’ai vu le salon avec cheminée sur votre site et j’aimerais réaliser un projet similaire. Mon logement se trouve à ",
    ),
    "en": ProjectStory(
        "en/projects/living-room-with-fireplace.html", "View project", "Enlarge photo",
        "Living room details", "White fireplace with alcoves for logs",
        "Exposed timber beams above the living room", "I’d like something similar",
        "Hi Manolo. I saw the living room with the fireplace on your website and I’d like something similar. My property is in ",
    ),
    "de": ProjectStory(
        "de/projekte/wohnzimmer-mit-kamin.html", "Projekt ansehen", "Foto vergrößern",
        "Details des Wohnzimmers", "Weißer Kamin mit Nischen für Brennholz",
        "Sichtbare Holzbalken an der Decke", "Ich plane etwas Ähnliches",
        "Hallo Manolo, ich habe das Wohnzimmer mit Kamin auf Ihrer Website gesehen und plane etwas Ähnliches. Meine Immobilie befindet sich in ",
    ),
    "nl": ProjectStory(
        "nl/projecten/woonkamer-met-haard.html", "Bekijk het project", "Foto vergroten",
        "Details van de woonkamer", "Witte haard met nissen voor haardhout",
        "Zichtbare houten balken aan het plafond", "Ik wil iets soortgelijks",
        "Hallo Manolo, ik zag de woonkamer met de haard op je website en wil graag iets soortgelijks. Mijn woning staat in ",
    ),
}


@dataclass(frozen=True)
class Project:
    photo_id: str
    width: int
    height: int
    thumb_width: int
    crops: Optional[tuple[str, str]]
    translations: dict[str, tuple[CompletedWork, ProjectStory]]
    location: str = ""
    detail_photo: Optional[tuple[str, int, int]] = None

    @property
    def original(self):
        return f"images/obras-reales/{self.photo_id}.webp"

    @property
    def thumbnail(self):
        return f"images/obras-reales/{self.photo_id}-mini.webp"


KITCHEN_PROJECT = {
    "es": (
        CompletedWork(
            "Cocina abierta al salón en Roses",
            "Una encimera roja recorre la pared y gira para formar una península. Los muebles blancos marcan la zona de trabajo y dejan un paso abierto hacia el salón.",
            "Si quieres abrir tu cocina al salón, en la primera visita Manolo puede revisar por dónde conviene pasar y qué conexiones habría que mover.",
            "Cocina abierta con encimera roja, muebles blancos y el salón al fondo",
            "La cocina terminada, con la península hacia el salón.",
        ),
        ProjectStory(
            "proyectos/cocina-abierta-en-roses.html", "Ver la obra", "Ampliar foto", "Detalles de la cocina",
            "Encimera roja sobre los muebles blancos", "La península y el paso hacia el salón", "Quiero hacer algo parecido",
            "Hola, Manolo. He visto la cocina abierta de Roses en tu web y quiero consultar una reforma parecida. Mi vivienda está en ",
        ),
    ),
    "ca": (
        CompletedWork(
            "Cuina oberta a la sala d’estar a Roses",
            "Un taulell vermell ressegueix la paret i gira per formar una península. Els mobles blancs delimiten la zona de treball i deixen un pas obert cap a la sala.",
            "Si vols obrir la cuina a la sala d’estar, a la primera visita en Manolo pot revisar per on convé passar i quines instal·lacions caldria moure.",
            "Cuina oberta amb taulell vermell, mobles blancs i la sala al fons",
            "La cuina acabada, amb la península cap a la sala.",
        ),
        ProjectStory(
            "ca/projectes/cuina-oberta-a-roses.html", "Veure l’obra", "Amplia la foto", "Detalls de la cuina",
            "Taulell vermell sobre els mobles blancs", "La península i el pas cap a la sala", "Vull fer una cosa semblant",
            "Hola, Manolo. He vist la cuina oberta de Roses al teu web i voldria consultar-te una reforma semblant. El meu habitatge és a ",
        ),
    ),
    "fr": (
        CompletedWork(
            "Cuisine ouverte sur le salon à Roses",
            "Le plan de travail rouge longe le mur puis forme un îlot en retour. Les meubles blancs délimitent la zone de travail et laissent un passage libre vers le salon.",
            "Pour ouvrir votre cuisine sur le salon, Manolo peut examiner dès la première visite la circulation et les raccordements à déplacer.",
            "Cuisine ouverte avec plan de travail rouge, meubles blancs et salon à l’arrière-plan",
            "La cuisine terminée, avec le retour du plan de travail vers le salon.",
        ),
        ProjectStory(
            "fr/realisations/cuisine-ouverte-a-roses.html", "Voir la réalisation", "Agrandir la photo", "Détails de la cuisine",
            "Le plan de travail rouge et les meubles blancs", "Le retour du plan de travail et le passage vers le salon", "J’aimerais un projet similaire",
            "Bonjour Manolo. Je vous écris depuis votre site. J’ai vu votre cuisine ouverte à Roses et je souhaite discuter d’une rénovation similaire. Mon logement se trouve à ",
        ),
    ),
    "en": (
        CompletedWork(
            "Open-plan kitchen in Roses",
            "A red worktop runs along the wall and turns into a peninsula. White cabinets define the working area and leave a clear route into the living room.",
            "If you want to open your kitchen up to the living room, Manolo can look at the layout and which connections might need moving during the first visit.",
            "Open-plan kitchen with a red worktop, white cabinetry and the living room beyond",
            "The finished kitchen, with the peninsula facing the living room.",
        ),
        ProjectStory(
            "en/projects/open-plan-kitchen-in-roses.html", "View project", "Enlarge photo", "Kitchen details",
            "Red worktop above white cabinets", "The peninsula and the route into the living room", "I’d like something similar",
            "Hi Manolo. I saw the open-plan kitchen in Roses on your site and would like to ask about something similar. My property is in ",
        ),
    ),
    "de": (
        CompletedWork(
            "Offene Küche mit Wohnbereich in Roses",
            "Eine rote Arbeitsplatte verläuft entlang der Wand und geht in eine Halbinsel über. Weiße Schränke fassen den Arbeitsbereich ein und lassen den Durchgang zum Wohnzimmer frei.",
            "Wenn Sie Ihre Küche zum Wohnzimmer öffnen möchten, kann Manolo beim ersten Termin den Durchgang und die Anschlüsse prüfen.",
            "Offene Küche mit roter Arbeitsplatte, weißen Schränken und Blick ins Wohnzimmer",
            "Die fertige Küche mit der Halbinsel zum Wohnzimmer.",
        ),
        ProjectStory(
            "de/projekte/offene-kueche-in-roses.html", "Projekt ansehen", "Foto vergrößern", "Details der Küche",
            "Rote Arbeitsplatte über weißen Schränken", "Halbinsel und Durchgang zum Wohnzimmer", "Ich plane etwas Ähnliches",
            "Hallo Manolo, ich habe die offene Küche in Roses auf Ihrer Website gesehen und möchte nach einem ähnlichen Umbau fragen. Meine Immobilie befindet sich in ",
        ),
    ),
    "nl": (
        CompletedWork(
            "Open keuken aan de woonkamer in Roses",
            "Een rood werkblad loopt langs de wand en vormt in de hoek een schiereiland. Witte kasten bakenen de werkruimte af en laten de doorgang naar de woonkamer vrij.",
            "Wil je een open keuken? Tijdens het eerste bezoek kan Manolo de loopruimte en de aansluitingen bekijken die eventueel moeten worden verplaatst.",
            "Open keuken met rood werkblad, witte kasten en de woonkamer op de achtergrond",
            "De afgewerkte keuken, met het schiereiland aan de woonkamer.",
        ),
        ProjectStory(
            "nl/projecten/open-keuken-in-roses.html", "Bekijk het project", "Foto vergroten", "Details van de keuken",
            "Rood werkblad boven de witte kasten", "Het schiereiland en de doorgang naar de woonkamer", "Ik wil iets soortgelijks",
            "Hallo Manolo, ik zag de open keuken in Roses op je website en wil graag iets soortgelijks bespreken. Mijn woning staat in ",
        ),
    ),
}


BATHROOM_PROJECT = {
    "es": (
        CompletedWork(
            "Baño con dos lavabos en Roses",
            "Dos muebles de madera con lavabo y espejo redondo enmarcan la entrada a la ducha. La mampara de vidrio deja ver las ventanas del fondo y mantiene la luz en toda la estancia.",
            "Para organizar un baño con dos lavabos, Manolo puede revisar en la primera visita cuánto paso queda libre y cómo encajan la ducha y los muebles.",
            "Baño con dos lavabos separados, espejos redondos y ducha con mampara al fondo",
            "El baño terminado, visto desde la entrada.",
            meta_description="Baño reformado en Roses con dos lavabos, muebles de madera y espejos redondos. Una mampara de vidrio deja entrar la luz natural a la ducha.",
        ),
        ProjectStory(
            "proyectos/bano-dos-lavabos-en-roses.html", "Ver la obra", "Ampliar foto", "Detalles del baño",
            "Mueble de lavabo de madera y espejo redondo", "Ducha acristalada con luz de la ventana", "Quiero hacer algo parecido",
            "Hola, Manolo. He visto el baño con dos lavabos de Roses en tu web y quiero consultar una reforma parecida. Mi vivienda está en ",
        ),
    ),
    "ca": (
        CompletedWork(
            "Bany amb dos lavabos a Roses",
            "Dos mobles de fusta amb lavabo i mirall rodó emmarquen el pas cap a la dutxa. La mampara de vidre deixa veure les finestres del fons i manté la llum a tota l’estança.",
            "Per organitzar un bany amb dos lavabos, a la primera visita en Manolo pot revisar l’espai de pas i com hi encaixen la dutxa i els mobles.",
            "Bany amb dos lavabos separats, miralls rodons i dutxa amb mampara al fons",
            "El bany acabat, vist des de l’entrada.",
        ),
        ProjectStory(
            "ca/projectes/bany-amb-dos-lavabos-a-roses.html", "Veure l’obra", "Amplia la foto", "Detalls del bany",
            "Moble de lavabo de fusta i mirall rodó", "Dutxa amb mampara de vidre i llum de la finestra", "Vull fer una cosa semblant",
            "Hola, Manolo. He vist el bany amb dos lavabos de Roses al teu web i voldria consultar-te una reforma semblant. El meu habitatge és a ",
        ),
    ),
    "fr": (
        CompletedWork(
            "Salle de bains à deux vasques à Roses",
            "Deux meubles en bois, chacun avec sa vasque et son miroir rond, encadrent l’accès à la douche. La paroi vitrée laisse passer la lumière des fenêtres du fond.",
            "Pour une salle de bains à deux vasques, Manolo peut vérifier dès la première visite l’espace de passage et la place disponible pour la douche et les meubles.",
            "Salle de bains avec deux vasques séparées, miroirs ronds et douche vitrée au fond",
            "La salle de bains terminée, vue depuis l’entrée.",
        ),
        ProjectStory(
            "fr/realisations/salle-de-bains-deux-vasques-a-roses.html", "Voir la réalisation", "Agrandir la photo", "Détails de la salle de bains",
            "Meuble vasque en bois et miroir rond", "Douche vitrée éclairée par la fenêtre", "J’aimerais un projet similaire",
            "Bonjour Manolo. Je vous écris depuis votre site. J’ai vu votre salle de bains à deux vasques à Roses et je souhaite discuter d’une rénovation similaire. Mon logement se trouve à ",
        ),
    ),
    "en": (
        CompletedWork(
            "Bathroom with two basins in Roses",
            "Two wooden vanity units, each with a basin and round mirror, frame the way to the shower. Its glass screen lets light from the windows reach the rest of the room.",
            "For a bathroom with two basins, Manolo can check the clearances and how the shower and vanity units will fit during the first visit.",
            "Bathroom with two separate basins, round mirrors and a glass-screened shower beyond",
            "The finished bathroom, seen from the entrance.",
        ),
        ProjectStory(
            "en/projects/two-basin-bathroom-in-roses.html", "View project", "Enlarge photo", "Bathroom details",
            "Wooden vanity unit and round mirror", "Glass shower screen and daylight from the window", "I’d like something similar",
            "Hi Manolo. I saw the bathroom with two basins in Roses on your site and would like to ask about something similar. My property is in ",
        ),
    ),
    "de": (
        CompletedWork(
            "Bad mit zwei Waschplätzen in Roses",
            "Zwei Holzwaschtische mit je einem Becken und einem runden Spiegel rahmen den Weg zur Dusche ein. Durch die Glasabtrennung fällt Tageslicht von den hinteren Fenstern in den Raum.",
            "Für ein Bad mit zwei Waschplätzen kann Manolo beim ersten Termin den Durchgang und den Platz für Dusche und Waschtische prüfen.",
            "Badezimmer mit zwei getrennten Waschplätzen, runden Spiegeln und Glasdusche im Hintergrund",
            "Das fertige Bad vom Eingang aus gesehen.",
        ),
        ProjectStory(
            "de/projekte/bad-mit-zwei-waschplaetzen-in-roses.html", "Projekt ansehen", "Foto vergrößern", "Details des Badezimmers",
            "Holzwaschtisch mit rundem Spiegel", "Dusche mit Glasabtrennung und Tageslicht", "Ich plane etwas Ähnliches",
            "Hallo Manolo, ich habe das Bad mit zwei Waschplätzen in Roses auf Ihrer Website gesehen und möchte nach einem ähnlichen Umbau fragen. Meine Immobilie befindet sich in ",
        ),
    ),
    "nl": (
        CompletedWork(
            "Badkamer met twee wastafels in Roses",
            "Twee houten wastafelmeubels met ronde spiegels flankeren de doorgang naar de douche. De glazen wand laat licht uit de ramen achter in de kamer door.",
            "Wil je een badkamer met twee wastafels? Manolo kan tijdens het eerste bezoek beoordelen hoeveel loopruimte er is en hoe de douche en meubels passen.",
            "Badkamer met twee losse wastafels, ronde spiegels en een glazen douchewand achterin",
            "De afgewerkte badkamer, gezien vanaf de ingang.",
        ),
        ProjectStory(
            "nl/projecten/badkamer-met-twee-wastafels-in-roses.html", "Bekijk het project", "Foto vergroten", "Details van de badkamer",
            "Houten wastafelmeubel en ronde spiegel", "Glazen douchewand en licht uit het raam", "Ik wil iets soortgelijks",
            "Hallo Manolo, ik zag de badkamer met twee wastafels in Roses op je website en wil graag iets soortgelijks bespreken. Mijn woning staat in ",
        ),
    ),
}


HOUSE_2026 = {
    "es": (
        CompletedWork(
            "Vivienda de obra nueva en Roses (2026)",
            "Manolo Rodríguez y el equipo de M.R. Salas construyeron esta vivienda en Roses, en la Costa Brava, en 2026. Se encargaron de toda la obra, desde los cimientos hasta la entrega.",
            "Cuéntale a Manolo dónde quieres construir y en qué punto está el proyecto.",
            "Vista general de la vivienda de dos plantas, con fachada blanca, revestimiento oscuro y barandilla de vidrio",
            "Vista general de la vivienda terminada en 2026.",
            meta_description="Vivienda de obra nueva en Roses, Costa Brava, terminada en 2026. M.R. Salas se encargó de toda la obra, desde los cimientos hasta la entrega.",
        ),
        ProjectStory(
            "proyectos/vivienda-obra-nueva-2026.html", "Ver la vivienda de obra nueva de 2026", "Ampliar foto",
            "Estructura y aislamiento", "Vista frontal de la fachada y la entrada desde la calle",
            "La estructura moderna da forma a los volúmenes blancos de la planta alta y a la terraza con barandilla de vidrio. El equipo cuidó el aislamiento de la vivienda para mejorar el confort interior.",
            "¿Tienes un proyecto de obra nueva?",
            "Hola, Manolo. He visto la vivienda de 2026 en tu web y quiero consultar una obra nueva. El proyecto está en ",
        ),
    ),
    "ca": (
        CompletedWork(
            "Habitatge d’obra nova a Roses (2026)",
            "Manolo Rodríguez i l’equip de M.R. Salas van construir aquest habitatge a Roses, a la Costa Brava, el 2026. Es van encarregar de tota l’obra, des dels fonaments fins al lliurament.",
            "Explica a en Manolo on vols construir i en quin punt es troba el projecte.",
            "Vista general de l’habitatge de dues plantes, amb façana blanca, revestiment fosc i barana de vidre",
            "Vista general de l’habitatge acabat el 2026.",
            meta_description="Habitatge d’obra nova a Roses, a la Costa Brava, acabat el 2026. M.R. Salas va executar tota l’obra, des dels fonaments fins al lliurament.",
        ),
        ProjectStory(
            "ca/projectes/habitatge-obra-nova-2026.html", "Veure l’habitatge d’obra nova del 2026", "Amplia la foto",
            "Estructura i aïllament", "Vista frontal de la façana i l’entrada des del carrer",
            "L’estructura moderna dona forma als volums blancs de la planta superior i a la terrassa amb barana de vidre. L’equip va cuidar l’aïllament de l’habitatge per millorar-ne el confort interior.",
            "Tens un projecte d’obra nova?",
            "Hola, Manolo. He vist l’habitatge del 2026 al teu web i voldria consultar-te una obra nova. El projecte és a ",
        ),
    ),
    "fr": (
        CompletedWork(
            "Maison neuve à Roses (2026)",
            "Manolo Rodríguez et l’équipe de M.R. Salas ont construit cette maison à Roses, sur la Costa Brava, en 2026. Ils ont réalisé l’ensemble des travaux, des fondations à la livraison.",
            "Indiquez à Manolo où vous souhaitez construire et où en est votre projet.",
            "Vue d’ensemble de la maison à deux niveaux, avec façade blanche, revêtement sombre et garde-corps en verre",
            "Vue d’ensemble de la maison achevée en 2026.",
            meta_description="Maison neuve à Roses, sur la Costa Brava, achevée en 2026. M.R. Salas a réalisé tous les travaux, des fondations à la livraison.",
        ),
        ProjectStory(
            "fr/realisations/maison-neuve-2026.html", "Voir la maison neuve de 2026", "Agrandir la photo",
            "Structure et isolation", "Vue de face de la façade et de l’entrée depuis la rue",
            "La structure moderne dessine les volumes blancs de l’étage et la terrasse avec son garde-corps vitré. L’équipe a soigné l’isolation de la maison pour améliorer le confort intérieur.",
            "Vous avez un projet de construction ?",
            "Bonjour Manolo. J’ai vu la maison de 2026 sur votre site et je souhaite vous parler d’une construction neuve. Le projet se situe à ",
        ),
    ),
    "en": (
        CompletedWork(
            "New-build home in Roses (2026)",
            "Manolo Rodríguez and the M.R. Salas team built this home in Roses on the Costa Brava in 2026. They carried out the entire build, from foundations to handover.",
            "Tell Manolo where you want to build and what stage your project has reached.",
            "Wide view of the two-storey home, with white walls, dark cladding and a glass balustrade",
            "Wide view of the home completed in 2026.",
        ),
        ProjectStory(
            "en/projects/new-build-home-2026.html", "View the 2026 new-build home", "Enlarge photo",
            "Structure and insulation", "Street-level view of the front façade and entrance",
            "The modern structure shapes the white upper-storey volumes and the terrace with its glass balustrade. The team paid particular attention to insulation to improve indoor comfort.",
            "Planning a new build?",
            "Hi Manolo. I saw the 2026 home on your website and would like to ask about a new build. The project is in ",
        ),
    ),
    "de": (
        CompletedWork(
            "Wohnhausneubau in Roses (2026)",
            "Manolo Rodríguez und das Team von M.R. Salas haben dieses Wohnhaus 2026 in Roses an der Costa Brava gebaut. Sie führten den gesamten Bau aus, vom Fundament bis zur Übergabe.",
            "Sagen Sie Manolo, wo Sie bauen möchten und wie weit Ihr Vorhaben geplant ist.",
            "Gesamtansicht des zweigeschossigen Hauses mit weißer Fassade, dunkler Verkleidung und Glasgeländer",
            "Gesamtansicht des 2026 fertiggestellten Hauses.",
            meta_description="Wohnhausneubau in Roses an der Costa Brava, 2026 fertiggestellt. M.R. Salas übernahm den gesamten Bau vom Fundament bis zur Übergabe.",
        ),
        ProjectStory(
            "de/projekte/wohnhaus-neubau-2026.html", "Den Neubau von 2026 ansehen", "Foto vergrößern",
            "Tragwerk und Wärmedämmung", "Frontalansicht der Fassade und des Eingangs von der Straße aus",
            "Das moderne Tragwerk prägt die weißen Baukörper im Obergeschoss und die Terrasse mit Glasgeländer. Das Team achtete besonders auf die Dämmung, um den Wohnkomfort zu verbessern.",
            "Planen Sie einen Neubau?",
            "Hallo Manolo, ich habe das Wohnhaus von 2026 auf Ihrer Website gesehen und möchte einen Neubau besprechen. Das Projekt ist in ",
        ),
    ),
    "nl": (
        CompletedWork(
            "Nieuwbouwwoning in Roses (2026)",
            "Manolo Rodríguez en het team van M.R. Salas bouwden deze woning in 2026 in Roses aan de Costa Brava. Ze voerden de volledige bouw uit, van de fundering tot de oplevering.",
            "Vertel Manolo waar je wilt bouwen en hoe ver je bent met de plannen.",
            "Overzicht van de woning met twee verdiepingen, een witte gevel, donkere bekleding en een glazen balustrade",
            "Overzicht van de woning die in 2026 is opgeleverd.",
            meta_description="Nieuwbouwwoning in Roses aan de Costa Brava, opgeleverd in 2026. M.R. Salas verzorgde de hele bouw, van de fundering tot de oplevering.",
        ),
        ProjectStory(
            "nl/projecten/nieuwbouwwoning-2026.html", "Bekijk de nieuwbouwwoning uit 2026", "Foto vergroten",
            "Constructie en isolatie", "Vooraanzicht van de gevel en de entree vanaf de straat",
            "De moderne constructie bepaalt de vorm van de witte bouwvolumes op de bovenverdieping en van het terras met glazen balustrade. Het team besteedde veel aandacht aan isolatie om het wooncomfort te verbeteren.",
            "Heb je plannen voor nieuwbouw?",
            "Hallo Manolo, ik zag de woning uit 2026 op je website en wil graag nieuwbouw bespreken. Het project ligt in ",
        ),
    ),
}

PROJECTS = {
    "integral": Project("09", 1600, 1200, 700, ("fireplace", "beams"), {
        lang: (case, FIREPLACE_PROJECT[lang]) for lang, case in INTEGRAL_WORK.items()
    }),
    "kitchen": Project("10", 1920, 1440, 700, ("worktop", "peninsula"), KITCHEN_PROJECT, "Roses"),
    "bathroom": Project("06", 650, 487, 650, ("vanity", "shower"), BATHROOM_PROJECT, "Roses"),
    "construction": Project(
        "vivienda-2026", 1600, 1200, 760, None, HOUSE_2026, "Roses, Costa Brava",
        detail_photo=("images/obras-reales/vivienda-2026-fachada.webp", 1080, 1440),
    ),
}


@dataclass(frozen=True)
class SecondHomeGuide:
    title: str
    intro: str
    steps: tuple
    cta: str
    message: str


SECOND_HOME_GUIDES = {
    "es": SecondHomeGuide(
        title="¿Cómo reformar una segunda residencia en Roses si vives fuera?",
        intro="Cuéntale a Manolo qué quieres cambiar, dónde está la vivienda y cuándo puedes estar allí. Si tienes fotos del estado actual, envíalas junto con la consulta.",
        steps=(
            ("Organiza la primera visita", "Indica cuándo vienes a Roses o si alguien de confianza puede abrir la vivienda. Acordad con Manolo cómo hacer la visita antes de fijar fechas."),
            ("Prepara la consulta de presupuesto", "Dinos qué estancias quieres reformar y qué es prioritario. Añade fotos y medidas aproximadas si las tienes. La visita sirve para revisar el estado de la vivienda y concretar el alcance."),
            ("Acuerda cómo seguir la obra", "Si vas a estar fuera, habla con Manolo antes de empezar sobre cuándo revisaréis el avance, cómo resolveréis dudas y quién dará el visto bueno a los cambios."),
        ),
        cta="Consultar por mi segunda residencia",
        message="Hola, Manolo. Te escribo desde tu web. Vivo fuera y quiero consultar una reforma de mi segunda residencia. El municipio es ",
    ),
    "ca": SecondHomeGuide(
        title="Com reformar una segona residència a Roses si vius fora?",
        intro="Explica a en Manolo què vols canviar, on és l’habitatge i quan hi pots ser. Si tens fotos de l’estat actual, envia-les amb la consulta.",
        steps=(
            ("Organitza la primera visita", "Indica quan vens a Roses o si algú de confiança pot obrir l’habitatge. Acordeu amb en Manolo com fareu la visita abans de fixar les dates."),
            ("Prepara la consulta del pressupost", "Digues quines estances vols reformar i què és prioritari. Afegeix fotos i mides aproximades si en tens. La visita serveix per revisar l’estat de l’habitatge i concretar l’abast de l’obra."),
            ("Acorda com seguir l’obra", "Si seràs fora, parla amb en Manolo abans de començar sobre quan revisareu l’avanç, com resoldreu els dubtes i qui donarà el vistiplau als canvis."),
        ),
        cta="Consulta per la meva segona residència",
        message="Hola, Manolo. T’escric des del teu web. Visc fora i voldria fer-te una consulta sobre la reforma de la meva segona residència. El municipi és ",
    ),
    "fr": SecondHomeGuide(
        title="Comment rénover une résidence secondaire à Roses quand on vit loin ?",
        intro="Indiquez à Manolo ce que vous souhaitez rénover, où se trouve le logement et quand vous pourrez être sur place. Si vous avez des photos de l’état actuel, joignez-les à votre message.",
        steps=(
            ("Organiser la première visite", "Précisez vos prochaines dates de séjour à Roses ou dites si une personne de confiance peut ouvrir le logement. Convenez avec Manolo du déroulement de la visite avant de fixer une date."),
            ("Préparer la demande de devis", "Listez les pièces à rénover et vos priorités. Ajoutez des photos et des mesures approximatives si vous en avez. La visite permet de voir l’état du logement et de préciser les travaux à prévoir."),
            ("Convenir du suivi des travaux", "Si vous êtes absent, voyez avec Manolo avant le démarrage quand faire le point, comment lui poser vos questions et qui devra valider les éventuelles modifications."),
        ),
        cta="Parler de ma résidence secondaire",
        message="Bonjour Manolo. Je vous écris depuis votre site. Je vis loin de Roses et j’aimerais vous parler de la rénovation de ma résidence secondaire. Le logement se trouve à ",
    ),
    "en": SecondHomeGuide(
        title="How can you renovate a second home in Roses when you live elsewhere?",
        intro="Tell Manolo what you want to change, where the property is and when you can be there. If you have photos of its current condition, send them with your enquiry.",
        steps=(
            ("Arrange the first visit", "Say when you will next be in Roses or whether someone you trust can let Manolo in. Agree how the property visit will work before setting a date."),
            ("Prepare your request for a quote", "List the rooms you want to renovate and your priorities. Add photos and approximate measurements if you have them. The visit is a chance to check the property and agree on the scope of the work."),
            ("Agree how to follow the work", "If you will be away, talk to Manolo before work starts about when to check progress, how to raise questions and who will approve changes."),
        ),
        cta="Ask about my second home",
        message="Hi Manolo. I’m writing from your website. I live elsewhere and would like to ask about renovating my second home. The property is in ",
    ),
    "de": SecondHomeGuide(
        title="Wie lässt sich ein Zweitwohnsitz in Roses aus der Ferne renovieren?",
        intro="Schildern Sie Manolo, was Sie verändern möchten, wo die Immobilie liegt und wann Sie vor Ort sein können. Wenn Sie Fotos vom aktuellen Zustand haben, schicken Sie diese mit Ihrer Anfrage.",
        steps=(
            ("Den ersten Termin organisieren", "Nennen Sie Ihre nächsten Termine in Roses oder sagen Sie, ob eine Vertrauensperson die Immobilie aufschließen kann. Klären Sie mit Manolo, wie die Besichtigung ablaufen soll, bevor Sie einen Termin festlegen."),
            ("Die Angebotsanfrage vorbereiten", "Listen Sie die Räume auf, die Sie renovieren möchten, und nennen Sie Ihre Prioritäten. Ergänzen Sie, falls vorhanden, Fotos und ungefähre Maße. Bei der Besichtigung lassen sich Zustand und Umfang der Arbeiten klären."),
            ("Die Abstimmung während der Arbeiten klären", "Wenn Sie nicht vor Ort sind, besprechen Sie vor Beginn mit Manolo, wann Sie den Fortschritt besprechen, wie Sie Rückfragen klären und wer Änderungen freigibt."),
        ),
        cta="Für meinen Zweitwohnsitz anfragen",
        message="Hallo Manolo, ich schreibe über Ihre Website. Ich wohne weiter weg und möchte mich zur Renovierung meines Zweitwohnsitzes beraten lassen. Die Immobilie befindet sich in ",
    ),
    "nl": SecondHomeGuide(
        title="Hoe renoveer je een tweede huis in Roses als je ergens anders woont?",
        intro="Vertel Manolo wat je wilt veranderen, waar de woning ligt en wanneer je er kunt zijn. Stuur foto’s van de huidige situatie mee als je die hebt.",
        steps=(
            ("Regel het eerste bezoek", "Geef aan wanneer je in Roses bent of wie je vertrouwt om de deur te openen. Stem met Manolo af hoe het bezoek verloopt voordat je een datum afspreekt."),
            ("Bereid je offerteaanvraag voor", "Geef aan welke ruimtes je wilt renoveren en wat voorrang heeft. Voeg foto’s en geschatte maten toe als je die hebt. Tijdens het bezoek bekijken jullie de staat van de woning en bepalen jullie welke werkzaamheden nodig zijn."),
            ("Spreek af hoe je de verbouwing volgt", "Als je afwezig bent, bespreek dan vooraf met Manolo wanneer jullie de voortgang doornemen, hoe je vragen stelt en wie wijzigingen goedkeurt."),
        ),
        cta="Vraag naar mijn tweede woning",
        message="Hallo Manolo, ik schrijf via je website. Ik woon verder weg en wil graag over de renovatie van mijn tweede woning overleggen. De woning staat in ",
    ),
}

@dataclass(frozen=True)
class BudgetGuide:
    title: str
    factors: tuple[tuple[str, str], ...]


BUDGET_GUIDES = {
    "es": {
        "bathroom": BudgetGuide("Qué cambia el presupuesto de un baño", (
            ("Distribución e instalaciones", "Mantener el lavabo, el inodoro y la ducha en su sitio simplifica el trabajo. Si se desplazan, se revisan las tomas, los desagües y el espacio disponible."),
            ("Estado y acabados", "El presupuesto contempla la retirada de lo existente, la preparación de las superficies y los acabados elegidos. Las humedades visibles conviene valorarlas en la visita."),
            ("Qué enviar a Manolo", "Indica el municipio, las medidas aproximadas y dos o tres fotos del baño completo. Cuéntale si quieres cambiar la distribución o sustituir la bañera por una ducha."),
        )),
        "kitchen": BudgetGuide("Qué cambia el presupuesto de una cocina", (
            ("Distribución y conexiones", "Reutilizar la distribución condiciona menos las instalaciones. Si se mueve el fregadero, la zona de cocción o la extracción, conviene revisar las conexiones en la visita."),
            ("Muebles y superficies", "Detalla qué se cambia. Un presupuesto puede incluir muebles, encimera, revestimientos, pavimento o trabajos de instalación según lo que acuerdes."),
            ("Qué enviar a Manolo", "Indica el municipio, las medidas y unas fotos que muestren el conjunto. Señala dónde están el fregadero, la cocción y las puertas, y qué quieres conservar."),
        )),
    },
    "ca": {
        "bathroom": BudgetGuide("Què condiciona el pressupost d’un bany", (
            ("Distribució i instal·lacions", "Mantenir el lavabo, el vàter i la dutxa al seu lloc simplifica l’obra. Si es mouen, cal revisar les preses, els desguassos i l’espai disponible."),
            ("Estat i acabats", "El pressupost té en compte la retirada del que hi ha, la preparació de les superfícies i els acabats triats. Durant la visita es poden valorar les humitats visibles."),
            ("Què pots enviar a en Manolo", "Indica el municipi, les mides aproximades i dues o tres fotos del bany sencer. Explica si vols canviar la distribució o substituir la banyera per una dutxa."),
        )),
        "kitchen": BudgetGuide("Què condiciona el pressupost d’una cuina", (
            ("Distribució i connexions", "Mantenir la distribució limita els canvis a les instal·lacions. Si es mou l’aigüera, la zona de cocció o l’extracció, convé revisar les connexions durant la visita."),
            ("Mobles i superfícies", "Concreta què vols canviar. El pressupost pot incloure mobles, taulell, revestiments, paviment o treballs d’instal·lació segons el que acordeu."),
            ("Què pots enviar a en Manolo", "Indica el municipi, les mides i unes fotos del conjunt. Assenyala on són l’aigüera, la zona de cocció i les portes, i què vols conservar."),
        )),
    },
    "fr": {
        "bathroom": BudgetGuide("Ce qui fait varier le devis d’une salle de bains", (
            ("Agencement et réseaux", "Conserver l’emplacement du lavabo, des toilettes et de la douche simplifie les travaux. En cas de déplacement, il faut examiner les arrivées d’eau, les évacuations et l’espace disponible."),
            ("État des lieux et finitions", "Le devis tient compte de la dépose, de la préparation des surfaces et des finitions choisies. Les traces d’humidité sont à examiner lors de la visite."),
            ("À envoyer à Manolo", "Indiquez la commune, les dimensions approximatives et joignez deux ou trois photos d’ensemble. Précisez si vous souhaitez modifier l’agencement ou remplacer la baignoire par une douche."),
        )),
        "kitchen": BudgetGuide("Ce qui fait varier le devis d’une cuisine", (
            ("Agencement et raccordements", "Conserver l’agencement limite les modifications des réseaux. Si l’évier, la cuisson ou l’extraction sont déplacés, les raccordements sont à vérifier sur place."),
            ("Meubles et surfaces", "Précisez ce qui doit changer. Le devis peut inclure meubles, plan de travail, revêtements, sol ou raccordements selon le périmètre convenu."),
            ("À envoyer à Manolo", "Indiquez la commune et les dimensions, avec des photos d’ensemble. Montrez l’emplacement de l’évier, de la cuisson et des portes, ainsi que ce que vous voulez conserver."),
        )),
    },
    "en": {
        "bathroom": BudgetGuide("What affects a bathroom renovation quote", (
            ("Layout and plumbing", "Keeping the basin, toilet and shower in place simplifies the job. Moving them calls for a check of the water supply, drainage and available space."),
            ("Condition and finishes", "The quote accounts for removal, surface preparation and the finishes you choose. Any visible damp should be looked at during the first visit."),
            ("What to send Manolo", "Share the town, approximate measurements and two or three photos of the whole bathroom. Say whether you want a different layout or to replace a bath with a shower."),
        )),
        "kitchen": BudgetGuide("What affects a kitchen renovation quote", (
            ("Layout and connections", "Keeping the existing layout limits work on utilities. If you move a sink, hob or extractor, the connections need a look during the visit."),
            ("Cabinets and surfaces", "Set out what you want to change. The quote can cover cabinets, worktops, wall finishes, flooring or fitting work, depending on what you agree."),
            ("What to send Manolo", "Share the town, approximate measurements and a few wide photos. Point out the sink, cooking area and doors, and say what you want to keep."),
        )),
    },
    "de": {
        "bathroom": BudgetGuide("Was den Kostenvoranschlag für ein Bad beeinflusst", (
            ("Aufteilung und Anschlüsse", "Bleiben Waschtisch, WC und Dusche an ihrem Platz, ist der Umbau einfacher. Beim Versetzen werden Anschlüsse, Abflüsse und der verfügbare Platz geprüft."),
            ("Zustand und Oberflächen", "Der Kostenvoranschlag berücksichtigt den Ausbau, die Vorbereitung der Flächen und die gewählten Materialien. Sichtbare Feuchtigkeit lässt sich beim Termin beurteilen."),
            ("Was Sie Manolo schicken können", "Nennen Sie den Ort und die ungefähren Maße und senden Sie zwei oder drei Fotos vom ganzen Bad. Sagen Sie, ob Sie die Aufteilung ändern oder die Wanne durch eine Dusche ersetzen möchten."),
        )),
        "kitchen": BudgetGuide("Was den Kostenvoranschlag für eine Küche beeinflusst", (
            ("Aufteilung und Anschlüsse", "Bleibt die bestehende Aufteilung, sind weniger Änderungen an den Leitungen nötig. Werden Spüle, Kochfeld oder Abzug versetzt, sollten die Anschlüsse vor Ort geprüft werden."),
            ("Möbel und Oberflächen", "Beschreiben Sie, was sich ändern soll. Je nach Vereinbarung umfasst der Kostenvoranschlag Möbel, Arbeitsplatte, Wandbeläge, Boden oder Montagearbeiten."),
            ("Was Sie Manolo schicken können", "Nennen Sie Ort und ungefähre Maße und senden Sie Übersichtsaufnahmen. Zeigen Sie Spüle, Kochbereich und Türen und nennen Sie, was erhalten bleiben soll."),
        )),
    },
    "nl": {
        "bathroom": BudgetGuide("Wat de offerte voor een badkamer bepaalt", (
            ("Indeling en aansluitingen", "Als wastafel, toilet en douche op hun plaats blijven, is de verbouwing eenvoudiger. Bij verplaatsing worden leidingen, afvoeren en de beschikbare ruimte bekeken."),
            ("Staat en afwerking", "De offerte houdt rekening met sloopwerk, voorbereiding en de gekozen afwerking. Zichtbaar vocht kan tijdens het bezoek worden beoordeeld."),
            ("Wat je aan Manolo kunt sturen", "Noem de plaats en de afmetingen bij benadering en stuur twee of drie overzichtsfoto’s. Vertel of je de indeling wilt wijzigen of het bad door een douche wilt vervangen."),
        )),
        "kitchen": BudgetGuide("Wat de offerte voor een keuken bepaalt", (
            ("Indeling en aansluitingen", "Door de bestaande indeling te behouden, hoeven er minder aansluitingen te veranderen. Bij verplaatsing van spoelbak, kookplaat of afzuiging worden de aansluitingen ter plaatse bekeken."),
            ("Kasten en oppervlakken", "Geef aan wat je wilt vervangen. De offerte kan kasten, werkblad, wandafwerking, vloer of montage omvatten, afhankelijk van wat je afspreekt."),
            ("Wat je aan Manolo kunt sturen", "Noem de plaats, geef globale maten en stuur overzichtsfoto’s van de hele keuken. Laat zien waar spoelbak, kookplek en deuren zitten en wat je wilt behouden."),
        )),
    },
}
