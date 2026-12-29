# -*- coding: utf-8 -*-
import legal_pages
import glob
import os
import json

# Definitions of all tours, metadata, and copy
tours = {
    "islas-ballestas": {
        "filename": "islas-ballestas.html",
        "image": "img/islas-ballestas.jpg",
        "price": "S/ 80",
        "price_val": "80",
        "price_cur": "PEN",
        "category": "mar",
        "es": {
            "title": "Tour Islas Ballestas: precio y horarios | SolyMar",
            "desc": "Paseo en lancha de 2 horas a las Islas Ballestas desde el muelle El Chaco: lobos marinos, pingüinos y el Candelabro. Guía bilingüe incluido.",
            "h1": "Tour a las Islas Ballestas desde Paracas",
            "keywords": "tour islas ballestas, islas ballestas precio, islas ballestas cuanto cuesta, tour ballestas paracas, islas ballestas horarios, galapagos peruanas, paseo en lancha paracas, que ver en islas ballestas",
            "subtitle": "Navega por las \"Galápagos peruanas\" y observa lobos marinos, pingüinos de Humboldt y miles de aves a pocos metros de tu lancha.",
            "intro": "Las <strong>Islas Ballestas</strong> son el destino estrella de Paracas. Bañadas por las aguas frías de la corriente de Humboldt, forman uno de los ecosistemas marinos más productivos del planeta: por algo se les llama las \"Galápagos del Perú\".",
            "intro_p2": "El recorrido parte del <strong>muelle turístico El Chaco</strong> en una lancha moderna con chalecos salvavidas y guía a bordo. Durante 2 horas navegarás junto a colonias de <strong>lobos marinos y pingüinos de Humboldt</strong>, piqueros, guanayes y zarcillos, con frecuentes avistamientos de delfines en ruta.",
            "intro_p3": "Antes de llegar a las islas, la embarcación se detiene frente al <strong>Candelabro de Paracas</strong>, un geoglifo gigante de más de 150 metros trazado en la ladera de arena, que solo puede apreciarse desde el mar. Antes de embarcar, revisa nuestra guía de <a href='blog/guia-islas-ballestas' class='link'>qué ver en las Islas Ballestas</a>, con consejos sobre qué llevar y cómo evitar el mareo.",
            "why_title": "¿Qué verás en el tour a las Islas Ballestas?",
            "why_items": [
                {"icon": "pets", "title": "Lobos Marinos", "desc": "Observa maternidades y colonias de lobos marinos descansando sobre las rocas."},
                {"icon": "egg", "title": "Pingüinos de Humboldt", "desc": "Hogar de simpáticos pingüinos en su entorno natural protegido."},
                {"icon": "flutter_dash", "title": "Aves Guaneras", "desc": "Miles de piqueros, guanayes, pelícanos y zarcillos cubriendo los cielos."},
                {"icon": "water", "title": "Delfines en Ruta", "desc": "Con frecuencia, grupos de delfines acompañan la embarcación en el trayecto."}
            ],
            "included": ["Lancha turística moderna", "Guía bilingüe certificado", "Duración: 2 horas aprox.", "Visita al Candelabro"],
            "excluded": ["Impuestos del muelle y SERNANP (S/ 16 adultos, S/ 8 niños)"],
            "schedule_label": "* Salidas diarias a las 8:00 AM y 10:00 AM desde el muelle El Chaco. Te recomendamos el primer turno (mar más calmado).",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour a las Islas Ballestas?", "a": "Nuestro tour cuesta S/ 80 por persona e incluye lancha moderna y guía certificado. Aparte se pagan en el muelle los impuestos (tasa SERNANP + embarque): S/ 16 los adultos y S/ 8 los niños de 5 a 16 años. A diferencia de los precios \"gancho\" que verás en internet, nosotros te informamos el costo total real antes de reservar: sin sorpresas ni cobros ocultos."},
                {"q": "¿Cuál es el mejor horario para ir a las Islas Ballestas?", "a": "El primer turno de las 8:00 AM es el más recomendado: el mar está más calmado, hay mejor visibilidad y la fauna está más activa. El turno de las 10:00 AM también es bueno, aunque suele haber algo más de viento y oleaje."},
                {"q": "¿Se puede bajar a las islas o nadar?", "a": "No, las Islas Ballestas son un área natural protegida. El recorrido es 100% en lancha y no se permite el desembarco ni nadar, para proteger a los lobos marinos y pingüinos."},
                {"q": "¿Es apto para niños, adultos mayores o embarazadas?", "a": "Sí, es un paseo muy seguro que no requiere esfuerzo físico: todos los pasajeros viajan sentados y con chaleco salvavidas obligatorio. Niños desde los 2 años, adultos mayores y gestantes (con embarazo sin complicaciones) lo disfrutan sin problema."},
                {"q": "¿Me puedo marear durante el paseo?", "a": "El trayecto dura 2 horas y en el primer turno el mar suele estar tranquilo. Si eres muy sensible al movimiento, toma una pastilla para el mareo 30 minutos antes de embarcar y desayuna ligero."},
                {"q": "¿Qué debo llevar al tour?", "a": "Cortavientos o casaca ligera, bloqueador solar, lentes de sol, gorra con ajuste (hay viento en el mar) y tu cámara o celular asegurado con correa. En el muelle hay baños y cafeterías para comprar agua antes de zarpar."},
                {"q": "¿Qué pasa si hay mal clima?", "a": "Si la Capitanía de Puerto cierra el muelle por oleaje anómalo, primero te ofrecemos otra fecha u horario. Si no puedes tomarlo, devolvemos el 70% de lo pagado (se descuenta 30% de gastos administrativos)."}
            ]
        },
        "en": {
            "title": "Ballestas Islands Tour: Price & Departure Times | SolyMar",
            "desc": "Two-hour boat tour to the Ballestas Islands from El Chaco pier: sea lions, Humboldt penguins and the Candelabra. Bilingual guide included.",
            "h1": "Ballestas Islands Tour from Paracas",
            "keywords": "ballestas islands tour, ballestas islands price, ballestas islands tour cost, ballestas islands paracas, ballestas islands schedule, peruvian galapagos, boat tour paracas, what to see ballestas islands",
            "subtitle": "Cruise the \"Peruvian Galapagos\" and watch sea lions, Humboldt penguins and thousands of seabirds just meters from your boat.",
            "intro": "The <strong>Ballestas Islands</strong> are the star attraction of Paracas. Fed by the cold Humboldt Current, they form one of the most productive marine ecosystems on Earth, which is why they are called the \"Peruvian Galapagos\".",
            "intro_p2": "The tour departs from <strong>El Chaco tourist pier</strong> aboard a modern speedboat with life jackets and an onboard guide. For 2 hours you will cruise alongside colonies of <strong>sea lions and Humboldt penguins</strong>, boobies, cormorants and Inca terns, with frequent dolphin sightings along the way.",
            "intro_p3": "Before reaching the islands, the boat stops in front of the <strong>Paracas Candelabra</strong>, a giant geoglyph over 150 meters tall etched into the sandy hillside, visible only from the sea. Before you board, read our guide on <a href='blog/guia-islas-ballestas' class='link'>what to see at the Ballestas Islands</a>, with tips on what to bring and how to avoid seasickness.",
            "why_title": "What will you see on the Ballestas Islands tour?",
            "why_items": [
                {"icon": "pets", "title": "Sea Lions", "desc": "Observe large colonies of sea lions resting and swimming in total freedom."},
                {"icon": "egg", "title": "Humboldt Penguins", "desc": "See penguins in their natural habitat within the marine reserve."},
                {"icon": "flutter_dash", "title": "Guano Birds", "desc": "Thousands of boobies, cormorants, pelicans, and terns soaring in the skies."},
                {"icon": "water", "title": "Dolphin Spotting", "desc": "Frequently, groups of playful dolphins accompany our speedboats along the way."}
            ],
            "included": ["Modern tourist speedboat", "Certified bilingual guide", "Duration: approx. 2 hours", "View of the Candelabra"],
            "excluded": ["Pier tax & SERNANP fee (S/ 16 adults, S/ 8 children)"],
            "schedule_label": "* Daily departures at 8:00 AM and 10:00 AM from El Chaco pier. The first departure is recommended for calmer seas.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Ballestas Islands tour cost?", "a": "Our tour costs S/ 80 per person and includes a modern speedboat and certified guide. Pier taxes (SERNANP + boarding fee) are paid separately: S/ 16 for adults and S/ 8 for children aged 5 to 16. Unlike the \"teaser\" prices you may see online, we tell you the real total cost before you book: no surprises, no hidden fees."},
                {"q": "What is the best departure time for the Ballestas Islands?", "a": "The 8:00 AM departure is the best one: the sea is calmer, visibility is better, and wildlife is most active. The 10:00 AM departure is also good, though wind and swell tend to pick up later in the morning."},
                {"q": "Can we walk on the islands or swim?", "a": "No, the Ballestas Islands are a protected reserve. The tour is 100% boat-based; stepping onto the islands or swimming is strictly prohibited to protect the sea lion and penguin colonies."},
                {"q": "Is it suitable for children, seniors, or pregnant travelers?", "a": "Yes, it is a very safe, zero-effort ride. All passengers remain seated wearing mandatory life jackets. Children from age 2, seniors, and pregnant travelers (with uncomplicated pregnancies) enjoy it without any issue."},
                {"q": "Will I get seasick?", "a": "The ride lasts 2 hours and the sea is usually calm at the first departure. If you are prone to motion sickness, take a seasickness pill 30 minutes before boarding and keep breakfast light."},
                {"q": "What should I bring?", "a": "A windbreaker or light jacket, sunscreen, sunglasses, a hat that straps on (it gets windy at sea), and your camera or phone secured with a strap. The pier has restrooms and cafés to grab water before departure."},
                {"q": "What happens in case of bad weather?", "a": "If the Port Authority closes the pier due to unusual swell, we first offer you another date or time. If you cannot take it, we refund 70% of what you paid (30% is kept for administrative costs)."}
            ]
        }
    },
    "reserva-nacional-paracas": {
        "filename": "reserva-nacional-paracas.html",
        "image": "img/reserva-nacional-paracas.jpg",
        "price": "S/ 50",
        "price_val": "50",
        "price_cur": "PEN",
        "category": "desierto",
        "es": {
            "title": "Tour Reserva Nacional de Paracas y Playa Roja | SolyMar",
            "desc": "Recorre la Reserva Nacional de Paracas con guía y transporte: Playa Roja, el mirador de La Catedral y la caleta Lagunillas, con recojo en tu hotel.",
            "h1": "Tour por la Reserva Nacional de Paracas",
            "keywords": "reserva nacional de paracas tour, reserva nacional de paracas precio, playa roja paracas, la catedral paracas, entrada reserva paracas, que ver en la reserva de paracas, que llevar a la reserva de paracas, playa lagunillas",
            "subtitle": "Explora el único lugar del Perú donde el desierto cae en acantilados de colores directamente sobre el Océano Pacífico.",
            "intro": "La <strong>Reserva Nacional de Paracas</strong> es la única área protegida marino-costera de su tipo en el Perú: más de 335 mil hectáreas donde el desierto, los acantilados y el mar frío de la corriente de Humboldt se combinan en paisajes que no verás en ningún otro lugar.",
            "intro_p2": "En este recorrido terrestre de 3.5 horas visitarás la famosa <strong>Playa Roja</strong>, el mirador de <strong>La Catedral</strong>, los miradores de la península y la caleta de pescadores de <strong>Lagunillas</strong>, con paradas fotográficas guiadas en cada punto.",
            "intro_p3": "Es el complemento perfecto del <a href='islas-ballestas' class='link'>tour a las Islas Ballestas</a>: en un solo día conoces el lado marino y el lado desértico de Paracas, con recojo y retorno a tu hotel incluidos. ¿Prefieres ir por tu cuenta? Aquí tienes el <a href='blog/circuito-reserva-nacional-paracas' class='link'>circuito de la Reserva Nacional de Paracas</a>, con mapa y paradas.",
            "why_title": "Paradas del tour: Playa Roja, La Catedral y Lagunillas",
            "why_items": [
                {"icon": "landscape", "title": "Playa Roja", "desc": "Su coloración rojiza única proviene de la erosión de cerros de granito rosado cercanos."},
                {"icon": "auto_awesome", "title": "La Catedral", "desc": "Mirador hacia la emblemática formación rocosa esculpida por el viento y el mar."},
                {"icon": "restaurant", "title": "Playa Lagunillas", "desc": "Caleta de pescadores donde realizamos una parada para disfrutar de gastronomía local de pescados y mariscos."},
                {"icon": "visibility", "title": "Mirador de la Península", "desc": "Una vista panorámica inigualable del contraste entre el desierto y el Océano Pacífico."}
            ],
            "included": ["Transporte turístico con aire acondicionado", "Guía profesional certificado en español", "Traslado ida y vuelta desde tu hotel"],
            "excluded": ["Boleto de ingreso SERNANP (S/ 11 adultos; niños de 5 a 16 años, S/ 3)", "Almuerzo en caleta Lagunillas"],
            "schedule_label": "* Salida diaria a las 11:00 AM desde nuestra oficina o recojo en hotel. Duración: 3.5 horas aprox.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour a la Reserva Nacional de Paracas?", "a": "Nuestro tour guiado cuesta S/ 50 por persona e incluye transporte, guía profesional y recojo en tu hotel de Paracas. Aparte se paga la entrada SERNANP: S/ 11 adultos y S/ 3 niños de 5 a 16 años (desde los 17 pagan como adultos). Costo total real para un adulto: S/ 61, sin cobros adicionales."},
                {"q": "¿Qué se ve en el tour por la Reserva Nacional de Paracas?", "a": "El circuito clásico incluye la Playa Roja (famosa por su arena granate), el mirador de La Catedral, los miradores del desierto costero y la caleta Lagunillas, donde puedes almorzar pescados y mariscos frente al mar."},
                {"q": "¿Se puede nadar en las playas de la Reserva?", "a": "En la mayoría de las playas del circuito el baño está prohibido por fuertes corrientes o para proteger la fauna. No obstante, en Playa La Mina o Raspón sí está permitido en tours específicos de temporada."},
                {"q": "¿Cuánto cuesta la entrada a la Reserva Nacional de Paracas?", "a": "La entrada general cuesta S/ 11 para adultos y S/ 3 para niños de 5 a 16 años (desde los 17 pagan como adultos). Si también visitas las Islas Ballestas, te conviene el boleto combinado por S/ 22 (niños S/ 11), válido por dos días."},
                {"q": "¿Qué debo llevar a la Reserva?", "a": "Bloqueador solar, sombrero o gorra con ajuste, lentes de sol, casaca cortavientos, agua y algo de efectivo para la entrada, artesanías o el almuerzo en Lagunillas. El clima es soleado y ventoso casi todo el año."},
                {"q": "¿Conviene ir en tour o por mi cuenta en bicicleta?", "a": "La bicicleta es una opción bonita pero exigente: son más de 30 km de recorrido con sol y viento fuerte. El tour guiado te lleva cómodo a todos los miradores, con explicación de la geología y la fauna, y con tiempo para fotos en cada parada."}
            ]
        },
        "en": {
            "title": "Paracas National Reserve Tour & Red Beach | SolyMar",
            "desc": "See the Paracas National Reserve with a guide and transport: Red Beach, the La Catedral viewpoint and Lagunillas cove, with hotel pick-up in Paracas.",
            "h1": "Paracas National Reserve Tour",
            "keywords": "paracas national reserve tour, paracas national reserve price, red beach paracas, cathedral rock paracas, paracas entry fee, what to see in paracas reserve, what to bring paracas reserve, lagunillas beach",
            "subtitle": "Explore the only place in Peru where the desert plunges in colored cliffs straight into the Pacific Ocean.",
            "intro": "The <strong>Paracas National Reserve</strong> is Peru's only marine-coastal protected area of its kind: over 335,000 hectares where the desert, dramatic cliffs, and the cold Humboldt Current combine into landscapes you will not find anywhere else.",
            "intro_p2": "On this 3.5-hour land tour you will visit the famous <strong>Red Beach</strong>, the <strong>La Catedral</strong> viewpoint, the peninsula lookouts, and the fishing cove of <strong>Lagunillas</strong>, with guided photo stops at every point.",
            "intro_p3": "It is the perfect companion to the <a href='islas-ballestas' class='link'>Ballestas Islands tour</a>: in a single day you see both the marine and the desert side of Paracas, with hotel pick-up and drop-off included. Rather go on your own? Use our <a href='blog/circuito-reserva-nacional-paracas' class='link'>Paracas National Reserve map</a> with every stop on the circuit.",
            "why_title": "Tour stops: Red Beach, La Catedral and Lagunillas",
            "why_items": [
                {"icon": "landscape", "title": "Red Beach", "desc": "Stunning dark red shoreline created by the erosion of nearby pink granodiorite cliffs."},
                {"icon": "auto_awesome", "title": "The Cathedral", "desc": "A viewpoint to the famous natural rock formation sculpted by wind and sea."},
                {"icon": "restaurant", "title": "Lagunillas Beach", "desc": "A charming fishing cove where we stop for a fresh seafood lunch by the ocean."},
                {"icon": "visibility", "title": "Desert Viewpoints", "desc": "Panoramas showing the stark contrast between dry yellow dunes and deep blue waters."}
            ],
            "included": ["Comfortable air-conditioned tourist transport", "Professional certified bilingual guide", "Hotel pick-up and drop-off in Paracas"],
            "excluded": ["SERNANP park entrance fee (S/ 11 adults; children aged 5 to 16, S/ 3)", "Lunch at Lagunillas Beach"],
            "schedule_label": "* Daily departure at 11:00 AM from our office or hotel pick-up. Duration: approx. 3.5 hours.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Paracas National Reserve tour cost?", "a": "Our guided tour costs S/ 50 per person and includes transport, a professional guide, and hotel pick-up in Paracas. The SERNANP entrance fee is paid separately: S/ 11 adults and S/ 3 children aged 5 to 16 (from 17 they pay as adults). Real total cost for an adult: S/ 61, with no extra charges."},
                {"q": "What will I see on the Paracas National Reserve tour?", "a": "The classic circuit includes Red Beach (famous for its garnet-colored sand), the La Catedral viewpoint, the coastal desert lookouts, and Lagunillas fishing cove, where you can have a fresh seafood lunch by the ocean."},
                {"q": "Can you swim in the reserve beaches?", "a": "Swimming is prohibited at most stops due to strong currents and wildlife protection. However, swimming is allowed at specific spots like La Mina Beach on seasonal or private tours."},
                {"q": "How much is the Paracas National Reserve entrance fee?", "a": "The general entrance fee is S/ 11 for adults and S/ 3 for children aged 5 to 16 (from 17 they pay as adults). If you also plan to visit the Ballestas Islands, buy the combined ticket for S/ 22 (children S/ 11), valid for 2 days."},
                {"q": "What should I bring?", "a": "Sunscreen, a hat that straps on, sunglasses, a windbreaker, water, and some cash for the entrance fee, crafts, or lunch at Lagunillas. The weather is sunny and windy almost all year round."},
                {"q": "Is it better to visit by guided tour or by bicycle?", "a": "Cycling is scenic but demanding: the loop is over 30 km under strong sun and wind. The guided tour takes you comfortably to every viewpoint, explains the geology and wildlife, and leaves time for photos at each stop."}
            ]
        }
    },
    "ballestas-y-reserva-full-day": {
        "filename": "ballestas-y-reserva-full-day.html",
        "image": "img/ballestas-y-reserva-full-day.jpg",
        "price": "S/ 120",
        "price_val": "120",
        "price_cur": "PEN",
        "category": "desierto",
        "es": {
            "title": "Full Day Paracas: Ballestas + Reserva Nacional | SolyMar",
            "desc": "Islas Ballestas en lancha por la mañana y Reserva Nacional con Playa Roja después, todo en un día. Te recogemos en tu hotel o en el terminal de bus.",
            "h1": "Full Day Paracas: Islas Ballestas + Reserva Nacional",
            "keywords": "full day paracas, full day paracas precio, tour paracas 1 dia, ballestas y reserva paracas, paracas en un dia, que hacer en paracas, tour completo paracas",
            "subtitle": "Lobos marinos y pingüinos por la mañana, Playa Roja y acantilados del desierto por la tarde: Paracas completo en un solo día.",
            "intro": "El <strong>Full Day Paracas</strong> es el itinerario preferido por quienes visitan Paracas por un día desde Lima o van de paso hacia Ica: combina el <a href='islas-ballestas' class='link'>tour en lancha a las Islas Ballestas</a> con el <a href='reserva-nacional-paracas' class='link'>tour por la Reserva Nacional de Paracas</a>, sin tiempos muertos.",
            "intro_p2": "Empezamos a las 7:45 AM navegando hacia las <strong>Islas Ballestas</strong> para ver lobos marinos, pingüinos de Humboldt y el Candelabro. A media mañana continuamos por tierra hacia la <strong>Playa Roja, La Catedral y Lagunillas</strong> en la Reserva Nacional.",
            "intro_p3": "Todo coordinado por nuestro equipo local: recojo en tu hotel o en el terminal de bus, guías bilingües y guardado gratuito de equipaje en nuestra oficina si estás de paso. Para preparar el viaje, lee <a href='blog/lima-a-paracas' class='link'>cómo llegar a Paracas desde Lima</a> y <a href='blog/guia-islas-ballestas' class='link'>qué ver en las Islas Ballestas</a>.",
            "why_title": "Itinerario del full day en Paracas",
            "why_items": [
                {"icon": "directions_boat", "title": "7:45 AM - Embarque Ballestas", "desc": "Embarque y navegación para observar el Candelabro, formaciones rocosas y fauna silvestre."},
                {"icon": "coffee", "title": "10:00 AM - Tiempo Libre", "desc": "Retorno al muelle de Paracas, tiempo libre para desayunar y caminar en el Boulevard El Chaco."},
                {"icon": "directions_bus", "title": "10:45 AM - Tour Reserva", "desc": "Inicio del tour terrestre hacia Playa Roja, miradores de la Catedral, y desierto costero."},
                {"icon": "restaurant", "title": "1:30 PM - Almuerzo y Retorno", "desc": "Tiempo libre para almorzar en Lagunillas antes de retornar a Paracas cerca de las 3:00 PM."}
            ],
            "included": ["Tour en lancha a Islas Ballestas", "Tour terrestre a la Reserva Nacional", "Guías bilingües certificados", "Traslado ida y vuelta desde tu hotel o estación de bus", "Chalecos salvavidas"],
            "excluded": ["Impuestos combinados de muelle y SERNANP (adultos S/ 22, niños S/ 11)", "Almuerzos y bebidas"],
            "schedule_label": "* Salida diaria a las 7:45 AM. Retorno aproximado a las 3:00 PM. Ideal si vienes desde Lima o vas hacia Ica.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el Full Day Paracas completo?", "a": "El tour cuesta S/ 120 por persona e incluye la lancha a Ballestas, el tour terrestre a la Reserva y los traslados. Aparte se paga el boleto combinado SERNANP + muelle de S/ 22 por adulto (niños de 5 a 16 años, S/ 11). Costo total real por adulto: S/ 142, sin cobros ocultos."},
                {"q": "¿Puedo hacer el full day Paracas si llego por la mañana en bus desde Lima?", "a": "Sí, es el caso más común. Si tu bus llega a Paracas antes de las 7:30 AM, te recogemos directamente en el terminal e iniciamos el tour de inmediato. Avísanos tu horario de llegada al reservar."},
                {"q": "¿Cuánto dura y a qué hora termina el full day?", "a": "Empieza a las 7:45 AM y termina aproximadamente a las 3:00 PM en Paracas, a tiempo para tomar un bus de tarde hacia Lima, Ica o Huacachina."},
                {"q": "¿El almuerzo está incluido?", "a": "No, pero el itinerario incluye una parada en la caleta Lagunillas, dentro de la Reserva, donde encontrarás restaurantes de pescados y mariscos frente al mar a buen precio."},
                {"q": "¿Se puede llevar equipaje durante el tour?", "a": "Sí, guardamos tus maletas gratis y de forma segura en nuestra oficina de Paracas mientras realizas los tours. Ideal si estás de paso entre Lima e Ica."},
                {"q": "¿Qué debo llevar?", "a": "Cortavientos, bloqueador, gorra con ajuste, lentes de sol, agua y efectivo para los impuestos y el almuerzo. Por la mañana en el mar hace algo de frío y al mediodía en el desierto el sol es fuerte: vístete en capas."}
            ]
        },
        "en": {
            "title": "Paracas Full Day Tour: Ballestas + Reserve | SolyMar",
            "desc": "Ballestas Islands by boat in the morning, then Red Beach and the National Reserve, all in one day. Pick-up at your hotel or the bus terminal in Paracas.",
            "h1": "Paracas Full Day Tour: Ballestas & National Reserve",
            "keywords": "full day paracas, paracas full day price, paracas 1 day tour, ballestas and reserve paracas, paracas in one day, what to do in paracas, paracas day trip",
            "subtitle": "Sea lions and penguins in the morning, Red Beach and desert cliffs in the afternoon: all of Paracas in a single day.",
            "intro": "The <strong>Paracas Full Day</strong> is the favorite itinerary for travelers visiting Paracas on a day trip from Lima or passing through towards Ica: it combines the <a href='islas-ballestas' class='link'>Ballestas Islands boat tour</a> with the <a href='reserva-nacional-paracas' class='link'>Paracas National Reserve tour</a>, with zero wasted time.",
            "intro_p2": "We start at 7:45 AM sailing to the <strong>Ballestas Islands</strong> to see sea lions, Humboldt penguins, and the Candelabra. Mid-morning we continue by land to <strong>Red Beach, La Catedral, and Lagunillas</strong> in the National Reserve.",
            "intro_p3": "Everything is coordinated by our local team: pick-up at your hotel or the bus terminal, bilingual guides, and free luggage storage at our office if you are passing through. To plan ahead, read <a href='blog/lima-a-paracas' class='link'>how to get from Lima to Paracas</a> and <a href='blog/guia-islas-ballestas' class='link'>what to see at the Ballestas Islands</a>.",
            "why_title": "Paracas One-Day Itinerary",
            "why_items": [
                {"icon": "directions_boat", "title": "7:45 AM - Boat Boarding", "desc": "Boarding and navigation to observe the Candelabra geoglyph, rock arches, and marine wildlife."},
                {"icon": "coffee", "title": "10:00 AM - Free Time", "desc": "Return to El Chaco pier, time to grab a coffee or stroll around the bay Boulevard."},
                {"icon": "directions_bus", "title": "10:45 AM - Reserve Tour", "desc": "Start of the coastal land tour towards Red Beach, Cathedral viewpoint, and dunes."},
                {"icon": "restaurant", "title": "1:30 PM - Lunch & Return", "desc": "Free time to lunch at Lagunillas fishermen cove, returning to Paracas town at around 3:00 PM."}
            ],
            "included": ["Speedboat tour to the Ballestas Islands", "Land tour to the Paracas National Reserve", "Certified bilingual guides (English/Spanish)", "Pick-up and drop-off from hotel or bus station", "Life jackets"],
            "excluded": ["Combined park entrance & pier fee (adults S/ 22, children S/ 11)", "Lunch and drinks"],
            "schedule_label": "* Daily departures at 7:45 AM. Return around 3:00 PM. Perfect for travelers coming from Lima or heading to Ica.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Paracas Full Day cost in total?", "a": "The tour costs S/ 120 per person and includes the Ballestas boat trip, the Reserve land tour, and transfers. The combined SERNANP + pier tax of S/ 22 per adult (S/ 11 for children aged 5 to 16) is paid separately. Real total cost per adult: S/ 142, with no hidden charges."},
                {"q": "Can I join the Paracas full day tour if I arrive by bus from Lima that morning?", "a": "Yes, this is the most common case. If your bus arrives in Paracas before 7:30 AM, we pick you up directly at the terminal and start the tour right away. Let us know your arrival time when booking."},
                {"q": "How long is the tour and when does it end?", "a": "It starts at 7:45 AM and ends around 3:00 PM in Paracas, in time to catch an afternoon bus to Lima, Ica, or Huacachina."},
                {"q": "Is lunch included?", "a": "No, but the itinerary includes a stop at Lagunillas cove, inside the Reserve, where you will find well-priced seafood restaurants right by the ocean."},
                {"q": "Can I store my luggage during the tour?", "a": "Yes, we store your bags for free and safely at our Paracas office while you are out on the tours. Perfect if you are passing through between Lima and Ica."},
                {"q": "What should I bring?", "a": "A windbreaker, sunscreen, a hat that straps on, sunglasses, water, and cash for the taxes and lunch. Mornings at sea are chilly and the midday desert sun is strong: dress in layers."}
            ]
        }
    },
    "buggies-sandboard-huacachina": {
        "filename": "buggies-sandboard-huacachina.html",
        "image": "img/huacachina.jpg",
        "price": "S/ 70",
        "price_val": "70",
        "price_cur": "PEN",
        "category": "desierto",
        "es": {
            "title": "Buggies en Huacachina: sandboard al atardecer | SolyMar",
            "desc": "Recorre las dunas de Huacachina, en Ica, en buggy tubular con chofer profesional y practica sandboard hasta la puesta de sol. Tabla y cera incluidas.",
            "h1": "Buggies y sandboard en Huacachina",
            "keywords": "buggies huacachina precio, sandboard huacachina, tour huacachina, tour buggies huacachina seguro, carros areneros ica, huacachina atardecer, que hacer en huacachina",
            "subtitle": "Sube y baja las dunas de Ica en un buggy tubular, deslízate en tabla y termina viendo el atardecer sobre el desierto.",
            "intro": "El <strong>Oasis de Huacachina</strong>, a 5 minutos de Ica, es el único oasis natural de Sudamérica: una laguna rodeada de palmeras en medio de dunas gigantes de arena fina. El tour en buggies y sandboard es su experiencia imperdible.",
            "intro_p2": "Nuestros <strong>buggies tubulares con jaula antivuelco y arneses</strong> te llevan en una montaña rusa por el desierto, conducidos por choferes autorizados que conocen cada duna. En las cumbres más altas paramos para que practiques <strong>sandboard</strong> con tabla y cera incluidas.",
            "intro_p3": "La jornada termina en un mirador natural del desierto, justo a tiempo para uno de los atardeceres más dorados del Perú. Importante: trabaja siempre con operadores formales, como exige la autoridad regional. ¿Sales desde Paracas? Mira el tour de <a href='paracas-huacachina-full-day' class='link'>Paracas y Huacachina en un día</a>, con el traslado incluido.",
            "why_title": "¿Cómo es el tour en buggies por Huacachina?",
            "why_items": [
                {"icon": "toys", "title": "Buggies Tubulares", "desc": "Vehículos areneros diseñados para subir y bajar dunas empinadas a alta velocidad con total seguridad."},
                {"icon": "sports_skateboarding", "title": "Sandboarding Libre", "desc": "Tablas incluidas. Puedes deslizarte de pie, sentado o recostado boca abajo para mayor diversión."},
                {"icon": "wb_twilight", "title": "Atardecer en el Desierto", "desc": "Parada estratégica para tomar fotos espectaculares de la puesta del sol sobre la arena."},
                {"icon": "landscape", "title": "El Oasis desde lo Alto", "desc": "Vistas increíbles de la laguna de Huacachina escondida en medio de las dunas gigantes."}
            ],
            "included": ["Recorrido en carro arenero tubular (buggy)", "Tablas de sandboard y cera especial", "Chofer profesional experimentado", "Punto de encuentro en Huacachina, Ica"],
            "excluded": ["Impuesto de dunas: extranjeros S/ 8.10, peruanos S/ 4, niños S/ 4", "Traslado Paracas-Ica (disponible como adicional)"],
            "schedule_label": "* Turnos recomendados a las 4:00 PM y 4:30 PM para disfrutar de la puesta del sol sin el calor sofocante del mediodía.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour en buggies y sandboard en Huacachina?", "a": "Nuestro tour cuesta S/ 70 por persona e incluye el recorrido en buggy tubular, tablas de sandboard con cera y chofer profesional. Aparte se paga el impuesto de dunas: S/ 8.10 extranjeros, S/ 4 peruanos y S/ 4 niños de cualquier nacionalidad. Te confirmamos el costo total antes de reservar, sin sorpresas."},
                {"q": "¿Es seguro el tour en buggies en Huacachina?", "a": "Con un operador formal, sí. Todos nuestros vehículos cuentan con jaula antivuelco, asientos con arnés y choferes autorizados con experiencia en el desierto. Evita los tours informales ofrecidos en la calle sin revisión técnica: las autoridades de Ica han advertido sobre ellos."},
                {"q": "¿Necesito experiencia para hacer sandboard en Huacachina?", "a": "Ninguna. Si es tu primera vez, puedes deslizarte echado boca abajo (modo trineo), lo cual es sumamente fácil, seguro y divertido. Los más experimentados pueden intentarlo sentados o de pie."},
                {"q": "¿Cuál es el mejor horario para el tour?", "a": "El turno de 4:00 PM es el favorito: la arena ya no quema, la luz es perfecta para fotos y terminas viendo la puesta de sol desde lo alto de las dunas. En verano también es agradable el primer turno de la mañana."},
                {"q": "¿Cómo llego de Paracas a Huacachina?", "a": "Huacachina está a 1 hora y 20 minutos de Paracas. Ofrecemos traslados privados o puedes tomar un bus interprovincial a Ica y luego un taxi local de 10 minutos. También tenemos el tour combinado Paracas + Huacachina en un día."},
                {"q": "¿Qué debo llevar?", "a": "Lentes de sol o antiparras (el viento levanta arena), zapatillas cerradas, bloqueador y tu celular o cámara bien asegurados. Evita llevar objetos sueltos: en el buggy todo debe ir sujeto."}
            ]
        },
        "en": {
            "title": "Huacachina Dune Buggy & Sandboarding at Sunset | SolyMar",
            "desc": "Ride the Huacachina dunes near Ica in a tubular buggy with a professional driver, then go sandboarding until sunset. Boards and wax are included.",
            "h1": "Huacachina Dune Buggy & Sandboarding Tour",
            "keywords": "huacachina dune buggy price, sandboarding huacachina, huacachina tour, safe buggy tour huacachina, sand dunes ica, huacachina sunset tour, things to do huacachina",
            "subtitle": "Ride up and down the Ica dunes in a tubular buggy, slide down on a sandboard and finish with a desert sunset.",
            "intro": "The <strong>Huacachina Oasis</strong>, 5 minutes from Ica, is South America's only natural desert oasis: a palm-fringed lagoon surrounded by giant dunes of fine sand. The dune buggy and sandboarding tour is its must-do experience.",
            "intro_p2": "Our <strong>tubular buggies with roll cages and harnesses</strong> take you on a desert rollercoaster, driven by authorized drivers who know every dune. At the highest crests we stop so you can go <strong>sandboarding</strong>, with boards and wax included.",
            "intro_p3": "The ride ends at a natural desert viewpoint just in time for one of Peru's most golden sunsets. Important: always ride with licensed operators, as regional authorities require. Starting from Paracas? See <a href='paracas-huacachina-full-day' class='link'>Paracas and Huacachina in one day</a>, with the transfer included.",
            "why_title": "What to expect on the Huacachina dune buggy tour",
            "why_items": [
                {"icon": "toys", "title": "Tubular Buggy Ride", "desc": "Custom-built sand dunes vehicles with professional drivers for a safe and thrilling roller-coaster ride."},
                {"icon": "sports_skateboarding", "title": "Sandboarding Fun", "desc": "Boards are included. You can slide down standing, sitting, or lying face down for maximum speed."},
                {"icon": "wb_twilight", "title": "Sunset Spot", "desc": "A scenic stop to take photos of the beautiful sunset painting the desert gold."},
                {"icon": "landscape", "title": "Oasis Panoramic View", "desc": "Get amazing birds-eye shots of the beautiful lagoon nestled in the middle of the dunes."}
            ],
            "included": ["Dune buggy ride with professional driver", "Sandboards and wax", "Full safety equipment (harness/roll-cage)", "Meeting point in Huacachina Oasis, Ica"],
            "excluded": ["Dune tax: foreigners S/ 8.10, Peruvians S/ 4, children S/ 4", "Transfer from Paracas to Ica (available as an extra)"],
            "schedule_label": "* Best times are 4:00 PM and 4:30 PM to enjoy the sunset and avoid the intense midday heat.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Huacachina buggy and sandboarding tour cost?", "a": "Our tour costs S/ 70 per person and includes the tubular buggy ride, sandboards with wax, and a professional driver. The dune tax is paid separately: S/ 8.10 for foreigners, S/ 4 for Peruvians and S/ 4 for children of any nationality. We confirm the total cost before you book, with no surprises."},
                {"q": "Is the Huacachina dune buggy tour safe?", "a": "With a licensed operator, yes. All our buggies have roll cages, harness seats, and authorized, experienced desert drivers. Avoid informal street-sold tours without technical inspection; regional authorities have issued warnings about them."},
                {"q": "Do I need experience to go sandboarding in Huacachina?", "a": "Not at all. Beginners can slide down lying flat on their stomachs (sled style), which is extremely easy, safe, and fun. More adventurous riders can try sitting or standing."},
                {"q": "What is the best time for the tour?", "a": "The 4:00 PM slot is the favorite: the sand is no longer scorching, the light is perfect for photos, and you finish watching the sunset from the top of the dunes. In summer, the early morning slot is also pleasant."},
                {"q": "How do I get from Paracas to Huacachina?", "a": "Huacachina is about 1 hour and 20 minutes from Paracas. We can arrange a private transfer, or you can take an intercity bus to Ica plus a 10-minute taxi. We also offer the combined Paracas + Huacachina full-day tour."},
                {"q": "What should I bring?", "a": "Sunglasses or goggles (the wind kicks up sand), closed shoes, sunscreen, and your phone or camera well secured. Avoid loose items: everything must be strapped down in the buggy."}
            ]
        }
    },
    "ruta-del-pisco-bodegas-ica": {
        "filename": "ruta-del-pisco-bodegas-ica.html",
        "image": "img/ruta-del-pisco.jpg",
        "price": "S/ 100",
        "price_val": "100",
        "min_charge_pax": 3,
        "price_cur": "PEN",
        "category": "cultura",
        "es": {
            "title": "Ruta del Pisco en Ica: bodegas y degustación | SolyMar",
            "desc": "Tour de bodegas en Ica con degustación de piscos y vinos en cada parada. Conoce productores artesanales e industriales, con transporte desde Paracas o Ica.",
            "h1": "Ruta del Pisco en Ica: bodegas y viñedos",
            "keywords": "ruta del pisco ica, tour bodegas ica, degustacion pisco ica, bodegas de vino ica, tour del pisco, que bodegas visitar en ica, cata de pisco",
            "subtitle": "Recorre bodegas vitivinícolas históricas y artesanales del valle más pisquero del Perú, con degustaciones guiadas en cada parada.",
            "intro": "El Pisco es la bebida bandera del Perú y el <strong>valle de Ica</strong> es su cuna histórica: aquí se cultivan las uvas pisqueras desde el siglo XVI. En la <strong>Ruta del Pisco</strong> conocerás este legado de la mano de productores locales.",
            "intro_p2": "Visitamos una combinación de <strong>bodegas industriales de renombre y bodegas artesanales</strong> que aún emplean lagares de pisado de uva, alambiques y falcas de la época colonial, donde el proceso se explica de principio a fin.",
            "intro_p3": "En cada parada disfrutarás de <strong>degustaciones guiadas</strong> de Pisco en sus distintas variedades (Quebranta, Italia, Acholado), además de vinos dulces, cachinas y mistelas típicas de Ica.",
            "why_title": "Qué conocerás en el tour de bodegas en Ica",
            "why_items": [
                {"icon": "wine_bar", "title": "Bodegas Artesanales", "desc": "Aprende el método tradicional que se mantiene intacto desde el siglo XVI, usando lagares de pisado de uva."},
                {"icon": "domain", "title": "Bodegas Industriales", "desc": "Visita viñedos modernos y conoce el proceso tecnificado de destilación a gran escala."},
                {"icon": "restaurant", "title": "Gastronomía Iqueña", "desc": "Las bodegas cuentan con excelentes restaurantes donde podrás almorzar platos típicos como la sopa seca o carapulcra."},
                {"icon": "local_bar", "title": "Degustación Completa", "desc": "Prueba piscos puros, acholados, vinos macerados y licores de crema de pisco."}
            ],
            "included": ["Transporte privado/compartido ida y vuelta", "Guía local conocedor de la historia del Pisco", "Degustaciones de piscos y vinos en cada parada"],
            "excluded": ["Entradas a las bodegas (corren por cuenta del cliente)", "Almuerzo en bodega (disponible a la carta)", "Botellas de Pisco compradas como souvenir"],
            "schedule_label": "* Salidas diarias a las 10:30 AM desde Ica o Paracas. Duración: 4.5 horas aprox. Mínimo 3 pasajeros: si son menos, se paga la diferencia.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour de la Ruta del Pisco?", "a": "El tour cuesta S/ 100 por persona, con un mínimo de 3 pasajeros (si son menos, se paga la diferencia: S/ 300 en total), e incluye transporte ida y vuelta desde Paracas o Ica, guía local y degustaciones en cada parada. No incluye las entradas a las bodegas (corren por cuenta del cliente), almuerzo ni botellas compradas."},
                {"q": "¿Qué bodegas se visitan en la Ruta del Pisco?", "a": "El circuito combina bodegas industriales reconocidas del valle de Ica con bodegas artesanales familiares que conservan lagares y alambiques coloniales. La selección puede variar según el día y la temporada de vendimia."},
                {"q": "¿Pueden realizar el tour personas menores de edad?", "a": "Sí, los niños y adolescentes son bienvenidos para conocer la historia y los viñedos, pero la degustación de bebidas alcohólicas está estrictamente reservada para mayores de 18 años."},
                {"q": "¿Incluye almuerzo el tour?", "a": "El tour hace una parada de almuerzo en una de las bodegas campestres, donde puedes probar platos iqueños como la carapulcra con sopa seca. El almuerzo se paga directamente según consumo."},
                {"q": "¿Es posible comprar piscos y vinos en las bodegas?", "a": "Sí, todas las bodegas cuentan con tiendas a precio de productor. Es la mejor oportunidad para llevar un pisco puro o una crema de pisco de recuerdo."},
                {"q": "¿Cuál es la mejor época para hacer la Ruta del Pisco?", "a": "Todo el año es buena época, pero de febrero a marzo coincide con la vendimia: verás la cosecha y el pisado de la uva en vivo, y en marzo se celebra el Festival Internacional de la Vendimia de Ica."}
            ]
        },
        "en": {
            "title": "Pisco Route in Ica: Winery Tour & Tastings | SolyMar",
            "desc": "Ica winery tour with pisco and wine tastings at every stop. Meet artisanal and industrial producers, with round-trip transport from Paracas or Ica.",
            "h1": "Pisco Route in Ica: Winery Tour & Tastings",
            "keywords": "pisco route ica, winery tour ica, pisco tasting peru, wine cellars ica, pisco tour from paracas, which wineries to visit in ica, pisco tasting tour",
            "subtitle": "Visit historic and artisanal wineries in Peru's premier Pisco valley, with guided tastings at every stop.",
            "intro": "Pisco is Peru's national spirit and the sunny <strong>Ica valley</strong> is its historical cradle: Pisco grapes have been grown here since the 16th century. On the <strong>Pisco Route</strong> you will discover this heritage guided by local producers.",
            "intro_p2": "We visit a combination of <strong>renowned industrial wineries and family-run artisanal bodegas</strong> that still use grape-stomping presses, colonial-era stills, and clay jars (botijas), with the whole process explained from vine to glass.",
            "intro_p3": "At each stop you will enjoy <strong>guided tastings</strong> of different Pisco varieties (Quebranta, Italia, Acholado), plus sweet wines, cachina, and traditional mistelas from Ica.",
            "why_title": "What to expect on the Ica winery tour",
            "why_items": [
                {"icon": "wine_bar", "title": "Artisanal Methods", "desc": "Learn how small wineries press grapes and ferment wine in ancient clay vessels from the 16th century."},
                {"icon": "domain", "title": "Modern Distilleries", "desc": "Explore modern production plants and witness high-tech fermentation and packaging."},
                {"icon": "restaurant", "title": "Local Creole Food", "desc": "We stop at countryside winery restaurants where you can enjoy traditional dishes like Carapulcra and Sopa Seca."},
                {"icon": "local_bar", "title": "Premium Tasting", "desc": "Sample pure Piscos, blended Acholados, aromatic sweet wines, and Pisco cream liqueurs."}
            ],
            "included": ["Round-trip transport from Paracas or Ica", "Local tour guide specializing in wine & spirits", "Guided tastings at all locations"],
            "excluded": ["Winery entrance tickets (paid directly by the customer)", "Lunch at the winery (available à la carte)", "Bottled wines or spirits purchased as souvenirs"],
            "schedule_label": "* Daily departures at 10:30 AM from Ica or Paracas. Duration: approx. 4.5 hours. 3-passenger minimum: smaller groups pay the difference.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Pisco Route tour cost?", "a": "The tour costs S/ 100 per person, with a 3-passenger minimum (smaller groups pay the difference: S/ 300 in total), and includes round-trip transport from Paracas or Ica, a local guide, and tastings at every stop. Winery entrance tickets are not included (at customer's expense), nor is lunch or purchased bottles."},
                {"q": "Which wineries do we visit on the Pisco Route?", "a": "The circuit combines renowned industrial wineries of the Ica valley with family-run artisanal bodegas that preserve colonial presses and stills. The selection may vary by day and by harvest season."},
                {"q": "Can minors join the tour?", "a": "Yes, children and teenagers are welcome to learn about the history and explore the vineyards. However, the alcohol tastings are strictly for adults aged 18 and older."},
                {"q": "Is lunch included in the price?", "a": "No, the tour stops at a countryside winery restaurant where you can try Ica specialties like carapulcra with sopa seca. Meals are paid directly at the restaurant."},
                {"q": "Can I buy wines and Piscos directly at the wineries?", "a": "Yes, all wineries have shops selling at cellar-door prices. It is the best chance to take home a pure Pisco or a Pisco cream liqueur."},
                {"q": "When is the best time for the Pisco Route?", "a": "The tour runs great all year, but February-March coincides with the grape harvest (vendimia): you will see the picking and grape-stomping live, and in March, Ica celebrates its International Harvest Festival."}
            ]
        }
    },
    "paracas-huacachina-full-day": {
        "filename": "paracas-huacachina-full-day.html",
        "image": "img/huacachina.jpg",
        "price": "S/ 190",
        "price_val": "190",
        "price_cur": "PEN",
        "return_price": 30,  # retorno opcional a Paracas, S/ por persona
        "price_options": [
            {"label_es": "Con CulturPisco y city tour", "label_en": "With CulturPisco and city tour", "price_val": "190", "tax": {"adult": 16, "child": 8}},
            {"label_es": "Con Reserva Nacional", "label_en": "With the National Reserve", "price_val": "190", "tax": {"adult": 22, "child": 11}},
        ],
        "category": "desierto",
        "es": {
            "trust_badge_bus": "Termina 6:00 PM en Huacachina",
            "bus_connection_text": "El tour termina a las 6:00 PM en Huacachina (Ica) y no incluye el retorno a Paracas. Puedes seguir tu ruta desde Ica con tu equipaje. Si tu bus sale de Paracas, añade el retorno opcional (S/ 30 por persona) y consúltanos los tiempos al reservar.",
            "title": "Paracas y Huacachina en un día: mar y dunas | SolyMar",
            "desc": "Islas Ballestas en lancha por la mañana y buggies con sandboard en Huacachina al atardecer. Incluye el traslado de Paracas a Huacachina.",
            "h1": "Paracas y Huacachina en un día",
            "keywords": "paracas y huacachina en un dia, tour paracas huacachina, ballestas y huacachina, full day ica paracas, paracas huacachina precio, ruta sur peru",
            "subtitle": "Navega junto a lobos marinos en Paracas por la mañana y vive la adrenalina de las dunas de Huacachina por la tarde.",
            "intro": "Este tour une <strong>Paracas y Huacachina en un día</strong>: por la mañana, el <a href='islas-ballestas' class='link'>tour a las Islas Ballestas</a> y su fauna marina; por la tarde, los <a href='buggies-sandboard-huacachina' class='link'>buggies en Huacachina</a> y el sandboard en las dunas que rodean el oasis.",
            "intro_p2": "Hay <strong>dos versiones</strong>, ambas a S/ 190 y ambas con salida en lancha a las <strong>Islas Ballestas</strong> por la mañana. <strong>Con CulturPisco y city tour:</strong> Islas Ballestas, traslado a Huacachina, CulturPisco, city tour, buggy y sandboarding. <strong>Con Reserva Nacional:</strong> Islas Ballestas y Reserva Nacional de Paracas hasta las 3:00 PM, luego traslado a Huacachina, buggy y sandboarding. En las dos, los buggies salen a las <strong>5:00 PM</strong> y el tour termina a las <strong>6:00 PM en Huacachina</strong>.",
            "intro_p3": "Es una buena opción para seguir la ruta sur: terminas en Huacachina y puedes continuar hacia Nazca o Arequipa, con tu equipaje viajando seguro en nuestro transporte. Si prefieres volver a Paracas, el retorno es opcional y cuesta S/ 30 por persona. Si vienes desde la capital, revisa <a href='blog/lima-a-paracas' class='link'>cómo llegar a Paracas desde Lima</a>.",
            "why_title": "Itinerario de Paracas a Huacachina",
            "why_items": [
                {"icon": "directions_boat", "title": "7:45 AM - Islas Ballestas", "desc": "Navegación de 2 horas para conocer el Candelabro y la fauna de las islas."},
                {"icon": "directions_bus", "title": "Con CulturPisco y city tour", "desc": "Después de las islas, traslado a Huacachina, con CulturPisco y city tour."},
                {"icon": "landscape", "title": "Con Reserva Nacional", "desc": "Después de las islas, Reserva Nacional de Paracas hasta las 3:00 PM y traslado a Huacachina."},
                {"icon": "toys", "title": "5:00 PM - Buggies y sandboard", "desc": "En las dos versiones terminas en las dunas de Huacachina, en buggy tubular y sandboard, a las 6:00 PM."}
            ],
            "included": ["Navegación en lancha a Islas Ballestas", "Según la versión: CulturPisco y city tour, o Reserva Nacional de Paracas", "Traslado interprovincial Paracas-Ica (Huacachina), solo ida", "Tour en carros areneros tubulares en Huacachina", "Tablas y guía para la práctica de sandboarding", "Asistencia en los puntos"],
            "excluded": ["Impuestos en Paracas, con CulturPisco y city tour: S/ 16 (niños S/ 8)", "Impuestos en Paracas, con Reserva Nacional: S/ 22 (niños S/ 11)", "Impuesto de dunas en Huacachina: extranjeros S/ 8.10, peruanos S/ 4, niños S/ 4", "Retorno a Paracas (opcional, S/ 30 por persona)", "Almuerzo y bebidas"],
            "schedule_label": "* Salida diaria a las 7:45 AM desde el muelle de Paracas. Buggies a las 5:00 PM; el tour termina a las 6:00 PM en Huacachina. Retorno a Paracas no incluido: opcional por S/ 30 por persona.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour Paracas + Huacachina en un día?", "a": "Las dos versiones cuestan S/ 190 por persona. Aparte se pagan los impuestos en Paracas: S/ 16 (niños S/ 8) con CulturPisco y city tour, o S/ 22 (niños S/ 11) con Reserva Nacional. En ambas se suma el impuesto de Huacachina: S/ 8.10 extranjeros, S/ 4 peruanos y S/ 4 niños. Los niños son de 5 a 16 años; desde los 17 pagan como adultos."},
                {"q": "¿Qué diferencia hay entre las dos versiones?", "a": "Una incluye CulturPisco y city tour además de las Islas Ballestas y los buggies. La otra cambia esas visitas por la Reserva Nacional de Paracas hasta las 3:00 PM y después viaja a Huacachina. Elige tu versión al reservar."},
                {"q": "¿El tour incluye el retorno a Paracas?", "a": "No. El tour termina a las 6:00 PM en Huacachina, en las dos versiones. El retorno a Paracas es opcional y cuesta S/ 30 por persona; márcalo al reservar. Muchos viajeros se quedan en Huacachina o continúan hacia Nazca o Arequipa, y llevamos su equipaje hasta allí sin costo extra."},
                {"q": "¿Qué pasa con mis maletas durante el día?", "a": "Las maletas viajan seguras en la maletera del transporte climatizado que te lleva de Paracas a Huacachina, por lo que no tienes que preocuparte por dejarlas en ningún hotel."},
                {"q": "¿El tour incluye comida?", "a": "No, el almuerzo y las bebidas van por tu cuenta en las dos versiones."},
                {"q": "¿Es muy agotador hacer Paracas y Huacachina en un día?", "a": "Es un día completo (de 7:45 AM a 6:00 PM aprox.) pero bien balanceado: navegación tranquila por la mañana, un traslado en el que puedes descansar y la adrenalina de los buggies por la tarde. La mayoría lo termina con energía para la puesta de sol."},
                {"q": "¿Qué debo llevar?", "a": "Cortavientos para la lancha, bloqueador, lentes de sol, gorra, zapatillas cerradas para el sandboard y efectivo para impuestos y almuerzo. Todo lo demás (chalecos, tablas, cera) lo ponemos nosotros."}
            ]
        },
        "en": {
            "trust_badge_bus": "Ends at 6:00 PM in Huacachina",
            "bus_connection_text": "The tour ends at 6:00 PM in Huacachina (Ica) and does not include the return to Paracas. You can continue your trip from Ica with your luggage. If your bus leaves from Paracas, add the optional return (S/ 30 per person) and check timings with us when booking.",
            "title": "Paracas and Huacachina in One Day: Sea & Dunes | SolyMar",
            "desc": "Ballestas Islands by boat in the morning, dune buggies and sandboarding in Huacachina at sunset. Transfer from Paracas to Huacachina included.",
            "h1": "Paracas & Huacachina One-Day Tour",
            "keywords": "paracas and huacachina one day, paracas huacachina tour, ballestas and huacachina, full day ica paracas, paracas huacachina price, peru south route",
            "subtitle": "Sail alongside sea lions in Paracas by morning and ride the giant dunes of Huacachina by afternoon.",
            "intro": "This tour brings together <strong>Paracas and Huacachina in one day</strong>: the <a href='islas-ballestas' class='link'>Ballestas Islands tour</a> and its marine wildlife in the morning, then a <a href='buggies-sandboard-huacachina' class='link'>Huacachina dune buggy</a> ride and sandboarding on the dunes around the oasis in the afternoon.",
            "intro_p2": "There are <strong>two versions</strong>, both S/ 190 and both starting with a morning boat trip to the <strong>Ballestas Islands</strong>. <strong>With CulturPisco and city tour:</strong> Ballestas Islands, transfer to Huacachina, CulturPisco, city tour, dune buggy and sandboarding. <strong>With the National Reserve:</strong> Ballestas Islands and the Paracas National Reserve until 3:00 PM, then transfer to Huacachina, dune buggy and sandboarding. In both, the buggies leave at <strong>5:00 PM</strong> and the tour ends at <strong>6:00 PM in Huacachina</strong>.",
            "intro_p3": "It works well if you are heading south: you finish in Huacachina and can continue to Nazca or Arequipa, with your luggage traveling safely in our vehicle. If you would rather go back to Paracas, the return is optional and costs S/ 30 per person. Coming from Lima? Read <a href='blog/lima-a-paracas' class='link'>how to get from Lima to Paracas</a>.",
            "why_title": "Paracas to Huacachina Itinerary",
            "why_items": [
                {"icon": "directions_boat", "title": "7:45 AM - Ballestas Islands", "desc": "2-hour speedboat tour to see the Candelabra geoglyph and island marine fauna."},
                {"icon": "directions_bus", "title": "With CulturPisco and city tour", "desc": "After the islands, transfer to Huacachina, with CulturPisco and a city tour."},
                {"icon": "landscape", "title": "With the National Reserve", "desc": "After the islands, the Paracas National Reserve until 3:00 PM, then the transfer to Huacachina."},
                {"icon": "toys", "title": "5:00 PM - Buggies & Sandboarding", "desc": "Both versions finish on the Huacachina dunes with a tubular buggy ride and sandboarding, at 6:00 PM."}
            ],
            "included": ["Speedboat tour to the Ballestas Islands", "Depending on the version: CulturPisco and city tour, or the Paracas National Reserve", "Direct one-way tourist transfer from Paracas to Huacachina (Ica)", "Tubular buggy tour in the Huacachina desert", "Sandboarding equipment and instruction", "Travel coordinator assistance"],
            "excluded": ["Paracas taxes, CulturPisco and city tour version: S/ 16 (children S/ 8)", "Paracas taxes, National Reserve version: S/ 22 (children S/ 11)", "Huacachina dune tax: foreigners S/ 8.10, Peruvians S/ 4, children S/ 4", "Return to Paracas (optional, S/ 30 per person)", "Lunch and drinks"],
            "schedule_label": "* Daily departures at 7:45 AM. Dune buggies at 5:00 PM; the tour ends at 6:00 PM in Huacachina. Return to Paracas not included: optional for S/ 30 per person.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Paracas + Huacachina one-day tour cost?", "a": "Both versions cost S/ 190 per person. Paracas taxes are paid separately: S/ 16 (children S/ 8) with CulturPisco and city tour, or S/ 22 (children S/ 11) with the National Reserve. Both add the Huacachina tax: S/ 8.10 for foreigners, S/ 4 for Peruvians and S/ 4 for children. Children means ages 5 to 16; from 17 they pay as adults."},
                {"q": "What is the difference between the two versions?", "a": "One adds CulturPisco and a city tour to the Ballestas Islands and the dune buggies. The other replaces them with the Paracas National Reserve until 3:00 PM and then drives to Huacachina. Choose your version when booking."},
                {"q": "Does the tour include the return to Paracas?", "a": "No. The tour ends at 6:00 PM in Huacachina in both versions. The return to Paracas is optional and costs S/ 30 per person; select it when booking. Many travelers stay in Huacachina or continue to Nazca or Arequipa, and we carry their luggage there at no extra cost."},
                {"q": "Where is my luggage kept during the tour?", "a": "Your bags travel securely in the trunk of the air-conditioned vehicle that takes you from Paracas to Huacachina, so you never have to leave them at a hotel."},
                {"q": "Is food included in the tour?", "a": "No, lunch and drinks are on your own in both versions."},
                {"q": "Is doing Paracas and Huacachina in one day exhausting?", "a": "It is a full day (approx. 7:45 AM to 6:00 PM) but well balanced: a calm boat ride in the morning, a transfer where you can rest, and the buggy adrenaline in the afternoon. Most travelers finish with energy to spare for the sunset."},
                {"q": "What should I bring?", "a": "A windbreaker for the boat, sunscreen, sunglasses, a cap, closed shoes for sandboarding, and cash for taxes and lunch. Everything else (life jackets, boards, wax) is on us."}
            ]
        }
    },
    "parapente": {
        "filename": "parapente.html",
        "image": "img/parapente.jpg",
        "price": "S/ 320",
        "price_val": "320",
        "price_cur": "PEN",
        "category": "aire",
        "es": {
            "title": "Parapente en Paracas: vuelo tándem y precio | SolyMar",
            "desc": "Vuela en parapente tándem sobre los acantilados de la Reserva Nacional de Paracas junto a un piloto certificado. No necesitas experiencia previa.",
            "h1": "Parapente en Paracas: vuelo tándem",
            "keywords": "parapente paracas, parapente paracas precio, vuelo tandem paracas, volar en parapente peru, parapente ica, parapente playa supay, deportes de aventura paracas",
            "subtitle": "Flota sobre los acantilados dorados y el mar turquesa de la Reserva Nacional de Paracas junto a un piloto certificado.",
            "intro": "Volar en <strong>parapente en Paracas</strong> es una de las experiencias de aventura más impresionantes de la costa peruana. Se realiza en modalidad tándem (biplaza), acompañado en todo momento de un piloto instructor certificado por la APVL.",
            "intro_p2": "Despegamos desde los altos acantilados de la Reserva, en puntos como <strong>Playa Supay o el Cerro Mirador</strong>, donde el viento marino constante de Paracas eleva el parapente suavemente sobre el contraste único del desierto y el mar.",
            "intro_p3": "No necesitas entrenamiento previo ni \"saltar al vacío\": el inflado del parapente es progresivo y el despegue se siente como empezar a flotar desde el suelo. A los pocos segundos ya estarás planeando con vista a toda la bahía.",
            "why_title": "Detalles del vuelo en parapente",
            "why_items": [
                {"icon": "account_circle", "title": "Piloto Instructor", "desc": "Vuelas acoplado a un piloto profesional certificado por la APVL (Asociación Peruana de Vuelo Libre)."},
                {"icon": "video_camera_back", "title": "Video HD Incluido", "desc": "Te grabamos en video de alta definición con una cámara de acción GoPro durante el vuelo para tu recuerdo."},
                {"icon": "wind_power", "title": "Vuelo de 10-15 Minutos", "desc": "Tiempo de vuelo suspendido en el aire aprovechando las corrientes térmicas y el viento costero."},
                {"icon": "explore", "title": "Vistas Espectaculares", "desc": "Contempla la bahía, las dunas, el mar y los impresionantes acantilados desérticos desde las alturas."}
            ],
            "included": ["Vuelo biplaza con piloto instructor certificado", "Uso de casco e insumos de seguridad", "Video grabado en alta definición con GoPro (traer tarjeta MicroSD o celular)", "Traslado ida y vuelta al punto de despegue en la Reserva"],
            "excluded": ["Boleto de ingreso a la Reserva Nacional (S/ 11.00)"],
            "schedule_label": "* El vuelo está sujeto a condiciones óptimas de viento. Típicamente se realiza entre las 10:00 AM y las 4:00 PM.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta volar en parapente en Paracas?", "a": "El vuelo tándem cuesta S/ 320 por persona e incluye piloto certificado, equipo de seguridad completo, video GoPro de tu vuelo y traslado al punto de despegue. Solo se paga aparte la entrada a la Reserva (S/ 11)."},
                {"q": "¿Cuánto dura el vuelo?", "a": "El vuelo dura entre 5 y 7 minutos en el aire, según las condiciones de viento. La experiencia completa, con el traslado, la preparación y la charla de seguridad, toma 1 hora como mínimo."},
                {"q": "¿Necesito experiencia para volar?", "a": "Ninguna. El piloto se encarga de todo el control del parapente. Tú solo debes seguir sus indicaciones básicas: correr unos pasos en el despegue y levantar las piernas al aterrizar."},
                {"q": "¿Da miedo o produce vértigo?", "a": "Menos de lo que imaginas. No hay caída libre ni giros bruscos: el vuelo es suave y estable, como estar sentado en una silla flotante. La mayoría de pasajeros se relaja a los pocos segundos y hasta pide acrobacias al final."},
                {"q": "¿Hay límites de edad o peso para volar en parapente?", "a": "El peso del pasajero debe estar entre 40 kg y 90 kg por seguridad. Los menores de edad pueden volar con autorización escrita de sus padres."},
                {"q": "¿Qué pasa si no hay viento el día programado?", "a": "El vuelo libre depende del viento. Si es insuficiente o muy fuerte, esperamos a que mejore dentro de la ventana de la tarde o reprogramamos la actividad sin costo para garantizar tu seguridad."},
                {"q": "¿Qué ropa debo llevar?", "a": "Ropa cómoda de manga larga, pantalón largo y zapatillas cerradas bien ajustadas. Nosotros ponemos el casco y el arnés. Si llevas celular, debe ir bien asegurado o dejarlo con nuestro equipo en tierra."}
            ]
        },
        "en": {
            "title": "Paragliding in Paracas: Tandem Flight & Price | SolyMar",
            "desc": "Fly a tandem paraglider over the cliffs of the Paracas National Reserve with a certified pilot by your side. No previous experience needed.",
            "h1": "Paragliding in Paracas: Tandem Flight",
            "keywords": "paragliding paracas, paragliding paracas price, tandem flight paracas, paragliding peru, paragliding ica, adventure sports paracas",
            "subtitle": "Float over the golden cliffs and turquoise sea of the Paracas National Reserve with a certified pilot.",
            "intro": "Tandem <strong>paragliding in Paracas</strong> is one of the most breathtaking adventure experiences on the Peruvian coast. You fly securely attached to an instructor pilot certified by the APVL (Peruvian Free Flight Association).",
            "intro_p2": "We take off from the Reserve's high cliffs, at spots like <strong>Supay Beach or the Mirador hill</strong>, where the steady Paracas sea breeze lifts the glider smoothly over the unique contrast of desert and ocean.",
            "intro_p3": "No training or cliff-jumping involved: the glider inflates gradually and takeoff feels like gently floating off the ground. Within seconds you are soaring with a view over the entire bay.",
            "why_title": "Tandem Paragliding Flight Details",
            "why_items": [
                {"icon": "account_circle", "title": "Certified Pilot", "desc": "Fly safely with an instructor certified by APVL (Peruvian Free Flight Association)."},
                {"icon": "video_camera_back", "title": "HD Video Included", "desc": "We record your flight using a GoPro action camera so you can take this memory home."},
                {"icon": "wind_power", "title": "10-15 Minute Flight", "desc": "Pure flight time suspended in the air, gliding along the coastal wind currents."},
                {"icon": "explore", "title": "Spectacular Views", "desc": "Get a bird's-eye view of the bay, the dunes, the cliffs, and the waves crashing on the shore."}
            ],
            "included": ["Tandem flight with a certified instructor pilot", "Use of helmet and professional safety harness", "GoPro HD action video recording of your flight", "Round-trip transport to the takeoff point in the Reserve"],
            "excluded": ["Paracas National Reserve entrance fee (S/ 11.00)"],
            "schedule_label": "* Paragliding is highly dependent on wind conditions. Flight windows are usually between 10:00 AM and 4:00 PM.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does paragliding in Paracas cost?", "a": "The tandem flight costs S/ 320 per person and includes a certified pilot, full safety equipment, a GoPro video of your flight, and transport to the takeoff point. Only the Reserve entrance fee (S/ 11) is paid separately."},
                {"q": "How long is the flight?", "a": "You spend 5 to 7 minutes in the air, depending on wind conditions. The full experience, including the ride to the takeoff point, gear-up and safety briefing, takes at least 1 hour."},
                {"q": "Do I need any previous experience?", "a": "None. The pilot does all the work. You only need to take a few running steps at takeoff and lift your legs when landing."},
                {"q": "Is it scary? Will I feel vertigo?", "a": "Less than you would think. There is no free fall and no sharp turns: the flight is smooth and stable, like sitting in a floating chair. Most passengers relax within seconds, and many ask for acrobatics at the end."},
                {"q": "Are there weight or age limits for paragliding?", "a": "For safety, passenger weight must be between 40 kg (90 lbs) and 90 kg (200 lbs). Minors can fly with written parental consent."},
                {"q": "What happens if there is no wind?", "a": "Paragliding depends entirely on the wind. If it is too weak or too strong, we wait for it to adjust within the afternoon window or reschedule at no cost to guarantee your safety."},
                {"q": "What should I wear?", "a": "Comfortable long sleeves, long pants, and well-fitted closed shoes. We provide the helmet and harness. Phones must be well secured or left with our ground team."}
            ]
        }
    },
    "buceo": {
        "filename": "buceo.html",
        "image": "img/buceo.jpg",
        "price": "S/ 480",
        "price_val": "480",
        "price_cur": "PEN",
        "price_options": [
            {"label_es": "Bahía de Paracas", "label_en": "Paracas Bay", "price_val": "480", "usd": 145},
            {"label_es": "Islas Blanca", "label_en": "Islas Blanca", "price_val": "850", "usd": 255},
        ],
        "category": "mar",
        "es": {
            "title": "Buceo en Paracas: bautizo y salidas guiadas | SolyMar",
            "desc": "Bautizo de buceo para principiantes e inmersiones para buzos certificados en la Bahía de Paracas e Islas Blanca. Equipo y fotos bajo el agua incluidos.",
            "h1": "Buceo en Paracas",
            "keywords": "buceo paracas, buceo paracas precio, buceo islas blanca, bautizo de buceo peru, donde bucear en peru, discover scuba diving peru, buceo con lobos marinos",
            "subtitle": "Sumérgete en los ecosistemas de la corriente de Humboldt: bosques de algas, estrellas de mar y lobos marinos curiosos.",
            "intro": "El <strong>buceo en Paracas</strong> te abre las puertas a uno de los mares más productivos del planeta: las aguas frías y ricas en nutrientes de la corriente de Humboldt concentran una vida marina que sorprende incluso a buzos experimentados.",
            "intro_p2": "Ofrecemos el <strong>Bautizo de Buceo (Discover Scuba Diving)</strong> para principiantes sin licencia y <strong>salidas guiadas para buzos certificados y aficionados</strong> en dos puntos principales: la <strong>Bahía de Paracas</strong> ($145 USD / S/ 480 soles) e <strong>Islas Blanca</strong> ($255 USD / S/ 850 soles).",
            "intro_p3": "Todas las salidas van acompañadas de instructores certificados que controlan tu flotabilidad y te guían paso a paso, con fotos y videos subacuáticos incluidos para que te lleves el recuerdo.",
            "why_title": "Dónde bucear en Paracas y qué incluye",
            "why_items": [
                {"icon": "water_drop", "title": "Bahía de Paracas ($145 USD / S/ 480)", "desc": "Inmersión en la Bahía de Paracas. Ideal para principiantes y bautizos de buceo en aguas tranquilas con variada fauna marina."},
                {"icon": "landscape", "title": "Islas Blanca ($255 USD / S/ 850)", "desc": "Navegación a Islas Blanca para sumergirte en aguas cristalinas con paisajes rocosos y abundantes especies marinas."},
                {"icon": "photo_camera", "title": "Fotos Subacuáticas", "desc": "Te tomamos fotos y videos bajo el agua con cámaras especiales para que compartas tu experiencia."},
                {"icon": "shield", "title": "Equipamiento Completo", "desc": "Traje de neopreno de 5mm, tanque, regulador, chaleco compensador (BCD), máscara, aletas y plomos incluidos."}
            ],
            "custom_price_html": """<div class="flex flex-col gap-3 mb-2">
    <div class="flex justify-between items-baseline border-b border-black/10 pb-3">
        <span class="text-base font-bold text-primary">Bahía de Paracas:</span>
        <span class="text-2xl font-extrabold text-on-surface">$145 USD <span class="text-sm font-semibold text-on-surface-variant">(S/ 480)</span></span>
    </div>
    <div class="flex justify-between items-baseline border-b border-black/10 pb-3">
        <span class="text-base font-bold text-primary">Islas Blanca:</span>
        <span class="text-2xl font-extrabold text-on-surface">$255 USD <span class="text-sm font-semibold text-on-surface-variant">(S/ 850)</span></span>
    </div>
</div>""",
            "price_sub_label": "Precio por persona según punto de inmersión",
            "included": ["Clase instructiva teórica y práctica", "Una inmersión guiada por instructor de buceo", "Equipo completo de buceo (traje, tanque, regulador, BCD, plomos)", "Fotos y videos digitales bajo el agua", "Navegación en bote al punto de inmersión"],
            "excluded": ["Entrada a la Reserva Nacional SERNANP (S/ 16.00 soles no incluidos)"],
            "schedule_label": "* Salidas diarias a las 8:30 AM. Duración total de la actividad: 3.5 horas aprox.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el buceo en Paracas?", "a": "El precio del buceo en Paracas varía según el punto de inmersión seleccionado:<br>• <strong>Bahía de Paracas:</strong> $145 USD ó S/ 480 soles por persona.<br>• <strong>Islas Blanca:</strong> $255 USD ó S/ 850 soles por persona.<br><br>Ambas opciones incluyen clase teórica y práctica, inmersión guiada con instructor certificado, equipo completo de buceo (traje de neopreno 5mm, tanque, regulador, BCD, plomos), fotos y videos digitales bajo el agua y navegación al punto de buceo. Solo se paga aparte la entrada a la Reserva Nacional SERNANP (S/ 16.00 soles por persona)."},
                {"q": "¿Necesito saber nadar para el bautizo de buceo?", "a": "Es recomendable sentirse cómodo en el agua, pero no necesitas ser un nadador experto. El instructor te sostiene y controla tu flotabilidad durante toda la inmersión."},
                {"q": "¿A qué profundidad descendemos?", "a": "Para el bautizo de buceo descendemos a una profundidad máxima de entre 5 y 10 metros, ideal para observar la fauna marina con luz natural y total seguridad."},
                {"q": "¿Qué fauna marina se ve buceando en Paracas?", "a": "El fondo marino de Paracas alberga erizos, estrellas de mar rojas, pulpos, cangrejos, lenguados, caballitos de mar en temporada, bosques de algas y, con frecuencia, lobos marinos juveniles curiosos que se acercan a los buzos."},
                {"q": "¿El agua no es muy fría?", "a": "El mar de Paracas está entre 14°C y 17°C, por eso todos los buzos usan traje de neopreno de 5mm de cuerpo completo que mantiene el calor corporal. La sensación es fresca al inicio y cómoda durante toda la inmersión."},
                {"q": "¿Desde qué edad se puede bucear?", "a": "El bautizo de buceo se puede realizar desde los 10 años acompañado de un padre o tutor. No hay edad máxima: solo se requiere salud general estable y no tener afecciones cardíacas o respiratorias graves."},
                {"q": "¿Ya soy buzo certificado, tienen salidas para mí?", "a": "Sí, organizamos inmersiones guiadas para buzos con credencial PADI/SSI (Open Water en adelante) en puntos como Islas Blanca o Bahía de Paracas, con profundidades y perfiles adaptados a tu nivel."}
            ]
        },
        "en": {
            "title": "Scuba Diving in Paracas: First & Guided Dives | SolyMar",
            "desc": "Discover scuba diving for beginners and guided dives for certified divers in Paracas Bay and Islas Blanca. Full gear and underwater photos included.",
            "h1": "Scuba Diving in Paracas",
            "keywords": "scuba diving paracas, scuba diving paracas price, diving islas blanca, discovery dive peru, where to dive in peru, diving with sea lions peru",
            "subtitle": "Dive into the Humboldt Current ecosystems: kelp forests, red starfish, and curious sea lions.",
            "intro": "<strong>Scuba diving in Paracas</strong> opens the door to one of the most productive seas on Earth: the cold, nutrient-rich waters of the Humboldt Current concentrate marine life that surprises even experienced divers.",
            "intro_p2": "We offer the <strong>Discover Scuba Diving</strong> experience for beginners without certification, as well as <strong>guided dives for certified divers</strong> in two main locations: <strong>Paracas Bay</strong> ($145 USD / S/ 480 soles) and <strong>Islas Blanca</strong> ($255 USD / S/ 850 soles).",
            "intro_p3": "Every trip is led by certified instructors who manage your buoyancy and guide you step by step, with underwater photos and videos included so you take the memory home.",
            "why_title": "Paracas Dive Spots & What's Included",
            "why_items": [
                {"icon": "water_drop", "title": "Paracas Bay ($145 USD / S/ 480)", "desc": "Diving experience in Paracas Bay. Perfect for beginners and discovery dives in calm, protected waters rich in marine life."},
                {"icon": "landscape", "title": "Islas Blanca ($255 USD / S/ 850)", "desc": "Boat trip to Islas Blanca to dive in clear island waters with underwater rock structures and diverse wildlife."},
                {"icon": "photo_camera", "title": "GoPro Photos & Videos", "desc": "We capture underwater HD photos and videos of your dive so you can remember and share your adventure."},
                {"icon": "shield", "title": "Complete Equipment", "desc": "5mm wetsuit, tanks, regulator, BCD jacket, mask, fins, and weights are fully provided."}
            ],
            "custom_price_html": """<div class="flex flex-col gap-3 mb-2">
    <div class="flex justify-between items-baseline border-b border-black/10 pb-3">
        <span class="text-base font-bold text-primary">Paracas Bay:</span>
        <span class="text-2xl font-extrabold text-on-surface">$145 USD <span class="text-sm font-semibold text-on-surface-variant">(S/ 480)</span></span>
    </div>
    <div class="flex justify-between items-baseline border-b border-black/10 pb-3">
        <span class="text-base font-bold text-primary">Islas Blanca:</span>
        <span class="text-2xl font-extrabold text-on-surface">$255 USD <span class="text-sm font-semibold text-on-surface-variant">(S/ 850)</span></span>
    </div>
</div>""",
            "price_sub_label": "Price per person based on selected dive spot",
            "included": ["Theoretical briefing and shallow water practice", "One guided dive with a certified instructor", "Full set of scuba gear rental (wetsuit, tank, regulator, BCD, weights)", "Digital underwater photos and videos", "Boat transport to the dive site"],
            "excluded": ["SERNANP Paracas Reserve entrance fee (S/ 16.00 soles not included)"],
            "schedule_label": "* Daily departures at 8:30 AM. Total activity duration: approx. 3.5 hours.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does scuba diving in Paracas cost?", "a": "The price for scuba diving in Paracas depends on the selected dive spot:<br>• <strong>Paracas Bay:</strong> $145 USD or S/ 480 soles per person.<br>• <strong>Islas Blanca:</strong> $255 USD or S/ 850 soles per person.<br><br>Both options include theoretical and practical instruction, a guided dive with a certified instructor, full dive gear (5mm wetsuit, tank, regulator, BCD, weights), digital underwater photos/videos, and boat transport. The SERNANP Paracas Reserve entrance fee (S/ 16.00 soles per person) is paid separately."},
                {"q": "Do I need to know how to swim for a discovery dive?", "a": "Basic water comfort is recommended, but you don't need to be an expert swimmer. Your instructor holds you and manages your buoyancy throughout the dive."},
                {"q": "How deep do we go?", "a": "For first-time divers, the maximum depth is restricted to 5-10 meters (15-30 feet), which is optimal for natural light, wildlife viewing, and safety."},
                {"q": "What marine life will we see diving in Paracas?", "a": "The cold waters host red starfish, sea urchins, octopuses, crabs, flounders, seasonal seahorses, kelp forests, and frequently curious juvenile sea lions that approach divers."},
                {"q": "Isn't the water too cold?", "a": "The Paracas sea runs between 14°C and 17°C (57-62°F), which is why all divers wear a full-length 5mm wetsuit that retains body heat. It feels brisk at first and comfortable for the whole dive."},
                {"q": "What is the minimum age to dive?", "a": "The Discover Scuba Dive is available from age 10 accompanied by a parent or guardian. There is no maximum age: only stable general health and no serious heart or respiratory conditions are required."},
                {"q": "I am a certified diver. Do you run trips for me?", "a": "Yes, we organize guided dives for credentialed divers (PADI/SSI Open Water and above) at sites like Islas Blanca or Paracas Bay, with depth profiles adapted to your level."}
            ]
        }
    },
    "kayak-paddle-paracas": {
        "filename": "kayak-paddle-paracas.html",
        "image": "img/kayak-paddle.jpg",
        "price": "S/ 60",
        "price_val": "60",
        "price_cur": "PEN",
        "category": "mar",
        "es": {
            "title": "Kayak en Paracas y stand up paddle en la bahía | SolyMar",
            "desc": "Rema en kayak o stand up paddle en la bahía de Paracas, con el mar calmado de la mañana. Para principiantes: remo, chaleco y charla de seguridad incluidos.",
            "h1": "Kayak y stand up paddle en Paracas",
            "keywords": "kayak paracas, paddle paracas, alquiler kayak paracas, sup paracas, deportes acuaticos paracas, kayak bahia paracas, que hacer en paracas",
            "subtitle": "Deslízate sobre las aguas mansas de la bahía al amanecer en kayak o tabla de stand up paddle.",
            "intro": "La bahía de Paracas destaca por sus aguas extremadamente mansas por las mañanas, convirtiéndola en un espejo de agua perfecto para el <strong>kayak y stand up paddle (SUP)</strong>.",
            "intro_p2": "Ofrecemos alquiler por horas para que explores a tu propio ritmo, así como tours guiados al amanecer para avistar aves y flamencos cerca de la orilla.",
            "intro_p3": "Una actividad ecológica, deportiva y sumamente relajante para iniciar el día sintiendo la brisa marina.",
            "why_title": "Alquiler de kayak y paddle en Paracas: equipos y horario",
            "why_items": [
                {"icon": "rowing", "title": "Kayaks Simples y Dobles", "desc": "Kayaks de travesía estables y fáciles de maniobrar, ideales para remar solo o en pareja."},
                {"icon": "surfing", "title": "Tablas de Stand Up Paddle", "desc": "Tablas inflables y rígidas de gran estabilidad, perfectas para practicar equilibrio de pie o de rodillas."},
                {"icon": "wb_sunny", "title": "Turno del Amanecer", "desc": "Remar entre las 6:30 AM y 9:00 AM te garantiza un mar sin viento, calmado como una piscina."},
                {"icon": "flutter_dash", "title": "Avistamiento Ecológico", "desc": "Remando en silencio es posible acercarse a flamencos, pelícanos y otras aves costeras sin ahuyentarlas."}
            ],
            "included": ["Alquiler de kayak o tabla de stand up paddle", "Remos de carbono y chaleco salvavidas de uso obligatorio", "Bolsa seca para proteger tu celular u objetos de valor", "Charla técnica de remado y seguridad antes de ingresar al mar"],
            "excluded": ["Guía en el agua (opcional en modalidad tour, consultar tarifa)"],
            "schedule_label": "* Disponible todos los días desde las 6:30 AM hasta las 12:00 PM. Se recomienda la mañana para evitar vientos fuertes (Paracas).",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta alquilar un kayak o paddle en Paracas?", "a": "El alquiler cuesta S/ 60 e incluye kayak o tabla SUP, remo, chaleco salvavidas, bolsa seca para tus cosas y la charla técnica de seguridad. El guía acompañante en el agua es opcional con tarifa adicional."},
                {"q": "¿Cuál es el mejor horario para remar en Paracas?", "a": "Entre las 6:30 AM y las 9:00 AM la bahía está completamente calmada, como una piscina. Después del mediodía se levanta el viento Paracas y la remada se vuelve exigente, por eso solo operamos por la mañana."},
                {"q": "¿Es difícil mantener el equilibrio en Paddle?", "a": "Nuestras tablas son de iniciación (anchas y estables), por lo que casi todo el mundo logra ponerse de pie en los primeros 10 minutos. Si te cuesta, puedes remar de rodillas de forma muy cómoda."},
                {"q": "¿Se requiere experiencia previa?", "a": "Ninguna. Antes de ingresar al agua, nuestro personal te enseña a remar, girar y subir de nuevo a la tabla o kayak en caso de caída."},
                {"q": "¿Se mojará mi ropa?", "a": "En kayak es común mojarse ligeramente por el salpicado del remo. En paddle existe la posibilidad de caer al agua. Recomendamos ropa de baño o deportiva de secado rápido y una muda seca para el final."},
                {"q": "¿Qué fauna se puede ver desde el kayak?", "a": "Remando en silencio por la orilla es común acercarse a pelícanos, zarcillos, gaviotas y, en temporada, flamencos que se alimentan en la bahía. Lleva tu celular en la bolsa seca para las fotos."}
            ]
        },
        "en": {
            "title": "Paracas Kayak & Stand Up Paddle in the Bay | SolyMar",
            "desc": "Paddle a kayak or stand-up paddleboard on Paracas Bay while the morning water is calm. Paddle, life jacket and safety briefing included. Beginners welcome.",
            "h1": "Kayak & Stand Up Paddle in Paracas",
            "keywords": "kayak paracas, paddle paracas, rent kayak paracas, sup paracas, water sports paracas, paracas bay kayaking, things to do in paracas",
            "subtitle": "Glide over the mirror-like waters of Paracas Bay at sunrise in a kayak or stand-up paddleboard.",
            "intro": "Paracas Bay is protected from open ocean swell, offering extremely flat and calm waters in the mornings, an absolute paradise for <strong>kayaking and stand-up paddleboarding (SUP)</strong>.",
            "intro_p2": "We offer hourly rentals for independent explorers, as well as early morning guided tours to view nesting birds and pink flamingos along the coastline.",
            "intro_p3": "A peaceful, ecological, and active way to start your day in touch with the local marine breeze.",
            "why_title": "Kayak & SUP Rental in Paracas: Gear and Best Time",
            "why_items": [
                {"icon": "rowing", "title": "Single & Double Kayaks", "desc": "Stable and easy-to-steer sit-on-top kayaks, ideal for solo paddlers or couples."},
                {"icon": "surfing", "title": "Stand-Up Paddleboards", "desc": "Wide, high-buoyancy boards designed for beginners to stand up and paddle with ease."},
                {"icon": "wb_sunny", "title": "The Golden Morning Window", "desc": "Paddling between 6:30 AM and 9:00 AM guarantees water flat as a pool before the winds pick up."},
                {"icon": "flutter_dash", "title": "Eco-friendly Wildlife Spotting", "desc": "Approach local shorebirds, pelicans, and pink flamingos quietly without disturbing their feeding."}
            ],
            "included": ["Kayak or stand-up paddleboard rental", "Paddles and mandatory high-visibility life jackets", "Dry bag for protecting your phone and camera", "Briefing on paddling techniques and safety before entering"],
            "excluded": ["In-water guide (optional for tours, please enquire)"],
            "schedule_label": "* Available daily from 6:30 AM to 12:00 PM. Morning hours are highly recommended to avoid the daily wind gusts.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does it cost to rent a kayak or SUP in Paracas?", "a": "The rental costs S/ 60 and includes the kayak or SUP board, paddle, life jacket, a dry bag for your belongings, and the safety briefing. An accompanying in-water guide is optional at an additional rate."},
                {"q": "What is the best time to kayak in Paracas?", "a": "Between 6:30 AM and 9:00 AM the bay is completely flat, like a pool. After midday the famous Paracas wind picks up and paddling gets demanding. That is why we only operate in the morning."},
                {"q": "Is it hard to balance on a Paddleboard?", "a": "We use beginner-friendly boards (wide and thick). Most people stand up within their first 10 minutes. If balancing is hard, you can comfortably paddle on your knees."},
                {"q": "Is any experience needed?", "a": "None. Our beach staff will show you how to hold the paddle, steer, and climb back aboard if you slip into the water."},
                {"q": "Will I get wet?", "a": "In a kayak, expect some paddle splashes. On a paddleboard, you might fall in. We recommend swimwear or quick-dry sportswear and a dry change of clothes for afterwards."},
                {"q": "What wildlife can I see from the kayak?", "a": "Paddling quietly along the shore, you can get close to pelicans, Inca terns, gulls and, in season, flamingos feeding in the bay. Keep your phone in the dry bag for photos."}
            ]
        }
    },
    "mini-buggies-paracas": {
        "filename": "mini-buggies-paracas.html",
        "image": "img/atv-gokart.jpg",
        "price": "S/ 80",
        "price_val": "80",
        "price_cur": "PEN",
        "price_options": [
            {"label_es": "Mini buggy (2 plazas)", "label_en": "Mini buggy (2 seats)", "price_val": "80", "min_pax": 2},
            {"label_es": "Cuatrimoto (1 persona por moto)", "label_en": "ATV (1 person per quad)", "price_val": "120", "no_kids": True},
        ],
        "category": "desierto",
        "es": {
            "price_sub_label": "Por persona en mini buggy (mín. 2); cuatrimoto, S/ 120",
            "per_person_no_fees_label": "Mini buggy, por persona (mínimo 2). Cuatrimoto, 1 persona por moto: S/ 120 (≈ US$ 33)",
            "title": "Cuatrimotos en Paracas: maneja tu ATV o mini buggy | SolyMar",
            "desc": "Maneja tu propia cuatrimoto o un mini buggy de dos plazas por rutas autorizadas de la Reserva de Paracas, con guía en caravana y vistas al mar.",
            "h1": "Cuatrimotos y mini buggies en Paracas",
            "keywords": "cuatrimotos paracas, cuatrimotos paracas precio, buggies paracas, atv paracas, tours paracas desierto, mini buggy paracas, que hacer en paracas aventura",
            "subtitle": "Maneja tu propia cuatrimoto individual o un mini buggy biplaza por los senderos de arena de la Reserva Nacional de Paracas.",
            "intro": "El tour de <strong>Cuatrimotos y Mini Buggies en Paracas</strong> es la aventura todoterreno más emocionante para explorar la Reserva Nacional a tu propio ritmo.",
            "intro_p2": "Conducirás vehículos automáticos de fácil manejo (cuatrimotos individuales o karts/buggies de dos asientos) siguiendo a nuestro guía instructor por rutas desérticas autorizadas hasta miradores con vistas impactantes del Océano Pacífico.",
            "intro_p3": "Siente la brisa marina y la adrenalina de transitar por planos de sal, acantilados costeros y formaciones rocosas únicas en una ruta de 2 horas. Si prefieres que maneje un chofer, mira el paseo en 4x4 y el sandboard en el <a href='desierto-california-sandboard' class='link'>Desierto California</a>.",
            "why_title": "¿Cómo es el tour en cuatrimoto o mini buggy?",
            "why_items": [
                {"icon": "sports_motorsports", "title": "Cuatrimotos o Buggies", "desc": "Elige entre cuatrimoto individual (ATV) para máximo dinamismo o mini buggy de 2 plazas para compartir con un copiloto."},
                {"icon": "terrain", "title": "Rutas Autorizadas", "desc": "Recorre caminos establecidos de la Reserva Nacional de Paracas, visitando miradores naturales y playas del desierto."},
                {"icon": "explore", "title": "Caravana Segura", "desc": "Un guía líder encabeza la caravana regulando la velocidad y asegurando que disfrutes del recorrido con total tranquilidad."},
                {"icon": "wb_sunny", "title": "Múltiples Turnos", "desc": "Salidas programadas durante todo el día (mañana y tarde) para que lo combines con tus otras actividades."}
            ],
            "included": ["Alquiler de Cuatrimoto (ATV) o Mini Buggy de 2 plazas", "Guía instructor en ruta liderando el grupo", "Casco de seguridad y lentes de protección antipolvo", "Charla técnica previa de inducción y prueba de manejo"],
            "excluded": ["Boleto de ingreso a la Reserva Nacional de Paracas (S/ 11.00)"],
            "schedule_label": "* Salidas diarias programadas a las 9:00 AM, 11:30 AM, 2:00 PM y 4:00 PM. Duración: 2 horas aprox.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour en cuatrimoto o mini buggy en Paracas?", "a": "El mini buggy de 2 plazas cuesta S/ 80 por persona (≈ US$ 22), con un mínimo de 2 pasajeros. La cuatrimoto cuesta S/ 120 (≈ US$ 33) y va 1 sola persona por moto. El precio incluye el vehículo, guía instructor en ruta, casco, lentes antipolvo y la práctica de manejo previa. Solo se paga aparte la entrada a la Reserva (S/ 11; niños de 5 a 16 años, S/ 3)."},
                {"q": "¿Se necesita experiencia para conducir?", "a": "No, todos nuestros vehículos son completamente automáticos y muy fáciles de operar. Realizamos una práctica previa antes de salir al desierto para tu seguridad."},
                {"q": "¿Es obligatorio tener licencia para manejar una cuatrimoto?", "a": "Sí, para quien vaya a conducir es obligatorio ser mayor de edad y presentar una licencia de conducir física vigente (peruana o internacional). Los menores de edad pueden viajar como acompañantes en los buggies."},
                {"q": "¿Cuál es la diferencia entre Cuatrimoto y Buggy?", "a": "La cuatrimoto (ATV) se conduce de manera individual y con manubrio (estilo motocicleta). El mini buggy es biplaza, con volante y pedales tradicionales (estilo kart), ideal para ir con copiloto."},
                {"q": "¿Qué debo llevar?", "a": "Zapatillas cerradas, bloqueador solar y un pañuelo o buff para el polvo. El casco y los lentes de protección los ponemos nosotros. Evita ropa suelta y lleva tu cámara bien asegurada."}
            ]
        },
        "en": {
            "price_sub_label": "Per person in a mini buggy (min. 2); ATV, S/ 120",
            "per_person_no_fees_label": "Mini buggy, per person (minimum 2). ATV, 1 person per quad: S/ 120 (≈ US$ 33)",
            "title": "Paracas ATV Tour: Quad Bikes & Mini Buggies | SolyMar",
            "desc": "Drive your own quad bike or a two-seater mini buggy along authorized trails in the Paracas Reserve, following a guide, with ocean views along the way.",
            "h1": "Paracas ATV & Mini Buggy Tour",
            "keywords": "quad bike paracas, atv paracas price, atv paracas, buggies paracas, desert tour paracas, mini buggy, paracas adventure activities",
            "subtitle": "Drive your own single quad bike or share a two-seater mini buggy across the stunning trails of the Paracas Reserve.",
            "intro": "The <strong>ATV & Mini Buggy tour in Paracas</strong> is the ultimate off-road adventure to explore the scenic coastal desert of the National Reserve at your own pace.",
            "intro_p2": "You will take the controls of easy-to-drive automatic machines (individual quad bikes or double dune karts) following an expert guide through approved tracks, stopping at high-altitude cliffs with views of the blue Pacific.",
            "intro_p3": "Feel the sea breeze and the thrill of riding across salt flats, desert dunes, and yellow cliffs in a dynamic 2-hour experience. Prefer to leave the driving to someone else? Try the 4x4 dune ride and sandboarding in the <a href='desierto-california-sandboard' class='link'>California Desert</a>.",
            "why_title": "What to expect on the Paracas ATV tour",
            "why_items": [
                {"icon": "sports_motorsports", "title": "ATVs or Dune Buggies", "desc": "Choose a single-rider quad bike for a sporty feel, or a double-seater mini buggy to share the driving experience."},
                {"icon": "terrain", "title": "Reserve Trails", "desc": "Ride through designated pathways inside the Paracas Reserve, stopping at viewpoints and dry clay plains."},
                {"icon": "explore", "title": "Guided Convoy", "desc": "A lead instructor sets a safe pace, guiding you through the best desert trails and helping you handle the machines."},
                {"icon": "wb_sunny", "title": "Flexible Schedules", "desc": "Multiple departure times throughout the day, making it easy to fit into your travel itinerary."}
            ],
            "included": ["Rental of automatic Quad Bike (ATV) or 2-seater Mini Buggy", "Professional route instructor leading the convoy", "Safety helmet and dust protection goggles", "Pre-tour safety briefing and driving practice"],
            "excluded": ["Paracas National Reserve entrance tax (S/ 11.00)"],
            "schedule_label": "* Daily departures at 9:00 AM, 11:30 AM, 2:00 PM, and 4:00 PM. Duration: approx. 2 hours.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Paracas ATV or mini buggy tour cost?", "a": "The 2-seater mini buggy costs S/ 80 per person (≈ US$ 22), with a minimum of 2 passengers. The ATV costs S/ 120 (≈ US$ 33), with only 1 person per quad. The price includes the vehicle, a route instructor, helmet, dust goggles, and a pre-tour driving practice. Only the Reserve entrance fee (S/ 11; children aged 5 to 16, S/ 3) is paid separately."},
                {"q": "Do I need experience to drive?", "a": "Not at all. All our ATVs and buggies are fully automatic and user-friendly. We run a brief practice test before departure to make sure you are comfortable."},
                {"q": "Do I need a driver's license to ride an ATV in Paracas?", "a": "Yes, drivers must be of legal age and show a valid physical driver's license (local or international). Minors are welcome to ride as passengers in the two-seater buggies."},
                {"q": "What is the difference between an ATV and a Buggy?", "a": "The ATV (quad bike) is a single-rider vehicle with handlebars (motorcycle style). The mini buggy is a two-seater with a steering wheel and pedals (kart style), perfect for riding with a co-pilot."},
                {"q": "What should I bring?", "a": "Closed shoes, sunscreen, and a bandana or buff for the dust. We provide the helmet and protective goggles. Avoid loose clothing and keep your camera well secured."}
            ]
        }
    },
    "tambo-colorado": {
        "filename": "tambo-colorado.html",
        "image": "img/tambo-colorado.jpg",
        "price": "S/ 80",
        "price_val": "80",
        "price_cur": "PEN",
        "category": "cultura",
        "es": {
            "title": "Tour a Tambo Colorado: ruinas incas en Pisco | SolyMar",
            "desc": "Recorre con guía Tambo Colorado, ruinas incas de adobe a 45 minutos de Pisco que aún conservan su pintura mural original. Transporte desde Paracas o Pisco.",
            "h1": "Tour a Tambo Colorado desde Paracas y Pisco",
            "keywords": "tambo colorado, tambo colorado tour, tambo colorado como llegar, sitio arqueologico pisco, ruinas incas cerca de lima, que hacer en pisco",
            "subtitle": "Recorre con guía un centro administrativo inca de adobe, en el valle de Pisco, que todavía conserva sus colores originales.",
            "intro": "<strong>Tambo Colorado</strong> (también conocido como Pucallacta o Pucahuasi) fue un asentamiento inca construido durante el gobierno de Pachacútec, en el siglo XV.",
            "intro_p2": "Está a unos 45 minutos de Pisco, camino a Ayacucho. Entre las <strong>ruinas incas cerca de Paracas</strong>, este sitio arqueológico destaca por sus muros de adobe, que aún conservan restos de la pintura mural original roja, amarilla y blanca.",
            "intro_p3": "Un tour cultural ideal para los amantes de la historia andina y la arqueología, alejado de las aglomeraciones de turistas.",
            "why_title": "¿Qué verás en Tambo Colorado?",
            "why_items": [
                {"icon": "architecture", "title": "Pinturas Murales Incas", "desc": "Observa los restos de pintura roja, blanca y amarilla que decoraban las hornacinas y paredes incas."},
                {"icon": "history_edu", "title": "Palacio Principal", "desc": "Recorre el Palacio Norte, los baños ceremoniales, las plazas de armas y la hornacina del trono inca."},
                {"icon": "museum", "title": "Museo de Sitio", "desc": "Pequeño museo donde se exponen cerámicas, restos textiles y herramientas encontradas durante las excavaciones."},
                {"icon": "group", "title": "Poca Concurrencia", "desc": "Disfruta de una caminata guiada tranquila, sintiendo la mística del lugar sin las multitudes de otros sitios arqueológicos."}
            ],
            "included": ["Transporte turístico climatizado ida y vuelta", "Guía local bilingüe especializado en arqueología", "Boleto de entrada al complejo arqueológico y museo de sitio", "Asistencia durante el recorrido"],
            "excluded": ["Almuerzo y bebidas"],
            "schedule_label": "* Salida diaria a las 9:00 AM desde tu hotel en Paracas o Pisco. Duración: 3.5 horas aprox.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour a Tambo Colorado?", "a": "El tour cuesta S/ 80 por persona y es de los pocos que incluye todo: transporte climatizado ida y vuelta, guía especializado en arqueología y el boleto de entrada al complejo y su museo de sitio. Solo el almuerzo va por tu cuenta."},
                {"q": "¿Por qué se llama Tambo Colorado?", "a": "Debe su nombre al color rojo arcilla predominante en la pintura de sus adobes. Los tambos eran centros de descanso y almacenamiento situados en la red del camino inca (Qhapaq Ñan)."},
                {"q": "¿El tour a Tambo Colorado es apto para niños?", "a": "Sí, el circuito peatonal es plano y muy fácil de caminar, por lo que es una visita educativa apta y recomendada para todas las edades."},
                {"q": "¿Qué se recomienda llevar?", "a": "El complejo está en una zona de sol constante y clima seco. Lleva protector solar, sombrero, lentes de sol, agua mineral y zapatillas cómodas para caminar sobre tierra."},
                {"q": "¿Vale la pena visitar Tambo Colorado si ya conoceré Cusco?", "a": "Sí: Tambo Colorado es único porque conserva la pintura mural original de sus muros, algo que casi no se ve en los sitios de piedra de Cusco. Además, se visita sin multitudes y se combina muy bien con los tours de Paracas."}
            ]
        },
        "en": {
            "title": "Tambo Colorado Tour: Inca Ruins near Paracas | SolyMar",
            "desc": "Walk with a guide through Tambo Colorado, adobe Inca ruins 45 minutes from Pisco that keep their original wall paint. Transport from Paracas or Pisco.",
            "h1": "Tambo Colorado Tour: Inca Ruins near Paracas",
            "keywords": "tambo colorado, tambo colorado tour, how to get to tambo colorado, archaeological site pisco, inca ruins near lima, things to do in pisco",
            "subtitle": "Walk with a guide through an adobe Inca administrative center in the Pisco valley that still shows its original colors.",
            "intro": "<strong>Tambo Colorado</strong> (also known as Pucallacta) was a military and administrative outpost built under the reign of Inca Emperor Pachacutec in the 15th century.",
            "intro_p2": "About 45 minutes up the valley from Pisco, these <strong>Inca ruins near Paracas</strong> stand out because the dry climate preserved the red, yellow, and white paint on the adobe walls.",
            "intro_p3": "An exceptional cultural tour for history enthusiasts, providing a peaceful walk far away from overcrowded tourist hotspots.",
            "why_title": "What will you see at Tambo Colorado?",
            "why_items": [
                {"icon": "architecture", "title": "Original Wall Paint", "desc": "Spot the remaining layers of red and yellow clay pigments that coated the trapezoidal niches and rooms."},
                {"icon": "history_edu", "title": "The Northern Palace", "desc": "Walk through ceremonial courtyards, Inca baths (baño del inca), barracks, and the main throne room."},
                {"icon": "museum", "title": "On-site Museum", "desc": "A small visitor center showcasing pottery, textiles, and artifacts excavated at the site."},
                {"icon": "group", "title": "Crowd-free Exploration", "desc": "Enjoy a quiet, informative tour, feeling the magic of the location at your own relaxed pace."}
            ],
            "included": ["Round-trip air-conditioned tourist transport", "Bilingual local guide specialized in history", "Entrance tickets to the ruins and museum", "On-site assistance"],
            "excluded": ["Lunch and drinks"],
            "schedule_label": "* Daily departures at 9:00 AM from Paracas or Pisco hotels. Duration: approx. 3.5 hours.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Tambo Colorado tour cost?", "a": "The tour costs S/ 80 per person and is one of the few that includes everything: round-trip air-conditioned transport, an archaeology-specialized guide, and the entrance ticket to the complex and its site museum. Only lunch is on you."},
                {"q": "Why is it called Tambo Colorado?", "a": "The name means 'Red Outpost', referring to the deep red mud paint coating the structures. Tambos were roadside rest and supply hubs along the Inca road network (Qhapaq Ñan)."},
                {"q": "Is Tambo Colorado a difficult walk?", "a": "Not at all. The tour takes place on flat dirt paths inside the ruins, making it a very easy and educational walking tour for families."},
                {"q": "What should I bring?", "a": "The site is located in a warm, dry valley. Bring sun protection, a hat, sunglasses, bottled water, and comfortable walking shoes."},
                {"q": "Is Tambo Colorado worth it if I am already visiting Cusco?", "a": "Yes: Tambo Colorado is unique because it preserves the original wall paint of its structures, something you will hardly see at the stone sites of Cusco. It is also crowd-free and combines perfectly with the Paracas tours."}
            ]
        }
    },
    "yakupark-paracas": {
        "filename": "yakupark-paracas.html",
        "image": "img/yakupark.jpg",
        "price": "S/ 50",
        "price_val": "50",
        "price_cur": "PEN",
        # Tarifas de yakupark.com (2026-12-23); 80, 60 y 150 son precios de oferta allí. kids_only: el adulto acompañante no se cobra.
        "price_options": [
            {"label_es": "Yakupark, 45 minutos", "label_en": "Yakupark, 45 minutes", "price_val": "50"},
            {"label_es": "Yakupark, 90 minutos", "label_en": "Yakupark, 90 minutes", "price_val": "80"},
            {"label_es": "Yakupark, día completo", "label_en": "Yakupark, full day", "price_val": "150"},
            {"label_es": "Yakukids (3 a 6), 45 minutos", "label_en": "Yakukids (3 to 6), 45 minutes", "price_val": "35", "kids_only": True},
            {"label_es": "Yakukids (3 a 6), 90 minutos", "label_en": "Yakukids (3 to 6), 90 minutes", "price_val": "60", "kids_only": True}
        ],
        "category": "mar",
        "es": {
            "title": "Yakupark Paracas: entradas al parque acuático | SolyMar",
            "desc": "Entradas al Yakupark, el parque acuático inflable de la bahía de Paracas: toboganes al mar, obstáculos y trampolines, con salvavidas certificados.",
            "h1": "Yakupark Paracas: parque acuático inflable",
            "keywords": "yakupark paracas, yakupark precio, yakupark entradas, parque acuatico paracas, que hacer con niños en paracas, planes familiares paracas",
            "subtitle": "Toboganes, obstáculos y trampolines que flotan frente a la playa El Chaco: un buen plan si viajas a Paracas con niños.",
            "intro": "<strong>Yakupark Paracas</strong> es un parque acuático inflable que flota en la bahía de Paracas, a pocos minutos a pie de los hoteles del pueblo. Es un plan refrescante para hacer en familia o con amigos.",
            "intro_p2": "Desafía tu agilidad cruzando pistas de obstáculos, resbalando por toboganes directo al mar, y saltando en trampolines elásticos flotantes.",
            "intro_p3": "La actividad cuenta con salvavidas profesionales y chalecos obligatorios, garantizando una tarde refrescante y divertida con total seguridad.",
            "why_title": "¿Qué hay en el parque acuático?",
            "why_items": [
                {"icon": "pool", "title": "Circuito de Obstáculos", "desc": "Puentes inflables, rampas resbalosas y escaladoras para competir y reír con amigos y familia."},
                {"icon": "water_slide", "title": "Toboganes al Mar", "desc": "Deslízate desde plataformas flotantes para darte un chapuzón en el océano pacífico."},
                {"icon": "health_and_safety", "title": "Seguridad Total", "desc": "Todos los usuarios ingresan equipados con chalecos salvavidas profesionales y bajo la supervisión de salvavidas."},
                {"icon": "access_time", "title": "45, 90 minutos o todo el día", "desc": "Elige cuánto tiempo quieres jugar. Los niños de 3 a 6 años tienen su propia zona, Yakukids."}
            ],
            "included": ["Entrada al circuito inflable flotante Yakupark", "Chaleco salvavidas de flotación obligatoria durante el juego", "Supervisión de salvavidas certificados en el agua"],
            "excluded": ["Traslados a la playa (el parque está ubicado frente al muelle de Paracas, de fácil acceso peatonal)"],
            "schedule_label": "* Abierto todos los días de 10:00 AM a 5:00 PM. Compra tus tickets por turnos vía WhatsApp.",
            "overrides": {"form_kids": "Niños (3 a 13 años)", "form_kids_note": "Yakukids: 3 a 6 años. Yakupark: desde 7, y hasta los 13 con un adulto."},
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta la entrada al Yakupark?", "a": "Yakupark, desde los 7 años: S/ 50 por 45 minutos, S/ 80 por 90 minutos o S/ 150 por el día completo. Yakukids, de 3 a 6 años: S/ 35 por 45 minutos o S/ 60 por 90 minutos. Todas las entradas incluyen el chaleco salvavidas y la supervisión de salvavidas certificados. Reserva tu turno por WhatsApp para asegurar tu cupo, especialmente en feriados y verano."},
                {"q": "¿Cuál es la edad mínima para entrar al Yakupark?", "a": "Al Yakupark se ingresa desde los 7 años, y de los 7 a los 13 años siempre en compañía de un adulto. Para los más pequeños, de 3 a 6 años, está Yakukids, también acompañados de un adulto."},
                {"q": "¿Es obligatorio saber nadar?", "a": "No es indispensable saber nadar perfectamente porque el uso de chaleco salvavidas de alta flotabilidad es obligatorio para todos. Además, hay salvavidas vigilando el circuito permanentemente."},
                {"q": "¿Se puede ingresar con cámaras o celulares?", "a": "No se recomienda ingresar con celulares u objetos de valor sueltos debido al riesgo de pérdida. Si usas cámaras deportivas (GoPro), deben ir sujetas con arnés de pecho o cabeza."},
                {"q": "¿Dónde queda el Yakupark y cómo llego?", "a": "El parque flota frente a la playa El Chaco, en plena bahía de Paracas, a pocos minutos a pie de cualquier hotel del pueblo. No necesitas traslado: llegas caminando por el malecón."}
            ]
        },
        "en": {
            "title": "Yakupark Paracas: Water Park Tickets & Prices | SolyMar",
            "desc": "Book tickets for Yakupark, the inflatable water park on Paracas Bay: slides into the sea, obstacles and trampolines, watched over by certified lifeguards.",
            "h1": "Yakupark Paracas: Inflatable Water Park",
            "keywords": "yakupark paracas, yakupark price, yakupark tickets, water park paracas, what to do with kids in paracas, family activities paracas",
            "subtitle": "Slides, obstacles and trampolines floating off El Chaco beach: a good pick if you are visiting Paracas with kids.",
            "intro": "<strong>Yakupark Paracas</strong> is an inflatable water park floating on Paracas Bay, a few minutes' walk from the hotels in town: a fun and refreshing challenge for kids and adults alike.",
            "intro_p2": "Test your balance crossing inflatable bridges, slip down slides directly into the sea, and bounce on floating trampolines.",
            "intro_p3": "With certified lifeguards on duty and mandatory life jackets, safety is always our priority while you splash and play.",
            "why_title": "What is inside the water park?",
            "why_items": [
                {"icon": "pool", "title": "Obstacle Courses", "desc": "Climb walls, balance beams, and slippery platforms to challenge your friends and family."},
                {"icon": "water_slide", "title": "Ocean Slides", "desc": "Slide down floating towers straight into the ocean waters of the bay."},
                {"icon": "health_and_safety", "title": "Certified Lifeguards", "desc": "A dedicated safety team monitors the area at all times. High-quality life vests are provided and mandatory."},
                {"icon": "access_time", "title": "45, 90 Minutes or All Day", "desc": "Choose how long you want to play. Children aged 3 to 6 have their own area, Yakukids."}
            ],
            "included": ["General entry pass to Yakupark inflatable circuit", "Mandatory life jacket for the duration of the activity", "Continuous supervision by certified ocean lifeguards"],
            "excluded": ["Transfers (the park is located on El Chaco beach, easily accessible on foot from any hotel in Paracas)"],
            "schedule_label": "* Open daily from 10:00 AM to 5:00 PM. Pre-book your time slot easily via WhatsApp.",
            "overrides": {"form_kids": "Children (3 to 13 years)", "form_kids_note": "Yakukids: ages 3 to 6. Yakupark: from 7, with an adult up to 13."},
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much are Yakupark tickets?", "a": "Yakupark, from age 7: S/ 50 for 45 minutes, S/ 80 for 90 minutes or S/ 150 for the full day. Yakukids, ages 3 to 6: S/ 35 for 45 minutes or S/ 60 for 90 minutes. Every ticket includes the life jacket and supervision by certified lifeguards. Book your slot via WhatsApp to secure your spot, especially on holidays and in summer."},
                {"q": "What is the minimum age for Yakupark?", "a": "Yakupark admits visitors from age 7, and children aged 7 to 13 must be accompanied by an adult. For younger children, aged 3 to 6, there is Yakukids, also accompanied by an adult."},
                {"q": "Do I need to know how to swim?", "a": "Not necessarily. All participants must wear high-buoyancy life vests, and lifeguards are stationed around the structures to assist anyone in the water."},
                {"q": "Can I bring my phone or GoPro?", "a": "We advise against carrying phones or loose valuables as they sink easily. Action cameras (like GoPros) are allowed only if securely mounted on a chest or head harness."},
                {"q": "Where is Yakupark and how do I get there?", "a": "The park floats right off El Chaco beach, in the middle of Paracas Bay, a few minutes' walk from any hotel in town. No transport needed: you arrive on foot along the boardwalk."}
            ]
        }
    },
    "trekking": {
        "filename": "trekking.html",
        "image": "img/trekking.jpg",
        "hero_gallery": [
            {
                "image": "img/trekking.jpg",
                "alt_es": "Trekking Sombras Doradas en Paracas - Vista panorámica al mar desde los acantilados",
                "alt_en": "Golden Shadows Trek in Paracas - Panoramic ocean view from the cliffs",
            },
            {
                "image": "img/trekking-2.jpg",
                "alt_es": "Grupo de senderistas recorriendo la cresta de acantilados dorados",
                "alt_en": "Group of hikers walking along the golden cliff crest",
            },
            {
                "image": "img/trekking-3.jpg",
                "alt_es": "Silueta al atardecer sosteniendo el sol sobre el mar de Paracas",
                "alt_en": "Sunset silhouette holding the sun above the Paracas ocean",
            },
            {
                "image": "img/trekking-4.jpg",
                "alt_es": "Acantilados y playas vírgenes de la Reserva Nacional de Paracas",
                "alt_en": "Cliffs and untouched shores of the Paracas National Reserve",
            },
            {
                "image": "img/trekking-5.jpg",
                "alt_es": "Salto de celebración frente a la puesta de sol en Paracas",
                "alt_en": "Celebration jump facing the golden sunset in Paracas",
            },
            {
                "image": "img/trekking-6.jpg",
                "alt_es": "Olas gigantes rompiendo al anochecer frente a los senderistas",
                "alt_en": "Giant ocean waves crashing at dusk before the hikers",
            },
        ],
        "price": "S/ 120",
        "price_val": "120",
        "price_cur": "PEN",
        "category": "desierto",
        "es": {
            "title": "Trekking en Paracas: caminata al atardecer | SolyMar",
            "desc": "Caminata guiada de 5 km por los acantilados de la Reserva Nacional de Paracas hasta la puesta de sol. Incluye transporte y fotos del recorrido.",
            "h1": "Trekking en Paracas: Sombras Doradas al atardecer",
            "keywords": "trekking paracas, golden shadows trek, senderismo reserva nacional paracas, caminata atardecer paracas, trekking sombras doradas, rutas de trekking ica, aventura paracas, hiking paracas",
            "subtitle": "Camina entre acantilados gigantescos y dunas doradas, presenciando una de las puestas de sol más mágicas del planeta.",
            "intro": "El <strong>Golden Shadows Trek</strong> (Caminata de las Sombras Doradas) es nuestra ruta de <strong>trekking en Paracas</strong>: un tour a pie por rincones poco visitados de la Reserva Nacional.",
            "intro_p2": "Recorreremos senderos al borde de impresionantes acantilados donde el desierto cae abruptamente hacia el mar de forma espectacular.",
            "intro_p3": "La ruta culmina al atardecer, cuando la luz solar tiñe los cerros de arena y acantilados de un color dorado intenso y místico. Si también quieres conocer la zona por tu cuenta, revisa el <a href='blog/circuito-reserva-nacional-paracas' class='link'>circuito de la Reserva Nacional de Paracas</a>.",
            "why_title": "¿Cómo es la caminata al atardecer?",
            "why_items": [
                {"icon": "directions_walk", "title": "Senderismo Moderado", "desc": "Caminata de aproximadamente 5 kilómetros apta para personas con condición física básica."},
                {"icon": "wb_twilight", "title": "Sombras Doradas", "desc": "Espectáculo visual al atardecer cuando las dunas costeras se iluminan de color oro."},
                {"icon": "explore", "title": "Acantilados Gigantes", "desc": "Miradores naturales hacia el mar abierto con formaciones de roca sedimentaria milenarias."},
                {"icon": "local_shipping", "title": "Transporte de Apoyo", "desc": "Vehículo de apoyo que acompaña al grupo para mayor seguridad y traslado de retorno."}
            ],
            "included": ["Transporte turístico ida y vuelta al punto de inicio", "Guía local certificado experto en senderismo", "Bastones de trekking (bajo solicitud)", "Fotos del recorrido tomadas por el guía"],
            "excluded": ["Boleto de entrada a la Reserva Nacional (S/ 11.00)"],
            "schedule_label": "* Salida diaria por la tarde a las 3:30 PM para coincidir con la puesta del sol. Duración: 3 horas aprox.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el trekking en Paracas (Golden Shadows Trek)?", "a": "La caminata cuesta S/ 120 por persona e incluye transporte ida y vuelta al punto de inicio, guía certificado, bastones bajo solicitud y las fotos del recorrido tomadas por el guía. Solo se paga aparte la entrada a la Reserva (S/ 11)."},
                {"q": "¿Es una ruta físicamente exigente?", "a": "Es una ruta de nivel moderado-bajo de unos 5 km. Hay algunas pendientes suaves de arena pero el ritmo es pausado e incluye descansos en los miradores."},
                {"q": "¿Qué calzado es adecuado?", "a": "Es indispensable usar zapatillas deportivas con buen agarre o botas de caminata. No está permitido realizar el recorrido con sandalias o zapatos de suela lisa."},
                {"q": "¿Pueden ir niños al trekking?", "a": "Se recomienda para niños mayores de 10 años acostumbrados a caminar, debido a la duración de la caminata de casi 2.5 horas."},
                {"q": "¿Por qué se hace por la tarde?", "a": "La ruta está diseñada para llegar al mirador final justo cuando el sol cae sobre el mar: la luz dorada tiñe los acantilados y las dunas, el fenómeno que da nombre al trek. Además, se evita el calor del mediodía."}
            ]
        },
        "en": {
            "title": "Paracas Sunset Hike: Golden Shadows Trek | SolyMar",
            "desc": "Guided 5 km sunset hike along the cliffs and dunes of the Paracas National Reserve. Round-trip transport and photos of the walk are included.",
            "h1": "Paracas Sunset Hike: Golden Shadows Trek",
            "keywords": "trekking paracas, golden shadows trek, hiking paracas reserve, sunset walk paracas, trekking peru coast, hiking tour paracas",
            "subtitle": "Hike between gigantic ocean cliffs and golden sand dunes, witnessing a magical sunset over the Pacific.",
            "intro": "The <strong>Golden Shadows Trek</strong> is our <strong>Paracas sunset hike</strong>: a guided walk through lesser-visited corners of the National Reserve.",
            "intro_p2": "We will walk along sandy trails bordering tall sea cliffs where the ocean waves meet the desert hills in dramatic fashion.",
            "intro_p3": "The hike is scheduled in the afternoon so we arrive at our final viewpoint as the setting sun colors the dunes and cliffs a brilliant gold. If you also want to explore the area on your own, see our <a href='blog/circuito-reserva-nacional-paracas' class='link'>Paracas National Reserve map</a>.",
            "why_title": "What is the sunset hike like?",
            "why_items": [
                {"icon": "directions_walk", "title": "Moderate Hiking", "desc": "A 5-kilometer (3-mile) hike suitable for active travelers with basic physical fitness."},
                {"icon": "wb_twilight", "title": "Golden Shadows", "desc": "Watch the sunlight play off the orange sand dunes, creating a glowing golden canvas."},
                {"icon": "explore", "title": "Massive Cliffs", "desc": "Hike to natural ledges overlooking the open Pacific Ocean waves crashing on the shore."},
                {"icon": "local_shipping", "title": "Safety Vehicle", "desc": "A support vehicle accompanies the group along the route for passenger security and return transfers."}
            ],
            "included": ["Round-trip tourist transport to the trail head", "Professional certified hiking guide", "Hike poles (available on request)", "Group photos taken by our guide"],
            "excluded": ["Paracas National Reserve entrance fee (S/ 11.00)"],
            "schedule_label": "* Daily departures in the afternoon at 3:30 PM. Duration: approx. 3 hours.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Golden Shadows Trek cost?", "a": "The hike costs S/ 120 per person and includes round-trip transport to the trailhead, a certified guide, trekking poles on request, and photos of the hike taken by your guide. Only the Reserve entrance fee (S/ 11) is extra."},
                {"q": "How hard is the Paracas hike?", "a": "The route is moderate-low difficulty, about 5 km. There are some gentle sandy climbs, but the pace is relaxed with plenty of stops at the viewpoints."},
                {"q": "What shoes should I wear?", "a": "Closed athletic shoes or hiking boots are mandatory. Flip-flops or flat-soled city shoes are not permitted for safety reasons."},
                {"q": "Can children join the trek?", "a": "We recommend this tour for children aged 10 and older who enjoy walking, given the 2.5-hour duration of the trail."},
                {"q": "Why is the trek in the afternoon?", "a": "The route is designed to reach the final viewpoint just as the sun sets over the ocean: the golden light paints the cliffs and dunes, the phenomenon that gives the trek its name. It also avoids the midday heat."}
            ]
        }
    },
    # Servicios del desierto (tarifas públicas 2027 del operador). Privado y trekking: se cobra un mínimo de 4 pasajeros.
    "desierto-california-sandboard": {
        "filename": "desierto-california-sandboard.html",
        "image": "img/desierto-california-tablas.webp",
        "hero_gallery": [
            {"image": "img/desierto-california-tablas.webp", "alt_es": "Viajeros suben una duna del Desierto California con sus tablas de sandboard", "alt_en": "Travelers climbing a dune in the California Desert with their sandboards"},
            {"image": "img/desierto-california-atardecer.webp", "alt_es": "Pareja con tablas de sandboard al atardecer en las dunas", "alt_en": "Couple with sandboards at sunset on the dunes"},
            {"image": "img/desierto-california-dunas.webp", "alt_es": "Dunas onduladas del Desierto California, entre Pisco y Paracas", "alt_en": "Rippled dunes of the California Desert, between Pisco and Paracas"},
        ],
        "price": "S/ 79",
        "price_val": "79",
        "price_cur": "PEN",
        "price_options": [
            {"label_es": "Desde la base, compartido", "label_en": "From the base, shared", "price_val": "79", "min_group": 4},
            {"label_es": "Desde Paracas, compartido", "label_en": "From Paracas, shared", "price_val": "89", "min_group": 4},
            {"label_es": "Desde la base, privado", "label_en": "From the base, private", "price_val": "99", "min_charge_pax": 4},
            {"label_es": "Desde Paracas, privado", "label_en": "From Paracas, private", "price_val": "109", "min_charge_pax": 4}
        ],
        "category": "desierto",
        "es": {
            "title": "Sandboard en Paracas: Desierto California | SolyMar",
            "desc": "Paseo 4x4 por las dunas del Desierto California y sandboard con guía, a 20 minutos de Paracas. Compartido desde S/ 79 o privado, con o sin traslado.",
            "h1": "Sandboard y dunas en el Desierto California",
            "keywords": "sandboard paracas, desierto california paracas, paseo 4x4 dunas paracas, sandboarding pisco, tour desierto paracas",
            "subtitle": "Cruza las dunas en un 4x4 y baja en tabla a tu ritmo, a solo 20 minutos de Paracas.",
            "intro": "El <strong>Desierto California</strong> está entre Pisco y Paracas, así que puedes hacer <strong>sandboard cerca de Paracas</strong> sin viajar hasta Huacachina. Un conductor con experiencia te lleva en 4x4 por las crestas hasta los mejores miradores.",
            "intro_p2": "En las pendientes te dan la tabla ya encerada y las indicaciones antes de cada bajada. Puedes bajar de pie o sentado: no hace falta experiencia.",
            "intro_p3": "Elige salir desde Paracas, con traslado de ida y vuelta, o llegar por tu cuenta a la base. Si quieres sumar agua al recorrido, mira la <a href='oasis-costa-rica-paracas' class='link'>visita al Oasis Costa Rica</a>.",
            "why_title": "¿Cómo es la experiencia en el desierto?",
            "why_items": [
                {"icon": "landscape", "title": "Dunas en 4x4", "desc": "Subidas y bajadas por las crestas con un conductor local que conoce el terreno."},
                {"icon": "snowboarding", "title": "Sandboard con ayuda", "desc": "Tablas enceradas e instrucciones antes de cada descenso, también para principiantes."},
                {"icon": "photo_camera", "title": "Paradas para fotos", "desc": "Miradores donde solo se ve arena y cielo, con tiempo para tus fotos."},
                {"icon": "groups", "title": "Compartido o privado", "desc": "Únete a otros viajeros o reserva la salida solo para tu grupo."}
            ],
            "included": ["Paseo en 4x4 por las dunas del Desierto California", "Sandboard recreativo con asistencia", "Tabla encerada", "Paradas en miradores para fotos", "Conductor local con experiencia"],
            "excluded": ["Traslado desde Paracas en las opciones con salida desde la base", "Alimentos y bebidas"],
            "schedule_label": "* Salidas a las 9:00 AM, 1:00 PM y 4:00 PM. Duración: 1 hora aprox. desde la base o 2 horas desde Paracas con traslado. El compartido sale con un mínimo de 4 pasajeros en total.",
            "per_person_no_fees_label": "Por persona, compartido desde la base (mínimo 4 pasajeros por salida) · Desde Paracas con traslado: S/ 89",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta hacer sandboard cerca de Paracas?", "a": "En servicio compartido cuesta S/ 79 por persona desde la base o S/ 89 desde Paracas con traslado de ida y vuelta. En privado son S/ 99 desde la base o S/ 109 desde Paracas, con un cobro mínimo de 4 pasajeros."},
                {"q": "¿Dónde queda la base y cómo llego?", "a": "Está en la Antigua Panamericana Sur Km 234, a unos 20 minutos en auto de Paracas. Si no tienes movilidad, elige una opción con traslado desde Paracas."},
                {"q": "¿Necesito experiencia en sandboard?", "a": "No. Recibes indicaciones antes de cada bajada y puedes bajar de pie o sentado, según te sientas cómodo."},
                {"q": "¿Qué horario conviene para ver el atardecer?", "a": "La salida de las 4:00 PM es la más cercana a la puesta de sol y la de menos calor. La hora exacta del atardecer cambia según el mes."},
                {"q": "¿Puedo ir solo o en pareja?", "a": "Sí. En el compartido pagas solo tu lugar, pero la salida se confirma cuando hay al menos 4 pasajeros entre todos los viajeros. En el privado se cobra el equivalente a 4 pasajeros aunque sean menos."}
            ],
            "overrides": {"sidebar_guarantee_badge": "Mínimo 4 pasajeros", "meeting_hotel_text": "<strong>Con traslado:</strong> si eliges salir desde Paracas, te recogemos en tu hotel u hostal de Paracas / El Chaco y te traemos de vuelta. <strong>Desde la base:</strong> llegas por tu cuenta a la Antigua Panamericana Sur Km 234, a unos 20 minutos."}
        },
        "en": {
            "title": "Sandboarding near Paracas: California Desert | SolyMar",
            "desc": "4x4 dune ride and guided sandboarding in the California Desert, 20 minutes from Paracas. Shared from S/ 79 or private, with or without transfer.",
            "h1": "Sandboarding and Dunes in the California Desert",
            "keywords": "sandboarding paracas, california desert peru, dune buggy paracas, sandboarding pisco, paracas desert tour",
            "subtitle": "Cross the dunes in a 4x4 and board down at your own pace, just 20 minutes from Paracas.",
            "intro": "The <strong>California Desert</strong> lies between Pisco and Paracas, so you can go <strong>sandboarding near Paracas</strong> without traveling to Huacachina. An experienced driver takes you along the crests in a 4x4 to the best viewpoints.",
            "intro_p2": "At each slope you get a freshly waxed board and instructions before you go down. Ride it standing or sitting: no experience needed.",
            "intro_p3": "Leave from Paracas with round-trip transfer, or make your own way to the base. To add some water to the day, see the <a href='oasis-costa-rica-paracas' class='link'>Costa Rica Oasis visit</a>.",
            "why_title": "What is the desert experience like?",
            "why_items": [
                {"icon": "landscape", "title": "4x4 Dune Ride", "desc": "Up and down the crests with a local driver who knows the terrain."},
                {"icon": "snowboarding", "title": "Assisted Sandboarding", "desc": "Waxed boards and instructions before every descent, beginners included."},
                {"icon": "photo_camera", "title": "Photo Stops", "desc": "Viewpoints with nothing but sand and sky, and time to take your pictures."},
                {"icon": "groups", "title": "Shared or Private", "desc": "Join other travelers or book the departure just for your group."}
            ],
            "included": ["4x4 ride across the California Desert dunes", "Assisted recreational sandboarding", "Waxed board", "Viewpoint stops for photos", "Experienced local driver"],
            "excluded": ["Transfer from Paracas on the options that start at the base", "Food and drinks"],
            "schedule_label": "* Departures at 9:00 AM, 1:00 PM and 4:00 PM. Duration: about 1 hour from the base or 2 hours from Paracas with transfer. Shared departures need at least 4 passengers in total.",
            "per_person_no_fees_label": "Per person, shared from the base (4-passenger minimum per departure) · From Paracas with transfer: S/ 89",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does sandboarding near Paracas cost?", "a": "The shared tour costs S/ 79 per person from the base or S/ 89 from Paracas with round-trip transfer. The private tour is S/ 99 from the base or S/ 109 from Paracas, with a 4-passenger minimum charge."},
                {"q": "Where is the base and how do I get there?", "a": "It is at Km 234 of the old Panamericana Sur highway, about 20 minutes by car from Paracas. If you have no transport, choose an option with transfer from Paracas."},
                {"q": "Do I need sandboarding experience?", "a": "No. You get instructions before every descent and can ride standing or sitting, whichever feels comfortable."},
                {"q": "Which departure is best for sunset?", "a": "The 4:00 PM departure is the closest to sunset and the coolest. The exact sunset time changes through the year."},
                {"q": "Can I come alone or as a couple?", "a": "Yes. On the shared tour you pay only for your own place, but the departure is confirmed once there are at least 4 passengers in total. The private tour is charged as 4 passengers even if you are fewer."}
            ],
            "overrides": {"sidebar_guarantee_badge": "4-passenger minimum", "meeting_hotel_text": "<strong>With transfer:</strong> if you leave from Paracas, we pick you up at your hotel or hostel in Paracas / El Chaco and bring you back. <strong>From the base:</strong> make your own way to Km 234 of the old Panamericana Sur highway, about 20 minutes away."}
        }
    },
    "oasis-costa-rica-paracas": {
        "filename": "oasis-costa-rica-paracas.html",
        "image": "img/oasis-costa-rica-laguna.webp",
        "hero_gallery": [
            {"image": "img/oasis-costa-rica-laguna.webp", "alt_es": "Bañistas en la laguna del Oasis Costa Rica, rodeada de dunas", "alt_en": "Swimmers in the Costa Rica Oasis lagoon, surrounded by dunes"},
            {"image": "img/oasis-costa-rica-totoras.webp", "alt_es": "Laguna del oasis entre totoras y dunas", "alt_en": "The oasis lagoon between reeds and dunes"},
            {"image": "img/oasis-costa-rica-paddle.webp", "alt_es": "Paddle board en la laguna del oasis", "alt_en": "Paddle boarding on the oasis lagoon"},
        ],
        "price": "S/ 109",
        "price_val": "109",
        "price_cur": "PEN",
        "price_options": [
            {"label_es": "Desde la base, compartido", "label_en": "From the base, shared", "price_val": "109", "min_group": 4},
            {"label_es": "Desde Paracas, compartido", "label_en": "From Paracas, shared", "price_val": "119", "min_group": 4},
            {"label_es": "Desde la base, privado", "label_en": "From the base, private", "price_val": "139", "min_charge_pax": 4},
            {"label_es": "Desde Paracas, privado", "label_en": "From Paracas, private", "price_val": "149", "min_charge_pax": 4}
        ],
        "category": "desierto",
        "es": {
            "title": "Oasis Costa Rica en Paracas: kayak y dunas | SolyMar",
            "desc": "Cruza las dunas hasta el Oasis Costa Rica, cerca de Paracas: kayak, paddle, bote a remo, baño en la laguna y sandboard. Desde S/ 109 por persona.",
            "h1": "Oasis Costa Rica: laguna, kayak y dunas en Paracas",
            "keywords": "oasis paracas, oasis costa rica pisco, laguna desierto paracas, kayak oasis paracas, paddle oasis pisco",
            "subtitle": "Una laguna escondida entre dunas para remar, nadar y hacer sandboard el mismo día.",
            "intro": "El <strong>Oasis Costa Rica</strong> es una laguna natural dentro del Desierto California, rodeada de totoras y arena. Se llega cruzando las dunas en 4x4, desde Paracas o desde la base.",
            "intro_p2": "Ya en la laguna tienes tiempo para el <strong>kayak, el paddle board, el bote a remo</strong> y para nadar, con chaleco salvavidas incluido.",
            "intro_p3": "El recorrido también incluye sandboard recreativo en las dunas. Si prefieres llegar al oasis caminando, mira el <a href='trekking-oasis-paracas' class='link'>trekking al oasis</a>.",
            "why_title": "¿Qué se hace en el oasis?",
            "why_items": [
                {"icon": "kayaking", "title": "Kayak y bote a remo", "desc": "Aguas tranquilas entre totoras, cómodas si es tu primera vez remando."},
                {"icon": "surfing", "title": "Paddle board", "desc": "Recorre la laguna de pie sobre la tabla, con las dunas de fondo."},
                {"icon": "pool", "title": "Baño en la laguna", "desc": "Tiempo libre para nadar y descansar en la orilla de arena."},
                {"icon": "snowboarding", "title": "Dunas y sandboard", "desc": "Paseo por las dunas y bajadas en tabla en el mismo recorrido."}
            ],
            "included": ["Paseo por las dunas hasta el Oasis Costa Rica", "Kayak, paddle board y bote a remo", "Baño en la laguna", "Sandboard recreativo", "Chalecos salvavidas"],
            "excluded": ["Traslado desde Paracas en las opciones con salida desde la base", "Alimentos y bebidas"],
            "schedule_label": "* Salidas a las 9:00 AM, 12:00 PM y 3:00 PM. Duración: 2 horas aprox. desde la base o 3 horas desde Paracas con traslado. El compartido sale con un mínimo de 4 pasajeros en total.",
            "per_person_no_fees_label": "Por persona, compartido desde la base (mínimo 4 pasajeros por salida) · Desde Paracas con traslado: S/ 119",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta visitar el Oasis Costa Rica?", "a": "En servicio compartido cuesta S/ 109 por persona desde la base o S/ 119 desde Paracas con traslado de ida y vuelta. En privado son S/ 139 desde la base o S/ 149 desde Paracas, con un cobro mínimo de 4 pasajeros."},
                {"q": "¿Hay un mínimo de pasajeros?", "a": "Sí, 4. En el compartido pagas solo tu lugar y la salida se confirma cuando hay al menos 4 pasajeros entre todos los viajeros. En el privado se cobra el equivalente a 4 aunque sean menos."},
                {"q": "¿El kayak y el paddle se pagan aparte?", "a": "No. El kayak, el paddle board, el bote a remo y los chalecos salvavidas están incluidos en la tarifa."},
                {"q": "¿Tengo que saber nadar o remar?", "a": "No necesitas experiencia remando. Usa siempre el chaleco salvavidas en el agua y avísanos al reservar si alguien del grupo no sabe nadar."},
                {"q": "¿Qué llevo para el oasis?", "a": "Ropa de baño, toalla, sandalias, una muda seca, bloqueador y agua. Para las dunas conviene llevar también calzado cerrado."},
                {"q": "¿Es lo mismo que la Huacachina?", "a": "No. La Huacachina está en Ica, a más de una hora de Paracas. El Oasis Costa Rica está en el desierto entre Pisco y Paracas y aquí sí se entra al agua."}
            ],
            "overrides": {"sidebar_guarantee_badge": "Mínimo 4 pasajeros", "meeting_hotel_text": "<strong>Con traslado:</strong> si eliges salir desde Paracas, te recogemos en tu hotel u hostal de Paracas / El Chaco y te traemos de vuelta. <strong>Desde la base:</strong> llegas por tu cuenta a la Antigua Panamericana Sur Km 234, a unos 20 minutos."}
        },
        "en": {
            "title": "Costa Rica Oasis, Paracas: Kayak and Dunes | SolyMar",
            "desc": "Cross the dunes to the Costa Rica Oasis near Paracas: kayaking, paddle boarding, rowing, swimming and sandboarding. From S/ 109 per person.",
            "h1": "Costa Rica Oasis: Lagoon, Kayak and Dunes in Paracas",
            "keywords": "paracas oasis, costa rica oasis pisco, desert lagoon paracas, kayak oasis peru, paddle boarding oasis paracas",
            "subtitle": "A lagoon hidden among the dunes where you can paddle, swim and sandboard on the same outing.",
            "intro": "The <strong>Costa Rica Oasis</strong> is a natural lagoon inside the California Desert, ringed by reeds and sand. You reach it by crossing the dunes in a 4x4, from Paracas or from the base.",
            "intro_p2": "Once there you have time for <strong>kayaking, paddle boarding, rowing</strong> and swimming, with life jackets included.",
            "intro_p3": "The outing also includes recreational sandboarding on the dunes. If you would rather reach the oasis on foot, see the <a href='trekking-oasis-paracas' class='link'>oasis trek</a>.",
            "why_title": "What can you do at the oasis?",
            "why_items": [
                {"icon": "kayaking", "title": "Kayak and Rowboat", "desc": "Calm water between the reeds, comfortable for first-time paddlers."},
                {"icon": "surfing", "title": "Paddle Boarding", "desc": "Glide across the lagoon standing up, with the dunes behind you."},
                {"icon": "pool", "title": "Swimming", "desc": "Free time to swim and relax on the sandy shore."},
                {"icon": "snowboarding", "title": "Dunes and Sandboarding", "desc": "A dune ride and board descents on the same outing."}
            ],
            "included": ["Dune ride to the Costa Rica Oasis", "Kayak, paddle board and rowboat", "Swimming in the lagoon", "Recreational sandboarding", "Life jackets"],
            "excluded": ["Transfer from Paracas on the options that start at the base", "Food and drinks"],
            "schedule_label": "* Departures at 9:00 AM, 12:00 PM and 3:00 PM. Duration: about 2 hours from the base or 3 hours from Paracas with transfer. Shared departures need at least 4 passengers in total.",
            "per_person_no_fees_label": "Per person, shared from the base (4-passenger minimum per departure) · From Paracas with transfer: S/ 119",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Costa Rica Oasis cost?", "a": "The shared tour costs S/ 109 per person from the base or S/ 119 from Paracas with round-trip transfer. The private tour is S/ 139 from the base or S/ 149 from Paracas, with a 4-passenger minimum charge."},
                {"q": "Is there a minimum number of passengers?", "a": "Yes, 4. On the shared tour you pay only for your own place and the departure is confirmed once there are at least 4 passengers in total. The private tour is charged as 4 even if you are fewer."},
                {"q": "Are kayaking and paddle boarding extra?", "a": "No. Kayak, paddle board, rowboat and life jackets are all included in the price."},
                {"q": "Do I need to know how to swim or paddle?", "a": "You need no paddling experience. Always wear the life jacket on the water, and tell us when booking if anyone in your group cannot swim."},
                {"q": "What should I bring to the oasis?", "a": "Swimwear, a towel, sandals, dry clothes, sunscreen and water. Closed shoes are also useful on the dunes."},
                {"q": "Is it the same as Huacachina?", "a": "No. Huacachina is in Ica, more than an hour from Paracas. The Costa Rica Oasis is in the desert between Pisco and Paracas, and here you do get in the water."}
            ],
            "overrides": {"sidebar_guarantee_badge": "4-passenger minimum", "meeting_hotel_text": "<strong>With transfer:</strong> if you leave from Paracas, we pick you up at your hotel or hostel in Paracas / El Chaco and bring you back. <strong>From the base:</strong> make your own way to Km 234 of the old Panamericana Sur highway, about 20 minutes away."}
        }
    },
    "oasis-moron": {
        "filename": "oasis-moron.html",
        "image": "img/oasis-moron-valle.webp",
        "hero_gallery": [
            {"image": "img/oasis-moron-valle.webp", "alt_es": "Caminante en la cresta de una duna frente al Oasis Morón y el valle de Pisco", "alt_en": "Walker on a dune crest facing the Moron Oasis and the Pisco valley"},
            {"image": "img/oasis-moron-duna.webp", "alt_es": "Laguna del Oasis Morón vista desde lo alto de una duna", "alt_en": "The Moron Oasis lagoon seen from the top of a dune"},
            {"image": "img/oasis-moron-orilla.webp", "alt_es": "Orilla del Oasis Morón con kayaks y bañistas", "alt_en": "Shore of the Moron Oasis with kayaks and swimmers"},
            {"image": "img/oasis-moron-kayak.webp", "alt_es": "Kayaks en el Oasis Morón entre totoras", "alt_en": "Kayaks on the Moron Oasis between the reeds"},
        ],
        "price": "S/ 250",
        "price_val": "250",
        "price_cur": "PEN",
        "price_options": [
            {"label_es": "Desde Paracas, con traslado", "label_en": "From Paracas, with transfer", "price_val": "250"},
            {"label_es": "Desde la base (Km 234)", "label_en": "From the base (Km 234)", "price_val": "250"}
        ],
        "group_price": {"max": 3, "price": 700},
        "category": "desierto",
        "es": {
            "title": "Oasis Morón desde Paracas: valle y dunas | SolyMar",
            "desc": "Tour vivencial al Oasis Morón desde Paracas: valle de Pisco, laguna entre dunas, sandboard y atardecer. S/ 250 por persona o S/ 700 de 1 a 3 viajeros.",
            "h1": "Oasis Morón y valle de Pisco: tour vivencial",
            "keywords": "oasis moron, oasis moron pisco, laguna moron, como llegar a laguna moron, tour laguna moron paracas",
            "subtitle": "Chacras, casas tradicionales y una laguna entre dunas, con el atardecer al volver.",
            "intro": "El <strong>Oasis Morón</strong>, conocido también como laguna Morón, aparece de golpe al llegar a lo alto de una duna. Este tour lo une con la vida del <strong>valle de Pisco</strong>: su agricultura, sus casas tradicionales, su historia y su fauna.",
            "intro_p2": "Desde el mirador se baja a la playa de la laguna, con tiempo para bañarte. Las actividades náuticas se contratan y pagan ahí mismo.",
            "intro_p3": "De regreso hay sandboard recreativo y el atardecer en el Desierto California. Para un plan más corto y con kayak incluido, mira el <a href='oasis-costa-rica-paracas' class='link'>Oasis Costa Rica</a>.",
            "why_title": "¿Qué verás en el recorrido?",
            "why_items": [
                {"icon": "agriculture", "title": "Valle de Pisco", "desc": "Cultivos, casas tradicionales e historia local antes de entrar a las dunas."},
                {"icon": "landscape", "title": "Mirador del oasis", "desc": "La laguna completa vista desde lo alto de una duna."},
                {"icon": "pool", "title": "Playa y baño", "desc": "Bajada a la orilla con tiempo para nadar en la laguna."},
                {"icon": "wb_twilight", "title": "Sandboard y atardecer", "desc": "Bajadas en tabla al volver y puesta de sol en el Desierto California."}
            ],
            "included": ["Recorrido por el valle de Pisco y el Oasis Morón", "Sandboard recreativo", "Botella de agua de 500 ml", "Snack de fruta fresca", "Traslado de ida y vuelta si sales desde Paracas"],
            "excluded": ["Guía profesional (opcional, consultar al reservar)", "Tabla profesional (opcional, consultar al reservar)", "Actividades náuticas en el oasis"],
            "schedule_label": "* Salida por la tarde, con hora confirmada según la puesta de sol. Duración: 4 horas aprox. desde Paracas o 3.5 horas desde la base.",
            "price_sub_label": "Por persona, desde 4 viajeros",
            "per_person_no_fees_label": "Por persona desde 4 viajeros · De 1 a 3: S/ 700 por grupo",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el tour al Oasis Morón?", "a": "De 1 a 3 viajeros cuesta S/ 700 por todo el grupo. Desde 4 viajeros cuesta S/ 250 por persona. El precio es el mismo si sales desde Paracas o desde la base."},
                {"q": "¿Cómo llego al Oasis Morón desde Paracas?", "a": "La forma más simple es el tour con traslado de ida y vuelta desde Paracas, de unas 4 horas en total. También puedes llegar por tu cuenta a la base, en la Antigua Panamericana Sur Km 234."},
                {"q": "¿Se puede nadar en la laguna Morón?", "a": "Sí, el recorrido deja tiempo para bañarte en la playa del oasis. Lleva ropa de baño, toalla y una muda seca."},
                {"q": "¿El kayak está incluido?", "a": "No. Las actividades náuticas del Oasis Morón se contratan y pagan en el lugar. Si quieres kayak y paddle incluidos, elige el Oasis Costa Rica."},
                {"q": "¿El tour incluye guía?", "a": "El recorrido va con el equipo local que conduce. El guía profesional es opcional y se cotiza al reservar."}
            ],
            "overrides": {
                "trust_badge_guide": "Equipo local",
                "sidebar_guarantee_badge": "Con reserva previa", "meeting_hotel_text": "<strong>Con traslado:</strong> si eliges salir desde Paracas, te recogemos en tu hotel u hostal de Paracas / El Chaco y te traemos de vuelta. <strong>Desde la base:</strong> llegas por tu cuenta a la Antigua Panamericana Sur Km 234, a unos 20 minutos."
            }
        },
        "en": {
            "title": "Moron Oasis from Paracas: Valley and Dunes | SolyMar",
            "desc": "Visit the Moron Oasis from Paracas: Pisco valley, a lagoon among dunes, sandboarding and sunset. S/ 250 per person or S/ 700 for 1 to 3 travelers.",
            "h1": "Moron Oasis and Pisco Valley Tour",
            "keywords": "moron oasis, laguna moron peru, moron lagoon pisco, how to get to laguna moron, paracas oasis tour",
            "subtitle": "Farmland, traditional homes and a lagoon among the dunes, with sunset on the way back.",
            "intro": "The <strong>Moron Oasis</strong>, also known as Laguna Moron, appears all at once when you reach the top of a dune. This tour pairs it with life in the <strong>Pisco valley</strong>: its farming, traditional homes, history and wildlife.",
            "intro_p2": "From the viewpoint you walk down to the lagoon beach, with time for a swim. Water activities are booked and paid for on site.",
            "intro_p3": "On the way back there is recreational sandboarding and sunset over the California Desert. For a shorter plan with kayaking included, see the <a href='oasis-costa-rica-paracas' class='link'>Costa Rica Oasis</a>.",
            "why_title": "What will you see on the way?",
            "why_items": [
                {"icon": "agriculture", "title": "Pisco Valley", "desc": "Crops, traditional homes and local history before you enter the dunes."},
                {"icon": "landscape", "title": "Oasis Viewpoint", "desc": "The whole lagoon seen from the top of a dune."},
                {"icon": "pool", "title": "Beach and Swim", "desc": "A walk down to the shore with time to swim in the lagoon."},
                {"icon": "wb_twilight", "title": "Sandboarding and Sunset", "desc": "Board descents on the way back and sunset over the California Desert."}
            ],
            "included": ["Tour of the Pisco valley and the Moron Oasis", "Recreational sandboarding", "500 ml bottle of water", "Fresh fruit snack", "Round-trip transfer if you leave from Paracas"],
            "excluded": ["Professional guide (optional, ask when booking)", "Professional board (optional, ask when booking)", "Water activities at the oasis"],
            "schedule_label": "* Afternoon departure, with the time confirmed according to sunset. Duration: about 4 hours from Paracas or 3.5 hours from the base.",
            "price_sub_label": "Per person, from 4 travelers",
            "per_person_no_fees_label": "Per person from 4 travelers · 1 to 3: S/ 700 per group",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the Moron Oasis tour cost?", "a": "For 1 to 3 travelers it costs S/ 700 for the whole group. From 4 travelers it costs S/ 250 per person. The price is the same from Paracas or from the base."},
                {"q": "How do I get to the Moron Oasis from Paracas?", "a": "The simplest way is the tour with round-trip transfer from Paracas, about 4 hours in total. You can also make your own way to the base, at Km 234 of the old Panamericana Sur highway."},
                {"q": "Can you swim in Laguna Moron?", "a": "Yes, the tour leaves time for a swim at the oasis beach. Bring swimwear, a towel and dry clothes."},
                {"q": "Is kayaking included?", "a": "No. Water activities at the Moron Oasis are booked and paid for on site. If you want kayaking and paddle boarding included, choose the Costa Rica Oasis."},
                {"q": "Does the tour include a guide?", "a": "You travel with the local team that drives. A professional guide is optional and quoted when you book."}
            ],
            "overrides": {
                "trust_badge_guide": "Local team",
                "sidebar_guarantee_badge": "Advance booking", "meeting_hotel_text": "<strong>With transfer:</strong> if you leave from Paracas, we pick you up at your hotel or hostel in Paracas / El Chaco and bring you back. <strong>From the base:</strong> make your own way to Km 234 of the old Panamericana Sur highway, about 20 minutes away."
            }
        }
    },
    "trekking-oasis-paracas": {
        "filename": "trekking-oasis-paracas.html",
        "image": "img/trekking-oasis-caminantes.webp",
        "hero_gallery": [
            {"image": "img/trekking-oasis-caminantes.webp", "alt_es": "Grupo caminando por las dunas del Desierto California", "alt_en": "Group walking across the dunes of the California Desert"},
            {"image": "img/trekking-oasis-cresta.webp", "alt_es": "Viajero fotografía el oasis desde la cresta de una duna", "alt_en": "Traveler photographing the oasis from a dune crest"},
        ],
        "price": "S/ 169",
        "price_val": "169",
        "price_cur": "PEN",
        "min_charge_pax": 4,
        "category": "desierto",
        "es": {
            "title": "Trekking al oasis en Paracas: dunas a pie | SolyMar",
            "desc": "Trekking guiado por las dunas hasta un oasis cerca de Paracas, con sandboard y atardecer. S/ 169 por persona con traslado, mínimo 4 pasajeros.",
            "h1": "Trekking por las dunas hasta el oasis",
            "keywords": "trekking desierto paracas, caminata dunas paracas, trekking oasis pisco, senderismo desierto ica",
            "subtitle": "Cruza a pie las crestas del Desierto California y llega a una laguna escondida.",
            "intro": "Este <strong>trekking por el desierto de Paracas</strong> cambia los acantilados por la arena: caminas con guía por las crestas de las dunas hasta llegar al <strong>oasis</strong>.",
            "intro_p2": "Es una salida tranquila, para grupos pequeños que buscan silencio, viento y paisajes abiertos. En el camino hay paradas para fotos y bajadas de sandboard.",
            "intro_p3": "La salida de la tarde termina con la puesta de sol y un detalle sorpresa. Si prefieres caminar frente al mar, mira el <a href='trekking' class='link'>trekking Sombras Doradas</a> en la Reserva Nacional.",
            "why_title": "¿Cómo es la caminata al oasis?",
            "why_items": [
                {"icon": "hiking", "title": "Crestas de arena", "desc": "Caminata guiada con subidas de duna, para quienes disfrutan del esfuerzo."},
                {"icon": "water", "title": "Llegada al oasis", "desc": "La laguna y sus totoras aparecen entre las dunas después de caminar."},
                {"icon": "snowboarding", "title": "Sandboard", "desc": "Bajadas recreativas con ayuda durante el recorrido."},
                {"icon": "wb_twilight", "title": "Atardecer", "desc": "La salida de la tarde llega a la puesta de sol en las dunas."}
            ],
            "included": ["Traslado de ida y vuelta desde Paracas", "Guía durante la caminata", "Visita al oasis", "Sandboard recreativo con asistencia", "Paradas para fotos y videos", "Detalle sorpresa al final"],
            "excluded": ["Alimentos y bebidas"],
            "schedule_label": "* Salidas a las 8:30 AM y a las 2:30 PM (con atardecer). Duración: 4 horas aprox. en total, con el traslado desde Paracas.",
            "overrides": {"sidebar_guarantee_badge": "Mínimo 4 pasajeros"},
            "price_sub_label": "Por persona, mínimo 4 pasajeros",
            "per_person_no_fees_label": "Por persona · Se cobra un mínimo de 4 pasajeros",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el trekking al oasis?", "a": "Cuesta S/ 169 por persona con traslado desde Paracas, guía y sandboard. Se cobra un mínimo de 4 pasajeros: si son menos, el grupo paga el equivalente a 4 (S/ 676)."},
                {"q": "¿Es una caminata difícil?", "a": "Es moderada: subir dunas cansa más que caminar en terreno firme. Conviene tener un estado físico básico y avisarnos si alguien tiene una lesión o condición médica."},
                {"q": "¿Qué salida elijo?", "a": "La de las 2:30 PM termina con el atardecer. La de las 8:30 AM es más fresca al empezar."},
                {"q": "¿Qué ropa y calzado llevo?", "a": "Zapatillas cerradas, ropa ligera, gorro, bloqueador, una casaca para la tarde y al menos un litro de agua por persona."},
                {"q": "¿En qué se diferencia del trekking Sombras Doradas?", "a": "Sombras Doradas recorre acantilados junto al mar en la Reserva Nacional de Paracas. Este va por las dunas del Desierto California y llega a un oasis."}
            ]
        },
        "en": {
            "title": "Paracas Desert Trek to an Oasis on Foot | SolyMar",
            "desc": "Guided trek across the dunes to an oasis near Paracas, with sandboarding and sunset. S/ 169 per person with transfer, 4-passenger minimum.",
            "h1": "Desert Trek across the Dunes to the Oasis",
            "keywords": "paracas desert trek, dune hike paracas, oasis trek pisco, desert hiking peru",
            "subtitle": "Walk the crests of the California Desert and arrive at a hidden lagoon.",
            "intro": "This <strong>Paracas desert trek</strong> swaps the sea cliffs for sand: you walk with a guide along the dune crests until you reach the <strong>oasis</strong>.",
            "intro_p2": "It is a quiet outing for small groups who want silence, wind and open views. There are photo stops and sandboard descents along the way.",
            "intro_p3": "The afternoon departure ends with sunset and a small surprise. If you would rather walk by the ocean, see the <a href='trekking' class='link'>Golden Shadows Trek</a> in the National Reserve.",
            "why_title": "What is the oasis trek like?",
            "why_items": [
                {"icon": "hiking", "title": "Sand Crests", "desc": "A guided walk with dune climbs, for people who enjoy the effort."},
                {"icon": "water", "title": "Reaching the Oasis", "desc": "The lagoon and its reeds appear between the dunes after the walk."},
                {"icon": "snowboarding", "title": "Sandboarding", "desc": "Assisted recreational descents along the route."},
                {"icon": "wb_twilight", "title": "Sunset", "desc": "The afternoon departure reaches sunset on the dunes."}
            ],
            "included": ["Round-trip transfer from Paracas", "Guide throughout the walk", "Visit to the oasis", "Assisted recreational sandboarding", "Photo and video stops", "A small surprise at the end"],
            "excluded": ["Food and drinks"],
            "schedule_label": "* Departures at 8:30 AM and 2:30 PM (with sunset). Duration: about 4 hours in total, including the transfer from Paracas.",
            "overrides": {"sidebar_guarantee_badge": "4-passenger minimum"},
            "price_sub_label": "Per person, 4-passenger minimum",
            "per_person_no_fees_label": "Per person · 4-passenger minimum charged",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the oasis trek cost?", "a": "It costs S/ 169 per person with transfer from Paracas, guide and sandboarding. A 4-passenger minimum is charged: smaller groups pay the equivalent of 4 (S/ 676)."},
                {"q": "Is it a hard walk?", "a": "It is moderate: climbing dunes is more tiring than walking on firm ground. Basic fitness helps, and please tell us if anyone has an injury or medical condition."},
                {"q": "Which departure should I choose?", "a": "The 2:30 PM departure ends with sunset. The 8:30 AM one is cooler at the start."},
                {"q": "What should I wear?", "a": "Closed shoes, light clothing, a hat, sunscreen, a jacket for the late afternoon and at least one liter of water per person."},
                {"q": "How is it different from the Golden Shadows Trek?", "a": "Golden Shadows follows sea cliffs in the Paracas National Reserve. This trek crosses the dunes of the California Desert and ends at an oasis."}
            ]
        }
    },
    "sunset-desierto-paracas": {
        "filename": "sunset-desierto-paracas.html",
        "image": "img/sunset-desierto-montaje.webp",
        "hero_gallery": [
            {"image": "img/sunset-desierto-montaje.webp", "alt_es": "Montaje con alfombras, cojines y faroles frente al atardecer en las dunas", "alt_en": "Rugs, cushions and lanterns set up facing the sunset on the dunes"},
            {"image": "img/sunset-desierto-siluetas.webp", "alt_es": "Siluetas con tablas de sandboard en el atardecer del desierto", "alt_en": "Silhouettes with sandboards in the desert sunset"},
            {"image": "img/sunset-desierto-brindis.webp", "alt_es": "Grupo brindando en una mesa sobre las dunas al atardecer", "alt_en": "Group toasting at a table on the dunes at sunset"},
        ],
        "price": "S/ 249",
        "price_val": "249",
        "price_cur": "PEN",
        "price_options": [
            {"label_es": "Solo el atardecer con brindis", "label_en": "Sunset toast only", "price_val": "249"},
            {"label_es": "Dunas y sandboard + atardecer", "label_en": "Dunes and sandboarding + sunset", "price_val": "329"},
            {"label_es": "Oasis Costa Rica + atardecer", "label_en": "Costa Rica Oasis + sunset", "price_val": "359"}
        ],
        "category": "desierto",
        "es": {
            "title": "Atardecer en el desierto de Paracas con brindis | SolyMar",
            "desc": "Brindis al atardecer en las dunas cerca de Paracas, con alfombras, cojines, mesa, luces y piqueos. S/ 249 por persona o combinado con sandboard u oasis.",
            "h1": "Atardecer con brindis en las dunas de Paracas",
            "keywords": "atardecer desierto paracas, sunset paracas, brindis en el desierto, plan romantico paracas, pedida de mano paracas",
            "subtitle": "Llega con todo listo: alfombras, luces cálidas y un brindis cuando el sol toca la arena.",
            "intro": "En este plan el <strong>atardecer en el desierto</strong> es lo principal. Antes de que llegues, el equipo prepara en las dunas del Desierto California un rincón con alfombras, cojines, mesa e iluminación.",
            "intro_p2": "Funciona bien para <strong>parejas, aniversarios, pedidas de mano</strong>, familias y grupos de amigos. Cuéntanos la ocasión al reservar y coordinamos los detalles.",
            "intro_p3": "Se reserva solo o combinado con el sandboard o el oasis antes de la puesta de sol. Para una velada más larga, mira la <a href='cena-desierto-paracas' class='link'>cena privada en el desierto</a>.",
            "why_title": "¿Qué hace especial este atardecer?",
            "why_items": [
                {"icon": "wb_twilight", "title": "Primera fila", "desc": "Un lugar en las dunas elegido para ver bajar el sol sin apuro."},
                {"icon": "deck", "title": "Montaje listo", "desc": "Alfombras, cojines, mesa y luces preparados antes de tu llegada."},
                {"icon": "wine_bar", "title": "Brindis y piqueos", "desc": "Bebidas, fruta y piqueos según lo que acordemos al reservar."},
                {"icon": "local_fire_department", "title": "Fogata", "desc": "Se enciende cuando el viento y la operación lo permiten."}
            ],
            "included": ["Atardecer en las dunas del Desierto California", "Montaje con alfombras, cojines, mesa e iluminación", "Brindis", "Piqueos, fruta y bebidas según el servicio acordado", "Fogata cuando las condiciones lo permiten"],
            "excluded": ["Traslado desde Paracas: se confirma al reservar", "Decoración o bebidas especiales fuera de lo acordado"],
            "schedule_label": "* Todos los días con reserva previa. La hora de encuentro se confirma según la puesta de sol de tu fecha.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el atardecer con brindis?", "a": "El atardecer solo cuesta S/ 249 por persona. Con paseo por las dunas y sandboard cuesta S/ 329, y con la visita al Oasis Costa Rica, S/ 359 por persona."},
                {"q": "¿Tengo que contratar otro tour?", "a": "No. El atardecer con brindis se reserva por sí solo. Los combinados son opcionales."},
                {"q": "¿Sirve para una pedida de mano o un aniversario?", "a": "Sí. Escríbenos la ocasión y lo que tienes en mente para coordinar el montaje y los tiempos antes de tu fecha."},
                {"q": "¿La fogata está asegurada?", "a": "No siempre. Depende del viento y de las condiciones del lugar ese día."},
                {"q": "¿Qué ropa llevo?", "a": "Ropa cómoda y una casaca: en el desierto refresca rápido cuando baja el sol. Las sandalias o zapatillas funcionan mejor que los tacos."}
            ],
            "overrides": {
                "sidebar_guarantee_badge": "Con reserva previa",
                "sidebar_small_group_badge": "Montaje incluido",
                "trust_badge_guide": "Montaje listo a tu llegada",
                "trust_badge_bus": "Hora según la puesta de sol",
                "meeting_hotel_text": "<strong>Encuentro:</strong> confirmamos contigo la hora y el punto de encuentro al reservar. Avísanos si necesitas traslado desde Paracas / El Chaco.",
                "bus_connection_text": "El plan termina después de la puesta de sol. Si tienes un bus esa noche, dinos la hora antes de reservar para confirmar que alcanzas a tomarlo. Puedes dejar tu equipaje en nuestra oficina."
            }
        },
        "en": {
            "title": "Paracas Desert Sunset with a Toast | SolyMar",
            "desc": "Sunset toast on the dunes near Paracas with rugs, cushions, table, lights and snacks. S/ 249 per person, or combined with sandboarding or the oasis.",
            "h1": "Sunset Toast on the Paracas Dunes",
            "keywords": "paracas desert sunset, sunset experience paracas, romantic things to do paracas, proposal in the desert peru",
            "subtitle": "Arrive with everything ready: rugs, warm lights and a toast as the sun touches the sand.",
            "intro": "On this plan the <strong>desert sunset</strong> is the main event. Before you arrive, the team sets up a corner of the California Desert dunes with rugs, cushions, a table and lighting.",
            "intro_p2": "It suits <strong>couples, anniversaries, proposals</strong>, families and groups of friends. Tell us the occasion when you book and we will arrange the details.",
            "intro_p3": "Book it alone or combined with sandboarding or the oasis before sunset. For a longer evening, see the <a href='cena-desierto-paracas' class='link'>private desert dinner</a>.",
            "why_title": "What makes this sunset special?",
            "why_items": [
                {"icon": "wb_twilight", "title": "Front Row", "desc": "A spot on the dunes chosen for watching the sun go down unhurried."},
                {"icon": "deck", "title": "Ready When You Arrive", "desc": "Rugs, cushions, table and lights set up before you get there."},
                {"icon": "wine_bar", "title": "Toast and Snacks", "desc": "Drinks, fruit and snacks as agreed when you book."},
                {"icon": "local_fire_department", "title": "Bonfire", "desc": "Lit when wind and operating conditions allow."}
            ],
            "included": ["Sunset on the California Desert dunes", "Setup with rugs, cushions, table and lighting", "Toast", "Snacks, fruit and drinks according to the agreed service", "Bonfire when conditions allow"],
            "excluded": ["Transfer from Paracas: confirmed when you book", "Special decoration or drinks beyond what is agreed"],
            "schedule_label": "* Every day with advance booking. The meeting time is confirmed according to sunset on your date.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does the sunset toast cost?", "a": "The sunset alone costs S/ 249 per person. With the dune ride and sandboarding it costs S/ 329, and with the Costa Rica Oasis visit S/ 359 per person."},
                {"q": "Do I have to book another tour?", "a": "No. The sunset toast can be booked on its own. The combinations are optional."},
                {"q": "Is it suitable for a proposal or an anniversary?", "a": "Yes. Tell us the occasion and what you have in mind so we can arrange the setup and timing before your date."},
                {"q": "Is the bonfire guaranteed?", "a": "Not always. It depends on the wind and the conditions on site that day."},
                {"q": "What should I wear?", "a": "Comfortable clothes and a jacket: the desert cools quickly once the sun drops. Sandals or sneakers work better than heels."}
            ],
            "overrides": {
                "sidebar_guarantee_badge": "Advance booking",
                "sidebar_small_group_badge": "Setup included",
                "trust_badge_guide": "Set up before you arrive",
                "trust_badge_bus": "Timed to the sunset",
                "meeting_hotel_text": "<strong>Meeting point:</strong> we confirm the time and place with you when you book. Let us know if you need a transfer from Paracas / El Chaco.",
                "bus_connection_text": "The plan ends after sunset. If you have a bus that night, tell us the time before booking so we can confirm you will make it. You can leave your luggage at our office."
            }
        }
    },
    "cena-desierto-paracas": {
        "filename": "cena-desierto-paracas.html",
        "image": "img/cena-desierto-mesas.webp",
        "hero_gallery": [
            {"image": "img/cena-desierto-mesas.webp", "alt_es": "Mesas servidas con faroles y luces en las dunas al anochecer", "alt_en": "Tables set with lanterns and string lights on the dunes at dusk"},
            {"image": "img/cena-desierto-laguna.webp", "alt_es": "Mesa servida entre dunas junto a la laguna", "alt_en": "Table set among the dunes beside the lagoon"},
            {"image": "img/cena-desierto-noche.webp", "alt_es": "Campamento iluminado con fogata en el desierto de noche", "alt_en": "Lit camp with a bonfire in the desert at night"},
        ],
        "price": "Cotizar",
        "price_val": "0",
        "price_cur": "PEN",
        "quote_only": True,
        "category": "desierto",
        "es": {
            "title": "Cena en el desierto de Paracas, privada | SolyMar",
            "desc": "Cena privada en las dunas cerca de Paracas: llegada en 4x4, mesas, luces, fogata y menú coordinado para tu grupo. Cotiza por WhatsApp.",
            "h1": "Cena privada en el desierto de Paracas",
            "keywords": "cena en el desierto paracas, cena romantica paracas, eventos en el desierto ica, cena privada dunas, evento corporativo paracas",
            "subtitle": "Mesa servida entre dunas, luces cálidas, fogata y un menú pensado para tu grupo.",
            "intro": "Una <strong>cena en el desierto</strong> solo para tu grupo, en las dunas del Desierto California. El 4x4 te lleva al lugar, donde las mesas, las luces y la fogata ya están listas.",
            "intro_p2": "El <strong>menú, las bebidas y la ambientación</strong> se coordinan contigo antes de la fecha, según la ocasión y el número de invitados.",
            "intro_p3": "Va bien para cumpleaños, aniversarios, pedidas de mano y reuniones de empresa. Si buscas algo más corto, mira el <a href='sunset-desierto-paracas' class='link'>atardecer con brindis</a>.",
            "why_title": "¿Cómo se organiza la cena?",
            "why_items": [
                {"icon": "directions_car", "title": "Llegada en 4x4", "desc": "Paseo por las dunas hasta el lugar preparado para tu grupo."},
                {"icon": "deck", "title": "Montaje completo", "desc": "Mesas, alfombras, cojines e iluminación integrados al paisaje."},
                {"icon": "restaurant", "title": "Menú a medida", "desc": "Comida y bebidas acordadas antes, también con dietas especiales."},
                {"icon": "local_fire_department", "title": "Fogata", "desc": "Fuego y cielo abierto para alargar la sobremesa."}
            ],
            "included": ["Paseo en 4x4 hasta el lugar de la cena", "Mesas, mobiliario, alfombras y cojines", "Iluminación ambiental y fogata", "Menú y bebidas coordinados con tu grupo", "Equipo de apoyo durante el evento"],
            "excluded": ["Servicios adicionales no incluidos en tu cotización (música en vivo, fotografía, decoración especial)"],
            "schedule_label": "* Con reserva anticipada. Coordinamos la hora según tu evento y te enviamos una cotización cerrada por WhatsApp.",
            "price_sub_label": "Según grupo, menú y fecha",
            "per_person_no_fees_label": "Cotización según grupo, menú y fecha",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta una cena en el desierto?", "a": "Depende del número de invitados, el menú, las bebidas y el montaje. Envíanos la fecha y cuántos son por WhatsApp y te respondemos con una cotización cerrada."},
                {"q": "¿Para qué ocasiones se puede reservar?", "a": "Cumpleaños, aniversarios, pedidas de mano, reuniones familiares y eventos de empresa. El montaje se adapta a cada ocasión."},
                {"q": "¿Se puede adaptar el menú?", "a": "Sí. Cuéntanos si hay vegetarianos, alergias u otras restricciones al pedir la cotización para incluirlas en la propuesta."},
                {"q": "¿Con cuánta anticipación reservo?", "a": "Lo antes posible, porque hay que coordinar menú, bebidas y montaje. Escríbenos aunque falte poco y te confirmamos si se puede."},
                {"q": "¿Hace frío de noche?", "a": "Sí, la temperatura baja al ponerse el sol y suele correr viento. Lleva una casaca aunque el día haya sido caluroso."}
            ],
            "overrides": {
                "sidebar_guarantee_badge": "Con reserva previa",
                "sidebar_small_group_badge": "Solo tu grupo",
                "trust_badge_guide": "Evento privado",
                "trust_badge_bus": "Hora a coordinar",
                "meeting_hotel_text": "<strong>Encuentro:</strong> acordamos contigo la hora y el punto de recojo al confirmar la cotización.",
                "bus_connection_text": "La cena termina de noche, así que conviene dormir en Paracas y tomar el bus al día siguiente. Si tienes que viajar esa misma noche, dinos la hora al pedir la cotización."
            }
        },
        "en": {
            "title": "Private Desert Dinner in Paracas | SolyMar",
            "desc": "Private dinner on the dunes near Paracas: 4x4 arrival, tables, lighting, bonfire and a menu arranged for your group. Get a quote on WhatsApp.",
            "h1": "Private Desert Dinner in Paracas",
            "keywords": "desert dinner paracas, romantic dinner paracas, desert event peru, private dinner dunes, corporate event paracas",
            "subtitle": "A table among the dunes, warm lights, a bonfire and a menu planned for your group.",
            "intro": "A <strong>desert dinner</strong> just for your group, on the dunes of the California Desert. The 4x4 takes you to the spot, where the tables, lights and bonfire are already in place.",
            "intro_p2": "The <strong>menu, drinks and setting</strong> are arranged with you beforehand, based on the occasion and the number of guests.",
            "intro_p3": "It works well for birthdays, anniversaries, proposals and company gatherings. For something shorter, see the <a href='sunset-desierto-paracas' class='link'>sunset toast</a>.",
            "why_title": "How is the dinner organized?",
            "why_items": [
                {"icon": "directions_car", "title": "4x4 Arrival", "desc": "A ride across the dunes to the spot prepared for your group."},
                {"icon": "deck", "title": "Full Setup", "desc": "Tables, rugs, cushions and lighting that blend into the landscape."},
                {"icon": "restaurant", "title": "Custom Menu", "desc": "Food and drinks agreed in advance, special diets included."},
                {"icon": "local_fire_department", "title": "Bonfire", "desc": "Fire and open sky to linger after dinner."}
            ],
            "included": ["4x4 ride to the dinner spot", "Tables, furniture, rugs and cushions", "Ambient lighting and bonfire", "Menu and drinks arranged with your group", "Support team during the event"],
            "excluded": ["Extra services not in your quote (live music, photography, special decoration)"],
            "schedule_label": "* Advance booking required. We agree the time with you and send a fixed quote on WhatsApp.",
            "price_sub_label": "Based on group, menu and date",
            "per_person_no_fees_label": "Quoted by group, menu and date",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does a desert dinner cost?", "a": "It depends on the number of guests, the menu, the drinks and the setup. Send us the date and group size on WhatsApp and we will reply with a fixed quote."},
                {"q": "What occasions can I book it for?", "a": "Birthdays, anniversaries, proposals, family gatherings and company events. The setup is adapted to each one."},
                {"q": "Can the menu be adapted?", "a": "Yes. Tell us about vegetarians, allergies or other restrictions when you ask for the quote so they are part of the proposal."},
                {"q": "How far ahead should I book?", "a": "As early as you can, because the menu, drinks and setup need arranging. Write to us even at short notice and we will confirm whether it is possible."},
                {"q": "Is it cold at night?", "a": "Yes, the temperature drops after sunset and it is often windy. Bring a jacket even if the day was hot."}
            ],
            "overrides": {
                "sidebar_guarantee_badge": "Advance booking",
                "sidebar_small_group_badge": "Your group only",
                "trust_badge_guide": "Private event",
                "trust_badge_bus": "Time arranged with you",
                "meeting_hotel_text": "<strong>Meeting point:</strong> we agree the time and pick-up point with you when you confirm the quote.",
                "bus_connection_text": "Dinner ends at night, so we suggest sleeping in Paracas and taking the bus the next day. If you must travel that same night, tell us the time when you ask for the quote."
            }
        }
    },
    "transporte-personalizado": {
        "filename": "transporte-personalizado.html",
        "image": "img/reserva-nacional-paracas.jpg",
        "price": "Cotizar",
        "price_val": "0",
        "price_cur": "PEN",
        "category": "traslados",
        "quote_only": True,
        "es": {
            "title": "Transporte privado Lima - Paracas, Ica y Nazca | SolyMar",
            "desc": "Traslados privados puerta a puerta entre Lima, el aeropuerto, Paracas, Ica, Huacachina y Nazca. Agrega paradas y tours en ruta. Cotiza por WhatsApp.",
            "h1": "Transporte privado Lima - Paracas, Ica y Nazca",
            "keywords": "traslado lima paracas, transporte privado paracas, traslado paracas ica, transporte turistico paracas, taxi lima paracas, tour privado lima paracas, traslados con tours en ruta",
            "subtitle": "Viaja puerta a puerta entre Lima, Paracas, Ica o Nazca en vehículo privado, y convierte el trayecto en un tour con paradas a tu medida.",
            "intro": "Nuestro servicio de <strong>transporte privado</strong> conecta Paracas con Lima (incluido el aeropuerto Jorge Chávez), Ica, Huacachina, Nazca o cualquier ciudad de la ruta sur, en vehículos cómodos con chofer profesional.",
            "intro_p2": "La diferencia está en el camino: en lugar de un viaje directo, puedes <strong>agregar tours y paradas en ruta que se adaptan a tu itinerario</strong>: bodegas de la Ruta del Pisco, el sitio inca de Tambo Colorado, el oasis de Huacachina o los tours de Paracas antes de partir.",
            "intro_p3": "Tú eliges la hora de salida, las paradas y el ritmo del viaje; nosotros armamos la logística <strong>puerta a puerta</strong>, con tu equipaje siempre contigo, sin transbordos ni esperas de buses. ¿Aún comparas opciones? Lee <a href='blog/lima-a-paracas' class='link'>cómo llegar a Paracas desde Lima</a> en bus, traslado o auto.",
            "why_title": "¿Por qué viajar con nuestro transporte privado?",
            "why_items": [
                {"icon": "route", "title": "Ruta a tu Medida", "desc": "Lima, aeropuerto, Ica, Huacachina, Nazca o el destino que necesites: diseñamos el trayecto según tu itinerario de viaje."},
                {"icon": "attractions", "title": "Tours en el Camino", "desc": "Convierte el traslado en excursión: bodegas de pisco, Tambo Colorado, Huacachina o la Reserva de Paracas, con paradas coordinadas."},
                {"icon": "airport_shuttle", "title": "Puerta a Puerta", "desc": "Te recogemos en tu hotel, aeropuerto o terminal y te dejamos exactamente donde necesitas, con tu equipaje siempre a bordo."},
                {"icon": "verified_user", "title": "Choferes Profesionales", "desc": "Vehículos modernos con mantenimiento al día y conductores formales con experiencia en la Panamericana Sur."}
            ],
            "included": ["Vehículo privado exclusivo para tu grupo (auto o minivan)", "Chofer profesional, combustible y peajes", "Recojo y llegada puerta a puerta (hotel, aeropuerto o terminal)", "Paradas y visitas coordinadas según tu itinerario", "Asistencia por WhatsApp durante todo el viaje"],
            "excluded": ["Entradas a los atractivos visitados en ruta", "Alimentación y bebidas", "Guía turístico a bordo (disponible como adicional)"],
            "schedule_label": "* Servicio disponible todos los días con reserva anticipada. La tarifa es por vehículo: cotización cerrada por WhatsApp según ruta, fecha y tamaño del grupo.",
            "faq_title": "Preguntas Frecuentes",
            "faqs": [
                {"q": "¿Cuánto cuesta el transporte privado de Lima a Paracas?", "a": "La tarifa es por vehículo (no por persona) y depende de la ruta, las paradas que quieras agregar y el tipo de vehículo. Escríbenos tu itinerario por WhatsApp y en minutos te enviamos una cotización cerrada, sin cobros ocultos ni sorpresas."},
                {"q": "¿Qué rutas cubre el transporte privado?", "a": "Las más solicitadas son Lima ⇄ Paracas (incluido el aeropuerto Jorge Chávez), Paracas ⇄ Ica / Huacachina y Paracas ⇄ Nazca. También cubrimos Chincha, Cañete, Lunahuaná y cualquier punto de la Panamericana Sur."},
                {"q": "¿Qué tours puedo agregar en el camino?", "a": "Depende de tu ruta: hacia Ica puedes parar en las bodegas de la Ruta del Pisco o en Huacachina para buggies y sandboard; hacia el valle, en Tambo Colorado; y antes de salir de Paracas, las Islas Ballestas o la Reserva Nacional. Armamos el itinerario contigo por WhatsApp."},
                {"q": "¿Para cuántas personas es el servicio?", "a": "Contamos con autos para grupos pequeños y minivans para grupos grandes o con equipaje voluminoso. Indícanos cuántos viajan y te asignamos el vehículo adecuado, siempre de uso exclusivo para tu grupo."},
                {"q": "¿Con cuánta anticipación debo reservar?", "a": "Recomendamos reservar con 24 a 48 horas de anticipación para garantizar disponibilidad. En temporada alta (Semana Santa, Fiestas Patrias, feriados largos) conviene hacerlo con varios días de anticipación."},
                {"q": "¿Mi equipaje viaja seguro?", "a": "Sí. El vehículo es exclusivo para tu grupo y tu equipaje viaja contigo en la maletera durante todo el trayecto, incluidas las paradas para tours: nunca tienes que dejarlo en un hotel ni en consigna."}
            ]
        },
        "en": {
            "title": "Private Transfer Lima to Paracas, Ica & Nazca | SolyMar",
            "desc": "Door-to-door private transfers between Lima, the airport, Paracas, Ica, Huacachina and Nazca. Add stops and tours along the way. Get a quote on WhatsApp.",
            "h1": "Private Transfer: Lima, Paracas, Ica & Nazca",
            "keywords": "lima to paracas transfer, private transport paracas, paracas to ica transfer, paracas to huacachina transfer, private driver peru, lima paracas private car, transfer with tours en route",
            "subtitle": "Travel door to door between Lima, Paracas, Ica or Nazca in a private vehicle, and turn the journey into a tour with stops tailored to you.",
            "intro": "Our <strong>private transfer</strong> service connects Paracas with Lima (including Jorge Chávez Airport), Ica, Huacachina, Nazca, or any city along the southern route, in comfortable vehicles with a professional driver.",
            "intro_p2": "The difference is the journey itself: instead of a direct drive, you can <strong>add tours and stops en route that adapt to your itinerary</strong>: Pisco Route wineries, the Inca site of Tambo Colorado, the Huacachina Oasis, or the Paracas tours before departing.",
            "intro_p3": "You choose the departure time, the stops, and the pace; we handle the <strong>door-to-door logistics</strong>, with your luggage always with you: no bus connections, no waiting at terminals. Still comparing options? Read <a href='blog/lima-a-paracas' class='link'>how to get from Lima to Paracas</a> by bus, transfer or car.",
            "why_title": "Why travel with our private transport?",
            "why_items": [
                {"icon": "route", "title": "Your Route, Your Way", "desc": "Lima, the airport, Ica, Huacachina, Nazca, or wherever you need: we design the journey around your travel itinerary."},
                {"icon": "attractions", "title": "Tours Along the Way", "desc": "Turn the transfer into an excursion: pisco wineries, Tambo Colorado, Huacachina, or the Paracas Reserve, with coordinated stops."},
                {"icon": "airport_shuttle", "title": "Door to Door", "desc": "We pick you up at your hotel, airport, or terminal and drop you exactly where you need, with your luggage always on board."},
                {"icon": "verified_user", "title": "Professional Drivers", "desc": "Modern, well-maintained vehicles and licensed drivers experienced on the Pan-American South highway."}
            ],
            "included": ["Private vehicle exclusively for your group (car or minivan)", "Professional driver, fuel, and tolls", "Door-to-door pick-up and drop-off (hotel, airport, or terminal)", "Stops and visits coordinated to your itinerary", "WhatsApp assistance throughout the journey"],
            "excluded": ["Entrance fees to attractions visited en route", "Meals and drinks", "Onboard tour guide (available as an add-on)"],
            "schedule_label": "* Available every day with advance booking. Rates are per vehicle: get a fixed quote via WhatsApp based on route, date, and group size.",
            "faq_title": "Frequently Asked Questions",
            "faqs": [
                {"q": "How much does a private transfer from Lima to Paracas cost?", "a": "The rate is per vehicle (not per person) and depends on the route, the stops you want to add, and the vehicle type. Send us your itinerary on WhatsApp and we will reply within minutes with a fixed quote: no hidden charges, no surprises."},
                {"q": "Which private transfer routes do you cover?", "a": "The most requested are Lima ⇄ Paracas (including Jorge Chávez Airport), Paracas ⇄ Ica / Huacachina, and Paracas ⇄ Nazca. We also cover Chincha, Cañete, Lunahuaná, and any point along the Pan-American South highway."},
                {"q": "What tours can I add along the way?", "a": "It depends on your route: towards Ica you can stop at the Pisco Route wineries or at Huacachina for buggies and sandboarding; up the valley, at Tambo Colorado; and before leaving Paracas, the Ballestas Islands or the National Reserve. We build the itinerary with you over WhatsApp."},
                {"q": "How many people can travel?", "a": "We have cars for small groups and minivans for larger groups or bulky luggage. Tell us how many are traveling and we will assign the right vehicle, always for your group's exclusive use."},
                {"q": "How far in advance should I book?", "a": "We recommend booking 24 to 48 hours ahead to guarantee availability. During high season (Easter, national holidays, long weekends), it is best to book several days in advance."},
                {"q": "Is my luggage safe during the trip?", "a": "Yes. The vehicle is exclusive to your group and your luggage travels with you in the trunk for the entire journey, including tour stops, so you never have to leave it at a hotel or storage."}
            ]
        }
    }
}

