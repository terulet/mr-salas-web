"""Trabajos de construcción y albañilería en Roses."""
from contenido import Service


CONSTRUCTION = {
    "es": Service(
        "albanileria-construccion-roses", "Albañilería y construcción", "Albañilería y trabajos de construcción en Roses",
        "En M.R. Salas construimos viviendas de obra nueva en Roses y hacemos trabajos de albañilería, reparación y reforma en casas y pisos.",
        (
            "Reparamos zonas deterioradas de paredes y revestimientos. Si hay fisuras, humedad o revoco suelto, miramos qué está causando el daño antes de definir la reparación.",
            "En cocinas y baños hacemos los trabajos de albañilería de la reforma, como preparar paredes y suelos, colocar revestimientos y rematar los encuentros.",
            "En terrazas y porches revisamos el pavimento, las pendientes y los desagües. Si la intervención forma parte de una reforma mayor, Manolo coordina las fases del trabajo.",
        ),
        "¿Puedo consultar un trabajo pequeño de albañilería?",
        "Sí. Dinos en qué zona de Roses está la vivienda y qué necesitas. Si nos mandas fotos y medidas aproximadas, podemos orientarte sobre la visita y el presupuesto. Si buscas una empresa constructora para una intervención más amplia, cuéntanos qué parte de la casa quieres reformar.",
        "Fachada de piedra en la galería de obras de M.R. Salas",
    ),
    "ca": Service(
        "paleta-construccio-roses", "Paleta i construcció", "Treballs de paleta i construcció a Roses",
        "A M.R. Salas construïm habitatges d’obra nova a Roses i fem feines de paleta, reparació i reforma de cases i pisos.",
        (
            "Reparem zones malmeses de parets i revestiments. Si hi ha esquerdes, humitat o arrebossat desprès, primer en revisem l’origen.",
            "En cuines i banys fem els treballs de paleta de la reforma, com preparar parets i terres, col·locar revestiments i resoldre els remats.",
            "En terrasses i porxos revisem el paviment, els pendents i els desguassos. Si és part d’una reforma més gran, en Manolo coordina les fases.",
        ),
        "Puc consultar una feina petita de paleta?",
        "Sí. Digues-nos on és l’habitatge i què cal fer. Amb fotos i mides aproximades podem orientar la visita i el pressupost.",
        "Façana de pedra de la galeria d’obres de M.R. Salas",
    ),
    "fr": Service(
        "maconnerie-construction-roses", "Maçonnerie et construction", "Travaux de maçonnerie et de construction à Roses",
        "M.R. Salas construit des maisons neuves à Roses et réalise des travaux de maçonnerie, de réparation et de rénovation.",
        (
            "Nous réparons les murs et revêtements abîmés. En cas de fissures, d’humidité ou d’enduit décollé, nous cherchons d’abord la cause.",
            "Pour les cuisines et salles de bains, nous préparons les murs et sols et posons les revêtements avec leurs finitions.",
            "Sur les terrasses et sous les porches, nous vérifions le sol, les pentes et l’évacuation de l’eau. Manolo coordonne les étapes d’une rénovation plus vaste.",
        ),
        "Puis-je vous contacter pour de petits travaux de maçonnerie ?",
        "Oui. Indiquez-nous où se trouve le logement et quels travaux sont nécessaires. Des photos et quelques dimensions nous aideront à préparer la visite et le devis.",
        "Façade en pierre dans la galerie de travaux de M.R. Salas",
    ),
    "en": Service(
        "masonry-building-work-roses", "Masonry and building work", "Masonry and building work in Roses",
        "M.R. Salas builds new homes in Roses, Spain, and carries out masonry, repairs and renovation work in houses and flats.",
        (
            "We repair damaged walls and finishes, looking at what caused cracks, damp or loose render before proposing a repair.",
            "During kitchen and bathroom renovations, we prepare walls and floors, fit wall and floor coverings and finish the junctions.",
            "For terraces and porches, we check the paving, falls and drainage. Manolo coordinates the stages when the work is part of a larger renovation.",
        ),
        "Can I ask about a small masonry repair?",
        "Yes. Tell us where the property is and what needs doing. Photos and approximate measurements help us plan the visit and prepare a quote.",
        "Stone façade in the M.R. Salas project gallery",
    ),
    "de": Service(
        "maurer-bauarbeiten-roses", "Maurer- und Bauarbeiten", "Maurer- und Bauarbeiten in Roses",
        "M.R. Salas baut neue Wohnhäuser in Roses, Spanien, und übernimmt Maurerarbeiten, Reparaturen und Sanierungen.",
        (
            "Wir reparieren beschädigte Wände und Oberflächen. Bei Rissen, Feuchtigkeit oder losem Putz prüfen wir zuerst die Ursache.",
            "Bei Küchen- und Badsanierungen bereiten wir Wände und Böden vor, verlegen Beläge und arbeiten die Anschlüsse aus.",
            "Bei Terrassen und Veranden prüfen wir den Belag, das Gefälle und den Wasserablauf. Bei größeren Sanierungen koordiniert Manolo die einzelnen Arbeiten.",
        ),
        "Kann ich auch kleinere Maurerarbeiten anfragen?",
        "Ja. Teilen Sie uns mit, wo die Immobilie liegt und welche Arbeiten anstehen. Fotos und ungefähre Maße helfen bei der Vorbereitung des Besuchs und des Angebots.",
        "Steinfassade in der Projektgalerie von M.R. Salas",
    ),
    "nl": Service(
        "metselwerk-bouwwerkzaamheden-roses", "Metselwerk en bouwwerkzaamheden", "Metselwerk en bouwwerkzaamheden in Roses",
        "M.R. Salas bouwt nieuwe woningen in Roses, Spanje, en verzorgt metselwerk, reparaties en renovaties aan huizen en appartementen.",
        (
            "We herstellen beschadigde muren en afwerkingen. Bij scheuren, vocht of los pleisterwerk zoeken we eerst naar de oorzaak.",
            "Bij keuken- en badkamerrenovaties bereiden we wanden en vloeren voor en verzorgen we de bekleding en afwerking.",
            "Op terrassen en veranda’s controleren we de bestrating, afschot en afwatering. Bij een grotere renovatie coördineert Manolo de verschillende werkzaamheden.",
        ),
        "Kan ik ook klein metselwerk aanvragen?",
        "Ja. Vertel ons waar de woning ligt en wat er moet gebeuren. Met foto’s en globale maten kunnen we het bezoek en de offerte voorbereiden.",
        "Stenen gevel in de projectgalerij van M.R. Salas",
    ),
}


