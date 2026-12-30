const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const { execFileSync } = require('node:child_process');
const { reservasPrecio } = require('../reservas/js/precio.js');
const tours = require('../reservas/tours.json');

const precio = (slug, people, option) => {
  const tour = tours.find((t) => t.slug === slug);
  return reservasPrecio(tour, tour.price_options[option], people);
};

test('reservas: mínimos, precio por grupo y tours de siempre', () => {
  assert.deepEqual(precio('islas-ballestas', 3), { total: 240, note: '' });
  assert.equal(precio('desierto-california-sandboard', 2, 0).total, 158);
  assert.match(precio('desierto-california-sandboard', 2, 0).note, /confirma con 4/);
  assert.equal(precio('desierto-california-sandboard', 2, 3).total, 436);
  assert.equal(precio('trekking-oasis-paracas', 1).total, 676);
  assert.equal(precio('ruta-del-pisco-bodegas-ica', 2).total, 300);
  for (const n of [1, 3]) assert.equal(precio('oasis-moron', n, 1).total, 700);
  assert.deepEqual(precio('oasis-moron', 4, 0), { total: 1000, note: '' });
});

test('reservas: el catálogo no tiene Adrenarena', () => {
  assert.ok(!tours.some((t) => /adrenarena/i.test(JSON.stringify(t))));
});

test('reservas: cada tour tiene la foto de su voucher', () => {
  for (const t of tours) assert.ok(fs.existsSync(`${__dirname}/../reservas/img/tours/${t.photo}`), t.slug);
  assert.ok(tours.some((t) => t.photo === 'reserva-nacional-paracas.jpg')); // foto general en tours.php
});

test('reservas: la búsqueda ignora tildes, mayúsculas y el formato del teléfono', () => {
  const buscar = (q) => execFileSync('php', ['-r', `require $argv[1];
    echo reservas_matches(['client_name' => 'María Ñandú PÉREZ', 'code' => 'SM-2027-0002', 'client_phone' => '+51 961 542 547'], $argv[2]) ? 'si' : 'no';`,
    '--', `${__dirname}/../reservas/strings.php`, q]).toString();
  for (const q of ['maria', 'PEREZ', 'pérez nandu', '961542547', '961-542', '0002', 'sm-2027-0002']) assert.equal(buscar(q), 'si', q);
  for (const q of ['maria lopez', '999', 'zzz']) assert.equal(buscar(q), 'no', q);
});
