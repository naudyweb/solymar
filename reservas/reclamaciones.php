<?php
// Libro de Reclamaciones virtual: pagina publica, sin clave.
require_once __DIR__ . '/session.php';
require_once __DIR__ . '/config.php';
require_once __DIR__ . '/db.php';
require_once __DIR__ . '/reclamos_lib.php';

$lang = ($_GET['lang'] ?? '') === 'en' ? 'en' : 'es';
$t = fn (string $es, string $en): string => $lang === 'en' ? $en : $es;
$e = empresa();
$listo = !empty($e['razon_social']) && !empty($e['ruc']) && !empty($e['direccion']) && !empty($e['correo']);
$_SESSION['reclamo_csrf'] ??= bin2hex(random_bytes(32));

// campo => [maximo, obligatorio]
$campos = [
    'nombre' => [120, true], 'tipo_doc' => [20, true], 'num_doc' => [20, true], 'domicilio' => [200, true],
    'telefono' => [30, true], 'email' => [120, true], 'apoderado' => [120, false], 'bien' => [10, true],
    'descripcion' => [200, true], 'monto' => [30, false], 'tipo' => [10, true], 'detalle' => [2000, true], 'pedido' => [1000, true],
];
$v = [];
foreach ($campos as $k => [$max]) {
    $raw = $_POST[$k] ?? '';
    $v[$k] = is_string($raw) ? trim($raw) : '';
}
$error = '';

if ($listo && $_SERVER['REQUEST_METHOD'] === 'POST') {
    $ip = hash('sha256', $_SERVER['REMOTE_ADDR'] ?? '');
    foreach ($campos as $k => [$max, $req]) {
        // length en bytes: suficiente como tope contra abuso.
        if (($req && $v[$k] === '') || strlen($v[$k]) > $max * 2) {
            $error = $t('Completa todos los campos obligatorios.', 'Please fill in all required fields.');
        }
    }
    if (!hash_equals($_SESSION['reclamo_csrf'], (string) ($_POST['csrf'] ?? ''))) {
        $error = $t('La página caducó. Envía el formulario otra vez.', 'The page expired. Please send the form again.');
    } elseif (($_POST['website'] ?? '') !== '') { // campo trampa
        $error = $t('No se pudo enviar.', 'Could not send.');
    } elseif (!$error && !filter_var($v['email'], FILTER_VALIDATE_EMAIL)) {
        $error = $t('Revisa el correo.', 'Check the email address.');
    } elseif (!$error && (!in_array($v['tipo'], ['Reclamo', 'Queja'], true) || !in_array($v['bien'], ['Servicio', 'Producto'], true))) {
        $error = $t('Elige las opciones del formulario.', 'Choose the form options.');
    }
    if (!$error) {
        $pdo = reservas_db();
        $recent = $pdo->prepare('SELECT COUNT(*) FROM reclamos WHERE ip_hash = ? AND created_at > ?');
        $recent->execute([$ip, date('Y-m-d H:i:s', time() - 3600)]);
        if ($recent->fetchColumn() >= 5) {
            $error = $t('Demasiados envíos. Intenta en una hora o acércate a la oficina.', 'Too many submissions. Try again in an hour or visit our office.');
        } else {
            $row = $v + ['created_at' => date('Y-m-d H:i:s'), 'lang' => $lang, 'ip_hash' => $ip];
            $cols = array_keys($row);
            $pdo->prepare('INSERT INTO reclamos (' . implode(',', $cols) . ') VALUES (:' . implode(',:', $cols) . ')')->execute($row);
            $row += ['id' => $pdo->lastInsertId(), 'respuesta' => '', 'respondido_at' => ''];
            $_SESSION['reclamo_id'] = $row['id'];
            $asunto = 'Hoja de reclamacion ' . numero_hoja($row) . ' - SolyMar Paracas';
            $_SESSION['reclamo_correo'] = enviar_correo($row['email'], $asunto, hoja_texto($row));
            enviar_correo($e['correo'], $asunto, hoja_texto($row) . "\nResponder antes del " . fecha_limite($row['created_at']));
            header('Location: reclamaciones.php?ok=1&lang=' . $lang);
            exit;
        }
    }
}

