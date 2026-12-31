const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { minAdults, buildMessage, whatsappUrl, prefill } = require('../js/booking.js');

// Lee los datos reales de las páginas generadas: así también se prueba el data-booking.
function tour(slug, lang = 'es') {
  const html = fs.readFileSync(path.join(__dirname, '..', lang === 'en' ? 'en' : '', `${slug}.html`), 'utf8');
  const json = html.match(/data-booking="([^"]*)"/)[1]
    .replace(/&quot;/g, '"').replace(/&#x27;/g, "'").replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&');
  return JSON.parse(json);
}
const ana = { first: 'Ana', last: 'Pérez', date: '2027-01-15', option: 0, pax: 1, kids: 0 };
const message = (slug, state, lang) => buildMessage(tour(slug, lang), { ...ana, ...state });

test('mensaje exacto en español', () => {
  assert.equal(message('islas-ballestas', { pax: 3, kids: 1 }), `👋 ¡Hola SolyMar! Quiero hacer una reserva.

🌊 *Tour a las Islas Ballestas desde Paracas*

👤 *Nombre:* Ana Pérez
📅 *Fecha:* viernes 15/01/2027
👥 *Pasajeros:* 3
   • Adultos: 2
   • Niños (5 a 16): 1

💰 *Total del tour:* S/ 240 (≈ US$ 66)

🧾 *Impuestos (se pagan aparte)*
   • Adultos: 2 × S/ 16 = S/ 32
   • Niños: 1 × S/ 8 = S/ 8
   • *Total impuestos:* S/ 40

_¿Me confirman la disponibilidad? ¡Gracias!_ 🙌`);
});

test('mensaje exacto en inglés', () => {
  assert.equal(message('islas-ballestas', { pax: 3, kids: 1 }, 'en'), `👋 Hi SolyMar! I would like to make a booking.

🌊 *Ballestas Islands Tour from Paracas*

👤 *Name:* Ana Pérez
📅 *Date:* Friday 15/01/2027
👥 *Passengers:* 3
   • Adults: 2
   • Children (5 to 16): 1

💰 *Tour total:* S/ 240 (≈ US$ 66)

🧾 *Taxes (paid separately)*
   • Adults: 2 × S/ 16 = S/ 32
   • Children: 1 × S/ 8 = S/ 8
   • *Total taxes:* S/ 40

_Could you confirm availability? Thank you!_ 🙌`);
});

test('Huacachina: no etiqueta nacionalidad y deja las dos tasas de dunas del adulto', () => {
  const m = message('buggies-sandboard-huacachina', { pax: 5, kids: 1 });
  assert.ok(m.includes(`   • Adultos: 4 × (S/ 4 o S/ 8.10 dunas)
   • Niños: 1 × S/ 4 (dunas) = S/ 4
   • *Total impuestos:* S/ 4 + dunas de adultos
`), m);
  assert.ok(!/peruan|extranjer/i.test(m), m);
  assert.ok(message('buggies-sandboard-huacachina', { pax: 2 }).includes('*Total impuestos:* dunas de adultos\n'));
});

test('las dos versiones de Paracas y Huacachina usan su propio impuesto', () => {
  const state = { pax: 3, kids: 1 };
  const pisco = message('paracas-huacachina-full-day', state);
  assert.ok(pisco.includes('*\n🔀 *Opción:* Con CulturPisco y city tour\n\n'), pisco);
  assert.ok(pisco.includes(`   • Adultos: 2 × (S/ 16 Paracas + S/ 4 o S/ 8.10 dunas)
   • Niños: 1 × (S/ 8 Paracas + S/ 4 dunas) = S/ 12
   • *Total impuestos:* S/ 44 + dunas de adultos
`), pisco);
  const reserva = message('paracas-huacachina-full-day', { ...state, option: 1 });
  assert.ok(reserva.includes(`(S/ 22 Paracas + S/ 4 o S/ 8.10 dunas)
   • Niños: 1 × (S/ 11 Paracas + S/ 4 dunas) = S/ 15
   • *Total impuestos:* S/ 59 + dunas de adultos
`), reserva);
});

test('retorno a Paracas: opcional, suma S/ 30 por persona al total', () => {
  const m = message('paracas-huacachina-full-day', { pax: 3, back: true });
  assert.ok(m.includes('\n\n🚌 *Retorno a Paracas:* 3 × S/ 30 = S/ 90\n💰 *Total del tour:* S/ 660 (≈ US$ 181)\n\n'), m);
  assert.ok(message('paracas-huacachina-full-day', { pax: 3, back: true }, 'en').includes('🚌 *Return to Paracas:* 3 × S/ 30 = S/ 90\n💰 *Tour total:* S/ 660'));
  const without = message('paracas-huacachina-full-day', { pax: 3 });
  assert.ok(!without.includes('🚌') && without.includes('S/ 570 (≈ US$ 156)'), without);
});

