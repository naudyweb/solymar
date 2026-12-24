/**
 * Total de un tour del catálogo (tours.json) para el formulario de reservas; mismas reglas que js/booking.js
 * del sitio público: mínimo de pasajeros cobrables y precio cerrado por grupo. Pruebas: node --test tests/
 */
function reservasPrecio(tour, option, people) {
    const group = tour.group_price && people <= tour.group_price.max ? tour.group_price : null;
    if (group) return { total: group.price, note: `Tarifa por grupo de 1 a ${group.max} personas.` };

    const billed = Math.max(people, (option && option.min_charge_pax) || tour.min_charge_pax || 1);
    let note = option && option.kids_only ? 'Precio por niño: pon solo el número de niños.' : '';
    if (billed > people) note = `Se cobra el mínimo de ${billed} pasajeros.`;
    else if (option && option.min_group > people) note = `La salida compartida se confirma con ${option.min_group} pasajeros en total.`;
    return { total: parseFloat(option ? option.price_val : tour.price_val) * billed, note };
}
if (typeof module !== 'undefined') module.exports = { reservasPrecio };
