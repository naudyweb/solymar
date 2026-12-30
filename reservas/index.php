<?php
require_once __DIR__ . '/auth.php';
require_once __DIR__ . '/db.php';
require_once __DIR__ . '/tours.php';
require_once __DIR__ . '/layout.php';

$pdo = reservas_db();
$editing = null;

if (isset($_GET['id'])) {
    $stmt = $pdo->prepare('SELECT * FROM reservations WHERE id = ?');
    $stmt->execute([(int) $_GET['id']]);
    $editing = $stmt->fetch(PDO::FETCH_ASSOC) ?: null;
    if (!$editing) {
        reservas_set_flash('error', 'No se encontró esa reserva.');
        header('Location: index.php');
        exit;
    }
}

$tours = reservas_tours();
$toursByCategory = reservas_tours_by_category();
$destinos = reservas_traslado_destinos();

// Al editar una reserva de Traslado VIP, intenta ubicar el value del select
// a partir de la etiqueta guardada; si no calza con ninguno, cae en "otro".
function reservas_traslado_field_state(array $destinos, string $storedLabel): array
{
    if ($storedLabel === '') {
        return ['value' => '', 'otro' => ''];
    }
    foreach ($destinos as $d) {
        if ($d['label_es'] === $storedLabel) {
            return ['value' => $d['value'], 'otro' => ''];
        }
    }
    return ['value' => 'otro', 'otro' => $storedLabel];
}

$isTrasladoVip = $editing && $editing['tour_slug'] === RESERVAS_TRASLADO_VIP_SLUG;
$origenState = reservas_traslado_field_state($destinos, $editing['traslado_origen'] ?? '');
$destinoState = reservas_traslado_field_state($destinos, $editing['traslado_destino'] ?? '');

