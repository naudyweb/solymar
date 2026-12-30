<?php
require_once __DIR__ . '/auth.php';
require_once __DIR__ . '/db.php';
require_once __DIR__ . '/tours.php';
require_once __DIR__ . '/strings.php';
require_once __DIR__ . '/layout.php';

$pdo = reservas_db();

$param = fn(string $key): string => is_string($_GET[$key] ?? null) ? trim($_GET[$key]) : '';
$trash = $param('papelera') === '1';

// Eliminar solo mueve a la papelera (deleted_at); restaurar la devuelve al historial.
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    csrf_check();
    $restore = ($_POST['accion'] ?? '') === 'restaurar';
    $stmt = $pdo->prepare("UPDATE reservations SET deleted_at = ? WHERE id = ? AND deleted_at " . ($restore ? "<> ''" : "= ''"));
    $stmt->execute([$restore ? '' : date('c'), (int) ($_POST['id'] ?? 0)]);
    if ($stmt->rowCount()) {
        reservas_set_flash('ok', $restore ? 'Reserva restaurada: ya está otra vez en el historial.' : 'Reserva movida a la papelera. Desde ahí puedes restaurarla.');
    }
    header('Location: historial.php?' . http_build_query($_GET));
    exit;
}

$q = $param('q');
$tourFilter = $param('tour');
$payment = $param('pago');
$from = $param('from');
$to = $param('to');
if ($from !== '' && $to !== '' && $from > $to) {
    [$from, $to] = [$to, $from];
}

// value => [etiqueta, ORDER BY]. "Proximas" pone primero lo que viene y despues lo ya pasado.
$orders = [
    'proximas' => ['Próximas reservas', 'tour_date < :hoy, CASE WHEN tour_date >= :hoy THEN tour_date END, tour_date DESC, created_at DESC'],
    'creadas' => ['Reservadas recientemente', 'created_at DESC'],
    'creadas_asc' => ['Reservadas hace más tiempo', 'created_at'],
    'fecha_desc' => ['Fecha del tour: última primero', 'tour_date DESC, created_at DESC'],
    'fecha_asc' => ['Fecha del tour: primera primero', 'tour_date, created_at'],
    'cliente' => ['Cliente, de la A a la Z', 'tour_date DESC'],
];
$order = isset($orders[$param('orden')]) ? $param('orden') : 'proximas';

$inView = $trash ? "deleted_at <> ''" : "deleted_at = ''";
$where = [$inView];
$params = [];

if ($order === 'proximas') {
    $params['hoy'] = (new DateTime('now', new DateTimeZone('America/Lima')))->format('Y-m-d');
}
if ($tourFilter !== '') {
    $where[] = 'tour_slug = :tour';
    $params['tour'] = $tourFilter;
}
if ($payment !== '') {
    $where[] = 'payment_status = :pago';
    $params['pago'] = $payment;
}
if ($from !== '') {
    $where[] = 'tour_date >= :from';
    $params['from'] = $from;
}
if ($to !== '') {
    $where[] = 'tour_date <= :to';
    $params['to'] = $to;
}

$stmt = $pdo->prepare('SELECT * FROM reservations WHERE ' . implode(' AND ', $where) . ' ORDER BY ' . $orders[$order][1]);
$stmt->execute($params);
$rows = $stmt->fetchAll(PDO::FETCH_ASSOC);

// shortcut: busca y ordena nombres en PHP porque SQLite no ignora tildes; con decenas de miles de reservas, guardar el nombre ya sin tildes.
if ($q !== '') {
    $rows = array_values(array_filter($rows, fn($r) => reservas_matches($r, $q)));
}
if ($order === 'cliente') {
    usort($rows, fn($x, $y) => reservas_plain($x['client_name']) <=> reservas_plain($y['client_name']));
}
$total = count($rows);
$rows = array_slice($rows, 0, 300);

// Tours que ya no se venden pero tienen reservas guardadas.
$retired = array_filter(
    $pdo->query("SELECT tour_slug, MAX(tour_title_es) FROM reservations WHERE $inView GROUP BY tour_slug")->fetchAll(PDO::FETCH_KEY_PAIR),
    fn($slug) => $slug !== RESERVAS_TRASLADO_VIP_SLUG && !reservas_tour_by_slug($slug),
    ARRAY_FILTER_USE_KEY
);

$trashCount = (int) $pdo->query("SELECT COUNT(*) FROM reservations WHERE deleted_at <> ''")->fetchColumn();

