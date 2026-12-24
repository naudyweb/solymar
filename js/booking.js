/**
 * Formulario de reserva de los tours (#reservar): calcula total e impuestos y abre
 * WhatsApp con el mensaje armado. Los datos vienen de generate_pages.py en data-booking.
 * No guarda ni envía nada a otro sitio. Pruebas: node --test tests/
 */
(function () {
  const PHONE = '51961542547';
  const EMOJI = { mar: '🌊', desierto: '🏜️', aire: '🪂', cultura: '🏛️', traslados: '🚐' };
  const TEXT = {
    es: {
      hi: '¡Hola SolyMar! Quiero hacer una reserva.', option: 'Opción', name: 'Nombre', date: 'Fecha', pax: 'Pasajeros',
      adults: 'Adultos', kids: 'Niños', kidsAge: 'Niños (5 a 16)',
      minimum: (n) => `se cobra el mínimo de ${n} pasajeros`, minGroup: (n) => `la salida compartida se confirma con ${n} pasajeros en total`, group: (n) => `tarifa por grupo de 1 a ${n} pasajeros`, kidsOnly: 'se cobra solo a los niños', back: 'Retorno a Paracas', total: 'Total del tour', taxes: 'Impuestos (se pagan aparte)', taxTotal: 'Total impuestos', dunes: 'dunas', or: 'o', plusDunes: 'dunas de adultos',
      tbc: 'a confirmar', bye: '¿Me confirman la disponibilidad? ¡Gracias!',
      days: ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado']
    },
    en: {
      hi: 'Hi SolyMar! I would like to make a booking.', option: 'Option', name: 'Name', date: 'Date', pax: 'Passengers',
      adults: 'Adults', kids: 'Children', kidsAge: 'Children (5 to 16)',
      minimum: (n) => `${n}-passenger minimum charged`, minGroup: (n) => `shared departure confirmed with ${n} passengers in total`, group: (n) => `flat rate for groups of 1 to ${n}`, kidsOnly: 'only children are charged', back: 'Return to Paracas', total: 'Tour total', taxes: 'Taxes (paid separately)', taxTotal: 'Total taxes', dunes: 'dunes', or: 'or', plusDunes: 'adult dune fee',
      tbc: 'to be confirmed', bye: 'Could you confirm availability? Thank you!',
      days: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    }
  };

  // Se suma en céntimos enteros para no arrastrar errores de coma flotante (8.10 × 3).
  const cents = (soles) => Math.round(soles * 100);
  const money = (c) => 'S/ ' + (c % 100 ? (c / 100).toFixed(2) : c / 100);

  /** Mínimo de adultos: el de pasajeros de la opción elegida menos los niños, y siempre uno. */
  const minAdults = (b, option, kids = 0) => Math.max(1, (b.options[option] ? b.options[option].minPax : 1) - kids);

  /** b: datos del tour (data-booking). s: { option, pax, kids, back }; pax es el total (adultos + niños), option es el índice en b.options. */
  function quote(b, s) {
    const t = TEXT[b.lang];
    const option = b.options[s.option];
    const kids = option && option.noKids ? 0 : s.kids;
    const adults = s.pax - kids;
    const dunes = b.dunes;
    const groups = [
      { label: t.adults, count: adults, tax: 'adult' },
      { label: t.kids, count: kids, tax: 'child', dunes: dunes && dunes.child, kids: true }
    ].filter((g) => g.count > 0);
    const back = s.back && b.returnPrice ? b.returnPrice * s.pax : 0;
    // Con menos pasajeros que el mínimo cobrable, el grupo paga la diferencia.
    const billed = option && option.kidsOnly ? kids : Math.max(s.pax, (option && option.minCharge) || b.minCharge || 1);
    // Los grupos chicos pueden tener un precio cerrado por todo el grupo.
    const group = b.group && s.pax <= b.group.max ? b.group : null;
    let minimum = null;
    if (group) minimum = t.group(group.max);
    else if (option && option.kidsOnly) minimum = t.kidsOnly;
    else if (billed > s.pax) minimum = t.minimum(billed);
    else if (option && option.minGroup > s.pax) minimum = t.minGroup(option.minGroup);
    let total = null;
    if (!b.quoteOnly) {
      const soles = (group ? group.price : (option ? option.price : b.price) * billed) + back;
      total = `${money(cents(soles))} (≈ US$ ${option && option.usd ? option.usd * billed : Math.round(soles * b.usd / b.price)})`;
    }

    const tax = (option && option.tax) || b.tax;
    let taxes = null;
    if (tax) {
      let sum = 0;
      // La tasa de dunas del adulto depende de la nacionalidad, que no se pregunta: se muestran las dos y no se suma.
      let open = false;
      const lines = groups.map((g) => {
        const local = tax[g.tax];
        if (local === null) {
          sum = null;
          return { text: `${g.label}: ${t.tbc}` };
        }
        if (dunes && !g.kids && !b.adultDunes) {
          open = true;
          if (sum !== null) sum += cents(local) * g.count;
          const fee = `${money(cents(dunes.peru))} ${t.or} ${money(cents(dunes.foreign))} ${t.dunes}`;
          return { text: `${g.label}: ${g.count} × ${local ? `(${money(cents(local))} Paracas + ${fee})` : `(${fee})`}` };
        }
        const fee = g.kids ? g.dunes : b.adultDunes;
        const each = cents(local) + cents(fee || 0);
        if (sum !== null) sum += each * g.count;
        let rate = money(each);
        if (dunes) rate = local ? `(${money(cents(local))} Paracas + ${money(cents(fee))} ${t.dunes})` : `${rate} (${t.dunes})`;
        return { text: `${g.label}: ${g.count} × ${rate} = ${money(each * g.count)}` };
      });
      let text = t.tbc;
      if (sum !== null) text = open ? (sum ? `${money(sum)} + ${t.plusDunes}` : t.plusDunes) : money(sum);
      taxes = { lines, total: text };
    }
    const backText = back ? `${s.pax} × ${money(cents(b.returnPrice))} = ${money(cents(back))}` : null;
    return { kids, groups, option, back: backText, minimum, total, taxes };
  }

  /** Mensaje completo; s añade { first, last, date: 'AAAA-MM-DD' }. */
  function buildMessage(b, s) {
    const t = TEXT[b.lang];
    const q = quote(b, s);
    const [y, m, d] = s.date.split('-');
    const day = t.days[new Date(Date.UTC(y, m - 1, d)).getUTCDay()];
    const bullet = (text) => `   • ${text}`;

    const out = [`👋 ${t.hi}`, '', `${EMOJI[b.category]} *${b.title}*`];
    if (q.option) out.push(`🔀 *${t.option}:* ${q.option.label}`);
    out.push('', `👤 *${t.name}:* ${s.first.trim()} ${s.last.trim()}`, `📅 *${t.date}:* ${day} ${d}/${m}/${y}`, `👥 *${t.pax}:* ${s.pax}`);
    if (q.kids) q.groups.forEach((g) => out.push(bullet(`${g.kids ? b.kidsLabel || t.kidsAge : g.label}: ${g.count}`)));
    if (q.total) out.push('');
    if (q.back) out.push(`🚌 *${t.back}:* ${q.back}`);
    if (q.total) out.push(`💰 *${t.total}:* ${q.total}`);
    if (q.minimum) out.push(`   • ${q.minimum}`);
    if (q.taxes) {
      out.push('', `🧾 *${t.taxes}*`);
      q.taxes.lines.forEach((l) => out.push(bullet(l.text)));
      out.push(`   • *${t.taxTotal}:* ${q.taxes.total}`);
    }
    out.push('', `_${t.bye}_ 🙌`);
    return out.join('\n');
  }

  const isoDay = (d) => [d.getFullYear(), d.getMonth() + 1, d.getDate()].map((n) => String(n).padStart(2, '0')).join('-');

  /** Fecha y pasajeros que llegan de la portada (?fecha=AAAA-MM-DD&pax=N); lo que no sirve se ignora. */
  function prefill(search, today) {
    const query = new URLSearchParams(search);
    const date = query.get('fecha') || '';
    const pax = query.get('pax') || '';
    // Un día imposible (30 de febrero) lo descarta el propio <input type="date">.
    return {
      date: /^\d{4}-\d{2}-\d{2}$/.test(date) && date >= today ? date : null,
      pax: /^[1-9]\d?$/.test(pax) ? pax : null
    };
  }

  const whatsappUrl = (message) => `https://api.whatsapp.com/send?phone=${PHONE}&text=${encodeURIComponent(message)}`;

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = { minAdults, buildMessage, whatsappUrl, prefill };
    return;
  }

  const form = document.getElementById('reservar');
  if (!form) return;
  const b = JSON.parse(form.dataset.booking);
  const t = TEXT[b.lang];
  const f = form.elements;
  const summary = form.querySelector('[data-summary]');

  const option = () => (f.option ? Number(f.option.value) : 0);
  const kidsOnly = () => Boolean(b.options[option()] && b.options[option()].kidsOnly);
  const limits = {
    adults: () => [minAdults(b, option(), kidsCount()), Infinity],
    kids: () => [kidsOnly() ? 1 : 0, Infinity]
  };
  const kidsCount = () => (f.hasKids.checked ? count('kids') : 0);
  // Lo que se está escribiendo puede estar vacío o fuera de rango: se calcula con el valor ya acotado.
  function count(name) {
    const [min, max] = limits[name]();
    return Math.min(max, Math.max(min, parseInt(f[name].value, 10) || 0));
  }

  function state() {
    return {
      first: f.first.value, last: f.last.value, date: f.date.value,
      option: option(), back: Boolean(f.back && f.back.checked),
      pax: count('adults') + kidsCount(), kids: kidsCount()
    };
  }

  function update(event) {
    f.date.min = isoDay(new Date());
    const noKids = Boolean(b.options[option()] && b.options[option()].noKids);
    if (noKids) f.hasKids.checked = false;
    if (kidsOnly()) f.hasKids.checked = true;
    f.hasKids.closest('label').hidden = noKids || kidsOnly();
    form.querySelector('[data-kids]').hidden = !f.hasKids.checked;

    ['adults', 'kids'].forEach((name) => {
      const input = f[name];
      if (!input) return;
      const value = count(name);
      const [min, max] = limits[name]();
      // Mientras se escribe no se toca nada: borrar "5" para poner "6" no debe dejar un 1 en medio.
      if (!event || event.type !== 'input') input.value = value;
      input.min = min;
      if (max !== Infinity) input.max = max;
      form.querySelectorAll(`[data-step="${name}"]`).forEach((button) => {
        button.setAttribute('aria-disabled', button.value === '1' ? value >= max : value <= min);
      });
    });

    const q = quote(b, state());
    // Cada bloque es una columna del resumen: [clase, texto] por línea.
    const blocks = [];
    if (q.total) {
      const [soles, dollars] = q.total.split(' (');
      blocks.push([['meta text-on-surface', t.total], ['font-display text-display text-on-surface', soles], ['text-on-surface-variant', `(${dollars}`]]);
      if (q.minimum) blocks[0].push(['text-on-surface-variant', q.minimum]);
      if (q.back) blocks[0].push(['text-on-surface-variant', `${t.back}: ${q.back}`]);
    }
    if (q.taxes) {
      blocks.push([
        ['meta text-on-surface', t.taxes],
        ...q.taxes.lines.map((l) => ['text-on-surface-variant', l.text]),
        ['text-on-surface', `${t.taxTotal}: ${q.taxes.total}`]
      ]);
    }
    // Solo se reescribe si cambió, para que el lector de pantalla no lo repita al escribir el nombre.
    const key = JSON.stringify(blocks);
    if (summary.dataset.key === key) return;
    summary.dataset.key = key;
    summary.hidden = !blocks.length;
    summary.replaceChildren(...blocks.map((lines) => {
      const block = document.createElement('div');
      block.append(...lines.map(([className, textContent]) => Object.assign(document.createElement('p'), { className, textContent })));
      return block;
    }));
  }

  form.addEventListener('input', update);
  form.addEventListener('change', update);
  f.hasKids.addEventListener('change', () => { if (f.hasKids.checked && !count('kids')) f.kids.value = 1; });
  form.addEventListener('click', (event) => {
    const button = event.target.closest('[data-step]');
    if (!button) return;
    const input = f[button.dataset.step];
    input.value = count(button.dataset.step) + Number(button.value);
    update();
  });
  form.addEventListener('submit', (event) => {
    event.preventDefault();
    window.open(whatsappUrl(buildMessage(b, state())), '_blank', 'noopener');
  });

  const sent = prefill(window.location.search, isoDay(new Date()));
  if (sent.date) f.date.value = sent.date;
  if (sent.pax) f.adults.value = sent.pax;
  update();
  form.hidden = false;
  // La barra fija de móvil taparía el formulario: se aparta mientras está en pantalla.
  const bar = document.getElementById('mobile-book-bar');
  if (bar) new IntersectionObserver(([entry]) => { bar.hidden = entry.isIntersecting; }).observe(form);
  document.getElementById('reservar-sin-js').hidden = true;
  document.querySelectorAll('[data-book-link]').forEach((link) => {
    link.href = '#reservar';
    link.removeAttribute('target');
    link.removeAttribute('rel');
  });
})();
