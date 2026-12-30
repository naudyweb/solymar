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
    reservas_set_flash('error', 'No se encontró esa reserva.');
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
<?php if ($r['deleted_at'] !== ''): ?>
<p class="no-print wrap gutter pt-2"><strong>Esta reserva está en la papelera.</strong> Restáurala desde <a href="historial.php?papelera=1" class="link">Papelera</a> si sigue vigente.</p>
<?php endif; ?>
<link rel="stylesheet" href="css/voucher.css?v=<?= filemtime(__DIR__ . '/css/voucher.css') ?>">
<div class="v-page">
    <div class="no-print flex flex-wrap items-center justify-between gap-3 mb-4">
        <div class="flex gap-2 text-sm">
            <a href="voucher.php?id=<?= $id ?>&lang=es"
               class="btn btn-sm <?= $lang === 'es' ? '' : 'btn-outline' ?>" <?= $lang === 'es' ? 'aria-current="true"' : '' ?>>Español</a>
            <a href="voucher.php?id=<?= $id ?>&lang=en"
               class="btn btn-sm <?= $lang === 'en' ? '' : 'btn-outline' ?>" <?= $lang === 'en' ? 'aria-current="true"' : '' ?>>English</a>
        </div>
        <div class="flex gap-3 text-sm">
            <a href="index.php?id=<?= $id ?>" class="btn btn-outline btn-sm">Editar</a>
            <button id="download-pdf-btn" type="button" class="btn btn-sm">Descargar PDF</button>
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
            <div class="v-panel v-client">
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

        <?php foreach (['meeting_point' => $meetingPoint, 'notes' => $r['notes']] as $label => $text): ?>
        <?php if ($label === 'notes'): // encabezado de la segunda hoja, solo visible con .v-two ?>
        <div class="v-top v-again">
            <img src="img/SolyMar-web.png" alt="">
            <div class="v-code">
                <div class="v-meta"><?= t('code', $lang) ?></div>
                <b><?= $e($r['code']) ?></b>
            </div>
        </div>
        <?php endif; ?>
        <?php if ($text !== ''): ?>
        <div class="v-wide">
            <div class="v-panel">
                <h2><?= t($label, $lang) ?></h2>
                <p><?= $e($text) ?></p>
            </div>
        </div>
        <?php endif; ?>
        <?php endforeach; ?>

        <div class="v-foot">
            <div>
                <strong><?= t('footer_note', $lang) ?></strong>
                <?= t('footer_contact', $lang) ?>
            </div>
            <div><?= t('issued_on', $lang) ?> <?= $e(format_date($r['created_at'], $lang)) ?></div>
        </div>
    </div>
    </div>

</div>

<script src="js/html2pdf.bundle.min.js"></script>
<script>
// El PDF es una imagen: se le superpone el mismo texto, invisible, para poder seleccionarlo y copiarlo.
// Devuelve cada linea del voucher con su posicion en px, medida en la copia que html2pdf va a fotografiar.
function voucherLines(container) {
    const box = container.getBoundingClientRect();
    const walker = document.createTreeWalker(container, NodeFilter.SHOW_TEXT);
    const range = document.createRange();
    const lines = [];
    while (walker.nextNode()) {
        const node = walker.currentNode;
        let line = null;
        for (const word of node.data.matchAll(/\S+/g)) {
            range.setStart(node, word.index);
            range.setEnd(node, word.index + word[0].length);
            const r = range.getBoundingClientRect();
            if (!r.width) continue; // oculto
            if (!line || Math.abs(r.top - box.top - line.top) > 2) {
                line = { text: '', left: r.left - box.left, top: r.top - box.top, height: r.height };
                lines.push(line);
            }
            line.text += (line.text && ' ') + word[0];
            line.right = r.right - box.left;
        }
    }
    return { width: box.width, lines };
}

function addTextLayer(pdf, { width, lines }) {
    const mm = pdf.internal.pageSize.getWidth() / width;
    const pageHeight = pdf.internal.pageSize.getHeight();
    pdf.setFont('helvetica', 'normal');
    for (const l of lines) {
        // shortcut: la fuente estandar del PDF solo cubre Latin-1 (se copia "Dvorak" por "Dvořák"); incrustar una TTF si hace falta mas.
        const text = l.text.replace(/[→—–]/g, '-').replace(/[^\x20-\xff]/gu, (c) => c.normalize('NFD').replace(/[^\x20-\xff]/gu, '') || '?');
        const top = l.top * mm;
        const page = Math.floor(top / pageHeight);
        pdf.setPage(page + 1);
        pdf.setFontSize(10);
        pdf.setFontSize(10 * (l.right - l.left) * mm / pdf.getTextWidth(text));
        pdf.text(text, l.left * mm, top - page * pageHeight + l.height * mm * 0.78, { renderingMode: 'invisible' });
    }
}

// Si no entra en una hoja A4, las notas pasan a una segunda con el logo y el codigo.
const A4 = 1122;
function fitPages() {
    const el = document.getElementById('voucher');
    el.style.minHeight = '';
    el.classList.remove('v-two');
    if (el.offsetHeight <= A4) return;
    el.classList.add('v-two');
    const first = el.querySelector('.v-again').offsetTop - el.offsetTop;
    const pages = Math.ceil(first / A4) + Math.ceil((el.offsetHeight - first) / A4);
    el.style.minHeight = pages * A4 + 'px'; // el fondo crema llena la ultima hoja
}
document.fonts.ready.then(fitPages);

document.getElementById('download-pdf-btn').addEventListener('click', function () {
    const el = document.getElementById('voucher');
    fitPages();
    let layer;
    html2pdf().set({
        filename: 'Voucher-<?= htmlspecialchars($r['code'], ENT_QUOTES) ?>-<?= $lang ?>.pdf',
        margin: 0,
        pagebreak: { mode: ['css', 'legacy'], avoid: ['.v-cols', '.v-wide', '.v-foot'] },
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2, useCORS: true },
        jsPDF: { unit: 'mm', format: 'a4', orientation: 'portrait' }
    }).from(el)
        .toContainer().get('container').then((container) => { layer = voucherLines(container); })
        .toPdf().get('pdf').then((pdf) => addTextLayer(pdf, layer))
        .save();
});
</script>
<?php
reservas_page_end();
