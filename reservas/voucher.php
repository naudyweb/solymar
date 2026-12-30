<?php
require_once __DIR__ . '/auth.php';
require_once __DIR__ . '/db.php';
require_once __DIR__ . '/tours.php';
require_once __DIR__ . '/strings.php';
require_once __DIR__ . '/layout.php';

$pdo = reservas_db();
$id = (int) ($_GET['id'] ?? 0);
$lang = ($_GET['lang'] ?? '') === 'en' ? 'en' : (($_GET['lang'] ?? '') === 'es' ? 'es' : null);

$stmt = $pdo->prepare('SELECT * FROM reservations WHERE id = ?');
$stmt->execute([$id]);
$r = $stmt->fetch(PDO::FETCH_ASSOC);

if (!$r) {
    reservas_set_flash('error', 'No se encontro esa reserva.');
    header('Location: index.php');
    exit;
}

if ($lang === null) {
    $lang = $r['last_lang'] ?: 'es';
} elseif ($lang !== $r['last_lang']) {
    $pdo->prepare('UPDATE reservations SET last_lang = ? WHERE id = ?')->execute([$lang, $id]);
}

$tourTitle = $lang === 'en' ? $r['tour_title_en'] : $r['tour_title_es'];
// Los horarios del catalogo empiezan con "* ", que en el voucher sobra.
$meetingPoint = ltrim($lang === 'en' ? $r['meeting_point_en'] : $r['meeting_point_es'], '* ');
$highlights = [
    [t('date', $lang), ...format_date_short($r['tour_date'], $lang)],
    [t('time', $lang), $r['tour_time'], t('time_hint', $lang)],
    [t('pickup_time', $lang), $r['pickup_time'], $r['hotel'] !== '' ? t('pickup_hint', $lang) : ''],
    [t('num_people', $lang), (string) $r['num_people'], ''],
];
$e = fn(string $text): string => htmlspecialchars($text, ENT_QUOTES);

reservas_page_start('Voucher ' . $r['code']);
reservas_render_flash();
?>
<link rel="stylesheet" href="css/voucher.css?v=<?= filemtime(__DIR__ . '/css/voucher.css') ?>">
<div class="v-page">
    <div class="no-print flex flex-wrap items-center justify-between gap-3 mb-4">
        <div class="flex gap-2 text-sm">
            <a href="voucher.php?id=<?= $id ?>&lang=es"
               class="px-3 py-1.5 rounded-full border <?= $lang === 'es' ? 'bg-primary text-white border-primary' : 'border-surface-container text-on-surface-variant' ?>">Espanol</a>
            <a href="voucher.php?id=<?= $id ?>&lang=en"
               class="px-3 py-1.5 rounded-full border <?= $lang === 'en' ? 'bg-primary text-white border-primary' : 'border-surface-container text-on-surface-variant' ?>">English</a>
        </div>
        <div class="flex gap-3 text-sm">
            <a href="index.php?id=<?= $id ?>" class="text-on-surface-variant hover:underline">Editar</a>
            <a href="historial.php" class="text-on-surface-variant hover:underline">Historial</a>
        </div>
    </div>

    <div class="v-scroll">
    <div id="voucher">
        <div class="v-top">
            <img src="img/SolyMar-web.png" alt="SolyMar Paracas">
            <div class="v-code">
                <div class="v-meta"><?= t('code', $lang) ?></div>
                <b><?= $e($r['code']) ?></b>
            </div>
        </div>

        <div class="v-hero" style="background-image:url('<?= $e(reservas_tour_photo($r['tour_slug'])) ?>')">
            <div class="v-scrim">
                <div class="v-meta"><?= t('voucher_title', $lang) ?></div>
                <h1><?= $e($tourTitle) ?></h1>
                <?php if ($r['tour_slug'] === RESERVAS_TRASLADO_VIP_SLUG): ?>
                <p><?= $e($r['traslado_origen']) ?> &rarr; <?= $e($r['traslado_destino']) ?></p>
                <?php endif; ?>
            </div>
        </div>

        <div class="v-bar">
            <?php foreach ($highlights as [$label, $value, $hint]): ?>
            <?php if ($value !== ''): ?>
            <div>
                <div class="v-meta"><?= $e($label) ?></div>
                <b><?= $e($value) ?></b>
                <span><?= $e($hint) ?></span>
            </div>
            <?php endif; ?>
            <?php endforeach; ?>
        </div>

        <div class="v-cols">
            <div class="v-panel">
                <h2><?= t('client_details', $lang) ?></h2>
                <?php foreach (['client' => 'client_name', 'phone' => 'client_phone', 'hotel' => 'hotel'] as $label => $field): ?>
                <?php if ($r[$field] !== ''): ?>
                <div class="v-row">
                    <div class="v-meta"><?= t($label, $lang) ?></div>
                    <div><?= $e($r[$field]) ?></div>
                </div>
                <?php endif; ?>
                <?php endforeach; ?>
            </div>
            <div class="v-panel">
                <h2><?= t('payment', $lang) ?></h2>
                <div class="v-meta"><?= t('price_total', $lang) ?></div>
                <div class="v-total"><?= $e(reservas_format_price($r['price_total'], $r['currency'])) ?></div>
                <div class="v-status v-<?= $e($r['payment_status']) ?>"><?= $e(payment_status_label($r['payment_status'], $lang)) ?></div>
            </div>
        </div>

        <?php if ($details = array_filter(['meeting_point' => $meetingPoint, 'notes' => $r['notes']], 'strlen')): ?>
        <div class="v-wide">
            <div class="v-panel">
                <?php foreach ($details as $label => $text): ?>
                <h2><?= t($label, $lang) ?></h2>
                <p><?= $e($text) ?></p>
                <?php endforeach; ?>
            </div>
        </div>
        <?php endif; ?>

        <div class="v-foot">
            <div>
                <strong><?= t('footer_note', $lang) ?></strong>
                <?= t('footer_contact', $lang) ?>
            </div>
            <div><?= t('issued_on', $lang) ?> <?= $e(format_date($r['created_at'], $lang)) ?></div>
        </div>
    </div>
    </div>

    <div class="no-print mt-6 text-center">
        <button id="download-pdf-btn" type="button"
                class="bg-tertiary text-on-tertiary font-semibold rounded-lg px-6 py-2.5 hover:opacity-90 transition inline-flex items-center gap-2">
            <?= t('download_pdf', $lang) ?>
        </button>
    </div>
</div>

<script src="js/html2pdf.bundle.min.js"></script>
<script>
document.getElementById('download-pdf-btn').addEventListener('click', function () {
    const el = document.getElementById('voucher');
    // El fondo crema llena hojas A4 completas aunque las notas pasen a una segunda.
    el.style.minHeight = Math.ceil(el.offsetHeight / 1122) * 1122 + 'px';
    html2pdf().set({
        filename: 'Voucher-<?= htmlspecialchars($r['code'], ENT_QUOTES) ?>-<?= $lang ?>.pdf',
        margin: 0,
        pagebreak: { mode: ['css', 'legacy'], avoid: ['.v-cols', '.v-wide', '.v-foot'] },
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2, useCORS: true },
        jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
    }).from(el).save();
});
</script>
<?php
reservas_page_end();