$hoja = null;
if (isset($_GET['ok'], $_SESSION['reclamo_id'])) {
    $stmt = reservas_db()->prepare('SELECT * FROM reclamos WHERE id = ?');
    $stmt->execute([$_SESSION['reclamo_id']]);
    $hoja = $stmt->fetch(PDO::FETCH_ASSOC) ?: null;
}

$input = 'mt-1 w-full rounded-chip border border-on-surface/30 bg-surface-container px-4 py-3';
$field = function (string $name, string $label, string $attrs = '') use (&$v, $campos, $input) {
    [$max, $req] = $campos[$name];
    echo '<label class="block text-sm">' . h($label) . "<input class=\"$input\" name=\"$name\" maxlength=\"$max\" value=\"" . h($v[$name]) . '" ' . ($req ? 'required ' : '') . $attrs . '></label>';
};
$area = function (string $name, string $label) use (&$v, $campos, $input) {
    echo '<label class="block text-sm">' . h($label) . "<textarea class=\"$input\" name=\"$name\" rows=\"4\" maxlength=\"{$campos[$name][0]}\" required>" . h($v[$name]) . '</textarea></label>';
};
$select = function (string $name, string $label, array $options) use (&$v, $input) {
    echo '<label class="block text-sm">' . h($label) . "<select class=\"$input\" name=\"$name\">";
    foreach ($options as $value => $text) {
        echo '<option value="' . h($value) . '"' . ($v[$name] === $value ? ' selected' : '') . '>' . h($text) . '</option>';
    }
    echo '</select></label>';
};
$button = 'cursor-pointer rounded-card bg-action px-8 py-4 text-on-action hover:bg-action/85 print:hidden';
?>
<!doctype html>
<html lang="<?= $lang ?>">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title><?= $t('Libro de Reclamaciones', 'Complaints book') ?> | SolyMar Paracas</title>
    <?php $url = 'https://reservas.solymarparacas.com/reclamaciones.php'; // ?lang=es repite la version sin parametro ?>
    <link rel="canonical" href="<?= $url . ($lang === 'en' ? '?lang=en' : '') ?>">
    <link rel="alternate" hreflang="es" href="<?= $url ?>">
    <link rel="alternate" hreflang="en" href="<?= $url ?>?lang=en">
    <link rel="icon" href="img/SolyMar-web.png" type="image/png">
    <link rel="stylesheet" href="css/reclamos.css?v=1">
</head>
<body class="bg-surface font-sans text-on-surface leading-relaxed antialiased">
<header class="mx-auto flex max-w-[760px] items-center justify-between gap-4 px-4 pt-6 print:hidden">
    <a href="https://solymarparacas.com/<?= $lang === 'en' ? 'en/' : '' ?>"><img src="img/SolyMar-web.png" alt="SolyMar Paracas" class="h-10 w-auto rounded-full bg-white px-3 py-1"></a>
    <a class="rounded-full border border-on-surface px-4 py-2 text-sm" href="reclamaciones.php?lang=<?= $lang === 'en' ? 'es' : 'en' ?>"><?= $lang === 'en' ? 'Español' : 'English' ?></a>
</header>
<main class="mx-auto max-w-[760px] px-4 py-10">
    <h1 class="font-display text-display mb-3"><?= $t('Libro de Reclamaciones', 'Complaints book') ?></h1>
<?php if (!$listo): ?>
    <p><?= $t('El libro virtual está en preparación. Pide el libro físico en nuestra oficina de El Chaco, Paracas, o escríbenos por WhatsApp al +51 961 542 547.', 'The online book is being set up. Ask for the printed book at our El Chaco office in Paracas, or message us on WhatsApp at +51 961 542 547.') ?></p>
<?php else: ?>
    <p class="text-sm text-on-surface-variant mb-8"><?= h($e['razon_social']) ?> · RUC <?= h($e['ruc']) ?> · <?= h($e['direccion']) ?></p>