reservas_page_start($editing ? 'Editar reserva' : 'Nueva reserva');
reservas_render_flash();
?>
<div class="mx-auto max-w-[880px] gutter py-8">
    <h1 class="font-display text-display mb-2"><?= $editing ? 'Editar reserva' : 'Nueva reserva' ?></h1>
    <p class="text-on-surface-variant mb-6">
        <?= $editing ? 'Código: ' . htmlspecialchars($editing['code'], ENT_QUOTES) : 'Completa los datos del cliente para generar el voucher.' ?>
    </p>

    <form method="post" action="guardar.php" id="reserva-form" class="space-y-4">
        <?= csrf_field() ?>
        <?php if ($editing): ?>
            <input type="hidden" name="id" value="<?= (int) $editing['id'] ?>">
        <?php endif; ?>

        <section class="panel p-5 sm:p-7 grid gap-5">
            <h2 class="font-display text-heading-sm">Actividad</h2>
        <div>
            <label for="tour_slug" class="block text-sm font-medium mb-1.5">Tour / Actividad *</label>
            <select id="tour_slug" name="tour_slug" required
                    class="control">
                <option value="">Selecciona un tour...</option>
                <option value="<?= htmlspecialchars(RESERVAS_TRASLADO_VIP_SLUG, ENT_QUOTES) ?>"
                    <?= $isTrasladoVip ? 'selected' : '' ?>>
                    Traslado VIP
                </option>
                <?php if ($editing && !$isTrasladoVip && !reservas_tour_by_slug($editing['tour_slug'])): // tour que ya no se vende ?>
                    <option value="<?= htmlspecialchars($editing['tour_slug'], ENT_QUOTES) ?>" selected>
                        <?= htmlspecialchars($editing['tour_title_es'], ENT_QUOTES) ?> (ya no se vende)
                    </option>
                <?php endif; ?>
                <?php foreach ($toursByCategory as $cat): ?>
                    <optgroup label="<?= htmlspecialchars($cat['label_es'], ENT_QUOTES) ?>">
                        <?php foreach ($cat['tours'] as $tour): ?>
                            <option value="<?= htmlspecialchars($tour['slug'], ENT_QUOTES) ?>"
                                <?= (isset($editing) && $editing['tour_slug'] === $tour['slug']) ? 'selected' : '' ?>>
                                <?= htmlspecialchars($tour['title_es'], ENT_QUOTES) ?>
                                (<?= !empty($tour['price_options']) ? 'desde ' : '' ?><?= htmlspecialchars($tour['price'], ENT_QUOTES) ?>)
                            </option>
                        <?php endforeach; ?>
                    </optgroup>
                <?php endforeach; ?>
            </select>
        </div>

        <div id="price-option-field" class="hidden">
            <label for="price_option" class="block text-sm font-medium mb-1.5">Opción / precio por persona</label>
            <select id="price_option"
                    class="control">
            </select>
        </div>

        <div id="traslado-vip-fields" class="grid sm:grid-cols-2 gap-4<?= $isTrasladoVip ? '' : ' hidden' ?>">
            <div>
                <label for="traslado_origen" class="block text-sm font-medium mb-1.5">Origen *</label>
                <select id="traslado_origen" name="traslado_origen"
                        class="control">
                    <option value="">Selecciona origen...</option>
                    <?php foreach ($destinos as $d): ?>
                        <option value="<?= htmlspecialchars($d['value'], ENT_QUOTES) ?>"
                            <?= $origenState['value'] === $d['value'] ? 'selected' : '' ?>>
                            <?= htmlspecialchars($d['label_es'], ENT_QUOTES) ?>
                        </option>
                    <?php endforeach; ?>
                </select>
                <input type="text" id="traslado_origen_otro" name="traslado_origen_otro" placeholder="Especifica el origen"
                       value="<?= htmlspecialchars($origenState['otro'], ENT_QUOTES) ?>"
                       class="mt-2 control <?= $origenState['value'] === 'otro' ? '' : 'hidden' ?>">
            </div>
            <div>
                <label for="traslado_destino" class="block text-sm font-medium mb-1.5">Destino *</label>
                <select id="traslado_destino" name="traslado_destino"
                        class="control">
                    <option value="">Selecciona destino...</option>
                    <?php foreach ($destinos as $d): ?>
                        <option value="<?= htmlspecialchars($d['value'], ENT_QUOTES) ?>"
                            <?= $destinoState['value'] === $d['value'] ? 'selected' : '' ?>>
                            <?= htmlspecialchars($d['label_es'], ENT_QUOTES) ?>
                        </option>
                    <?php endforeach; ?>
                </select>
                <input type="text" id="traslado_destino_otro" name="traslado_destino_otro" placeholder="Especifica el destino"
                       value="<?= htmlspecialchars($destinoState['otro'], ENT_QUOTES) ?>"
                       class="mt-2 control <?= $destinoState['value'] === 'otro' ? '' : 'hidden' ?>">
            </div>
        </div>
        </section>

        <section class="marigold rounded-card p-5 sm:p-7 grid grid-cols-2 lg:grid-cols-4 gap-5" aria-label="Fecha, horarios y personas">
            <div>
                <label for="tour_date" class="block text-sm font-medium mb-1.5">Fecha del tour *</label>
                <input type="date" id="tour_date" name="tour_date" required
                       value="<?= htmlspecialchars($editing['tour_date'] ?? '', ENT_QUOTES) ?>"
                       class="control">
            </div>
            <div>
                <label for="tour_time" class="block text-sm font-medium mb-1.5">Hora</label>
                <input type="text" id="tour_time" name="tour_time" placeholder="ej. 8:00 AM"
                       value="<?= htmlspecialchars($editing['tour_time'] ?? '', ENT_QUOTES) ?>"
                       class="control">
            </div>
            <div>
                <label for="pickup_time" class="block text-sm font-medium mb-1.5">Hora de recojo</label>
                <input type="text" id="pickup_time" name="pickup_time" placeholder="ej. 7:15 AM"
                       value="<?= htmlspecialchars($editing['pickup_time'] ?? '', ENT_QUOTES) ?>"
                       class="control">
            </div>
            <div>
                <label for="num_people" class="block text-sm font-medium mb-1.5">Personas *</label>
                <input type="number" id="num_people" name="num_people" min="1" step="1" required
                       value="<?= htmlspecialchars((string) ($editing['num_people'] ?? 1), ENT_QUOTES) ?>"
                       class="control">
            </div>
        </section>

        <section class="panel p-5 sm:p-7 grid gap-5">
            <h2 class="font-display text-heading-sm">Cliente</h2>
            <div>
                <label for="client_name" class="block text-sm font-medium mb-1.5">Nombre del cliente *</label>
                <input type="text" id="client_name" name="client_name" required
                       value="<?= htmlspecialchars($editing['client_name'] ?? '', ENT_QUOTES) ?>"
                       class="control">
            </div>
        <div class="grid sm:grid-cols-2 gap-5">
            <div>
                <label for="client_phone" class="block text-sm font-medium mb-1.5">Teléfono / WhatsApp</label>
                <input type="text" id="client_phone" name="client_phone"
                       value="<?= htmlspecialchars($editing['client_phone'] ?? '', ENT_QUOTES) ?>"
                       class="control">
            </div>
            <div>
                <label for="hotel" class="block text-sm font-medium mb-1.5">Hotel</label>
                <input type="text" id="hotel" name="hotel"
                       value="<?= htmlspecialchars($editing['hotel'] ?? '', ENT_QUOTES) ?>"
                       class="control">
            </div>
        </div>
        </section>

        <section class="panel p-5 sm:p-7 grid gap-5">
            <h2 class="font-display text-heading-sm">Pago</h2>
        <div class="grid sm:grid-cols-3 gap-5">
            <div>
                <label for="price_total" class="block text-sm font-medium mb-1.5">Precio total</label>
                <input type="text" id="price_total" name="price_total"
                       value="<?= htmlspecialchars($editing['price_total'] ?? '', ENT_QUOTES) ?>"
                       aria-describedby="price-note"
                       class="control">
                <p id="price-note" aria-live="polite" class="text-sm text-on-surface-variant mt-1"></p>
            </div>
            <div>
                <label for="currency" class="block text-sm font-medium mb-1.5">Moneda</label>
                <select id="currency" name="currency"
                        class="control">
                    <?php $cur = $editing['currency'] ?? 'PEN'; ?>
                    <option value="PEN" <?= $cur === 'PEN' ? 'selected' : '' ?>>S/ (PEN)</option>
                    <option value="USD" <?= $cur === 'USD' ? 'selected' : '' ?>>$ (USD)</option>
                </select>
            </div>
            <div>
                <label for="payment_status" class="block text-sm font-medium mb-1.5">Estado de pago</label>
                <?php $status = $editing['payment_status'] ?? 'pendiente'; ?>
                <select id="payment_status" name="payment_status"
                        class="control">
                    <option value="pendiente" <?= $status === 'pendiente' ? 'selected' : '' ?>>Pendiente</option>
                    <option value="parcial" <?= $status === 'parcial' ? 'selected' : '' ?>>Pago parcial</option>
                    <option value="pagado" <?= $status === 'pagado' ? 'selected' : '' ?>>Pagado</option>
                </select>
            </div>
        </div>
        </section>

        <section class="panel p-5 sm:p-7 grid gap-5">
            <h2 class="font-display text-heading-sm">Punto de encuentro y notas</h2>
        <div class="grid sm:grid-cols-2 gap-5">
            <div>
                <label for="meeting_point_es" class="block text-sm font-medium mb-1.5">Punto de encuentro (español)</label>
                <textarea id="meeting_point_es" name="meeting_point_es" rows="3"
                          class="control"><?= htmlspecialchars($editing['meeting_point_es'] ?? '', ENT_QUOTES) ?></textarea>
            </div>
            <div>
                <label for="meeting_point_en" class="block text-sm font-medium mb-1.5">Punto de encuentro (inglés)</label>
                <textarea id="meeting_point_en" name="meeting_point_en" rows="3"
                          class="control"><?= htmlspecialchars($editing['meeting_point_en'] ?? '', ENT_QUOTES) ?></textarea>
            </div>
        </div>
        <div>
            <label for="notes" class="block text-sm font-medium mb-1.5">Notas (salen en el voucher del cliente)</label>
            <textarea id="notes" name="notes" rows="3"
                      class="control"><?= htmlspecialchars($editing['notes'] ?? '', ENT_QUOTES) ?></textarea>
        </div>
        </section>

        <div class="flex flex-wrap items-center gap-3 pt-2">
            <button type="submit" class="btn"><?= $editing ? 'Guardar cambios' : 'Generar voucher' ?></button>
            <?php if ($editing): ?>
                <a href="voucher.php?id=<?= (int) $editing['id'] ?>" class="btn btn-outline">Cancelar</a>
            <?php endif; ?>
        </div>
    </form>
