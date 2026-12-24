"""Privacidad, cookies, términos y reembolsos (ES/EN). Lo ejecuta generate_pages.py."""
import json
import os

with open("reservas/empresa.json", encoding="utf-8") as f:
    EMPRESA = json.load(f)

UPDATED = {"es": "23 de diciembre de 2026", "en": "December 23, 2026"}
LIBRO = "https://reservas.solymarparacas.com/reclamaciones.php"


# Sin los datos de la empresa solo se publica la página de cookies; js/footer.js lleva el mismo interruptor.
LISTAS = all(EMPRESA.values())


def dato(key, lang):
    falta = {"es": "pendiente", "en": "pending"}[lang]
    nombre = {"razon_social": ("razón social", "legal name"), "ruc": ("RUC", "tax ID"),
              "direccion": ("dirección fiscal", "registered address"), "correo": ("correo", "email")}[key]
    return EMPRESA[key] or f"<mark>[{falta}: {nombre[lang == 'en']}]</mark>"


def empresa(lang):
    es = lang == "es"
    return (f"SolyMar Paracas, {'nombre comercial de' if es else 'trading name of'} {dato('razon_social', lang)}, "
            f"RUC {dato('ruc', lang)}, {dato('direccion', lang)}. "
            f"{'Teléfono' if es else 'Phone'}: +51 961 542 547. {'Correo' if es else 'Email'}: {dato('correo', lang)}.")