tours_formatted = tours

# ==========================================
# CONSTANTS & METADATA FOR ENHANCED TOURS
# ==========================================

PRICE_USD_MAP = {
    "islas-ballestas": "≈ US$ 22",
    "reserva-nacional-paracas": "≈ US$ 14",
    "ballestas-y-reserva-full-day": "≈ US$ 33",
    "buggies-sandboard-huacachina": "≈ US$ 19",
    "ruta-del-pisco-bodegas-ica": "≈ US$ 27",
    "paracas-huacachina-full-day": "≈ US$ 52",
    "parapente": "≈ US$ 87",
    "buceo": "≈ US$ 145",
    "kayak-paddle-paracas": "≈ US$ 16",
    "mini-buggies-paracas": "≈ US$ 22",
    "tambo-colorado": "≈ US$ 22",
    "yakupark-paracas": "≈ US$ 14",
    "trekking": "≈ US$ 33",
    "desierto-california-sandboard": "≈ US$ 23",
    "oasis-costa-rica-paracas": "≈ US$ 32",
    "oasis-moron": "≈ US$ 75",
    "trekking-oasis-paracas": "≈ US$ 50",
    "sunset-desierto-paracas": "≈ US$ 74",
    "cena-desierto-paracas": "Custom Quote",
    "transporte-personalizado": "Custom Quote",
}