</div>

<script src="js/precio.js?v=<?= filemtime(__DIR__ . '/js/precio.js') ?>"></script>
<script>
const TOURS = <?= json_encode($tours, JSON_UNESCAPED_UNICODE) ?>;
const isEditing = <?= $editing ? 'true' : 'false' ?>;
const TRASLADO_VIP_SLUG = <?= json_encode(RESERVAS_TRASLADO_VIP_SLUG) ?>;

const trasladoFields = document.getElementById('traslado-vip-fields');
const trasladoOrigen = document.getElementById('traslado_origen');
const trasladoDestino = document.getElementById('traslado_destino');
const trasladoOrigenOtro = document.getElementById('traslado_origen_otro');
const trasladoDestinoOtro = document.getElementById('traslado_destino_otro');

function toggleTrasladoOtro(select, input) {
    const showOtro = select.value === 'otro';
    input.classList.toggle('hidden', !showOtro);
    input.required = showOtro;
}

function updateTrasladoVisibility() {
    const isVip = document.getElementById('tour_slug').value === TRASLADO_VIP_SLUG;
    trasladoFields.classList.toggle('hidden', !isVip);
    trasladoOrigen.required = isVip;
    trasladoDestino.required = isVip;
    if (!isVip) {
        trasladoOrigenOtro.required = false;
        trasladoDestinoOtro.required = false;
    } else {
        toggleTrasladoOtro(trasladoOrigen, trasladoOrigenOtro);
        toggleTrasladoOtro(trasladoDestino, trasladoDestinoOtro);
    }
}

