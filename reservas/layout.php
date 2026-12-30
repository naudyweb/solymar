<?php
// Cabecera y pie de pagina comunes a todas las paginas de la herramienta de reservas.

function reservas_page_start(string $title, bool $showNav = true): void
{
    ?>
<!doctype html>
<html lang="es" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="robots" content="noindex, nofollow">
    <title><?= htmlspecialchars($title, ENT_QUOTES) ?> · Reservas SolyMar Paracas</title>
    <link rel="icon" href="img/SolyMar-web.png" type="image/png">
    <link rel="stylesheet" href="css/style.css?v=<?= filemtime(__DIR__ . '/css/style.css') ?>">
    <link rel="stylesheet" href="css/reservas.css">
</head>
<body class="bg-surface font-sans text-on-surface leading-relaxed antialiased min-h-screen flex flex-col">
    <?php if ($showNav): ?>
    <header class="no-print">
        <div class="wrap gutter py-4 flex flex-wrap items-center justify-between gap-x-6 gap-y-3">
            <a href="index.php"><img src="img/SolyMar-web.png" alt="SolyMar Paracas, reservas" width="310" height="100" class="h-11 w-auto"></a>
            <nav class="flex flex-wrap items-center gap-x-5 gap-y-1 text-[0.9375rem] font-medium">
                <?php foreach (['index.php' => 'Nueva reserva', 'historial.php' => 'Historial', 'reclamos.php' => 'Reclamos'] as $file => $label): ?>
                <?php $current = basename($_SERVER['SCRIPT_NAME']) === $file && !isset($_GET['id']); ?>
                <a href="<?= $file ?>" <?= $current ? 'aria-current="page"' : '' ?>
                   class="py-2 underline-offset-8 decoration-2 hover:text-primary <?= $current ? 'underline decoration-tertiary' : '' ?>"><?= $label ?></a>
                <?php endforeach; ?>
                <a href="logout.php" class="py-2 text-on-surface-variant hover:text-on-surface">Salir</a>
            </nav>
        </div>
    </header>
    <?php endif; ?>
    <main class="flex-1">
    <?php
}

function reservas_page_end(): void
{
    ?>
    </main>
    <footer class="no-print text-center text-xs text-on-surface-variant py-6">
        SolyMar Paracas &middot; Herramienta interna de reservas
    </footer>
</body>
</html>
    <?php
}

// Muestra los mensajes flash guardados en sesion (uso: reservas_flash('ok', '...') antes de un redirect).
function reservas_set_flash(string $type, string $message): void
{
    $_SESSION['flash'] = ['type' => $type, 'message' => $message];
}

function reservas_render_flash(): void
{
    if (empty($_SESSION['flash'])) {
        return;
    }
    $flash = $_SESSION['flash'];
    unset($_SESSION['flash']);
    $color = $flash['type'] === 'error' ? 'border-2 border-on-surface' : 'bg-secondary-container';
    echo '<div class="wrap gutter pt-2 no-print"><div role="status" class="rounded-chip px-4 py-3 ' . $color . '">'
        . htmlspecialchars($flash['message'], ENT_QUOTES) . '</div></div>';
}