NEW_BUILD = {
    "es": (
        "Construcción de viviendas de obra nueva en Roses",
        "Manolo Rodríguez y su equipo construyeron esta vivienda en Roses, Costa Brava, en 2026. Se encargaron de toda la obra, desde los cimientos hasta la entrega, incluidos la estructura y el aislamiento.",
    ),
    "ca": (
        "Construcció d’habitatges d’obra nova a Roses",
        "En Manolo Rodríguez i el seu equip van construir aquest habitatge a Roses, a la Costa Brava, el 2026. Van fer tota l’obra, des dels fonaments fins al lliurament, incloent-hi l’estructura i l’aïllament.",
    ),
    "fr": (
        "Construction de maisons neuves à Roses",
        "Manolo Rodríguez et son équipe ont construit cette maison à Roses, sur la Costa Brava, en 2026. Ils ont réalisé tous les travaux, des fondations à la livraison, y compris la structure et l’isolation.",
    ),
    "en": (
        "Building new homes in Roses",
        "Manolo Rodríguez and his team built this home in Roses on the Costa Brava in 2026. They carried out the entire build, from foundations to handover, including the structure and insulation.",
    ),
    "de": (
        "Wohnhausneubau in Roses",
        "Manolo Rodríguez und sein Team bauten dieses Wohnhaus 2026 in Roses an der Costa Brava. Sie führten den Bau vom Fundament bis zur Übergabe aus, einschließlich Tragwerk und Wärmedämmung.",
    ),
    "nl": (
        "Nieuwbouwwoningen in Roses",
        "Manolo Rodríguez en zijn team bouwden deze woning in 2026 in Roses aan de Costa Brava. Ze voerden de hele bouw uit, van de fundering tot de oplevering, inclusief de constructie en isolatie.",
    ),
}