def pages():
    """slug -> lang -> (título, descripción, [(subtítulo, [párrafos o listas])])"""
    mail_es, mail_en = dato("correo", "es"), dato("correo", "en")
    return {
        "reembolsos": {
            "es": ("Cambios, cancelaciones y reembolsos", "Cómo cambiar la fecha de tu tour en Paracas y cuándo hay reembolso.", [
                ("Si no puedes ir", ["Avisa con un mínimo de <strong>24 horas</strong> antes del horario del tour y cambiamos tu fecha sin costo. En este caso no hay devolución del dinero."]),
                ("Si avisas tarde o no te presentas", ["Con menos de 24 horas de aviso, o si no te presentas, se pierde el monto pagado."]),
                ("Si la actividad no se puede realizar", [
                    "Por ejemplo, porque la Capitanía de Puerto cierra el muelle, SERNANP cierra la reserva o no hay viento para volar.",
                    "Primero te ofrecemos otra fecha u horario. Si no puedes tomarlo, te devolvemos el <strong>70%</strong> de lo pagado: se descuenta un 30% por gastos administrativos. Solo en este caso hay reembolso."]),
                ("Cómo pedirlo", [f"Escríbenos por WhatsApp al +51 961 542 547 o a {mail_es} con tu nombre, el tour y la fecha."]),
            ]),
            "en": ("Changes, cancellations and refunds", "How to change your Paracas tour date and when a refund applies.", [
                ("If you cannot make it", ["Tell us at least <strong>24 hours</strong> before the tour time and we will change your date at no cost. No money is returned in this case."]),
                ("Late notice or no-show", ["With less than 24 hours' notice, or if you do not show up, the amount paid is lost."]),
                ("If the activity cannot take place", [
                    "For example, because the Port Authority closes the pier, SERNANP closes the reserve or there is no wind to fly.",
                    "We first offer you another date or time. If you cannot take it, we refund <strong>70%</strong> of what you paid: 30% is kept for administrative costs. This is the only case with a refund."]),
                ("How to ask", [f"Message us on WhatsApp at +51 961 542 547 or write to {mail_en} with your name, tour and date."]),
            ]),
        },
        "terminos": {
            "es": ("Términos y condiciones", "Condiciones para reservar tours y actividades con SolyMar Paracas.", [
                ("Quiénes somos", [empresa("es")]),
                ("Reserva y pago", ["La reserva se coordina por WhatsApp y queda confirmada cuando te respondemos con la disponibilidad y recibimos el pago acordado.",
                                    "Puedes pagar con Yape, Plin, transferencia, tarjeta mediante enlace seguro o efectivo."]),
                ("Precios e impuestos", ["Los precios son por persona en soles. El monto en dólares es referencial.",
                                         "Los impuestos y entradas que se indican aparte no están incluidos y se pagan por separado. Algunos tours exigen un mínimo de pasajeros, que se indica en su página."]),
                ("Cambios y reembolsos", ['Se rigen por la <a href="reembolsos">Política de cambios y reembolsos</a>.']),
                ("Menores de edad", ["Los menores deben viajar con un adulto responsable. Las cuatrimotos no admiten niños. Consulta la edad permitida antes de reservar una actividad de aventura."]),
                ("Seguridad", ["Debes seguir las indicaciones del guía e informar antes de la actividad cualquier condición de salud que pueda afectarte, como embarazo o problemas cardíacos, respiratorios o de columna.",
                               "Por seguridad podemos negar o detener la participación de quien no siga las indicaciones o no esté en condiciones."]),
                ("Horarios y clima", ["Los horarios son referenciales y pueden cambiar por el clima, el mar o decisiones de las autoridades."]),
                ("Reclamos y ley aplicable", [f'Puedes presentar un reclamo en nuestro <a href="{LIBRO}">Libro de Reclamaciones</a> o en la oficina. Estos términos se rigen por las leyes del Perú y no limitan tus derechos como consumidor ante Indecopi.']),
            ]),
            "en": ("Terms and conditions", "Conditions for booking tours and activities with SolyMar Paracas.", [
                ("Who we are", [empresa("en")]),
                ("Booking and payment", ["Bookings are arranged on WhatsApp and are confirmed once we reply with availability and receive the agreed payment.",
                                         "You can pay with Yape, Plin, bank transfer, card through a secure link or cash."]),
                ("Prices and taxes", ["Prices are per person in Peruvian soles. US dollar amounts are for reference.",
                                      "Taxes and entrance fees listed separately are not included and are paid apart. Some tours require a minimum number of passengers, shown on their page."]),
                ("Changes and refunds", ['They follow the <a href="reembolsos">changes and refunds policy</a>.']),
                ("Minors", ["Minors must travel with a responsible adult. Children are not allowed on ATVs. Check the permitted age before booking an adventure activity."]),
                ("Safety", ["You must follow the guide's instructions and tell us before the activity about any health condition that may affect you, such as pregnancy or heart, breathing or back problems.",
                            "For safety we may refuse or stop the participation of anyone who does not follow instructions or is not fit to take part."]),
                ("Times and weather", ["Times are approximate and may change because of the weather, the sea or decisions by the authorities."]),
                ("Complaints and governing law", [f'You can file a complaint in our <a href="{LIBRO}?lang=en">complaints book</a> or at our office. These terms are governed by Peruvian law and do not limit your consumer rights before Indecopi.']),
            ]),
        },
        "privacidad": {
            "es": ("Política de privacidad", "Qué datos personales trata SolyMar Paracas, para qué y cómo ejercer tus derechos.", [
                ("Responsable", [empresa("es"), "Tratamos tus datos según la Ley 29733 de Protección de Datos Personales y su reglamento."]),
                ("Qué datos tratamos y para qué", [[
                    "<strong>Reserva por WhatsApp:</strong> nombre, fecha, número de pasajeros y lo que nos escribas, para atender tu reserva. El formulario de la web no guarda nada: solo arma el mensaje.",
                    "<strong>Gestión de reservas:</strong> nombre, teléfono, hotel, punto de recojo y pago, para prestar el servicio y emitir tu voucher.",
                    "<strong>Libro de Reclamaciones:</strong> nombre, documento, domicilio, teléfono, correo y el detalle del reclamo, porque la ley nos obliga a registrarlo y responderlo.",
                    "<strong>Estadísticas:</strong> datos de navegación con Google Analytics, solo si lo aceptas."]]),
                ("Con quién se comparten", ["Con quienes participan en el servicio que reservas (operadores, transporte), con las autoridades cuando la ley lo exige y con proveedores tecnológicos: WhatsApp (Meta), Google (Analytics y Maps) y nuestro proveedor de alojamiento. Algunos procesan datos fuera del Perú.",
                                            "No vendemos tus datos."]),
                ("Cuánto tiempo", ["El necesario para prestar el servicio y cumplir las obligaciones legales. Las hojas del Libro de Reclamaciones se conservan al menos 2 años."]),
                ("Tus derechos", [f"Puedes pedir acceso, rectificación, cancelación u oposición sobre tus datos escribiendo a {mail_es}, indicando tu nombre y lo que solicitas. Responderemos en los plazos que fija la ley.",
                                  "Si no estás conforme, puedes acudir a la Autoridad Nacional de Protección de Datos Personales."]),
                ("Menores", ["Los datos de menores solo deben entregarlos su padre, madre o representante."]),
            ]),
            "en": ("Privacy policy", "What personal data SolyMar Paracas handles, why, and how to exercise your rights.", [
                ("Who is responsible", [empresa("en"), "We handle your data under Peru's Personal Data Protection Law 29733 and its regulation."]),
                ("What we handle and why", [[
                    "<strong>WhatsApp booking:</strong> name, date, number of passengers and whatever you write to us, to handle your booking. The website form stores nothing: it only builds the message.",
                    "<strong>Booking management:</strong> name, phone, hotel, pick-up point and payment, to provide the service and issue your voucher.",
                    "<strong>Complaints book:</strong> name, ID document, address, phone, email and the details, because the law requires us to record and answer it.",
                    "<strong>Statistics:</strong> browsing data with Google Analytics, only if you accept it."]]),
                ("Who we share it with", ["With those who take part in the service you book (operators, transport), with authorities when the law requires it, and with technology providers: WhatsApp (Meta), Google (Analytics and Maps) and our hosting provider. Some process data outside Peru.",
                                          "We do not sell your data."]),
                ("How long", ["As long as needed to provide the service and meet legal duties. Complaints book entries are kept for at least 2 years."]),
                ("Your rights", [f"You can ask for access, correction, deletion or object to the use of your data by writing to {mail_en} with your name and request. We will answer within the legal time limits.",
                                 "If you are not satisfied, you can go to Peru's National Data Protection Authority."]),
                ("Minors", ["Only a parent or legal representative should give us a minor's data."]),
            ]),
        },
        "cookies": {
            "es": ("Política de cookies", "Qué guarda este sitio en tu navegador y cómo cambiar tu elección.", [
                ("Necesarias", ["Se guardan en tu navegador y no te identifican:", [
                    "<strong>theme:</strong> el modo claro u oscuro que elegiste.",
                    "<strong>aviso:</strong> que cerraste el anuncio superior (dura la visita).",
                    "<strong>cookies:</strong> si aceptaste o rechazaste las de estadísticas.",
                    "<strong>PHPSESSID:</strong> solo en el Libro de Reclamaciones, para proteger el envío."]]),
                ("Estadísticas (opcionales)", ["Google Analytics usa las cookies <strong>_ga</strong> y <strong>_ga_M8XTGFB65Y</strong>, hasta por 2 años, para saber qué páginas se visitan. Solo se cargan si pulsas Aceptar."]),
                ("Cambiar tu elección", ["Usa «Preferencias de cookies» al pie de la página, o borra las cookies desde tu navegador."]),
            ]),
            "en": ("Cookie policy", "What this site stores in your browser and how to change your choice.", [
                ("Necessary", ["Stored in your browser and they do not identify you:", [
                    "<strong>theme:</strong> the light or dark mode you chose.",
                    "<strong>aviso:</strong> that you closed the top notice (for the visit).",
                    "<strong>cookies:</strong> whether you accepted or rejected statistics.",
                    "<strong>PHPSESSID:</strong> only in the complaints book, to protect the form."]]),
                ("Statistics (optional)", ["Google Analytics uses the <strong>_ga</strong> and <strong>_ga_M8XTGFB65Y</strong> cookies, for up to 2 years, to know which pages are visited. They load only if you press Accept."]),
                ("Changing your choice", ['Use "Cookie preferences" at the bottom of the page, or delete cookies in your browser.']),
            ]),
        },
    }


TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">

<head>
    <meta charset="utf-8" />
    <script>try{{var t=localStorage.getItem("theme");if(t==="dark"||t==="light")document.documentElement.dataset.theme=t}}catch(e){{}}</script>
    <link rel="icon" type="image/webp" href="{root}img/SolyMar-ico.webp" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title} | SolyMar Paracas</title>
    <meta name="description" content="{desc}">
    <meta name="robots" content="index, follow">
    <link rel="canonical" href="https://solymarparacas.com/{prefix}{slug}">
    <link rel="alternate" hreflang="es" href="https://solymarparacas.com/{slug}">
    <link rel="alternate" hreflang="en" href="https://solymarparacas.com/en/{slug}">
    <link rel="alternate" hreflang="x-default" href="https://solymarparacas.com/{slug}">
    <link rel="stylesheet" href="{root}css/style.css?v={v}" />
</head>

<body class="font-sans bg-surface text-on-surface leading-relaxed antialiased overflow-x-hidden pt-16">
    <nav id="header-placeholder"></nav>

    <main class="gutter py-12 md:py-20">
        <article class="wrap">
            <div class="max-w-[68ch]">
                <h1 class="font-display text-display text-on-surface mb-3">{title}</h1>
                <p class="text-sm text-on-surface-variant">{updated}</p>
{body}
            </div>
        </article>
    </main>

    <footer class="footer"></footer>

    <script src="{root}js/header.js?v={v}" defer></script>
    <script src="{root}js/footer.js?v={v}" defer></script>
</body>

</html>
"""

LINKS = ' [&_a]:text-primary [&_a]:underline [&_a]:underline-offset-4'


def block(item):
    if isinstance(item, list):
        lis = "".join(f"<li>{x}</li>" for x in item)
        return f'                <ul class="mt-3 list-disc space-y-2 pl-5{LINKS}">{lis}</ul>'
    return f'                <p class="mt-3{LINKS}">{item}</p>'


def render(version):
    for slug, langs in pages().items():
        if not LISTAS and slug != "cookies":
            continue
        for lang, (title, desc, sections) in langs.items():
            body = []
            for heading, items in sections:
                body.append(f'                <h2 class="font-display text-heading-sm mt-10">{heading}</h2>')
                body += [block(i) for i in items]
            en = lang == "en"
            with open(os.path.join("en" if en else ".", f"{slug}.html"), "w", encoding="utf-8") as f:
                f.write(TEMPLATE.format(lang=lang, root="../" if en else "", prefix="en/" if en else "", slug=slug,
                                        title=title, desc=desc, v=version, body="\n".join(body),
                                        updated=("Last updated: " if en else "Última actualización: ") + UPDATED[lang]))
    print("Generated legal pages")