trasladoOrigen.addEventListener('change', () => toggleTrasladoOtro(trasladoOrigen, trasladoOrigenOtro));
trasladoDestino.addEventListener('change', () => toggleTrasladoOtro(trasladoDestino, trasladoDestinoOtro));
updateTrasladoVisibility();

const priceOptionField = document.getElementById('price-option-field');
const priceOption = document.getElementById('price_option');

// Tours con varios precios (p. ej. buceo: Bahía / Islas Blanca) muestran un selector de opción
function updatePriceOptions(tour) {
    const options = (tour && tour.price_options) || [];
    priceOption.innerHTML = '';
    options.forEach((opt, i) => {
        const symbol = tour.price_cur === 'USD' ? '$' : 'S/';
        priceOption.add(new Option(`${opt.label_es} (${symbol} ${opt.price_val})`, i));
    });
    priceOptionField.classList.toggle('hidden', options.length === 0);
}

priceOption.addEventListener('change', function () {
    if (isEditing) return;
    const tour = TOURS.find(t => t.slug === document.getElementById('tour_slug').value);
    if (tour && !tour.quote_only) recalcPrice(tour);
});

document.getElementById('tour_slug').addEventListener('change', function () {
    updateTrasladoVisibility();
    updatePriceOptions(TOURS.find(t => t.slug === this.value));
    if (isEditing) return; // no pisar datos ya guardados al editar
    document.getElementById('price-note').textContent = '';

    if (this.value === TRASLADO_VIP_SLUG) {
        document.getElementById('meeting_point_es').value = '';
        document.getElementById('meeting_point_en').value = '';
        document.getElementById('price_total').value = '';
        return;
    }

    const tour = TOURS.find(t => t.slug === this.value);
    if (!tour) return;

    document.getElementById('meeting_point_es').value = tour.schedule_es || '';
    document.getElementById('meeting_point_en').value = tour.schedule_en || '';
    document.getElementById('currency').value = tour.price_cur || 'PEN';

    if (tour.quote_only) {
        document.getElementById('price_total').value = '';
    } else {
        recalcPrice(tour);
    }
});

document.getElementById('num_people').addEventListener('input', function () {
    if (isEditing) return;
    const tour = TOURS.find(t => t.slug === document.getElementById('tour_slug').value);
    if (tour && !tour.quote_only) recalcPrice(tour);
});

function recalcPrice(tour) {
    const people = parseInt(document.getElementById('num_people').value || '1', 10);
    const { total, note } = reservasPrecio(tour, (tour.price_options || [])[priceOption.value], people || 1);
    const symbol = tour.price_cur === 'USD' ? '$' : 'S/';
    document.getElementById('price_total').value = `${symbol} ${total.toFixed(2)}`;
    document.getElementById('price-note').textContent = note;
}
</script>
<?php
reservas_page_end();
