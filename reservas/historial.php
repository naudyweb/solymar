<?php
require_once __DIR__ . '/auth.php';
require_once __DIR__ . '/db.php';
require_once __DIR__ . '/tours.php';
require_once __DIR__ . '/strings.php';
require_once __DIR__ . '/layout.php';

$pdo = reservas_db();

$q = trim((string) ($_GET['q'] ?? ''));
$tourFilter = trim((string) ($_GET['tour'] ?? ''));
$from = trim((string) ($_GET['from'] ?? ''));
$to = trim((string) ($_GET['to'] ?? ''));

$where = [];
$params = [];

if ($q !== '') {
    $where[] = '(client_name LIKE :q OR code LIKE :q OR client_phone LIKE :q)';
    $params['q'] = '%' . $q . '%';
}
if ($tourFilter !== '') {
    $where[] = 'tour_slug = :tour';
    $params['tour'] = $tourFilter;
}
if ($from !== '') {
    $where[] = 'tour_date >= :from';
    $params['from'] = $from;
}
if ($to !== '') {
    $where[] = 'tour_date <= :to';
    $params['to'] = $to;
}

$sql = 'SELECT * FROM reservations';
if ($where) {
    $sql .= ' WHERE ' . implode(' AND ', $where);
}
$sql .= ' ORDER BY tour_date DESC, created_at DESC LIMIT 300';

$stmt = $pdo->prepare($sql);
$stmt->execute($params);
$rows = $stmt->fetchAll(PDO::FETCH_ASSOC);

reservas_page_start('Historial de reservas');
reservas_render_flash();
?>
<div class="wrap gutter py-8">
    <div class="flex items-center justify-between flex-wrap gap-3 mb-6">
        <h1 class="font-display text-display">Historial de reservas</h1>
        <a href="index.php" class="btn btn-sm">Nueva reserva</a>
    </div>

    <form method="get" class="panel p-5 mb-6 grid sm:grid-cols-2 lg:grid-cols-5 gap-4 items-end">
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
        <div class="sm:col-span-full flex items-center gap-4">
            <button type="submit" class="btn btn-sm">Filtrar</button>
            <a href="historial.php" class="link text-sm">Limpiar filtros</a>
        </div>
    </form>

    <?php if (!$rows): ?>
        <p class="panel p-5">No hay reservas que coincidan con la búsqueda.</p>
    <?php else: ?>
    <?php $statusColors = ['pagado' => 'bg-[#006434] text-white', 'parcial' => 'bg-secondary-container', 'pendiente' => 'bg-tertiary']; ?>
    <div class="lg:panel lg:p-3">
        <table class="w-full text-[0.9375rem] max-lg:block">
            <thead class="text-left text-sm text-on-surface-variant max-lg:hidden">
                <tr>
                    <?php foreach (['Código', 'Cliente', 'Tour', 'Fecha', 'Personas', 'Precio', 'Pago', ''] as $heading): ?>
                    <th class="px-3 py-3 font-medium"><?= $heading ?></th>
                    <?php endforeach; ?>
                </tr>
            </thead>
            <tbody class="max-lg:grid max-lg:gap-3 sm:max-lg:grid-cols-2">
                <?php foreach ($rows as $r): ?>
                <?php [$date, $weekday] = format_date_short($r['tour_date'], 'es'); ?>
                <tr class="lg:border-t lg:border-on-surface/15 max-lg:panel max-lg:flex max-lg:flex-col max-lg:gap-2 max-lg:p-5 lg:[&>td]:px-3 lg:[&>td]:py-3">
                    <td class="whitespace-nowrap tabular-nums max-lg:text-sm max-lg:text-on-surface-variant"><?= htmlspecialchars($r['code'], ENT_QUOTES) ?></td>
                    <td class="[overflow-wrap:anywhere]">
                        <strong class="max-lg:text-subheading"><?= htmlspecialchars($r['client_name'], ENT_QUOTES) ?></strong>
                        <?php if ($r['client_phone']): ?><div class="text-sm text-on-surface-variant"><?= htmlspecialchars($r['client_phone'], ENT_QUOTES) ?></div><?php endif; ?>
                    </td>
                    <td><?= htmlspecialchars($r['tour_title_es'], ENT_QUOTES) ?></td>
                    <td class="lg:whitespace-nowrap"><strong><?= htmlspecialchars($date, ENT_QUOTES) ?></strong> <span class="text-sm text-on-surface-variant lg:block"><?= htmlspecialchars($weekday, ENT_QUOTES) ?></span></td>
                    <td><?= (int) $r['num_people'] ?><span class="lg:hidden"> persona(s)</span></td>
                    <td class="price lg:whitespace-nowrap"><?= htmlspecialchars(reservas_format_price($r['price_total'], $r['currency']), ENT_QUOTES) ?></td>
                    <td>
                        <span class="inline-block whitespace-nowrap rounded-full px-3 py-1 text-sm font-medium <?= $statusColors[$r['payment_status']] ?? '' ?>"><?= htmlspecialchars(payment_status_label($r['payment_status'], 'es'), ENT_QUOTES) ?></span>
                    </td>
                    <td class="whitespace-nowrap max-lg:mt-auto max-lg:pt-2 lg:text-right">
                        <a href="voucher.php?id=<?= (int) $r['id'] ?>" class="btn btn-sm">Voucher</a>
                        <a href="index.php?id=<?= (int) $r['id'] ?>" class="btn btn-outline btn-sm">Editar</a>
                    </td>
                </tr>
                <?php endforeach; ?>
            </tbody>
        </table>
    </div>
    <p class="text-sm text-on-surface-variant mt-3"><?= count($rows) ?> reserva(s) mostrada(s) (máximo 300).</p>
    <?php endif; ?>
</div>
<?php
reservas_page_end();
