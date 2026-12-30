const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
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