test('mini buggy: mínimo 2; cuatrimoto y demás tours: 1', () => {
  for (const lang of ['es', 'en']) {
    assert.equal(minAdults(tour('mini-buggies-paracas', lang), 0), 2);
    assert.equal(minAdults(tour('mini-buggies-paracas', lang), 1), 1);
  }
  // El mini buggy es de 2 plazas: un adulto con un niño ya lo llena, pero nunca va un niño solo.
  assert.equal(minAdults(tour('mini-buggies-paracas'), 0, 1), 1);
  assert.equal(minAdults(tour('mini-buggies-paracas'), 0, 3), 1);
  assert.equal(minAdults(tour('islas-ballestas'), 0), 1);
  assert.equal(minAdults(tour('buceo'), 1), 1);
  const buggy = message('mini-buggies-paracas', { pax: 2 });
  assert.ok(buggy.includes('🔀 *Opción:* Mini buggy (2 plazas)\n'), buggy);
  assert.ok(buggy.includes('👥 *Pasajeros:* 2\n\n💰 *Total del tour:* S/ 160 (≈ US$ 44)\n'), buggy);
  const quad = message('mini-buggies-paracas', { option: 1 });
  assert.ok(quad.includes('💰 *Total del tour:* S/ 120 (≈ US$ 33)\n'), quad);
});

test('tarifa desconocida: buceo con niños no inventa ni suma parciales', () => {
  const m = message('buceo', { pax: 2, kids: 1, option: 1 });
  assert.ok(m.includes('💰 *Total del tour:* S/ 1700 (≈ US$ 510)\n'), m);
  assert.ok(m.includes(`   • Adultos: 1 × S/ 16 = S/ 16
   • Niños: a confirmar
   • *Total impuestos:* a confirmar
`), m);
});

test('transporte sin total ni impuestos; tour sin tarifas publicadas, sin impuestos', () => {
  assert.equal(message('transporte-personalizado', { pax: 4 }), `👋 ¡Hola SolyMar! Quiero hacer una reserva.

🚐 *Transporte privado Lima - Paracas, Ica y Nazca*

👤 *Nombre:* Ana Pérez
📅 *Fecha:* viernes 15/01/2027
👥 *Pasajeros:* 4

_¿Me confirman la disponibilidad? ¡Gracias!_ 🙌`);
  const kayak = message('kayak-paddle-paracas', {});
  assert.ok(kayak.includes('💰') && !kayak.includes('🧾'), kayak);
});

test('el enlace codifica el mensaje completo', () => {
  const url = new URL(whatsappUrl('Ana & Luis #1\n*50%* 🌊'));
  assert.equal(url.searchParams.get('phone'), '51961542547');
  assert.equal(url.searchParams.get('text'), 'Ana & Luis #1\n*50%* 🌊');
  assert.equal(url.hash, '');
});

test('en inglés los adultos pagan las dunas de extranjero y se suman', () => {
  const m = message('buggies-sandboard-huacachina', { pax: 3, kids: 1 }, 'en');
  assert.ok(m.includes(`   • Adults: 2 × S/ 8.10 (dunes) = S/ 16.20
   • Children: 1 × S/ 4 (dunes) = S/ 4
   • *Total taxes:* S/ 20.20
`), m);
  assert.ok(message('paracas-huacachina-full-day', { pax: 2 }, 'en').includes('Adults: 2 × (S/ 16 Paracas + S/ 8.10 dunes) = S/ 48.20'));
});

test('cuatrimoto no admite niños', () => {
  const m = message('mini-buggies-paracas', { option: 1, pax: 2, kids: 1 });
  assert.ok(!/Niños/.test(m), m);
  assert.ok(m.includes('• Adultos: 2 × S/ 11 = S/ 22'), m);
});

test('Ruta del Pisco cobra mínimo 3 pasajeros y el buceo usa sus dólares publicados', () => {
  const state = { first: 'Ana', last: 'Pérez', date: '2027-01-15', option: 0, back: false, pax: 2, kids: 0 };
  assert.ok(message('ruta-del-pisco-bodegas-ica', state).includes('S/ 300 (≈ US$ 81)'));
  assert.ok(message('ruta-del-pisco-bodegas-ica', { ...state, pax: 4 }).includes('S/ 400 (≈ US$ 108)'));
  assert.ok(message('buceo', { ...state, option: 1 }).includes('S/ 1700 (≈ US$ 510)'));
});