# Impuestos/entradas por persona en S/ (niño: 5 a 16 años). None = no aplica o se confirma por WhatsApp.
TAXES = {
    "islas-ballestas": {"adult": 16, "child": 8, "huacachina": False},
    "reserva-nacional-paracas": {"adult": 11, "child": 3, "huacachina": False},
    "ballestas-y-reserva-full-day": {"adult": 22, "child": 11, "huacachina": False},
    "parapente": {"adult": 11, "child": 3, "huacachina": False},
    "trekking": {"adult": 11, "child": 3, "huacachina": False},
    "mini-buggies-paracas": {"adult": 11, "child": 3, "huacachina": False},
    "buggies-sandboard-huacachina": {"adult": 0, "child": 0, "huacachina": True},
    "paracas-huacachina-full-day": {"adult": None, "child": None, "huacachina": True},  # Paracas: price_options[].tax
    "buceo": {"adult": 16, "child": None, "huacachina": False},
}
HUACACHINA_TAX = {"peru": 4, "foreign": 8.10, "child": 4}

QUICK_FACTS = {
    "islas-ballestas": {
        "es": {"sched": "8:00 AM y 10:00 AM", "sched_sub": "Salidas diarias muelle", "dur": "2 Horas", "dur_sub": "Navegación guiada", "type": "Crucero en Lancha", "type_sub": "Fauna y Candelabro", "diff": "Fácil", "diff_sub": "Todas las edades", "guide": "Guía Bilingüe", "guide_sub": "Certificado a bordo", "group": "Lancha Compartida", "group_sub": "Chaleco salvavidas inc."},
        "en": {"sched": "8:00 AM & 10:00 AM", "sched_sub": "Daily pier departures", "dur": "2 Hours", "dur_sub": "Guided navigation", "type": "Speedboat Cruise", "type_sub": "Wildlife & Candelabra", "diff": "Easy", "diff_sub": "All ages welcome", "guide": "Bilingual Guide", "guide_sub": "Certified on board", "group": "Shared Boat", "group_sub": "Life vests included"}
    },
    "reserva-nacional-paracas": {
        "es": {"sched": "Diario 11:00 AM", "sched_sub": "Recojo en hotel 10:45 AM", "dur": "3.5 Horas", "dur_sub": "Circuito terrestre", "type": "Ruta Costera", "type_sub": "Playa Roja y Catedral", "diff": "Fácil", "diff_sub": "Apto para familias", "guide": "Guía Bilingüe", "guide_sub": "Experto en geología", "group": "Grupo Reducido", "group_sub": "Miniván climatizada"},
        "en": {"sched": "Daily 11:00 AM", "sched_sub": "Hotel pick-up 10:45 AM", "dur": "3.5 Hours", "dur_sub": "Coastal road tour", "type": "Coastal Route", "type_sub": "Red Beach & Cathedral", "diff": "Easy", "diff_sub": "Family friendly", "guide": "Bilingual Guide", "guide_sub": "Geology & nature expert", "group": "Small Group", "group_sub": "Air-conditioned van"}
    },
    "ballestas-y-reserva-full-day": {
        "es": {"sched": "7:45 AM", "sched_sub": "Salida diaria", "dur": "7 Horas", "dur_sub": "Retorno 3:00 PM aprox.", "type": "Combo Mar y Desierto", "type_sub": "Ballestas + Reserva", "diff": "Fácil", "diff_sub": "Todas las edades", "guide": "Guía Bilingüe", "guide_sub": "Acompañamiento total", "group": "Grupo Reducido", "group_sub": "Tiempo para almorzar"},
        "en": {"sched": "7:45 AM", "sched_sub": "Daily departure", "dur": "7 Hours", "dur_sub": "Back around 3:00 PM", "type": "Sea & Desert Combo", "type_sub": "Ballestas + Reserve", "diff": "Easy", "diff_sub": "All ages welcome", "guide": "Bilingual Guide", "guide_sub": "Full accompaniment", "group": "Small Group", "group_sub": "Lunch break included"}
    },
    "buggies-sandboard-huacachina": {
        "es": {"sched": "4:00 PM (Atardecer)", "sched_sub": "Turno estelar en dunas", "dur": "2 Horas", "dur_sub": "Adrenalina pura", "type": "Tubulares 4x4", "type_sub": "Dunas de Huacachina", "diff": "Moderado", "diff_sub": "Paseo de aventura", "guide": "Piloto Experto", "guide_sub": "Altamente calificado", "group": "Grupo Reducido", "group_sub": "Tablas incluidas"},
        "en": {"sched": "4:00 PM (Sunset)", "sched_sub": "Best golden hour slot", "dur": "2 Hours", "dur_sub": "Pure desert adrenaline", "type": "Dune Buggy 4x4", "type_sub": "Huacachina dunes", "diff": "Moderate", "diff_sub": "Adventure activity", "guide": "Pro Dune Driver", "guide_sub": "Highly experienced", "group": "Small Group", "group_sub": "Sandboards included"}
    },
    "ruta-del-pisco-bodegas-ica": {
        "es": {"sched": "Diario 10:30 AM", "sched_sub": "Recojo en hotel", "dur": "4.5 Horas", "dur_sub": "Recorrido vitivinícola", "type": "Cata y Tradición", "type_sub": "Bodegas artesanal e industrial", "diff": "Fácil", "diff_sub": "Cultural y gastronómico", "guide": "Guía Sommelier", "guide_sub": "Especialista pisquero", "group": "Grupo Reducido", "group_sub": "Degustación incluida"},
        "en": {"sched": "Daily 10:30 AM", "sched_sub": "Hotel pick-up", "dur": "4.5 Hours", "dur_sub": "Winery & vineyard trail", "type": "Tasting & Heritage", "type_sub": "Artisanal & historic cellars", "diff": "Easy", "diff_sub": "Culture & tasting", "guide": "Sommelier Guide", "guide_sub": "Pisco expert", "group": "Small Group", "group_sub": "Tastings included"}
    },
    "paracas-huacachina-full-day": {
        "es": {"sched": "Diario 7:45 AM", "sched_sub": "Salida temprano", "dur": "10 Horas", "dur_sub": "Ballestas + Huacachina", "type": "Combo Todo en Uno", "type_sub": "City tour o Reserva", "diff": "Fácil - Moderado", "diff_sub": "Aventura completa", "guide": "Guía Bilingüe", "guide_sub": "Coordinación continua", "group": "Grupo Reducido", "group_sub": "Traslado a Huacachina inc."},
        "en": {"sched": "Daily 7:45 AM", "sched_sub": "Early morning start", "dur": "10 Hours", "dur_sub": "Ballestas + Huacachina", "type": "All-in-One Combo", "type_sub": "City tour or Reserve", "diff": "Easy - Moderate", "diff_sub": "Complete day trip", "guide": "Bilingual Guide", "guide_sub": "Full-day assistance", "group": "Small Group", "group_sub": "Transfer to Huacachina inc."}
    },
    "parapente": {
        "es": {"sched": "10:00 AM - 4:00 PM", "sched_sub": "Ventana de viento óptima", "dur": "5-7 min vuelo", "dur_sub": "1 h o más en total", "type": "Vuelo Tándem", "type_sub": "Cerro Maldito / Supay", "diff": "Fácil", "diff_sub": "Sin experiencia previa", "guide": "Piloto Instructor", "guide_sub": "Licencia oficial APVL", "group": "Vuelo 1 a 1", "group_sub": "Equipos homologados"},
        "en": {"sched": "10:00 AM - 4:00 PM", "sched_sub": "Optimal wind window", "dur": "5-7 min flight", "dur_sub": "1 h or more in total", "type": "Tandem Paragliding", "type_sub": "Cerro Maldito / Supay", "diff": "Easy", "diff_sub": "No experience needed", "guide": "Certified Pilot", "guide_sub": "Official APVL license", "group": "1-on-1 Tandem", "group_sub": "Certified safety gear"}
    },
    "buceo": {
        "es": {"sched": "Diario 8:30 AM", "sched_sub": "Muelle de Paracas", "dur": "3.5 Horas", "dur_sub": "Teoría + Inmersión", "type": "Bautismo PADI", "type_sub": "Fauna submarina Pacífico", "diff": "Principiantes", "diff_sub": "No requiere certificación", "guide": "Instructor PADI", "guide_sub": "Supervisión directa en agua", "group": "Atención Personal", "group_sub": "Max 2 buzos por instructor"},
        "en": {"sched": "Daily 8:30 AM", "sched_sub": "Paracas dock", "dur": "3.5 Hours", "dur_sub": "Theory + Pacific dive", "type": "PADI Discovery Scuba", "type_sub": "Pacific marine life", "diff": "Beginner Friendly", "diff_sub": "No prior cert required", "guide": "PADI Instructor", "guide_sub": "1-on-1 in-water care", "group": "Small Group", "group_sub": "Max 2 divers per pro"}
    },
    "kayak-paddle-paracas": {
        "es": {"sched": "6:30 AM - 12:00 PM", "sched_sub": "Mar en calma matutina", "dur": "1.5 - 2 Horas", "dur_sub": "Paseo por la bahía", "type": "Travesía a Remo", "type_sub": "Bahía de Paracas", "diff": "Fácil", "diff_sub": "Apto principiantes", "guide": "Instructor de Seguridad", "guide_sub": "Inducción y apoyo", "group": "Kayaks Simples/Dobles", "group_sub": "Chaleco salvavidas inc."},
        "en": {"sched": "6:30 AM - 12:00 PM", "sched_sub": "Calm morning waters", "dur": "1.5 - 2 Hours", "dur_sub": "Bay exploration", "type": "Paddling Tour", "type_sub": "Paracas Bay wildlife", "diff": "Easy", "diff_sub": "Beginner friendly", "guide": "Safety Instructor", "guide_sub": "Briefing & support", "group": "Single or Double", "group_sub": "Life vests included"}
    },
    "mini-buggies-paracas": {
        "es": {"sched": "Salidas programadas", "sched_sub": "Mañanas y tardes", "dur": "2 Horas", "dur_sub": "Circuito por dunas", "type": "Manejo Propio 4x4", "type_sub": "Dunas y senderos desérticos", "diff": "Fácil - Moderado", "diff_sub": "Breve instrucción previa", "guide": "Guía Líder 4x4", "guide_sub": "Vehículo guía y auxilio", "group": "2 por Buggy, 1 por Cuatrimoto", "group_sub": "Casco y antiparras inc."},
        "en": {"sched": "Scheduled departures", "sched_sub": "Mornings & afternoons", "dur": "2 Hours", "dur_sub": "Dune trail driving", "type": "Self-Drive Buggies", "type_sub": "Dunes & desert trails", "diff": "Easy - Moderate", "diff_sub": "Briefing & practice", "guide": "Lead Guide & Support", "guide_sub": "Pace leader & assistance", "group": "2 per Buggy, 1 per ATV", "group_sub": "Helmet & goggles inc."}
    },
    "tambo-colorado": {
        "es": {"sched": "Diario 9:00 AM", "sched_sub": "Recojo en hotel", "dur": "3.5 Horas", "dur_sub": "Valle de Pisco", "type": "Arqueología Inca", "type_sub": "Palacio de adobe rojo", "diff": "Fácil", "diff_sub": "Paseo peatonal suave", "guide": "Guía de Historia", "guide_sub": "Certificado especializado", "group": "Grupo Reducido", "group_sub": "Transporte ida y vuelta"},
        "en": {"sched": "Daily 9:00 AM", "sched_sub": "Hotel pick-up", "dur": "3.5 Hours", "dur_sub": "Pisco river valley", "type": "Inca Archaeology", "type_sub": "Painted adobe fortress", "diff": "Easy", "diff_sub": "Gentle walking tour", "guide": "History Guide", "guide_sub": "Certified local expert", "group": "Small Group", "group_sub": "Round-trip transfer"}
    },
    "yakupark-paracas": {
        "es": {"sched": "10:00 AM - 5:00 PM", "sched_sub": "Turnos continuos", "dur": "45 o 90 min", "dur_sub": "O día completo", "type": "Parque Acuático", "type_sub": "Obstáculos inflables en mar", "diff": "Divertido y Activo", "diff_sub": "Desde 7 años; Yakukids, 3 a 6", "guide": "Salvavidas en Agua", "guide_sub": "Staff de seguridad permanente", "group": "Circuito Abierto", "group_sub": "Chaleco obligatorio inc."},
        "en": {"sched": "10:00 AM - 5:00 PM", "sched_sub": "Continuous sessions", "dur": "45 or 90 min", "dur_sub": "Or full day", "type": "Inflatable Water Park", "type_sub": "Floating sea obstacle course", "diff": "Fun & Active", "diff_sub": "Ages 7+; Yakukids, ages 3-6", "guide": "Certified Lifeguards", "guide_sub": "Stationed on obstacles", "group": "Open Session", "group_sub": "Mandatory vest included"}
    },
    "trekking": {
        "es": {"sched": "Diario 3:30 PM", "sched_sub": "Recojo en hotel 3:15 PM", "dur": "3 Horas", "dur_sub": "Retorno 6:30-7:00 PM", "type": "Sombras Doradas", "type_sub": "5 km acantilados y dunas", "diff": "Fácil - Moderado", "diff_sub": "Paso relajado para fotos", "guide": "Guía en Inglés / Español", "guide_sub": "Certificado en senderismo", "group": "Grupo Reducido", "group_sub": "Max 8-10 senderistas"},
        "en": {"sched": "Daily 3:30 PM", "sched_sub": "Hotel pick-up 3:15 PM", "dur": "3 Hours", "dur_sub": "Back by 6:30-7:00 PM", "type": "Golden Shadows", "type_sub": "5 km ocean cliffs & dunes", "diff": "Easy - Moderate", "diff_sub": "Relaxed photo pace", "guide": "English-Speaking Guide", "guide_sub": "Certified hiking expert", "group": "Small Group", "group_sub": "Max 8-10 hikers"}
    },
    "desierto-california-sandboard": {
        "es": {"sched": "9 AM, 1 PM y 4 PM", "sched_sub": "Salidas diarias", "dur": "1 - 2 Horas", "dur_sub": "Según punto de salida", "type": "4x4 y Sandboard", "type_sub": "Desierto California", "diff": "Fácil", "diff_sub": "Sin experiencia previa", "guide": "Conductor Local", "guide_sub": "Con experiencia en dunas", "group": "Compartido o Privado", "group_sub": "Mínimo 4 pasajeros"},
        "en": {"sched": "9 AM, 1 PM & 4 PM", "sched_sub": "Daily departures", "dur": "1 - 2 Hours", "dur_sub": "Depends on starting point", "type": "4x4 & Sandboarding", "type_sub": "California Desert", "diff": "Easy", "diff_sub": "No experience needed", "guide": "Local Driver", "guide_sub": "Experienced on the dunes", "group": "Shared or Private", "group_sub": "4-passenger minimum"}
    },
    "oasis-costa-rica-paracas": {
        "es": {"sched": "9 AM, 12 PM y 3 PM", "sched_sub": "Salidas diarias", "dur": "2 - 3 Horas", "dur_sub": "Según punto de salida", "type": "Oasis y Dunas", "type_sub": "Kayak, paddle y sandboard", "diff": "Fácil", "diff_sub": "Sin experiencia previa", "guide": "Equipo Local", "guide_sub": "Asistencia en el recorrido", "group": "Compartido o Privado", "group_sub": "Mínimo 4 pasajeros"},
        "en": {"sched": "9 AM, 12 PM & 3 PM", "sched_sub": "Daily departures", "dur": "2 - 3 Hours", "dur_sub": "Depends on starting point", "type": "Oasis & Dunes", "type_sub": "Kayak, paddle & sandboard", "diff": "Easy", "diff_sub": "No experience needed", "guide": "Local Team", "guide_sub": "Assistance along the way", "group": "Shared or Private", "group_sub": "4-passenger minimum"}
    },
    "oasis-moron": {
        "es": {"sched": "Por la tarde", "sched_sub": "Hora según el atardecer", "dur": "3.5 - 4 Horas", "dur_sub": "Según punto de salida", "type": "Tour Vivencial", "type_sub": "Valle, laguna y dunas", "diff": "Fácil", "diff_sub": "Bajada a pie a la laguna", "guide": "Equipo Local", "guide_sub": "Guía profesional opcional", "group": "1 a 3: S/ 700", "group_sub": "Precio por grupo"},
        "en": {"sched": "Afternoon", "sched_sub": "Timed to the sunset", "dur": "3.5 - 4 Hours", "dur_sub": "Depends on starting point", "type": "Local Life Tour", "type_sub": "Valley, lagoon & dunes", "diff": "Easy", "diff_sub": "Walk down to the lagoon", "guide": "Local Team", "guide_sub": "Professional guide optional", "group": "1 to 3: S/ 700", "group_sub": "Price per group"}
    },
    "trekking-oasis-paracas": {
        "es": {"sched": "8:30 AM y 2:30 PM", "sched_sub": "La tarde incluye atardecer", "dur": "4 Horas", "dur_sub": "Con traslado desde Paracas", "type": "Caminata Guiada", "type_sub": "Dunas y oasis", "diff": "Moderado", "diff_sub": "Subidas en arena", "guide": "Guía Local", "guide_sub": "Durante la caminata", "group": "Grupo Pequeño", "group_sub": "Mínimo 4 pasajeros"},
        "en": {"sched": "8:30 AM & 2:30 PM", "sched_sub": "Afternoon includes sunset", "dur": "4 Hours", "dur_sub": "With transfer from Paracas", "type": "Guided Hike", "type_sub": "Dunes and oasis", "diff": "Moderate", "diff_sub": "Sand climbs", "guide": "Local Guide", "guide_sub": "Throughout the walk", "group": "Small Group", "group_sub": "4-passenger minimum"}
    },
    "sunset-desierto-paracas": {
        "es": {"sched": "Al atardecer", "sched_sub": "Hora según la fecha", "dur": "A coordinar", "dur_sub": "Se confirma al reservar", "type": "Brindis en las Dunas", "type_sub": "Montaje incluido", "diff": "Muy Fácil", "diff_sub": "Solo relajarse", "guide": "Equipo de Montaje", "guide_sub": "Todo listo a tu llegada", "group": "Parejas y Grupos", "group_sub": "También combinado"},
        "en": {"sched": "At sunset", "sched_sub": "Time depends on date", "dur": "Flexible", "dur_sub": "Confirmed when booking", "type": "Toast on the Dunes", "type_sub": "Setup included", "diff": "Very Easy", "diff_sub": "Just relax", "guide": "Setup Team", "guide_sub": "Ready when you arrive", "group": "Couples & Groups", "group_sub": "Combinations available"}
    },
    "cena-desierto-paracas": {
        "es": {"sched": "A coordinar", "sched_sub": "Con reserva previa", "dur": "A coordinar", "dur_sub": "Según tu evento", "type": "Cena Privada", "type_sub": "Dunas, luces y fogata", "diff": "Muy Fácil", "diff_sub": "Llegada en 4x4", "guide": "Equipo de Apoyo", "guide_sub": "Durante el evento", "group": "Solo tu Grupo", "group_sub": "Menú a medida"},
        "en": {"sched": "Flexible", "sched_sub": "Advance booking", "dur": "Flexible", "dur_sub": "Based on your event", "type": "Private Dinner", "type_sub": "Dunes, lights & bonfire", "diff": "Very Easy", "diff_sub": "4x4 arrival", "guide": "Support Team", "guide_sub": "During the event", "group": "Your Group Only", "group_sub": "Custom menu"}
    },
    "transporte-personalizado": {
        "es": {"sched": "100% a tu medida", "sched_sub": "Disponible 24/7", "dur": "A convenir", "dur_sub": "Según ruta elegida", "type": "Traslado Privado", "type_sub": "Puerta a puerta", "diff": "Confort Ejecutivo", "diff_sub": "Vehículos modernos climatizados", "guide": "Conductor Profesional", "guide_sub": "Puntual y experimentado", "group": "Servicio Exclusivo", "group_sub": "Solo para tu grupo"},
        "en": {"sched": "100% Tailored", "sched_sub": "Available 24/7", "dur": "Flexible", "dur_sub": "Based on chosen route", "type": "Private Transfer", "type_sub": "Door-to-door service", "diff": "Executive Comfort", "diff_sub": "Modern air-conditioned cars", "guide": "Pro Driver", "guide_sub": "Punctual & experienced", "group": "Exclusive Ride", "group_sub": "Only for your group"}
    }
}

