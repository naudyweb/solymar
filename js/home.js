/**
 * Portada (ES y EN): aviso, cinta de precios, barra de búsqueda (#buscar-tour) y filtros.
 * Los textos salen del HTML, así que sirve igual para los dos idiomas.
 */
(function () {
  const notice = document.getElementById('aviso');
  if (notice) document.getElementById('aviso-cerrar').addEventListener('click', () => {
    notice.hidden = true;
    try { sessionStorage.setItem('aviso', '1'); } catch (e) { /* almacenamiento bloqueado: vuelve en la próxima página */ }
  });

  const pause = document.querySelector('[data-ticker-pause]');
  if (pause) pause.addEventListener('click', () => pause.setAttribute('aria-pressed', pause.getAttribute('aria-pressed') !== 'true'));

  const form = document.getElementById('buscar-tour');
  if (form) {
    const now = new Date();
    form.elements.fecha.min = [now.getFullYear(), now.getMonth() + 1, now.getDate()].map((n) => String(n).padStart(2, '0')).join('-');
    // El navegador añade ?fecha=...&pax=... y conserva el ancla; js/booking.js los lee en la página del tour.
    form.addEventListener('submit', () => { form.action = `${document.getElementById('buscar-experiencia').value}#reservar`; });
  }

  const grid = document.querySelector('[data-filter-grid]');
  if (!grid) return;
  const buttons = document.querySelectorAll('[data-filter]');
  const status = document.querySelector('[data-filter-status]');
  buttons.forEach((button) => button.addEventListener('click', () => {
    const category = button.dataset.filter;
    let shown = 0;
    [...grid.children].forEach((card) => {
      card.hidden = Boolean(category) && !card.dataset.category.split(' ').includes(category);
      if (!card.hidden) shown += 1;
    });
    if (category) grid.dataset.filtered = category;
    else delete grid.dataset.filtered;
    buttons.forEach((b) => b.setAttribute('aria-pressed', b === button));
    status.textContent = `${shown} ${shown === 1 ? status.dataset.one : status.dataset.many}`;
  }));
})();