test('desierto: el privado cobra mínimo 4 y Oasis Morón cobra por grupo hasta 3', () => {
  const total = (slug, state, lang) => message(slug, state, lang).match(/(?:Total del tour|Tour total):\* (.*)/)[1];
  assert.equal(total('desierto-california-sandboard', { pax: 2 }), 'S/ 158 (≈ US$ 46)');
  assert.ok(message('desierto-california-sandboard', { pax: 3 }).includes('S/ 237 (≈ US$ 69)\n   • la salida compartida se confirma con 4 pasajeros en total'));
  assert.ok(!message('oasis-costa-rica-paracas', { pax: 4, option: 1 }).includes('se confirma con'));
  const privado = message('desierto-california-sandboard', { pax: 2, option: 3 });
  assert.ok(privado.includes('S/ 436 (≈ US$ 127)\n   • se cobra el mínimo de 4 pasajeros'), privado);
  assert.equal(total('oasis-costa-rica-paracas', { pax: 5, option: 2 }), 'S/ 695 (≈ US$ 204)');
  assert.equal(total('trekking-oasis-paracas', { pax: 1 }), 'S/ 676 (≈ US$ 200)');
  for (const pax of [1, 3]) {
    const grupo = message('oasis-moron', { pax });
    assert.ok(grupo.includes('S/ 700 (≈ US$ 210)\n   • tarifa por grupo de 1 a 3 pasajeros'), grupo);
  }
  const cuatro = message('oasis-moron', { pax: 4, kids: 1 }, 'en');
  assert.ok(cuatro.includes('S/ 1000 (≈ US$ 300)') && !cuatro.includes('flat rate'), cuatro);
  assert.ok(!message('cena-desierto-paracas', { pax: 8 }).includes('💰'));
});

test('Yakukids cobra solo a los niños; Yakupark, a todos', () => {
  const kids = message('yakupark-paracas', { option: 3, pax: 3, kids: 2 });
  assert.ok(kids.includes('   • Niños (3 a 13 años): 2') && kids.includes('S/ 70 (≈ US$ 20)\n   • se cobra solo a los niños'), kids);
  const park = message('yakupark-paracas', { option: 1, pax: 3, kids: 1 }, 'en');
  assert.ok(park.includes('S/ 240 (≈ US$ 67)') && !park.includes('only children'), park);
});

test('la portada precarga fecha y pasajeros solo si son válidos', () => {
  const at = (search) => prefill(search, '2027-01-15');
  assert.deepEqual(at('?fecha=2027-01-15&pax=4'), { date: '2027-01-15', pax: '4' });
  assert.deepEqual(at('?fecha=2027-01-14&pax=99'), { date: null, pax: '99' });
  for (const search of ['', '?fecha=15/01/2027&pax=0', '?fecha=2027-1-20&pax=100', '?fecha=&pax=2.5', '?pax=-3']) {
    assert.deepEqual(at(search), { date: null, pax: null }, search);
  }
});

test('la barra de la portada ofrece los mismos tours que el menú', () => {
  const read = (file) => fs.readFileSync(path.join(__dirname, '..', file), 'utf8');
  const menu = read('js/header.js').match(/const tourGroups = \[([\s\S]*?)\n    \];/)[1].match(/[a-z]+(-[a-z]+)*/g);
  for (const page of ['index.html', 'en/index.html']) {
    const select = read(page).match(/<select id="buscar-experiencia"[\s\S]*?<\/select>/)[0];
    assert.deepEqual([...select.matchAll(/value="([^"]+)"/g)].map((m) => m[1]), menu, page);
  }
});

test('los precios de la portada (tarjetas y cinta) son los de cada tour', () => {
  for (const [page, lang] of [['index.html', 'es'], ['en/index.html', 'en']]) {
    const html = fs.readFileSync(path.join(__dirname, '..', page), 'utf8');
    const cards = html.match(/<article [\s\S]*?<\/article>/g).map((card) => {
      const slug = card.match(/<h3[^>]*><a href="([^"]+)"/)[1];
      const price = card.match(/S\/ (\d+)/)[1];
      assert.equal(Number(price), tour(slug, lang).price, `${page}: ${slug}`);
      return price;
    });
    const ticker = html.match(/data-ticker [\s\S]*?<\/ul>/)[0];
    assert.deepEqual([...ticker.matchAll(/S\/ (\d+)/g)].map((m) => m[1]), cards, page);
  }
});