WHAT_TO_BRING = {
    "mar": {
        "es": [
            ("air", "Casaca cortavientos", "El viento marino es fresco en la lancha, especialmente en el trayecto de ida y vuelta."),
            ("wb_sunny", "Bloqueador y lentes de sol", "Alta radiación en mar abierto. Gorro o sombrero con ajuste para que no vuele."),
            ("photo_camera", "Cámara o celular con correa", "Asegura bien tus dispositivos para capturar fotos de lobos y pingüinos."),
            ("payments", "Efectivo para tasas de muelle", "S/ 16 por adulto (SERNANP + tasa de embarque) a pagar en la boletería del muelle."),
            ("medication", "Pastilla para mareo (opcional)", "Si eres sensible al movimiento, tómala 30 minutos antes de zarpar."),
            ("water_drop", "Botella de agua", "Mantente hidratado durante la travesía de 2 horas.")
        ],
        "en": [
            ("air", "Windbreaker or light jacket", "Ocean breeze can be brisk on the speedboat, especially during transit to the islands."),
            ("wb_sunny", "Sunscreen & sunglasses", "High UV reflection on open water. A hat with a chin strap is recommended."),
            ("photo_camera", "Camera or phone with strap", "Secure your device firmly to shoot photos of sea lions and penguins safely."),
            ("payments", "Cash for pier taxes", "S/ 16 per adult (SERNANP + boarding tax) paid in cash at the pier ticket booth."),
            ("medication", "Motion sickness pill (optional)", "If prone to seasickness, take medication 30 minutes before boarding."),
            ("water_drop", "Water bottle", "Stay comfortably hydrated during the 2-hour marine excursion.")
        ]
    },
    "desierto": {
        "es": [
            ("hiking", "Calzado cerrado o zapatillas", "Indispensable para caminar con tracción sobre arena y miradores rocosos."),
            ("air", "Casaca cortavientos", "En el desierto corre viento costero en las tardes; la temperatura baja rápidamente al atardecer."),
            ("wb_sunny", "Bloqueador y lentes de sol", "Fuerte reflejo del sol sobre la arena. Protege tu piel y ojos."),
            ("water_drop", "1 a 1.5 L de agua", "Lleva agua suficiente para mantenerte hidratado en el clima seco del desierto."),
            ("payments", "Efectivo para la entrada", "Entrada SERNANP (S/ 11 adultos) en efectivo si tu tour visita la Reserva."),
            ("photo_camera", "Celular con batería cargada", "Paisajes desérticos espectaculares ideales para fotografía panorámica.")
        ],
        "en": [
            ("hiking", "Closed shoes or sneakers", "Mandatory for traction on sand trails, dune climbs, and rocky cliff viewpoints."),
            ("air", "Windbreaker jacket", "Desert coastal winds pick up late afternoon; temperature cools rapidly at sunset."),
            ("wb_sunny", "Sunscreen & sunglasses", "Strong sun reflection off desert sand. Essential UV protection for skin and eyes."),
            ("water_drop", "1 to 1.5 L of water", "Stay properly hydrated throughout your desert adventure in the dry climate."),
            ("payments", "Cash for entrance fee", "SERNANP reserve gate fee (S/ 11 adults) paid in Peruvian Soles cash on arrival."),
            ("photo_camera", "Charged camera or smartphone", "Spectacular desert and coastal panoramas perfect for wide-angle photos.")
        ]
    },
    "aire": {
        "es": [
            ("badge", "DNI o Pasaporte", "Documento de identidad para el registro del vuelo tándem."),
            ("hiking", "Zapatillas cómodas y cerradas", "Calzado seguro para la carrera de despegue y aterrizaje en tierra."),
            ("air", "Cortavientos o casaca ligera", "El viento en los acantilados de despegue (Cerro Maldito / Supay) es fresco."),
            ("wb_sunny", "Lentes de sol y bloqueador", "Alta radiación en el aire y la zona de vuelo en el desierto costero."),
            ("payments", "Efectivo para ingreso a la Reserva", "S/ 11 por adulto (tasa SERNANP) a pagar en la garita del parque."),
            ("photo_camera", "Celular o cámara con correa", "El vuelo tándem incluye fotos y videos en alta definición.")
        ],
        "en": [
            ("badge", "Passport or National ID", "Identification document required for tandem flight registration."),
            ("hiking", "Comfortable closed sneakers", "Secure footwear essential for the takeoff run and smooth landing."),
            ("air", "Windbreaker or light jacket", "Coastal cliff launch sites (Cerro Maldito / Supay) are windy and fresh."),
            ("wb_sunny", "Sunglasses & sunscreen", "High solar radiation while gliding above the desert coastline."),
            ("payments", "Cash for park entrance", "SERNANP reserve gate fee (S/ 11 adults) paid in Peruvian Soles cash."),
            ("photo_camera", "Phone or camera with strap", "Tandem flights include high-definition action photos and video.")
        ]
    },
    "cultura": {
        "es": [
            ("hiking", "Zapatillas cómodas para caminar", "Los sitios arqueológicos y bodegas cuentan con senderos de tierra y adoquines."),
            ("wb_sunny", "Gorro, bloqueador y lentes de sol", "Ica y Pisco tienen clima soleado y caluroso todo el año."),
            ("water_drop", "Botella de agua", "Mantén la hidratación durante las visitas y recorridos guiados."),
            ("payments", "Efectivo para compras y degustaciones", "Para adquirir botellas de pisco artesanal, vinos o souvenirs locales."),
            ("photo_camera", "Cámara o celular", "Arquitectura inca y lagares coloniales con gran valor fotográfico e histórico.")
        ],
        "en": [
            ("hiking", "Comfortable walking shoes", "Archaeological ruins and wineries have cobblestone, dirt, and stone pathways."),
            ("wb_sunny", "Sun hat, sunscreen & sunglasses", "Ica and Pisco enjoy sunny, warm desert weather year-round."),
            ("water_drop", "Water bottle", "Stay hydrated during guided historical walks and cellar tours."),
            ("payments", "Cash for tastings and souvenirs", "Helpful for purchasing artisanal pisco bottles, wines, and local delicacies."),
            ("photo_camera", "Camera or smartphone", "Colonial lagares and Inca adobe architecture offer rich photo opportunities.")
        ]
    },
    "traslados": {
        "es": [
            ("badge", "DNI o Pasaporte", "Documento de identificación para registros en ruta y controles de tránsito."),
            ("checkroom", "Ropa cómoda de viaje", "Viste prendas confortables para trayectos interurbanos en vehículo climatizado."),
            ("battery_charging_full", "Cargador y audífonos", "Nuestros vehículos cuentan con tomas USB para cargar tus dispositivos."),
            ("water_drop", "Bebida o snacks personales", "Para disfrutar durante las paradas y el viaje por la carretera Panamericana.")
        ],
        "en": [
            ("badge", "Passport or ID", "Personal identification for highway checkpoints and hotel check-ins."),
            ("checkroom", "Comfortable travel clothing", "Dress in comfortable layers for highway journeys in air-conditioned vehicles."),
            ("battery_charging_full", "Phone charger & headphones", "Our modern vehicles feature USB ports to keep your electronics charged."),
            ("water_drop", "Water & snacks", "Enjoy refreshments during highway stops and your scenic drive along the coast.")
        ]
    }
}

