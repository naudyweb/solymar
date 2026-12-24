document.addEventListener("DOMContentLoaded", () => {
    const pathSegments = window.location.pathname.split('/').filter(s => s.length > 0);
    const isEn = pathSegments.includes('en');
    const isBlog = pathSegments.includes('blog');
    const rootPath = isEn ? (isBlog ? "../../" : "../") : (isBlog ? "../" : "");

    const translations = {
        es: {
            experiences: "Experiencias",
            about: "Nosotros",
            blog: "Guía de viaje",
            faq: "Preguntas",
            book: "Reservar por WhatsApp",
            menu: "Abrir menú",
            toDark: "Activar modo oscuro",
            toLight: "Activar modo claro",
            waText: "Hola%2C+quiero+reservar+un+tour",
            groups: ["Mar", "Desierto", "Dunas y oasis", "Aire, cultura y traslados"],
            tours: {
                "islas-ballestas": "Islas Ballestas",
                "buceo": "Buceo",
                "kayak-paddle-paracas": "Kayak y paddle",
                "yakupark-paracas": "Yakupark",
                "reserva-nacional-paracas": "Reserva Nacional",
                "ballestas-y-reserva-full-day": "Ballestas + Reserva",
                "paracas-huacachina-full-day": "Paracas + Huacachina",
                "buggies-sandboard-huacachina": "Buggies Huacachina",
                "mini-buggies-paracas": "Cuatrimotos y mini buggies",
                "trekking": "Trekking Sombras Doradas",
                "desierto-california-sandboard": "Dunas y sandboard",
                "oasis-costa-rica-paracas": "Oasis Costa Rica",
                "oasis-moron": "Oasis Morón",
                "trekking-oasis-paracas": "Trekking al oasis",
                "sunset-desierto-paracas": "Atardecer con brindis",
                "cena-desierto-paracas": "Cena en el desierto",
                "parapente": "Parapente",
                "ruta-del-pisco-bodegas-ica": "Ruta del Pisco",
                "tambo-colorado": "Tambo Colorado",
                "transporte-personalizado": "Traslados privados"
            },
            all: "Ver todos los tours"
        },
        en: {
            experiences: "Experiences",
            about: "About us",
            blog: "Travel guide",
            faq: "FAQ",
            book: "Book on WhatsApp",
            menu: "Open menu",
            toDark: "Switch to dark mode",
            toLight: "Switch to light mode",
            waText: "Hi%2C+I+would+like+to+book+a+tour",
            groups: ["Sea", "Desert", "Dunes & oases", "Air, culture & transfers"],
            tours: {
                "islas-ballestas": "Ballestas Islands",
                "buceo": "Diving",
                "kayak-paddle-paracas": "Kayak & paddle",
                "yakupark-paracas": "Yakupark",
                "reserva-nacional-paracas": "National Reserve",
                "ballestas-y-reserva-full-day": "Ballestas + Reserve",
                "paracas-huacachina-full-day": "Paracas + Huacachina",
                "buggies-sandboard-huacachina": "Huacachina Buggies",
                "mini-buggies-paracas": "ATVs & mini buggies",
                "trekking": "Golden Shadows Trek",
                "desierto-california-sandboard": "Dunes and sandboarding",
                "oasis-costa-rica-paracas": "Costa Rica Oasis",
                "oasis-moron": "Moron Oasis",
                "trekking-oasis-paracas": "Oasis trek",
                "sunset-desierto-paracas": "Sunset toast",
                "cena-desierto-paracas": "Desert dinner",
                "parapente": "Paragliding",
                "ruta-del-pisco-bodegas-ica": "Pisco Route",
                "tambo-colorado": "Tambo Colorado",
                "transporte-personalizado": "Private transfers"
            },
            all: "View all tours"
        }
    };

    const t = isEn ? translations.en : translations.es;
    const langPath = isEn ? "en/" : "";
    const baseNavPath = `${rootPath}${langPath}`;
    const homePath = baseNavPath || "./";

    // Compute language switch links (clean URLs: "" = index of the folder)
    let currentFile = window.location.pathname.split('/').pop().replace(/\.html$/, '');
    if (currentFile === "index" || currentFile === "en" || currentFile === "blog") currentFile = "";

    const esPath = isBlog ? (isEn ? "../../blog/" : "./") : (isEn ? "../" : "./");
    const enPath = isBlog ? (isEn ? "./" : "../en/blog/") : (isEn ? "./" : "en/");

    const esLink = `${esPath}${currentFile}`;
    const enLink = `${enPath}${currentFile}`;
    const otherLangLink = isEn ? esLink : enLink;
    const otherLangText = isEn ? "ES" : "EN";
    const otherLangTitle = isEn ? "Cambiar a Español" : "Switch to English";
    const otherLangCode = isEn ? "es" : "en";

    const tourGroups = [
        ["islas-ballestas", "buceo", "kayak-paddle-paracas", "yakupark-paracas"],
        ["reserva-nacional-paracas", "ballestas-y-reserva-full-day", "paracas-huacachina-full-day", "buggies-sandboard-huacachina", "mini-buggies-paracas", "trekking"],
        ["desierto-california-sandboard", "oasis-costa-rica-paracas", "oasis-moron", "trekking-oasis-paracas", "sunset-desierto-paracas", "cena-desierto-paracas"],
        ["parapente", "ruta-del-pisco-bodegas-ica", "tambo-colorado", "transporte-personalizado"]
    ];
    const tourLinks = tourGroups.map((slugs, i) => `
                        <div>
                            <p class="pt-2 pb-1 meta text-on-surface-variant lg:pt-0">${t.groups[i]}</p>
                            ${slugs.map(slug => `<a href="${baseNavPath}${slug}" class="block py-2 text-[0.9375rem] text-on-surface transition-colors hover:text-primary">${t.tours[slug]}</a>`).join("")}
                        </div>`).join("");

    const navLink = "block py-4 text-lg text-on-surface transition-colors hover:text-primary lg:py-2 lg:whitespace-nowrap lg:text-[0.9375rem] xl:text-base";
    const waIcon = `<svg class="w-4 h-4 fill-current shrink-0" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>`;

    const headerHTML = `
        <div class="max-w-[1344px] mx-auto gutter h-16 flex justify-between items-center gap-3 lg:gap-4 xl:gap-6">
            <a href="${homePath}" class="min-w-0">
                <!-- El archivo trae margen transparente arriba y abajo: object-cover lo recorta. -->
                <img class="w-36 sm:w-39 xl:w-[186px] aspect-[310/66] object-cover dark:box-content dark:rounded-full dark:bg-on-surface dark:py-1.5 dark:px-2 sm:dark:px-3" src="${rootPath}img/SolyMar-web.webp" alt="SolyMar Paracas" width="310" height="100" decoding="async" />
            </a>

            <!-- Mobile: idioma + menú -->
            <div class="flex items-center gap-1 sm:gap-2 lg:hidden">
                <button type="button" data-theme-toggle class="w-10 h-10 inline-flex items-center justify-center rounded-full text-on-surface-variant transition-colors hover:text-on-surface hover:bg-on-surface/10" aria-label="${t.toDark}">
                    <span class="flex dark:hidden"><span class="material-symbols-outlined text-[1.375rem]" aria-hidden="true">dark_mode</span></span>
                    <span class="hidden dark:flex"><span class="material-symbols-outlined text-[1.375rem]" aria-hidden="true">light_mode</span></span>
                </button>
                <a href="${otherLangLink}" hreflang="${otherLangCode}" title="${otherLangTitle}" aria-label="${otherLangText} — ${otherLangTitle}" class="btn btn-outline btn-sm">${otherLangText}</a>
                <button type="button" class="relative w-11 h-11 flex items-center justify-center rounded-full z-[1100]" aria-label="${t.menu}" aria-expanded="false" aria-controls="mobile-nav" id="mobile-menu-btn">
                    <span class="w-6 h-0.5 bg-on-surface relative transition-colors before:content-[''] before:absolute before:w-6 before:h-0.5 before:bg-on-surface before:top-0 before:-translate-y-2 before:left-0 before:transition after:content-[''] after:absolute after:w-6 after:h-0.5 after:bg-on-surface after:top-0 after:translate-y-2 after:left-0 after:transition" id="hamburger-icon"></span>
                </button>
            </div>

            <!-- Navegación -->
            <div class="fixed top-0 right-0 translate-x-full w-[86%] max-w-[360px] h-[100dvh] overflow-y-auto bg-surface-container-low rounded-l-card flex flex-col pt-20 px-6 pb-24 transition-transform duration-500 ease-out-soft z-[1000] lg:static lg:w-auto lg:max-w-none lg:h-auto lg:overflow-visible lg:bg-transparent lg:flex-row lg:items-center lg:p-0 lg:gap-4 xl:gap-8 lg:rounded-none lg:translate-none lg:transition-none" id="mobile-nav">
                <div class="relative group">
                    <button type="button" class="${navLink} w-full text-left flex items-center justify-between gap-1 lg:w-auto" aria-haspopup="true" id="tours-menu-btn">
                        ${t.experiences}
                        <span class="hidden lg:flex"><span class="material-symbols-outlined text-xl" aria-hidden="true">expand_more</span></span>
                    </button>
                    <div class="pl-4 py-2 lg:absolute lg:top-full lg:-left-6 lg:hidden lg:group-hover:block lg:group-focus-within:block lg:bg-surface-container-low lg:w-[800px] lg:p-6 lg:rounded-card">
                        <div class="flex flex-col gap-2 lg:grid lg:grid-cols-4 lg:gap-6">${tourLinks}
                        </div>
                        <a href="${baseNavPath}tours" class="inline-block py-2.5 mt-1 text-[0.9375rem] link lg:mt-4">${t.all}</a>
                    </div>
                </div>
                <a class="${navLink}" href="${homePath}#nosotros">${t.about}</a>
                <a class="${navLink}" href="${baseNavPath}blog/">${t.blog}</a>
                <a class="${navLink}" href="${homePath}#faq">${t.faq}</a>

                <div class="mt-8 flex flex-col gap-5 lg:hidden">
                    <a href="https://wa.me/51961542547?text=${t.waText}" target="_blank" rel="noopener" class="btn">${waIcon}${t.book}</a>
                    <div class="flex gap-4 text-sm">
                        <a href="${esLink}" hreflang="es" class="${!isEn ? 'text-primary underline underline-offset-4' : 'text-on-surface-variant'}">Español</a>
                        <a href="${enLink}" hreflang="en" class="${isEn ? 'text-primary underline underline-offset-4' : 'text-on-surface-variant'}">English</a>
                    </div>
                </div>
            </div>

            <!-- Desktop: idioma + reserva -->
            <div class="hidden lg:flex items-center gap-2 xl:gap-4 shrink-0">
                <button type="button" data-theme-toggle class="w-10 h-10 inline-flex items-center justify-center rounded-full text-on-surface-variant transition-colors hover:text-on-surface hover:bg-on-surface/10" aria-label="${t.toDark}">
                    <span class="flex dark:hidden"><span class="material-symbols-outlined text-[1.375rem]" aria-hidden="true">dark_mode</span></span>
                    <span class="hidden dark:flex"><span class="material-symbols-outlined text-[1.375rem]" aria-hidden="true">light_mode</span></span>
                </button>
                <a href="${otherLangLink}" hreflang="${otherLangCode}" title="${otherLangTitle}" aria-label="ES / EN: ${otherLangTitle}" class="btn btn-outline btn-sm">ES / EN</a>
                <a href="https://wa.me/51961542547?text=${t.waText}" target="_blank" rel="noopener" class="btn btn-sm">${waIcon}${t.book}</a>
            </div>
        </div>
    `;

    const placeholder = document.getElementById('header-placeholder');
    if (placeholder) {
        placeholder.innerHTML = headerHTML;
        // En la portada el aviso va encima: ahí el HTML ya trae el header en flujo (sticky). El clip
        // evita que el menú móvil cerrado, fuera de pantalla, ensanche la página.
        const position = placeholder.classList.contains('sticky') ? 'sticky overflow-x-clip' : 'fixed';
        placeholder.className = `${position} top-0 w-full z-[1000] bg-surface/90 backdrop-blur-md`;

        const menuToggle = document.getElementById('mobile-menu-btn');
        const headerNav = document.getElementById('mobile-nav');
        const hamburgerIcon = document.getElementById('hamburger-icon');

        const setOpen = (open) => {
            headerNav.classList.toggle('translate-x-0', open);
            headerNav.classList.toggle('translate-x-full', !open);
            menuToggle.setAttribute('aria-expanded', String(open));
            hamburgerIcon.classList.toggle('bg-transparent', open);
            hamburgerIcon.classList.toggle('bg-on-surface', !open);
            ['before:rotate-45', 'before:translate-y-0', 'after:-rotate-45', 'after:translate-y-0'].forEach(c => hamburgerIcon.classList.toggle(c, open));
            ['before:-translate-y-2', 'after:translate-y-2'].forEach(c => hamburgerIcon.classList.toggle(c, !open));
            document.body.style.overflow = open ? 'hidden' : '';
        };

        if (menuToggle && headerNav) {
            menuToggle.addEventListener('click', (e) => {
                e.preventDefault();
                setOpen(!headerNav.classList.contains('translate-x-0'));
            });

            headerNav.querySelectorAll('a').forEach(link => {
                link.addEventListener('click', () => setOpen(false));
            });

            document.addEventListener('keydown', (e) => {
                if (e.key === 'Escape' && headerNav.classList.contains('translate-x-0')) setOpen(false);
            });
        }
    }

    // Tema claro/oscuro: sin elección sigue al sistema; el botón fija data-theme
    // en <html> y lo guarda (el <head> de cada página lo aplica antes de pintar).
    const root = document.documentElement;
    const systemDark = window.matchMedia('(prefers-color-scheme: dark)');
    const isDark = () => root.dataset.theme ? root.dataset.theme === 'dark' : systemDark.matches;
    const syncThemeButtons = () => {
        document.querySelectorAll('[data-theme-toggle]').forEach(b => {
            b.setAttribute('aria-label', isDark() ? t.toLight : t.toDark);
            b.setAttribute('aria-pressed', String(isDark()));
        });
    };
    document.querySelectorAll('[data-theme-toggle]').forEach(b => b.addEventListener('click', () => {
        const next = isDark() ? 'light' : 'dark';
        root.dataset.theme = next;
        try { localStorage.setItem('theme', next); } catch (e) { /* almacenamiento bloqueado: solo esta visita */ }
        syncThemeButtons();
    }));
    systemDark.addEventListener('change', syncThemeButtons);
    syncThemeButtons();
});