test('no quedan promesas de reembolso total ni cancelación gratis', () => {
    const fs = require('node:fs');
    const path = require('node:path');
    const root = path.join(__dirname, '..');
    const files = ['', 'en', 'blog', 'en/blog'].flatMap((d) =>
        fs.readdirSync(path.join(root, d)).filter((f) => f.endsWith('.html')).map((f) => path.join(d, f))).concat('llms.txt');
    const bad = /(reembolso|devoluci[oó]n) (del )?(100%|completo)|100% (full )?refund|full refund|cancelaci[oó]n (gratuita|sin)|free cancell?ation/i;
    assert.deepStrictEqual(files.filter((f) => bad.test(fs.readFileSync(path.join(root, f), 'utf8'))), []);
});

test('los botones salen de `btn` y ninguna etiqueta va encima de una foto de tarjeta', () => {
  const root = path.join(__dirname, '..');
  const pages = ['', 'en', 'blog', 'en/blog'].flatMap((d) =>
    fs.readdirSync(path.join(root, d)).filter((f) => f.endsWith('.html')).map((f) => path.join(d, f)));
  for (const page of pages) {
    const html = fs.readFileSync(path.join(root, page), 'utf8');
    assert.doesNotMatch(html, /class="[^"]*\b(bg-action|hover:bg-)/, page);
    for (const [, inner] of html.matchAll(/<div class="(?:[^"]* )?photo(?: [^"]*)?">([\s\S]*?)<\/div>/g)) {
      assert.doesNotMatch(inner, /<(p|span|div|h\d)\b/, page);
    }
  }
});

test('las páginas legales solo existen y se enlazan con los datos de la empresa completos', () => {
  const root = path.join(__dirname, '..');
  const read = (file) => fs.readFileSync(path.join(root, file), 'utf8');
  const ready = Object.values(JSON.parse(read('reservas/empresa.json'))).every(Boolean);
  assert.equal(/LEGAL_LISTO = true/.test(read('js/footer.js')), ready, 'LEGAL_LISTO en js/footer.js');
  for (const slug of ['terminos', 'reembolsos', 'privacidad']) {
    assert.equal(fs.existsSync(path.join(root, `${slug}.html`)), ready, slug);
    assert.equal(read('sitemap.xml').includes(`/${slug}<`), ready, `sitemap: ${slug}`);
  }
  assert.equal(read('islas-ballestas.html').includes('href="terminos"'), ready);
});

test('llms.txt lista todos los tours con el precio y las tarifas de su página', () => {
  const text = fs.readFileSync(path.join(__dirname, '..', 'llms.txt'), 'utf8');
  const menu = fs.readFileSync(path.join(__dirname, '..', 'js/header.js'), 'utf8')
    .match(/const tourGroups = \[([\s\S]*?)\n    \];/)[1].match(/[a-z]+(-[a-z]+)*/g);
  for (const lang of ['es', 'en']) {
    for (const slug of menu) {
      const b = tour(slug, lang);
      const start = text.indexOf(`**[${b.title}](https://solymarparacas.com/${lang === 'en' ? 'en/' : ''}${slug})**`);
      assert.ok(start > 0, `${lang}: ${slug}`);
      const block = text.slice(start).split(/\n\n/)[0];
      const prices = b.quoteOnly ? [] : [b.price, ...b.options.map((o) => o.price)];
      for (const price of prices) assert.match(block, new RegExp(`S/ ${price}\\b`), `${lang}: ${slug} S/ ${price}`);
      if (!b.quoteOnly) assert.ok(block.includes(`US$ ${b.usd})`), `${lang}: ${slug} US$ ${b.usd}`);
      if (b.tax && b.tax.child) assert.match(block, new RegExp(`S/ ${b.tax.child}\\b`), `${lang}: ${slug} niños`);
    }
  }
});

test('no vuelven los testimonios inventados y solo opinan los tours con comentario real', () => {
  const fs = require('node:fs');
  const path = require('node:path');
  const root = path.join(__dirname, '..');
  const files = ['', 'en'].flatMap((d) => fs.readdirSync(path.join(root, d)).filter((f) => f.endsWith('.html')).map((f) => path.join(d, f)));
  const read = (f) => fs.readFileSync(path.join(root, f), 'utf8');
  assert.deepStrictEqual(files.filter((f) => /Carlos Rodr|Sarah Johnson|Miguel Ángel|Reserva verificada|Verified booking/i.test(read(f))), []);
  const real = ['buceo', 'buggies-sandboard-huacachina', 'transporte-personalizado', 'trekking'];
  assert.deepStrictEqual(files.filter((f) => read(f).includes('<!-- Opiniones -->')).sort(), real.flatMap((t) => [`${t}.html`, `en/${t}.html`]).sort());
});