# ==========================================
# MASTER HTML TEMPLATE FOR INDIVIDUAL TOURS
# ==========================================

# Responsive images: optimize_images.py writes img/w/<name>-<width>.webp variants.
def img_variants(image):
    name = os.path.splitext(os.path.basename(image))[0]
    matched = []
    for p in glob.glob(f"img/w/{name}-*.webp"):
        base = os.path.basename(p)
        prefix, suffix = base.rsplit("-", 1)
        if prefix == name and suffix[:-5].isdigit():
            matched.append(int(suffix[:-5]))
    return name, sorted(matched)



def img_attrs(root_prefix, image, sizes):
    """src/srcset/sizes attributes for an <img>, falling back to the original file."""
    name, widths = img_variants(image)
    if not widths:
        return f'src="{root_prefix}{image}"'
    srcset = ", ".join(f"{root_prefix}img/w/{name}-{w}.webp {w}w" for w in widths)
    return f'src="{root_prefix}img/w/{name}-{widths[-1]}.webp" srcset="{srcset}" sizes="{sizes}"'


# Hero photo card: the whole 1280px container (same sizes as the homepage hero).
HERO_SIZES = "(min-width: 1344px) 1280px, calc(100vw - 2rem)"


def hero_slideshow(root_prefix, slides, label):
    """Hero photo-card slideshow: slides is a list of (image, alt); js/hero-slider.js cross-fades them."""
    imgs = []
    for idx, (image, alt) in enumerate(slides):
        if idx == 0:
            imgs.append(f'                <img class="hero-slide is-active" {img_attrs(root_prefix, image, HERO_SIZES)} width="1264" height="848" alt="{alt}" fetchpriority="high" decoding="async" />')
        else:
            imgs.append(f'                <img class="hero-slide" {img_attrs(root_prefix, image, HERO_SIZES)} width="1264" height="848" alt="{alt}" loading="lazy" decoding="async" />')
    joined = "\n".join(imgs)
    return f'''<div class="hero-slider absolute inset-0 w-full h-full overflow-hidden" aria-label="{label}">
{joined}
            </div>'''