reservas_page_start($trash ? 'Papelera' : 'Historial de reservas');
reservas_render_flash();
?>
<div class="wrap gutter py-8">
    <div class="flex items-center justify-between flex-wrap gap-3 mb-6">
        <h1 class="font-display text-display"><?= $trash ? 'Papelera' : 'Historial de reservas' ?></h1>
        <div class="flex flex-wrap gap-2">
            <?php if ($trash): ?>
            <a href="historial.php" class="btn btn-sm">Volver al historial</a>
            <?php else: ?>
            <a href="historial.php?papelera=1" class="btn btn-outline btn-sm">Papelera (<?= $trashCount ?>)</a>
            <a href="index.php" class="btn btn-sm">Nueva reserva</a>
            <?php endif; ?>
        </div>
    </div>
    <?php if ($trash): ?>
    <p class="text-on-surface-variant mb-6">Las reservas eliminadas se guardan aquí y puedes restaurarlas cuando quieras.</p>
    <?php endif; ?>

    <form method="get" class="panel p-5 mb-6 grid sm:grid-cols-2 lg:grid-cols-5 gap-4 items-end">
        <?php if ($trash): ?><input type="hidden" name="papelera" value="1"><?php endif; ?>
        <div class="sm:col-span-2">
            <label for="f-q" class="block text-sm font-medium mb-1.5">Buscar por nombre, código o teléfono</label>
            <input type="search" id="f-q" name="q" value="<?= htmlspecialchars($q, ENT_QUOTES) ?>"
                   class="control">
        </div>
        <div>
            <label for="f-tour" class="block text-sm font-medium mb-1.5">Tour</label>
            <select id="f-tour" name="tour" class="control">
                <option value="">Todos</option>
                <option value="<?= htmlspecialchars(RESERVAS_TRASLADO_VIP_SLUG, ENT_QUOTES) ?>" <?= $tourFilter === RESERVAS_TRASLADO_VIP_SLUG ? 'selected' : '' ?>>Traslado VIP</option>
                <?php foreach (reservas_tours() as $tour): ?>
                    <option value="<?= htmlspecialchars($tour['slug'], ENT_QUOTES) ?>" <?= $tourFilter === $tour['slug'] ? 'selected' : '' ?>>
                        <?= htmlspecialchars($tour['title_es'], ENT_QUOTES) ?>
                    </option>
                <?php endforeach; ?>
                <?php foreach ($retired as $slug => $title): ?>
                    <option value="<?= htmlspecialchars($slug, ENT_QUOTES) ?>" <?= $tourFilter === $slug ? 'selected' : '' ?>>
                        <?= htmlspecialchars($title, ENT_QUOTES) ?> (ya no se vende)
                    </option>
                <?php endforeach; ?>
            </select>
        </div>
        <div>
            <label for="f-from" class="block text-sm font-medium mb-1.5">Desde</label>
            <input id="f-from" type="date" name="from" value="<?= htmlspecialchars($from, ENT_QUOTES) ?>"
                   class="control">
        </div>
        <div>
            <label for="f-to" class="block text-sm font-medium mb-1.5">Hasta</label>
            <input id="f-to" type="date" name="to" value="<?= htmlspecialchars($to, ENT_QUOTES) ?>"
                   class="control">
        </div>
        <div class="sm:col-span-2">
            <label for="f-orden" class="block text-sm font-medium mb-1.5">Ordenar por</label>
            <select id="f-orden" name="orden" class="control">
                <?php foreach ($orders as $value => [$label]): ?>
                    <option value="<?= $value ?>" <?= $order === $value ? 'selected' : '' ?>><?= $label ?></option>
                <?php endforeach; ?>
            </select>
        </div>
        <div>
            <label for="f-pago" class="block text-sm font-medium mb-1.5">Estado de pago</label>
            <select id="f-pago" name="pago" class="control">
                <option value="">Todos</option>
                <?php foreach (['pendiente', 'parcial', 'pagado'] as $status): ?>
                    <option value="<?= $status ?>" <?= $payment === $status ? 'selected' : '' ?>><?= payment_status_label($status, 'es') ?></option>
                <?php endforeach; ?>
            </select>
        </div>
        <div class="lg:col-span-2 flex items-center gap-4">
            <button type="submit" class="btn btn-sm">Filtrar</button>
            <a href="historial.php<?= $trash ? '?papelera=1' : '' ?>" class="link text-sm">Limpiar filtros</a>
        </div>
    </form>

    <?php if (!$rows): ?>
        <p class="panel p-5"><?= $trash && !$trashCount ? 'La papelera está vacía.' : 'No hay reservas que coincidan con la búsqueda.' ?></p>
    <?php else: ?>
    <?php $statusColors = ['pagado' => 'bg-[#006434] text-white', 'parcial' => 'bg-secondary-container', 'pendiente' => 'bg-tertiary']; ?>
    <div class="xl:panel xl:p-3">
        <table class="w-full text-[0.9375rem] max-xl:block">
            <thead class="text-left text-sm text-on-surface-variant max-xl:hidden">
                <tr>
                    <?php foreach (['Código', 'Cliente', 'Tour', 'Fecha del tour', 'Personas', 'Precio', 'Pago', ''] as $heading): ?>
                    <th class="px-3 py-3 font-medium"><?= $heading ?></th>
                    <?php endforeach; ?>
                </tr>
            </thead>
            <tbody class="max-xl:grid max-xl:gap-3 sm:max-xl:grid-cols-2">
                <?php foreach ($rows as $r): ?>
                <?php [$date, $weekday] = format_date_short($r['tour_date'], 'es'); ?>
                <tr class="xl:border-t xl:border-on-surface/15 max-xl:panel max-xl:flex max-xl:flex-col max-xl:gap-2 max-xl:p-5 xl:[&>td]:px-3 xl:[&>td]:py-3">
                    <td class="whitespace-nowrap tabular-nums max-xl:text-sm max-xl:text-on-surface-variant"><?= htmlspecialchars($r['code'], ENT_QUOTES) ?>
                        <div class="text-sm text-on-surface-variant">Reservó: <?= htmlspecialchars(format_date_short($r['created_at'], 'es')[0], ENT_QUOTES) ?></div>
                        <?php if ($trash): ?><div class="text-sm text-on-surface-variant">Eliminada: <?= htmlspecialchars(format_date_short($r['deleted_at'], 'es')[0], ENT_QUOTES) ?></div><?php endif; ?>
                    </td>
                    <td class="[overflow-wrap:anywhere]">
                        <strong class="max-xl:text-subheading"><?= htmlspecialchars($r['client_name'], ENT_QUOTES) ?></strong>
                        <?php if ($r['client_phone']): ?><div class="text-sm text-on-surface-variant"><?= htmlspecialchars($r['client_phone'], ENT_QUOTES) ?></div><?php endif; ?>
                    </td>
                    <td><?= htmlspecialchars($r['tour_title_es'], ENT_QUOTES) ?></td>
                    <td class="xl:whitespace-nowrap"><strong><?= htmlspecialchars($date, ENT_QUOTES) ?></strong> <span class="text-sm text-on-surface-variant xl:block"><?= htmlspecialchars($weekday, ENT_QUOTES) ?></span></td>
                    <td><?= (int) $r['num_people'] ?><span class="xl:hidden"> persona(s)</span></td>
                    <td class="price xl:whitespace-nowrap"><?= htmlspecialchars(reservas_format_price($r['price_total'], $r['currency']), ENT_QUOTES) ?></td>
                    <td>
                        <span class="inline-block whitespace-nowrap rounded-full px-3 py-1 text-sm font-medium <?= $statusColors[$r['payment_status']] ?? '' ?>"><?= htmlspecialchars(payment_status_label($r['payment_status'], 'es'), ENT_QUOTES) ?></span>
                    </td>
                    <td class="whitespace-nowrap max-xl:mt-auto max-xl:pt-2 xl:text-right">
                        <a href="voucher.php?id=<?= (int) $r['id'] ?>" class="btn btn-sm">Voucher</a>
                        <?php if (!$trash): ?><a href="index.php?id=<?= (int) $r['id'] ?>" class="btn btn-outline btn-sm">Editar</a><?php endif; ?>
                        <form method="post" class="inline-block">
                            <?= csrf_field() ?>
                            <input type="hidden" name="id" value="<?= (int) $r['id'] ?>">
                            <button name="accion" value="<?= $trash ? 'restaurar' : 'eliminar' ?>" aria-label="<?= $trash ? 'Restaurar' : 'Eliminar' ?> la reserva <?= htmlspecialchars($r['code'], ENT_QUOTES) ?>"
                                    class="<?= $trash ? 'btn btn-outline btn-sm' : 'min-h-11 cursor-pointer px-2 text-sm underline underline-offset-4' ?>"><?= $trash ? 'Restaurar' : 'Eliminar' ?></button>
                        </form>
                    </td>
                </tr>
                <?php endforeach; ?>
            </tbody>
        </table>
    </div>
    <p class="text-sm text-on-surface-variant mt-3"><?= $total ?> reserva(s)<?= $total > 300 ? '. Se muestran las primeras 300: usa los filtros para ver el resto' : '' ?>.</p>
    <?php endif; ?>
</div>
<script>
// Tour, pago y orden se aplican al elegirlos; el texto y las fechas, con Enter o "Filtrar".
for (const id of ['f-tour', 'f-pago', 'f-orden']) {
    document.getElementById(id).addEventListener('change', (e) => e.target.form.requestSubmit());
}
</script>
<?php
reservas_page_end();