<?php if ($hoja): ?>
    <section class="rounded-card bg-surface-container p-6">
        <p class="mb-4"><?= $t('Registramos tu hoja. Guarda o imprime esta constancia. Responderemos en un plazo máximo de 15 días hábiles.', 'Your entry is registered. Save or print this receipt. We will reply within 15 business days.') ?>
        <?= ($_SESSION['reclamo_correo'] ?? false) ? $t('También la enviamos a tu correo.', 'We also sent it to your email.') : $t('No pudimos enviar el correo: guarda esta página.', 'We could not send the email: keep this page.') ?></p>
        <pre class="whitespace-pre-wrap break-words font-sans text-sm"><?= h(hoja_texto($hoja)) ?></pre>
    </section>
    <button type="button" class="<?= $button ?> mt-6" onclick="print()"><?= $t('Imprimir', 'Print') ?></button>
<?php else: ?>
    <?php if ($error): ?><p role="alert" class="mb-6 rounded-chip border-2 border-on-surface p-4"><?= h($error) ?></p><?php endif; ?>
    <form method="post" class="grid gap-5">
        <input type="hidden" name="csrf" value="<?= h($_SESSION['reclamo_csrf']) ?>">
        <input type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true" class="hidden">
        <h2 class="font-display text-heading-sm"><?= $t('1. Tus datos', '1. Your details') ?></h2>
        <?php $field('nombre', $t('Nombre completo', 'Full name'), 'autocomplete="name"'); ?>
        <div class="grid gap-5 sm:grid-cols-2">
            <?php $select('tipo_doc', $t('Documento', 'ID type'), ['DNI' => 'DNI', 'CE' => $t('Carné de extranjería', 'Foreigner ID'), 'Pasaporte' => $t('Pasaporte', 'Passport')]); ?>
            <?php $field('num_doc', $t('Número de documento', 'ID number')); ?>
        </div>
        <?php $field('domicilio', $t('Domicilio', 'Address'), 'autocomplete="street-address"'); ?>
        <div class="grid gap-5 sm:grid-cols-2">
            <?php $field('telefono', $t('Teléfono', 'Phone'), 'type="tel" autocomplete="tel"'); ?>
            <?php $field('email', $t('Correo', 'Email'), 'type="email" autocomplete="email"'); ?>
        </div>
        <?php $field('apoderado', $t('Si eres menor de edad: nombre de tu padre, madre o apoderado', 'If you are a minor: name of parent or guardian')); ?>
        <h2 class="font-display text-heading-sm mt-4"><?= $t('2. Lo que contrataste', '2. What you booked') ?></h2>
        <div class="grid gap-5 sm:grid-cols-2">
            <?php $select('bien', $t('Tipo de bien', 'Type'), ['Servicio' => $t('Servicio', 'Service'), 'Producto' => $t('Producto', 'Product')]); ?>
            <?php $field('monto', $t('Monto reclamado (opcional)', 'Amount claimed (optional)')); ?>
        </div>
        <?php $field('descripcion', $t('Tour o servicio y fecha', 'Tour or service and date')); ?>
        <h2 class="font-display text-heading-sm mt-4"><?= $t('3. Tu reclamo o queja', '3. Your claim or complaint') ?></h2>
        <?php $select('tipo', $t('Tipo', 'Type'), ['Reclamo' => $t('Reclamo: disconformidad con el servicio', 'Claim: about the service itself'), 'Queja' => $t('Queja: malestar con la atención', 'Complaint: about how you were treated')]); ?>
        <?php $area('detalle', $t('Qué pasó', 'What happened')); ?>
        <?php $area('pedido', $t('Qué pides', 'What you are asking for')); ?>
        <p class="text-sm text-on-surface-variant"><?= $t('Formular un reclamo no impide acudir a otras vías de solución ni es requisito previo para denunciar ante el INDECOPI. Responderemos en un plazo máximo de 15 días hábiles.', 'Filing a claim does not prevent other ways of solving the dispute and is not required before reporting to INDECOPI. We will reply within 15 business days.') ?>
        <a class="underline" href="https://solymarparacas.com/<?= $lang === 'en' ? 'en/' : '' ?>privacidad"><?= $t('Política de privacidad', 'Privacy policy') ?></a>.</p>
        <button type="submit" class="<?= $button ?> sm:w-fit"><?= $t('Enviar hoja de reclamación', 'Send form') ?></button>
    </form>
<?php endif; endif; ?>
</main>
</body>
</html>