def img_preload(root_prefix, image):
    name, widths = img_variants(image)
    if not widths:
        return ""
    srcset = ", ".join(f"{root_prefix}img/w/{name}-{w}.webp {w}w" for w in widths)
    return f'<link rel="preload" as="image" imagesrcset="{srcset}" imagesizes="{HERO_SIZES}" fetchpriority="high" />'


# Hero slideshow photos of tours.html / en/tours.html
TOURS_INDEX_HERO_GALLERY = [
    "img/reserva-nacional-paracas.jpg", "img/islas-ballestas.jpg", "img/huacachina.jpg",
    "img/buceo.jpg", "img/parapente.jpg", "img/trekking.jpg",
]

# Extra hero slideshow photos per tour (only photos of that tour or the same place).
# A tour's own "hero_gallery" (with alt texts, see trekking) takes precedence;
# tours missing here show just their main photo.
HERO_GALLERIES = {
    "islas-ballestas": ["img/islas-ballestas.jpg", "img/ballestas-y-reserva-full-day.jpg"],
    "reserva-nacional-paracas": ["img/reserva-nacional-paracas.jpg", "img/trekking-4.jpg", "img/caminata-paracas.jpg"],
    "ballestas-y-reserva-full-day": ["img/ballestas-y-reserva-full-day.jpg", "img/islas-ballestas.jpg", "img/reserva-nacional-paracas.jpg"],
    "buggies-sandboard-huacachina": ["img/huacachina.jpg"],
    "paracas-huacachina-full-day": ["img/huacachina.jpg", "img/islas-ballestas.jpg"],
    "buceo": ["img/buceo.jpg", "img/snorkel.jpg"],
    "kayak-paddle-paracas": ["img/kayak-paddle.jpg", "img/caminata-paracas.jpg"],
    "yakupark-paracas": ["img/yakupark.jpg", "img/kayak-paddle.jpg"],
    "mini-buggies-paracas": ["img/atv-gokart.jpg", "img/Atv-GoKart-Paracas.webp", "img/gokarts.webp"],
    "transporte-personalizado": ["img/reserva-nacional-paracas.jpg", "img/huacachina.jpg", "img/ruta-del-pisco.jpg", "img/tambo-colorado.jpg"],
}

# Bump when css/style.css or js/*.js change: the server caches them for a month.
ASSET_VERSION = "2026122403"

# Shared SVG snippet (WhatsApp mark from Simple Icons)
WA_ICON = '<svg class="w-5 h-5 fill-current shrink-0" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>'
template = """<!DOCTYPE html>
<html lang="{lang}">

<head>
    <meta charset="utf-8" />
    <script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
    <link rel="icon" type="image/webp" href="{root_prefix}img/SolyMar-ico.webp" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <!-- ===== SEO: META TITLE & DESCRIPTION ===== -->
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <meta name="author" content="SolyMar Paracas">
    <link rel="canonical" href="{canonical}">
    <link rel="alternate" hreflang="es" href="{canonical_es}">
    <link rel="alternate" hreflang="en" href="{canonical_en}">
    <link rel="alternate" hreflang="x-default" href="{canonical_es}">

    <!-- ===== OPEN GRAPH ===== -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:image" content="https://solymarparacas.com/{og_image}">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:locale" content="{locale}">
    <meta property="og:site_name" content="SolyMar Paracas">

    <!-- ===== TWITTER CARD ===== -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{desc}">
    <meta name="twitter:image" content="https://solymarparacas.com/{og_image}">
    <!-- ===== FIN SEO ===== -->
    <link rel="stylesheet" href="{root_prefix}css/style.css?v={asset_version}" />
    {hero_preload}

    <!-- ===== ESTRUCTURA DE DATOS (JSON-LD) PARA GOOGLE ===== -->
    <script type="application/ld+json">
    [
      {{
        "@context": "https://schema.org",
        "@type": "TouristTrip",
        "name": {json_h1},
        "description": {json_desc},
        "touristType": ["Adventure tourism", "Eco tourism", "Nature tourism"],
        "provider": {{
          "@type": "TravelAgency",
          "name": "SolyMar Paracas",
          "url": "https://solymarparacas.com/",
          "telephone": "+51 961 542 547",
          "address": {{
            "@type": "PostalAddress",
            "streetAddress": "El Chaco, Paracas",
            "addressLocality": "Paracas",
            "addressRegion": "Ica",
            "addressCountry": "PE"
          }}
        }},
        {offers_json}"image": [
          "https://solymarparacas.com/{image}"
        ]
      }},
      {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{
            "@type": "ListItem",
            "position": 1,
            "name": "{home_label}",
            "item": "{home_url}"
          }},
          {{
            "@type": "ListItem",
            "position": 2,
            "name": "{tours_index_label}",
            "item": "{tours_index_url}"
          }},
          {{
            "@type": "ListItem",
            "position": 3,
            "name": {json_h1},
            "item": "{canonical}"
          }}
        ]
      }}{faq_schema}
    ]
    </script>
</head>

<body class="font-sans bg-surface text-on-surface leading-relaxed antialiased overflow-x-hidden pt-16 pb-20 lg:pb-0">
    <nav id="header-placeholder"></nav>

    <main>
        <!-- Hero -->
        <section class="gutter pt-3">
            <div class="wrap">
                <nav aria-label="Breadcrumb" class="rise-in text-sm text-on-surface-variant px-2 pt-1 pb-4">
                    <a href="{home_link}" class="hover:text-primary hover:underline">{home_label}</a>
                    <span class="mx-2" aria-hidden="true">/</span>
                    <a href="{tours_link}" class="hover:text-primary hover:underline">{tours_index_label}</a>
                    <span class="mx-2" aria-hidden="true">/</span>
                    <span aria-current="page">{breadcrumb_title}</span>
                </nav>
                <div class="on-photo relative flex flex-col justify-end min-h-[500px] sm:min-h-[560px] lg:min-h-[max(480px,min(70dvh,660px))] overflow-hidden rounded-hero">
                    {hero_bg_html}
                    <div class="relative px-6 pt-28 pb-14 sm:px-10 lg:px-12 lg:pb-26">
                        <div class="photo-scrim absolute inset-0" aria-hidden="true"></div>
                        <div class="relative max-w-[720px]">
                            <h1 class="rise-in [--i:1] font-display text-display-lg text-primary mb-4 lg:mb-5 text-balance">{h1}</h1>
                            <p class="rise-in [--i:2] text-subheading font-light text-on-surface-variant max-w-[46ch] mb-6 lg:mb-7">{subtitle}</p>
                            <a data-book-link href="https://api.whatsapp.com/send?phone=+51961542547&text={whatsapp_text}" target="_blank" rel="noopener" class="btn rise-in [--i:3] w-full sm:w-fit">
                                {wa_icon}
                                <span>{sidebar_whatsapp_btn}</span>
                            </a>
                        </div>
                    </div>
                </div>

                <!-- Reserva: solapa el borde inferior de la foto, como la barra de la portada -->
                <div class="marigold relative z-10 -mt-6 lg:-mt-16 sm:mx-6 lg:mx-8 rounded-hero px-6 py-7 sm:p-8 lg:px-10">
                    <div class="flex flex-wrap items-baseline justify-between gap-x-8 gap-y-2 mb-6">
                        <h2 id="reservar-titulo" class="font-display text-heading-lg text-on-surface">{book_card_title}</h2>
                        <p class="text-sm text-on-surface-variant">{instant_reply_subtext}</p>
                    </div>
{booking_form}
                    <a id="reservar-sin-js" href="https://api.whatsapp.com/send?phone=+51961542547&text={whatsapp_text}" target="_blank" rel="noopener" class="btn w-full sm:w-fit">
                        {wa_icon}
                        <span>{sidebar_whatsapp_btn}</span>
                    </a>
                    <p class="mt-4 empty:hidden text-sm text-on-surface-variant [&_a]:underline [&_a]:underline-offset-4">{form_terms}</p>
                </div>
            </div>
        </section>

        <!-- Datos rápidos -->
        <section class="gutter pt-8 md:pt-10">
            <dl class="reveal wrap panel p-5 sm:p-8 grid grid-cols-2 gap-x-4 gap-y-5 sm:gap-x-6 sm:gap-y-7 md:grid-cols-4 lg:grid-cols-7">
                <div class="flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">schedule</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{qf_sched_sub}</dt>
                    <dd class="text-[0.9375rem] sm:text-base text-on-surface leading-snug">{qf_sched}</dd>
                </div>
                <div class="flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">timelapse</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{qf_dur_sub}</dt>
                    <dd class="text-[0.9375rem] sm:text-base text-on-surface leading-snug">{qf_dur}</dd>
                </div>
                <div class="flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">terrain</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{qf_type_sub}</dt>
                    <dd class="text-[0.9375rem] sm:text-base text-on-surface leading-snug">{qf_type}</dd>
                </div>
                <div class="flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">speed</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{qf_diff_sub}</dt>
                    <dd class="text-[0.9375rem] sm:text-base text-on-surface leading-snug">{qf_diff}</dd>
                </div>
                <div class="flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">record_voice_over</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{qf_guide_sub}</dt>
                    <dd class="text-[0.9375rem] sm:text-base text-on-surface leading-snug">{qf_guide}</dd>
                </div>
                <div class="flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">groups</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{qf_group_sub}</dt>
                    <dd class="text-[0.9375rem] sm:text-base text-on-surface leading-snug">{qf_group}</dd>
                </div>
                <div class="col-span-2 md:col-span-2 lg:col-span-1 flex flex-col gap-1">
                    <span class="material-symbols-outlined text-xl text-primary mb-1" aria-hidden="true">sell</span>
                    <dt class="order-last meta text-on-surface-variant leading-snug">{price_sub_label}</dt>
                    <dd class="font-medium text-[0.9375rem] sm:text-base text-on-surface leading-snug tabular-nums">{qf_price_badge}</dd>
                </div>
            </dl>
        </section>

        <!-- Detalles -->
        <section class="section">
            <div class="wrap grid grid-cols-1 lg:grid-cols-[1fr_400px] gap-12 md:gap-16">

                <div class="flex flex-col gap-12 md:gap-20 min-w-0">

                    <!-- Descripción -->
                    <div>
                        <h2 class="font-display text-heading-lg text-on-surface mb-7">{details_label}</h2>
                        <div class="flex flex-col gap-5 text-base md:text-lg text-on-surface-variant leading-relaxed max-w-[68ch]">
                            <p>{intro}</p>
                            <p>{intro_p2}</p>
                            <p>{intro_p3}</p>
                        </div>
                        <ul class="flex flex-wrap gap-x-7 gap-y-3 mt-8 text-sm text-on-surface">
                            <li class="inline-flex items-center gap-2"><span class="material-symbols-outlined text-primary" aria-hidden="true">verified</span>{trust_badge_guide}</li>
                            <li class="inline-flex items-center gap-2"><span class="material-symbols-outlined text-primary" aria-hidden="true">event_available</span>{trust_badge_cancel}</li>
                            <li class="inline-flex items-center gap-2"><span class="material-symbols-outlined text-primary" aria-hidden="true">directions_bus</span>{trust_badge_bus}</li>
                        </ul>
                    </div>

                    <!-- Lo más destacado -->
                    <div>
                        <h2 class="font-display text-heading-lg text-on-surface mb-8">{why_title}</h2>
                        <ul class="fill-row grid grid-cols-1 gap-4 sm:grid-cols-2">
{why_items_html}
                        </ul>
                    </div>

                    <!-- Punto de encuentro -->
                    <div class="reveal panel p-5 sm:p-10">
                        <h2 class="font-display text-heading-sm text-on-surface mb-5 flex items-center gap-3">
                            <span class="material-symbols-outlined text-3xl text-primary" aria-hidden="true">location_on</span>
                            {meeting_card_title}
                        </h2>
                        <div class="flex flex-col gap-4 text-on-surface-variant leading-relaxed max-w-[68ch]">
                            <p>{meeting_hotel_text}</p>
                            <p>{meeting_office_text}</p>
                        </div>
                        <div class="mt-7 bg-surface rounded-chip p-5">
                            <p class="font-medium text-on-surface flex items-center gap-2 mb-1">
                                <span class="material-symbols-outlined text-primary" aria-hidden="true">departure_board</span>
                                {bus_connection_title}
                            </p>
                            <p class="text-sm text-on-surface-variant leading-relaxed max-w-[68ch]">{bus_connection_text}</p>
                        </div>
                    </div>

                    <!-- Qué llevar -->
                    <div>
                        <h2 class="font-display text-heading-lg text-on-surface mb-8">{what_to_bring_title}</h2>
                        <div class="fill-row grid grid-cols-1 gap-4 sm:grid-cols-2">
{what_to_bring_html}
                        </div>
                    </div>

                    <!-- Opiniones -->
                    <div>
                        <h2 class="font-display text-heading-lg text-on-surface mb-8">{reviews_title}</h2>
                        <figure class="max-w-[60ch]">
                            <blockquote class="font-display text-heading-sm md:text-heading text-on-surface">&ldquo;{featured_review_text}&rdquo;</blockquote>
                            <figcaption class="mt-5 flex flex-wrap items-center gap-x-3 gap-y-1 text-sm">
                                <span class="text-on-surface text-base">{featured_review_author}</span>
                                <span class="inline-flex items-center gap-1 text-on-surface-variant"><span class="material-symbols-outlined text-base" aria-hidden="true">verified</span>{verified_booking_label}</span>
                                <span class="text-on-surface-variant">{featured_review_date}</span>
                            </figcaption>
                        </figure>
                    </div>

                </div>

                <!-- Precio e incluidos -->
                <aside class="lg:flex lg:flex-col">
                    <div class="panel p-5 sm:p-9 flex flex-col gap-7 lg:sticky lg:bottom-8 lg:mt-auto">

                        <div>
                            <p class="flex flex-wrap items-center justify-between gap-2 meta">
                                <span class="text-on-surface">{sidebar_guarantee_badge}</span>
                                <span class="text-on-surface-variant">{sidebar_small_group_badge}</span>
                            </p>
                            {sidebar_price_block}
                            <p class="text-sm text-on-surface-variant mt-1">{per_person_no_fees_label}</p>
                        </div>

                        <div>
                            <h2 class="font-display text-subheading text-on-surface mb-4">{whats_included_label}</h2>
                            <ul class="flex flex-col gap-3 text-[0.9375rem]">
{included_html}{excluded_html}
                            </ul>
                        </div>

                        <ul class="flex flex-col gap-2.5 text-sm">
                            <li class="flex items-start gap-2.5 text-on-surface"><span class="material-symbols-outlined text-lg text-primary" aria-hidden="true">event_available</span>{cancel_guarantee_text}</li>
                            <li class="flex items-start gap-2.5 text-on-surface"><span class="material-symbols-outlined text-lg text-primary" aria-hidden="true">cloud_sync</span>{weather_guarantee_text}</li>
                            <li class="flex items-start gap-2.5 text-on-surface-variant"><span class="material-symbols-outlined text-lg text-primary" aria-hidden="true">credit_card</span>{payment_methods_text}</li>
                        </ul>

                        <a data-book-link href="https://api.whatsapp.com/send?phone=+51961542547&text={whatsapp_text}" target="_blank" rel="noopener" class="btn w-full">
                            {wa_icon}
                            <span>{sidebar_whatsapp_btn}</span>
                        </a>

                        <div class="text-sm">
                            <p class="text-on-surface-variant mb-3">{alt_contacts_label}</p>
                            <div class="flex flex-wrap gap-x-6 gap-y-2">
                                <a href="mailto:reservas@solymarparacas.com?subject=Booking%20Inquiry:%20{mail_subject_encoded}&body={mail_body_encoded}" class="inline-flex items-center gap-1.5 link">
                                    <span class="material-symbols-outlined text-lg" aria-hidden="true">mail</span>{email_btn_label}
                                </a>
                                <a href="https://instagram.com/solymarparacas" target="_blank" rel="noopener" class="inline-flex items-center gap-1.5 link">
                                    <svg class="w-4 h-4 fill-current" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
                                    Instagram DM
                                </a>
                            </div>
                        </div>

                        <p class="text-sm">
                            <strong class="block font-medium text-on-surface">{schedule_callout_main}</strong>
                            <span class="text-on-surface-variant">{schedule_label}</span>
                        </p>

                    </div>
                </aside>

            </div>
        </section>

{faq_section_html}
        <!-- Tours relacionados -->
        <section class="section">
            <div class="wrap">
                <h2 class="font-display text-display text-on-surface mb-8 md:mb-10 text-balance">{related_title}</h2>
                <div class="sm:max-lg:fill-card grid grid-cols-1 gap-x-6 gap-y-10 lg:gap-x-8 sm:grid-cols-2 lg:grid-cols-3">
{related_html}                </div>
            </div>
        </section>

        <!-- Por qué elegirnos -->
        <section class="section">
            <div class="wrap grid grid-cols-1 gap-8 lg:grid-cols-12 lg:items-center lg:gap-16">
                <h2 class="lg:col-span-5 font-display text-display text-on-surface text-balance">{why_choose_us_label}</h2>
                <ul class="lg:col-span-7 grid grid-cols-1 gap-4 sm:grid-cols-2">
                    <li class="flex gap-4 panel p-5 sm:flex-col sm:p-6">
                        <span class="material-symbols-outlined text-3xl text-primary shrink-0" aria-hidden="true">shield</span>
                        <div><h3 class="font-display text-subheading text-on-surface mb-1">{val_prop_1_title}</h3><p class="text-on-surface-variant leading-relaxed">{val_prop_1_desc}</p></div>
                    </li>
                    <li class="flex gap-4 panel p-5 sm:flex-col sm:p-6">
                        <span class="material-symbols-outlined text-3xl text-primary shrink-0" aria-hidden="true">record_voice_over</span>
                        <div><h3 class="font-display text-subheading text-on-surface mb-1">{val_prop_2_title}</h3><p class="text-on-surface-variant leading-relaxed">{val_prop_2_desc}</p></div>
                    </li>
                    <li class="flex gap-4 panel p-5 sm:flex-col sm:p-6">
                        <span class="material-symbols-outlined text-3xl text-primary shrink-0" aria-hidden="true">location_on</span>
                        <div><h3 class="font-display text-subheading text-on-surface mb-1">{val_prop_3_title}</h3><p class="text-on-surface-variant leading-relaxed">{val_prop_3_desc}</p></div>
                    </li>
                    <li class="flex gap-4 panel p-5 sm:flex-col sm:p-6">
                        <span class="material-symbols-outlined text-3xl text-primary shrink-0" aria-hidden="true">verified_user</span>
                        <div><h3 class="font-display text-subheading text-on-surface mb-1">{val_prop_4_title}</h3><p class="text-on-surface-variant leading-relaxed">{val_prop_4_desc}</p></div>
                    </li>
                </ul>
            </div>
        </section>

        <!-- Reserva final -->
        <section class="py-20 md:py-24 gutter">
            <div class="wrap reveal marigold rounded-card lg:rounded-hero px-5 py-10 sm:px-12 md:py-20">
                <div class="max-w-[680px]">
                    <p class="meta mb-4">{cta_kicker}</p>
                    <h2 class="font-display text-display mb-5 md:mb-6 text-balance">{cta_title}</h2>
                    <p class="text-subheading font-light mb-10 max-w-[52ch]">{cta_desc}</p>
                    <div class="flex flex-col sm:flex-row sm:items-center gap-4 sm:gap-6">
                        <a data-book-link href="https://api.whatsapp.com/send?phone=+51961542547&text={whatsapp_text}" target="_blank" rel="noopener" class="btn">
                            {wa_icon}
                            <span>{cta_button_label}</span>
                        </a>
                        <a href="mailto:reservas@solymarparacas.com?subject=Booking%20Inquiry:%20{mail_subject_encoded}&body={mail_body_encoded}" class="btn btn-outline">
                            <span class="material-symbols-outlined text-lg" aria-hidden="true">mail</span>
                            <span>{email_btn_label}</span>
                        </a>
                    </div>
                    <p class="text-sm text-on-surface-variant mt-8">{cta_guarantee_footer}</p>
                </div>
            </div>
        </section>
    </main>

    <!-- Reserva fija en móvil -->
    <div id="mobile-book-bar" class="fixed inset-x-0 bottom-0 z-[900] lg:hidden flex items-center justify-between gap-4 bg-surface-container-low rounded-t-card px-4 pt-3 pb-[max(0.75rem,env(safe-area-inset-bottom))]">
        <div class="min-w-0">
            <p class="text-xs text-on-surface-variant truncate">{price_sub_label}</p>
            <p class="font-display text-lg text-on-surface leading-tight whitespace-nowrap tabular-nums">{bar_price}</p>
        </div>
        <a data-book-link href="https://api.whatsapp.com/send?phone=+51961542547&text={whatsapp_text}" target="_blank" rel="noopener" class="btn btn-sm shrink-0">
            {wa_icon}
            <span>{sidebar_whatsapp_btn}</span>
        </a>
    </div>

    <footer class="footer"></footer>

    <script src="{root_prefix}js/header.js?v={asset_version}" defer></script>
    <script src="{root_prefix}js/footer.js?v={asset_version}" defer></script>
    <script src="{root_prefix}js/booking.js?v={asset_version}" defer onerror="document.getElementById('reservar').remove()"></script>
    {hero_slider_js}
</body>

</html>
"""

# ==========================================
# COMMON DICTIONARY
# ==========================================

common = {
    "es": {
        "home_label": "Inicio",
        "home_url": "https://solymarparacas.com/",
        "tours_index_label": "Tours",
        "tours_index_url": "https://solymarparacas.com/tours",
        "home_link": "./",
        "tours_link": "tours",
        "details_label": "Detalles de la experiencia",
        "book_card_title": "Reservar tour",
        "price_sub_label": "Por persona",
        "per_person_no_fees_label": "Por persona · Sin cargos ocultos",
        "whats_included_label": "Qué incluye",
        "sidebar_guarantee_badge": "Salida diaria garantizada",
        "sidebar_small_group_badge": "Grupo reducido",
        "sidebar_whatsapp_btn": "Reservar por WhatsApp",
        "form_first": "Nombre",
        "form_last": "Apellido",
        "form_date": "Fecha del tour",
        "form_option": "Opción",
        "form_adults": "Adultos",
        "form_has_kids": "Viajan niños",
        "form_kids": "Niños (5 a 16 años)",
        "form_kids_note": "Desde los 17 pagan como adultos. Menores de 5: consultar.",
        "form_return": "Retorno a Paracas (+S/ {price} por persona)",
        "form_less": "Quitar uno",
        "form_more": "Añadir uno",
        "form_terms": 'Al reservar aceptas los <a href="terminos">Términos</a> y la <a href="reembolsos">Política de reembolsos</a>.',
        "instant_reply_subtext": "Respuesta inmediata y confirmación de fecha",
        "alt_contacts_label": "¿No usas WhatsApp? Escríbenos aquí",
        "email_btn_label": "Enviar email",
        "schedule_callout_main": "Horario de salida",
        "cancel_guarantee_text": "Cambio de fecha gratis avisando 24h antes",
        "weather_guarantee_text": "Reprogramación si el clima impide la salida",
        "payment_methods_text": "Paga con tarjeta por link seguro o efectivo",
        "trust_badge_guide": "Guías locales certificados",
        "trust_badge_cancel": "Cambio de fecha con 24h",
        "trust_badge_bus": "Regreso a tiempo para buses nocturnos",
        "meeting_card_title": "Punto de encuentro y conexión de buses",
        "meeting_hotel_text": "<strong>Recojo gratuito en hotel:</strong> Te recogemos directamente en tu hotel u hostal en Paracas / El Chaco.",
        "meeting_office_text": "<strong>Oficina central:</strong> Si te hospedas fuera del centro o llegas con maletas antes del tour, te esperamos en nuestra oficina en el malecón El Chaco: <a href='https://maps.google.com/?q=SolyMar+Paracas+Peru' target='_blank' rel='noopener' class='link ml-1'>SolyMar Paracas (Google Maps)</a>",
        "bus_connection_title": "¿Tomas un bus nocturno esa misma noche?",
        "bus_connection_text": "Nuestros horarios están planificados para que regreses al pueblo con tiempo de sobra para cenar o abordar tu bus nocturno a Lima, Huacachina o Arequipa (Cruz del Sur, Peru Hop). ¡Puedes dejar tu equipaje en custodia gratuita en nuestra oficina!",
        "what_to_bring_title": "Qué llevar",
        "related_title": "También te puede interesar",
        "reviews_title": "La experiencia de nuestros clientes",
        "verified_booking_label": "Reserva verificada",
        "featured_review_text": "Excelente servicio de inicio a fin. Todo muy puntual, el guía fue súper atento y las vistas son increíbles. 100% recomendados en Paracas.",
        "featured_review_author": "Carlos Rodríguez",
        "featured_review_date": "Reseña reciente",
        "why_choose_us_label": "Por qué elegir SolyMar Paracas",
        "val_prop_1_title": "Seguridad garantizada",
        "val_prop_1_desc": "Equipos modernos y chalecos homologados para tu total tranquilidad.",
        "val_prop_2_title": "Guías locales expertos",
        "val_prop_2_desc": "Guías bilingües certificados apasionados por la fauna marina, el desierto y la historia.",
        "val_prop_3_title": "Oficina en El Chaco",
        "val_prop_3_desc": "Te recibimos en el malecón de Paracas y te atendemos por WhatsApp antes y después del tour.",
        "val_prop_4_title": "Garantías flexibles",
        "val_prop_4_desc": "Cambia tu fecha gratis avisando 24h antes. Si el clima impide la salida, reprogramamos.",
        "cta_kicker": "Cupos limitados por turno",
        "cta_title": "¿Listo para comenzar tu aventura en Paracas?",
        "cta_desc": "Escríbenos hoy mismo para asegurar tus espacios. Coordinamos tu reserva en minutos con total flexibilidad.",
        "cta_button_label": "Reservar por WhatsApp",
        "cta_guarantee_footer": "Paga con tarjeta mediante enlace seguro o en efectivo al llegar · Cambio de fecha sin costo avisando 24h antes",
        "locale": "es_PE"
    },
    "en": {
        "home_label": "Home",
        "home_url": "https://solymarparacas.com/en/",
        "tours_index_label": "Tours",
        "tours_index_url": "https://solymarparacas.com/en/tours",
        "home_link": "./",
        "tours_link": "tours",
        "details_label": "Adventure details",
        "book_card_title": "Book tour",
        "price_sub_label": "Per person",
        "per_person_no_fees_label": "Per person · No hidden booking fees",
        "whats_included_label": "What's included",
        "sidebar_guarantee_badge": "Guaranteed daily departure",
        "sidebar_small_group_badge": "Small group",
        "sidebar_whatsapp_btn": "Book on WhatsApp",
        "form_first": "First name",
        "form_last": "Last name",
        "form_date": "Tour date",
        "form_option": "Option",
        "form_adults": "Adults",
        "form_has_kids": "Travelling with children",
        "form_kids": "Children (5 to 16 years)",
        "form_kids_note": "From age 17 they pay as adults. Under 5: please ask us.",
        "form_return": "Return to Paracas (+S/ {price} per person)",
        "form_less": "Remove one",
        "form_more": "Add one",
        "form_terms": 'By booking you accept the <a href="terminos">Terms</a> and the <a href="reembolsos">refund policy</a>.',
        "instant_reply_subtext": "Instant reply & date confirmation in English",
        "alt_contacts_label": "Don't use WhatsApp? Reach out here",
        "email_btn_label": "Send email",
        "schedule_callout_main": "Departure schedule",
        "cancel_guarantee_text": "Free date change with 24h notice",
        "weather_guarantee_text": "Rescheduling if weather prevents departure",
        "payment_methods_text": "Pay by card via secure link or cash on arrival",
        "trust_badge_guide": "Certified bilingual guides",
        "trust_badge_cancel": "Date change with 24h notice",
        "trust_badge_bus": "Back in time for evening night buses",
        "meeting_card_title": "Meeting point & bus connections",
        "meeting_hotel_text": "<strong>Free hotel pick-up:</strong> Complimentary pick-up from any hotel, hostel, or Airbnb in Paracas town / El Chaco area.",
        "meeting_office_text": "<strong>Central meeting office:</strong> If you are staying outside the center or arriving with luggage before the tour, meet us at our boardwalk office: <a href='https://maps.google.com/?q=SolyMar+Paracas+Peru' target='_blank' rel='noopener' class='link ml-1'>SolyMar Paracas (Google Maps)</a>",
        "bus_connection_title": "Catching an evening night bus?",
        "bus_connection_text": "All our day and afternoon tours are timed so you return with plenty of time for dinner or to catch your evening night bus (Cruz del Sur, Peru Hop) to Lima, Huacachina, or Arequipa. Free luggage storage is available at our office!",
        "what_to_bring_title": "What to bring",
        "related_title": "You may also like",
        "reviews_title": "Loved by travelers worldwide",
        "verified_booking_label": "Verified booking",
        "featured_review_text": "Incredible experience with SolyMar! Booking was super easy, guides spoke great English, and the scenery was breathtaking. The best operator in Paracas!",
        "featured_review_author": "Sarah Johnson, USA",
        "featured_review_date": "Recent review",
        "why_choose_us_label": "Why book with SolyMar Paracas",
        "val_prop_1_title": "Safety first",
        "val_prop_1_desc": "Modern equipment and certified guides for total peace of mind.",
        "val_prop_2_title": "Expert local guides",
        "val_prop_2_desc": "Friendly bilingual guides sharing historical facts, desert geology, and spotting hidden wildlife.",
        "val_prop_3_title": "Office in El Chaco",
        "val_prop_3_desc": "Visit us on the Paracas boardwalk or message us on WhatsApp before and after your tour.",
        "val_prop_4_title": "Flexible guarantees",
        "val_prop_4_desc": "Change your date for free with 24h notice. If weather prevents departure, we reschedule.",
        "cta_kicker": "Limited spots per departure",
        "cta_title": "Ready to start your Paracas adventure?",
        "cta_desc": "Get in touch with us today to secure your seats. We confirm your booking in minutes with flexible options!",
        "cta_button_label": "Book on WhatsApp",
        "cta_guarantee_footer": "Pay by card via secure payment link or cash on arrival · Free date change with 24h notice",
        "locale": "en_US"
    }
}

# ==========================================
# GENERATE INDIVIDUAL TOUR PAGES
# ==========================================

import html
import urllib.parse
import json
import os

# Related tours block on each tour page (same for ES and EN)
RELATED = {
    "islas-ballestas": ["buceo", "ballestas-y-reserva-full-day", "reserva-nacional-paracas"],
    "buceo": ["islas-ballestas", "kayak-paddle-paracas", "parapente"],
    "kayak-paddle-paracas": ["yakupark-paracas", "buceo", "islas-ballestas"],
    "yakupark-paracas": ["kayak-paddle-paracas", "islas-ballestas", "oasis-costa-rica-paracas"],
    "reserva-nacional-paracas": ["ballestas-y-reserva-full-day", "trekking", "mini-buggies-paracas"],
    "ballestas-y-reserva-full-day": ["reserva-nacional-paracas", "paracas-huacachina-full-day", "islas-ballestas"],
    "paracas-huacachina-full-day": ["buggies-sandboard-huacachina", "ballestas-y-reserva-full-day", "transporte-personalizado"],
    "buggies-sandboard-huacachina": ["paracas-huacachina-full-day", "desierto-california-sandboard", "ruta-del-pisco-bodegas-ica"],
    "mini-buggies-paracas": ["desierto-california-sandboard", "trekking", "reserva-nacional-paracas"],
    "trekking": ["trekking-oasis-paracas", "reserva-nacional-paracas", "sunset-desierto-paracas"],
    "parapente": ["trekking", "reserva-nacional-paracas", "buceo"],
    "ruta-del-pisco-bodegas-ica": ["tambo-colorado", "buggies-sandboard-huacachina", "transporte-personalizado"],
    "tambo-colorado": ["ruta-del-pisco-bodegas-ica", "transporte-personalizado", "reserva-nacional-paracas"],
    "desierto-california-sandboard": ["oasis-costa-rica-paracas", "sunset-desierto-paracas", "mini-buggies-paracas"],
    "oasis-costa-rica-paracas": ["oasis-moron", "desierto-california-sandboard", "kayak-paddle-paracas"],
    "oasis-moron": ["oasis-costa-rica-paracas", "trekking-oasis-paracas", "ruta-del-pisco-bodegas-ica"],
    "trekking-oasis-paracas": ["trekking", "oasis-costa-rica-paracas", "oasis-moron"],
    "sunset-desierto-paracas": ["cena-desierto-paracas", "desierto-california-sandboard", "trekking"],
    "cena-desierto-paracas": ["sunset-desierto-paracas", "oasis-costa-rica-paracas", "transporte-personalizado"],
    "transporte-personalizado": ["paracas-huacachina-full-day", "ruta-del-pisco-bodegas-ica", "tambo-colorado"],
}

# Category names of the cards and filter pills (js/home.js): the keys are the tours' "category".
filter_labels = {
    "es": {"": "Todos", "mar": "Mar", "desierto": "Desierto", "aire": "Aire", "cultura": "Cultura", "traslados": "Traslados"},
    "en": {"": "All", "mar": "Sea", "desierto": "Desert", "aire": "Air", "cultura": "Culture", "traslados": "Transfers"},
}

# Orden de tours.html y del sistema de reservas: los más populares primero, mezclando categorías. También da a cada
# tarjeta su "Experiencia NN". Un tour que falte aquí detiene la generación.
sorted_tours = [
    "islas-ballestas",
    "reserva-nacional-paracas",
    "desierto-california-sandboard",
    "ballestas-y-reserva-full-day",
    "oasis-costa-rica-paracas",
    "mini-buggies-paracas",
    "buggies-sandboard-huacachina",
    "sunset-desierto-paracas",
    "paracas-huacachina-full-day",
    "parapente",
    "oasis-moron",
    "buceo",
    "kayak-paddle-paracas",
    "trekking-oasis-paracas",
    "ruta-del-pisco-bodegas-ica",
    "trekking",
    "yakupark-paracas",
    "cena-desierto-paracas",
    "tambo-colorado",
    "transporte-personalizado",
]
assert sorted(sorted_tours) == sorted(tours_formatted), "sorted_tours no coincide con tours"

# Los más reservados según el dueño; llevan la etiqueta marigold en tours.html.
MOST_BOOKED = {"islas-ballestas", "reserva-nacional-paracas"}


def tour_whatsapp_text(h1, lang):
    if lang == "en":
        return urllib.parse.quote(f"Hi! I'd like to book the {h1}. Date: ___ · People: ___")
    return urllib.parse.quote(f"Hola! Quiero reservar el tour {h1}. Fecha: ___ · Personas: ___")


def tour_card(tour_key, lang, root_prefix, heading, with_desc=False, layout=""):
    """Tour card of the tours index and the related-tours block. The title link covers the whole card, so
    the WhatsApp link can sit beside it. layout: "wide" (two columns), "beside" (next to the wide one, same photo height) or "panel" (full row)
    on desktop, unfiltered."""
    tour_info = tours_formatted[tour_key]
    h1 = tour_info[lang]["h1"]
    cat = tour_info["category"]
    if tour_info.get("quote_only"):
        price_badge = "Cotizar" if lang == "es" else "Get a Quote"
    else:
        price_badge = f"{tours_index_texts[lang]['from_label']} {tour_info['price']} ({PRICE_USD_MAP[tour_key]})"
    number = f"{'Experience' if lang == 'en' else 'Experiencia'} {sorted_tours.index(tour_key) + 1:02d}"
    desc_html = f"""
                        <p class="text-[0.9375rem] text-on-surface-variant leading-relaxed line-clamp-3 max-w-[60ch]">{tour_info[lang]['desc']}</p>""" if with_desc else ""
    top_badge = f'<p class="badge marigold">{"Most booked" if lang == "en" else "Más reservado"}</p>' if with_desc and tour_key in MOST_BOOKED else ""
    card_class = {"wide": " lg:not-in-data-filtered:col-span-2", "panel": " lg:not-in-data-filtered:wide-panel"}.get(layout, "")
    photo_class = " lg:not-in-data-filtered:h-(--photo-wide-h)" if layout in ("wide", "beside") else ""
    # sizes="auto": al filtrar, una tarjeta puede pasar a ocupar la fila entera y necesita una foto más grande.
    # "beside" recorta los lados de la foto: pide el ancho que da su alto, no el de la tarjeta.
    sizes = f"{'' if layout == 'beside' else 'auto, '}(min-width: 1024px) {dict(wide='66vw', panel='66vw', beside='656px').get(layout, '33vw')}, (min-width: 640px) 50vw, calc(100vw - 2rem)"
    book = common[lang]["sidebar_whatsapp_btn"]
    return f"""                <article data-category="{cat}" class="reveal group relative flex flex-col gap-4{card_class}">
                    <div class="photo aspect-4/3 sm:aspect-auto sm:h-64 lg:h-72{photo_class}">
                        <img {img_attrs(root_prefix, tour_info['image'], sizes)} width="1264" height="848" alt="{h1}" loading="lazy" decoding="async" />
                    </div>
                    <div class="flex flex-1 flex-col gap-2">
                        <div class="flex flex-wrap items-center gap-x-3 gap-y-1"><p class="meta text-primary">{number} · {filter_labels[lang][cat]}</p>{top_badge}</div>
                        <{heading} class="font-display text-heading-sm{' lg:text-heading' if layout in ('wide', 'panel') else ''} text-on-surface"><a href="{tour_info['filename'].removesuffix('.html')}" class="after:absolute after:inset-0 group-hover:underline decoration-1 underline-offset-4">{h1}</a></{heading}>{desc_html}
                        <div class="card-foot"><a href="https://api.whatsapp.com/send?phone=+51961542547&text={tour_whatsapp_text(h1, lang)}" target="_blank" rel="noopener" aria-label="{book}: {h1}" class="btn btn-sm relative z-10">{WA_ICON}{book}</a><p class="price">{price_badge}</p></div>
                    </div>
                </article>
"""


tours_index_texts = {
    "es": {
        "title": "Precios de tours en Paracas e Ica | SolyMar",
        "desc": "Compara tours en Paracas, Pisco e Ica: Islas Ballestas, Reserva Nacional, dunas, oasis, Huacachina, buceo y más. Precio, horario y qué incluye cada uno.",
        "h1": "Precios de tours en Paracas, Pisco e Ica",
        "subtitle": "Compara la lista completa por precio y elige entre mar, desierto, aire y cultura. Somos SolyMar, tu agencia local en Paracas.",
        "from_label": "Desde",
        "view_details_label": "Ver Detalles",
        "cta_title": "¿No sabes cuál elegir?",
        "cta_desc": "Escríbenos por WhatsApp y te ayudamos a diseñar un itinerario a tu medida en Paracas y los principales destinos de Ica.",
        "cta_button_label": "Escríbenos por WhatsApp",
        "whatsapp_text": "Hola!%20Quiero%20ayuda%20para%20armar%20mi%20itinerario%20de%20tours"
    },
    "en": {
        "title": "Paracas and Ica Tour Prices: Full List | SolyMar",
        "desc": "Compare tours in Paracas, Pisco and Ica: Ballestas Islands, National Reserve, dunes, oases, Huacachina, scuba diving and more. Price, times and inclusions.",
        "h1": "Paracas, Pisco & Ica Tour Prices",
        "subtitle": "Compare the full list by price and choose between sea, desert, air and culture. We are SolyMar, your local agency in Paracas.",
        "from_label": "From",
        "view_details_label": "View Details",
        "cta_title": "Unsure which tour to pick?",
        "cta_desc": "Message us on WhatsApp. Our local experts will help you design a customized itinerary for your trip to Paracas and Ica.",
        "cta_button_label": "Chat with us on WhatsApp",
        "whatsapp_text": "Hi!%20I'd%20like%20help%20planning%20my%20tours%20itinerary%20in%20Paracas"
    }
}

FIELD_CLASS = "field"
FIELD_LABEL_CLASS = "block meta text-on-surface"
STEP_CLASS = "btn btn-outline btn-sm size-12 shrink-0 px-0 text-xl leading-none"


def stepper(name, label, value, comm, note=""):
    note_id = f' aria-describedby="book-{name}-note"' if note else ""
    note_html = f'\n                        <p id="book-{name}-note" class="text-sm text-on-surface-variant sm:max-w-[24ch]">{note}</p>' if note else ""
    return f"""<div class="flex flex-col gap-2 sm:flex-row sm:items-end sm:gap-4">
                        <div>
                            <label for="book-{name}" class="{FIELD_LABEL_CLASS} mb-1.5">{label}</label>
                            <div class="flex items-center gap-2">
                                <button type="button" data-step="{name}" value="-1" aria-label="{label}: {comm['form_less']}" class="{STEP_CLASS}">−</button>
                                <input id="book-{name}" name="{name}" type="number" inputmode="numeric" required value="{value}"{note_id} class="{FIELD_CLASS} sm:w-20 [appearance:textfield] [&::-webkit-inner-spin-button]:appearance-none text-center tabular-nums" />
                                <button type="button" data-step="{name}" value="1" aria-label="{label}: {comm['form_more']}" class="{STEP_CLASS}">+</button>
                            </div>
                        </div>{note_html}
                    </div>"""


def booking_form(tour_key, lang):
    """Formulario #reservar; js/booking.js lo muestra, calcula con data-booking y arma el mensaje de WhatsApp."""
    tour = tours_formatted[tour_key]
    overrides = tour[lang].get("overrides", {})
    comm = common[lang] | overrides
    quote_only = tour.get("quote_only", False)
    tax = TAXES.get(tour_key)
    huacachina = bool(tax and tax["huacachina"])
    return_price = tour.get("return_price")
    options = [
        {"label": o[f"label_{lang}"], "price": float(o["price_val"]), "tax": o.get("tax"), "usd": o.get("usd"), "minPax": o.get("min_pax", 1), "noKids": o.get("no_kids", False), "minCharge": o.get("min_charge_pax"), "minGroup": o.get("min_group"), "kidsOnly": o.get("kids_only", False)}
        for o in tour.get("price_options", [])
    ]
    data = {
        "lang": lang,
        "title": tour[lang]["h1"],
        "category": tour["category"],
        "quoteOnly": quote_only,
        "price": float(tour["price_val"]),
        "usd": 0 if quote_only else int(PRICE_USD_MAP[tour_key].split()[-1]),
        "returnPrice": return_price,
        "minCharge": tour.get("min_charge_pax"),
        "group": tour.get("group_price"),
        "options": options,
        "kidsLabel": overrides.get("form_kids"),
        "tax": tax and {"adult": tax["adult"], "child": tax["child"]},
        "dunes": HUACACHINA_TAX if huacachina else None,
        # En inglés los adultos cuentan como extranjeros; en español no se sabe y se muestran las dos tasas.
        "adultDunes": HUACACHINA_TAX["foreign"] if huacachina and lang == "en" else None,
    }
    data_attr = html.escape(json.dumps(data, ensure_ascii=False))

    def checkbox(name, label):
        return f"""<label class="flex min-h-12 cursor-pointer items-center gap-3 text-on-surface sm:max-w-[26ch]">
                        <input name="{name}" type="checkbox" class="size-5 shrink-0 accent-primary" />
                        {label}
                    </label>"""

    def field(name, control):
        # En dos columnas, un último campo impar ocupa la fila entera.
        return f"""<div class="sm:max-lg:last:odd:col-span-2 lg:not-first:border-l lg:not-first:border-on-surface/25 lg:not-first:pl-5">
                        <label for="book-{name}" class="{FIELD_LABEL_CLASS}">{comm[f'form_{name}']}</label>
                        {control}
                    </div>"""

    fields = [
        field("first", f'<input id="book-first" name="first" type="text" autocomplete="given-name" required pattern=".*\\S.*" class="{FIELD_CLASS}" />'),
        field("last", f'<input id="book-last" name="last" type="text" autocomplete="family-name" required pattern=".*\\S.*" class="{FIELD_CLASS}" />'),
        field("date", f'<input id="book-date" name="date" type="date" required class="{FIELD_CLASS}" />'),
    ]
    if options:
        items = "".join(f'<option value="{i}">{html.escape(o["label"])}</option>' for i, o in enumerate(options))
        fields.append(field("option", f'<div class="relative"><select id="book-option" name="option" class="{FIELD_CLASS} appearance-none truncate pr-6">{items}</select><span class="material-symbols-outlined pointer-events-none absolute right-0 top-2.5" aria-hidden="true">expand_more</span></div>'))
    people = [
        stepper("adults", comm["form_adults"], 1, comm),
        checkbox("hasKids", comm["form_has_kids"]),
        '<div data-kids hidden>' + stepper("kids", comm["form_kids"], 0, comm, comm["form_kids_note"]) + "</div>",
    ]
    if return_price:
        people.append(checkbox("back", comm["form_return"].format(price=return_price)))
    row = "\n                    ".join
    return f"""                <form id="reservar" hidden aria-labelledby="reservar-titulo" data-booking="{data_attr}" class="flex scroll-mt-32 flex-col gap-4 sm:gap-6">
                    <div class="grid gap-x-6 gap-y-5 sm:grid-cols-2 lg:gap-x-5 lg:auto-cols-fr lg:grid-flow-col lg:grid-cols-none">
                    {row(fields)}
                    </div>
                    <div class="flex flex-col gap-4 sm:flex-row sm:flex-wrap sm:items-end sm:gap-x-8">
                    {row(people)}
                    </div>
                    <div class="mt-2 flex flex-col gap-6 lg:flex-row lg:items-end lg:justify-between">
                        <div data-summary aria-live="polite" class="grid gap-5 text-sm tabular-nums sm:grid-cols-[auto_1fr] sm:gap-x-14 lg:min-h-21"></div>
                        <button type="submit" class="btn w-full shrink-0 sm:w-fit">
                            {WA_ICON}
                            <span>{comm['sidebar_whatsapp_btn']}</span>
                        </button>
                    </div>
                </form>"""


for tour_key, tour_info in tours_formatted.items():
    cat = tour_info["category"]
    price_usd = PRICE_USD_MAP.get(tour_key, "")
    
    for lang in ["es", "en"]:
        root_prefix = "../" if lang == "en" else ""
        content = tour_info[lang]
        comm = common[lang] | content.get("overrides", {})
        
        
        # Build Why Items HTML
        why_items_html = ""
        for item in content["why_items"]:
            why_items_html += f"""                            <li class="reveal flex gap-4 panel p-5 sm:flex-col sm:p-6">
                                <span class="material-symbols-outlined text-3xl text-primary shrink-0" aria-hidden="true">{item['icon']}</span>
                                <div>
                                    <h3 class="font-display text-subheading text-on-surface mb-1">{item['title']}</h3>
                                    <p class="text-on-surface-variant leading-relaxed">{item['desc']}</p>
                                </div>
                            </li>
"""
        
        # Build Included HTML
        included_html = ""
        for inc in content["included"]:
            included_html += f"""                                <li class="flex items-start gap-2.5 text-on-surface">
                                    <span class="material-symbols-outlined text-lg text-primary shrink-0" aria-hidden="true">check</span>
                                    <span>{inc}</span>
                                </li>
"""
        
        # Build Excluded HTML
        excluded_html = ""
        for exc in content["excluded"]:
            excluded_html += f"""                                <li class="flex items-start gap-2.5 text-on-surface-variant">
                                    <span class="material-symbols-outlined text-lg text-primary shrink-0" aria-hidden="true">info</span>
                                    <span>{exc}</span>
                                </li>
"""
        
        # What to bring HTML
        bring_items = WHAT_TO_BRING.get(cat, WHAT_TO_BRING["desierto"])[lang]
        what_to_bring_html = ""
        for b_icon, b_title, b_desc in bring_items:
            what_to_bring_html += f"""                            <div class="flex items-start gap-4 panel p-5 sm:p-6">
                                <span class="material-symbols-outlined text-2xl text-primary shrink-0" aria-hidden="true">{b_icon}</span>
                                <div>
                                    <h3 class="font-medium text-on-surface mb-0.5">{b_title}</h3>
                                    <p class="text-sm text-on-surface-variant leading-relaxed">{b_desc}</p>
                                </div>
                            </div>
"""
        
        # Build FAQs HTML
        faq_section_html = ""
        faq_schema = ""
        if "faqs" in content:
            faq_section_html = f"""        <!-- Preguntas frecuentes -->
        <section class="section">
            <div class="wrap grid grid-cols-1 gap-8 lg:grid-cols-12 lg:gap-16">
                <h2 class="lg:col-span-4 lg:sticky lg:top-28 lg:self-start font-display text-display text-on-surface text-balance">{content['faq_title']}</h2>
                <div class="lg:col-span-8 flex flex-col gap-3">"""
            
            faq_schema_items = []
            for faq in content["faqs"]:
                faq_section_html += f"""
                            <details class="group panel px-5 sm:px-6">
                                <summary class="flex items-center justify-between gap-6 py-5 cursor-pointer list-none">
                                    <h3 class="text-base md:text-subheading text-on-surface group-open:text-primary">{faq['q']}</h3>
                                    <span class="material-symbols-outlined text-primary shrink-0 transition-transform group-open:rotate-45" aria-hidden="true">add</span>
                                </summary>
                                <p class="pb-6 sm:pr-8 text-on-surface-variant leading-relaxed max-w-[68ch]">{faq['a']}</p>
                            </details>"""
                
                # Build FAQ JSON-LD schema
                faq_schema_items.append(f"""      {{
        "@type": "Question",
        "name": {json.dumps(faq['q'])},
        "acceptedAnswer": {{
          "@type": "Answer",
          "text": {json.dumps(faq['a'])}
        }}
      }}""")
            
            faq_section_html += """
                </div>
            </div>
        </section>
"""
            
            if faq_schema_items:
                faq_schema = """,
      {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
    """ + ",\n".join(faq_schema_items) + """
        ]
      }"""
        
        # WhatsApp prefilled text
        whatsapp_text_encoded = tour_whatsapp_text(content["h1"], lang)
        
        # Mail prefilled
        mail_subj = f"Booking Inquiry: {content['h1']}"
        mail_body = f"Hi SolyMar Paracas!\\n\\nI would like to book: {content['h1']}\\nDate:\\nNumber of people:\\nHotel in Paracas:\\nQuestions:"
        mail_subj_enc = urllib.parse.quote(mail_subj)
        mail_body_enc = urllib.parse.quote(mail_body)
        
        # Clean canonical URL
        clean_filename = tour_info['filename'].removesuffix('.html')
        canonical_es = f"https://solymarparacas.com/{clean_filename}"
        canonical_en = f"https://solymarparacas.com/en/{clean_filename}"
        canonical = canonical_en if lang == "en" else canonical_es
        
        # Quick facts data
        qf_data = QUICK_FACTS.get(tour_key, {}).get(lang, {
            "sched": "Daily / Diarias", "sched_sub": "Check schedule",
            "dur": "2-3 Hours", "dur_sub": "Guided tour",
            "type": "Paracas Tour", "type_sub": "Nature & Adventure",
            "diff": "Easy", "diff_sub": "All levels",
            "guide": "Certified Guide", "guide_sub": "Bilingual pro",
            "group": "Small Group", "group_sub": "Personalized care"
        })
        
        # Pricing logic
        if tour_info.get("quote_only"):
            price_display = "Cotizar" if lang == "es" else "Get a Quote"
            price_sub = content.get("price_sub_label", "Tarifa por vehículo, según ruta" if lang == "es" else "Per vehicle, based on route")
            sidebar_price_block = f'<p class="font-display text-heading-lg text-on-surface mt-3">{price_display}</p>'
            qf_price_badge = price_display
            offers_json = ""
        else:
            price_display = tour_info["price"]
            price_sub = content.get("price_sub_label", comm["price_sub_label"])
            usd_str = f" ({price_usd})" if price_usd else ""
            sidebar_price_block = f'''<p class="flex flex-wrap items-baseline gap-x-2 mt-3">
                                <span class="font-display text-[3rem] leading-none tracking-[-0.02em] text-on-surface tabular-nums">{price_display}</span>
                                <span class="text-xl text-on-surface-variant tabular-nums">{usd_str}</span>
                            </p>'''
            qf_price_badge = f"{price_display}{usd_str}"
            offers_json = f'''"offers": {{
          "@type": "Offer",
          "price": "{tour_info['price_val']}",
          "priceCurrency": "{tour_info['price_cur']}",
          "priceValidUntil": "2027-12-31",
          "availability": "https://schema.org/InStock",
          "url": "{canonical}"
        }},
        '''
        
        # Review personalization (Sarah for trekking, Carlos for others)
        if tour_key == "trekking":
            rev_text = "The Golden Shadows Trek was the absolute highlight of my trip to Peru! Watching the sun set over the wild desert cliffs of Paracas with the ocean crashing below was breathtaking. Our guide spoke fluent English, knew the best photo angles, and made sure our small group was comfortable the entire way." if lang == "en" else "El Golden Shadows Trek fue lo más inolvidable de mi viaje a Paracas. Caminar por los acantilados viendo caer el sol sobre el mar dorado es una experiencia mágica. El guía nos tomó fotos increíbles y el ritmo fue perfecto."
            rev_author = "Sarah Johnson, Chicago, USA" if lang == "en" else "Sarah Johnson (EE. UU.)"
        else:
            rev_text = comm["featured_review_text"]
            rev_author = comm["featured_review_author"]
        
        # Hero slideshow: the tour's hero_gallery, else HERO_GALLERIES, else just its main photo
        gallery = tour_info.get("hero_gallery") or [{"image": image} for image in HERO_GALLERIES.get(tour_key, [tour_info["image"]])]
        hero_bg_html = hero_slideshow(
            root_prefix,
            [(item["image"], item.get(f"alt_{lang}", item.get("alt_es", content["h1"]))) for item in gallery],
            "Galería de fotos" if lang == "es" else "Photo gallery",
        )

        # Render page
        rendered_html = template.format(
            lang=lang,
            root_prefix=root_prefix,
            title=content["title"],
            desc=content["desc"],
            canonical=canonical,
            canonical_es=canonical_es,
            canonical_en=canonical_en,
            locale=comm["locale"],
            h1=content["h1"],
            json_h1=json.dumps(content["h1"]),
            json_desc=json.dumps(content["desc"]),
            breadcrumb_title=content["h1"],
            image=tour_info["image"],
            og_image=f"img/og/{os.path.splitext(os.path.basename(tour_info['image']))[0]}.jpg",
            subtitle=content["subtitle"],
            home_label=comm["home_label"],
            home_url=comm["home_url"],
            tours_index_label=comm["tours_index_label"],
            tours_index_url=comm["tours_index_url"],
            home_link=comm["home_link"],
            tours_link=comm["tours_link"],
            qf_sched=qf_data["sched"],
            qf_sched_sub=qf_data["sched_sub"],
            qf_dur=qf_data["dur"],
            qf_dur_sub=qf_data["dur_sub"],
            qf_type=qf_data["type"],
            qf_type_sub=qf_data["type_sub"],
            qf_diff=qf_data["diff"],
            qf_diff_sub=qf_data["diff_sub"],
            qf_guide=qf_data["guide"],
            qf_guide_sub=qf_data["guide_sub"],
            qf_group=qf_data["group"],
            qf_group_sub=qf_data["group_sub"],
            qf_price_badge=qf_price_badge,
            related_title=comm["related_title"],
            related_html="".join(
                tour_card(key, lang, root_prefix, "h3")
                for key in RELATED[tour_key]
            ),
            details_label=comm["details_label"],
            intro=content["intro"],
            intro_p2=content["intro_p2"],
            intro_p3=content["intro_p3"],
            trust_badge_guide=comm["trust_badge_guide"],
            trust_badge_cancel=comm["trust_badge_cancel"],
            trust_badge_bus=content.get("trust_badge_bus", comm["trust_badge_bus"]),
            why_title=content["why_title"],
            why_items_html=why_items_html,
            meeting_card_title=comm["meeting_card_title"],
            meeting_hotel_text=comm["meeting_hotel_text"],
            meeting_office_text=comm["meeting_office_text"],
            bus_connection_title=comm["bus_connection_title"],
            bus_connection_text=content.get("bus_connection_text", comm["bus_connection_text"]),
            what_to_bring_title=comm["what_to_bring_title"],
            what_to_bring_html=what_to_bring_html,
            reviews_title=comm["reviews_title"],
            verified_booking_label=comm["verified_booking_label"],
            featured_review_text=rev_text,
            featured_review_author=rev_author,
            featured_review_date=comm["featured_review_date"],
            faq_section_html=faq_section_html,
            book_card_title=comm["book_card_title"],
            sidebar_guarantee_badge=comm["sidebar_guarantee_badge"],
            sidebar_small_group_badge=comm["sidebar_small_group_badge"],
            sidebar_price_block=sidebar_price_block,
            per_person_no_fees_label=content.get("per_person_no_fees_label", comm["per_person_no_fees_label"]),
            whats_included_label=comm["whats_included_label"],
            price_sub_label=price_sub,
            included_html=included_html,
            excluded_html=excluded_html,
            cancel_guarantee_text=comm["cancel_guarantee_text"],
            weather_guarantee_text=comm["weather_guarantee_text"],
            payment_methods_text=comm["payment_methods_text"],
            whatsapp_text=whatsapp_text_encoded,
            booking_form=booking_form(tour_key, lang),
            sidebar_whatsapp_btn=comm["sidebar_whatsapp_btn"],
            form_terms=comm["form_terms"] if legal_pages.LISTAS else "",
            instant_reply_subtext=comm["instant_reply_subtext"],
            alt_contacts_label=comm["alt_contacts_label"],
            mail_subject_encoded=mail_subj_enc,
            mail_body_encoded=mail_body_enc,
            email_btn_label=comm["email_btn_label"],
            schedule_callout_main=comm["schedule_callout_main"],
            schedule_label=content["schedule_label"],
            why_choose_us_label=comm["why_choose_us_label"],
            val_prop_1_title=comm["val_prop_1_title"],
            val_prop_1_desc=comm["val_prop_1_desc"],
            val_prop_2_title=comm["val_prop_2_title"],
            val_prop_2_desc=comm["val_prop_2_desc"],
            val_prop_3_title=comm["val_prop_3_title"],
            val_prop_3_desc=comm["val_prop_3_desc"],
            val_prop_4_title=comm["val_prop_4_title"],
            val_prop_4_desc=comm["val_prop_4_desc"],
            cta_kicker=comm["cta_kicker"],
            cta_title=comm["cta_title"],
            cta_desc=comm["cta_desc"],
            cta_button_label=comm["cta_button_label"],
            cta_guarantee_footer=comm["cta_guarantee_footer"],
            offers_json=offers_json,
            wa_icon=WA_ICON,
            asset_version=ASSET_VERSION,
            hero_bg_html=hero_bg_html,
            hero_slider_js=f'<script src="{root_prefix}js/hero-slider.js?v={ASSET_VERSION}" defer></script>',
            bar_price=price_display,
            hero_preload=img_preload(root_prefix, tour_info["image"]),
            faq_schema=faq_schema
        )
        
        # Write output file
        out_dir = "en" if lang == "en" else "."
        out_path = os.path.join(out_dir, tour_info["filename"])
        os.makedirs(out_dir, exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(rendered_html)
        print(f"Generated: {out_path}")

print("Successfully generated all enhanced individual tour pages.")

# ==========================================
# MASTER HTML TEMPLATE FOR TOURS INDEX
# ==========================================

index_template = """<!DOCTYPE html>
<html lang="{lang}">

<head>
    <meta charset="utf-8" />
    <script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
    <link rel="icon" type="image/webp" href="{root_prefix}img/SolyMar-ico.webp" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <!-- ===== SEO: META TITLE & DESCRIPTION ===== -->
    <title>{title}</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <meta name="author" content="SolyMar Paracas">
    <link rel="canonical" href="{canonical}">
    <link rel="alternate" hreflang="es" href="{canonical_es}">
    <link rel="alternate" hreflang="en" href="{canonical_en}">
    <link rel="alternate" hreflang="x-default" href="{canonical_es}">

    <!-- ===== OPEN GRAPH ===== -->
    <meta property="og:type" content="website">
    <meta property="og:url" content="{canonical}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{desc}">
    <meta property="og:image" content="https://solymarparacas.com/img/og-solymar-paracas.jpg">
    <meta property="og:image:width" content="1200">
    <meta property="og:image:height" content="630">
    <meta property="og:locale" content="{locale}">
    <meta property="og:site_name" content="SolyMar Paracas">

    <!-- ===== TWITTER CARD ===== -->
    <meta name="twitter:card" content="summary_large_image">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{desc}">
    <meta name="twitter:image" content="https://solymarparacas.com/img/og-solymar-paracas.jpg">
    <!-- ===== FIN SEO ===== -->
    <link rel="stylesheet" href="{root_prefix}css/style.css?v={asset_version}" />
    {hero_preload}

    <!-- ===== ESTRUCTURA DE DATOS (JSON-LD) PARA GOOGLE ===== -->
    <script type="application/ld+json">
    [
      {{
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": {json_h1},
        "description": {json_desc},
        "url": "{canonical}",
        "numberOfItems": {num_items},
        "itemListElement": [
          {item_list_elements}
        ]
      }},
      {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
          {{
            "@type": "ListItem",
            "position": 1,
            "name": "{home_label}",
            "item": "{home_url}"
          }},
          {{
            "@type": "ListItem",
            "position": 2,
            "name": "{tours_index_label}",
            "item": "{canonical}"
          }}
        ]
      }}
    ]
    </script>
</head>

<body class="font-sans bg-surface text-on-surface leading-relaxed antialiased overflow-x-hidden pt-16">
    <nav id="header-placeholder"></nav>

    <main>
        <!-- Hero -->
        <section class="gutter pt-3">
            <div class="wrap">
                <nav aria-label="Breadcrumb" class="rise-in text-sm text-on-surface-variant px-2 pt-1 pb-4">
                    <a href="{home_link}" class="hover:text-primary hover:underline">{home_label}</a>
                    <span class="mx-2" aria-hidden="true">/</span>
                    <span aria-current="page">{tours_index_label}</span>
                </nav>
                <div class="on-photo relative flex flex-col justify-end min-h-[560px] sm:min-h-[600px] lg:min-h-[max(480px,min(76dvh,720px))] overflow-hidden rounded-hero">
                    {hero_bg_html}
                    <div class="relative px-6 pt-28 pb-10 sm:px-10 lg:px-12 lg:pb-12">
                        <div class="photo-scrim absolute inset-0" aria-hidden="true"></div>
                        <div class="relative max-w-[720px]">
                            <h1 class="rise-in [--i:1] font-display text-display-lg text-primary mb-4 lg:mb-5 text-balance">{h1}</h1>
                            <p class="rise-in [--i:2] text-subheading font-light text-on-surface-variant max-w-[46ch]">{subtitle}</p>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Tours -->
        <section class="pt-10 md:pt-14 gutter">
            <div class="wrap">
                <div role="group" aria-label="{filter_group_label}" class="noscript:hidden flex flex-wrap gap-2 mb-8 md:mb-10">
{filter_html}
                    <p role="status" data-filter-status data-one="tour" data-many="tours" class="sr-only"></p>
                </div>
                <div data-filter-grid class="sm:max-lg:fill-card lg:data-filtered:fill-card grid grid-cols-1 gap-x-6 gap-y-10 lg:gap-x-8 sm:grid-cols-2 lg:not-data-filtered:grid-cols-3">
{grid_html}
                </div>
            </div>
        </section>

        <!-- Ayuda -->
        <section class="py-20 md:py-24 gutter">
            <div class="wrap reveal marigold rounded-card lg:rounded-hero px-5 py-10 sm:px-12 md:py-20">
                <div class="max-w-[680px]">
                    <h2 class="font-display text-display mb-5 md:mb-6 text-balance">{cta_title}</h2>
                    <p class="text-subheading font-light mb-10 max-w-[52ch]">{cta_desc}</p>
                    <a href="https://api.whatsapp.com/send?phone=+51961542547&text={whatsapp_text}" target="_blank" rel="noopener" class="btn">
                        {wa_icon}
                        <span>{cta_button_label}</span>
                    </a>
                </div>
            </div>
        </section>
    </main>

    <footer class="footer"></footer>

    <script src="{root_prefix}js/header.js?v={asset_version}" defer></script>
    <script src="{root_prefix}js/footer.js?v={asset_version}" defer></script>
    <script src="{root_prefix}js/hero-slider.js?v={asset_version}" defer></script>
    <script src="{root_prefix}js/home.js?v={asset_version}" defer></script>
</body>

</html>
"""

# Generate tours.html and en/tours.html
for lang in ["es", "en"]:
    root_prefix = "../" if lang == "en" else ""
    comm = common[lang]
    texts = tours_index_texts[lang]
    
    
    # Tres columnas sin huecos: la primera tarjeta ocupa dos y la última la fila entera, según cuántas haya.
    total = len(sorted_tours)
    layouts = {total - 1: "panel" if total % 3 != 2 else ""}
    if total % 3 != 1:
        layouts |= {0: "wide", 1: "beside"}
    
    grid_html = ""
    item_list_elements = []
    position = 1
    
    for tour_key in sorted_tours:
        tour_info = tours_formatted[tour_key]
        tour_content = tour_info[lang]
        card_html = tour_card(
            tour_key, lang, root_prefix, "h2",
            with_desc=True, layout=layouts.get(position - 1, ""),
        )
        grid_html += card_html
        
        clean_filename = tour_info['filename'].removesuffix('.html')
        tour_url = f"https://solymarparacas.com/en/{clean_filename}" if lang == "en" else f"https://solymarparacas.com/{clean_filename}"
        item_list_elements.append(f"""          {{
            "@type": "ListItem",
            "position": {position},
            "name": {json.dumps(tour_content['h1'])},
            "url": "{tour_url}"
          }}""")
        position += 1
    
    filter_html = "\n".join(
        f'                    <button type="button" data-filter="{cat}" aria-pressed="{"false" if cat else "true"}" class="btn btn-outline btn-sm">{label if cat else f"{label} ({total})"}</button>'
        for cat, label in filter_labels[lang].items()
    )

    canonical_es = "https://solymarparacas.com/tours"
    canonical_en = "https://solymarparacas.com/en/tours"
    canonical = canonical_en if lang == "en" else canonical_es
    
    rendered_index = index_template.format(
        lang=lang,
        root_prefix=root_prefix,
        title=texts["title"],
        desc=texts["desc"],
        canonical=canonical,
        canonical_es=canonical_es,
        canonical_en=canonical_en,
        locale=comm["locale"],
        h1=texts["h1"],
        json_h1=json.dumps(texts["h1"]),
        json_desc=json.dumps(texts["desc"]),
        subtitle=texts["subtitle"],
        home_label=comm["home_label"],
        home_url=comm["home_url"],
        tours_index_label=comm["tours_index_label"],
        home_link=comm["home_link"],
        num_items=len(tours_formatted),
        item_list_elements=",\n".join(item_list_elements),
        filter_group_label="Filtrar experiencias por categoría" if lang == "es" else "Filter experiences by category",
        filter_html=filter_html,
        grid_html=grid_html,
        cta_title=texts["cta_title"],
        cta_desc=texts["cta_desc"],
        whatsapp_text=texts["whatsapp_text"],
        cta_button_label=texts["cta_button_label"],
        wa_icon=WA_ICON,
        asset_version=ASSET_VERSION,
        hero_bg_html=hero_slideshow(
            root_prefix,
            [(image, texts["h1"]) for image in TOURS_INDEX_HERO_GALLERY],
            "Galería de fotos" if lang == "es" else "Photo gallery",
        ),
        hero_preload=img_preload(root_prefix, TOURS_INDEX_HERO_GALLERY[0])
    )
    
    out_dir = "en" if lang == "en" else "."
    out_path = os.path.join(out_dir, "tours.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(rendered_index)
    print(f"Generated Tours Index: {out_path}")

legal_pages.render(ASSET_VERSION)

print("All tour pages and index successfully generated!")
