<?php
require_once __DIR__ . '/session.php';
require_once __DIR__ . '/config.php';
require_once __DIR__ . '/layout.php';

if (!empty($_SESSION['reservas_auth'])) {
    header('Location: index.php');
    exit;
}

$error = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $password = (string) ($_POST['password'] ?? '');
    if ($password !== '' && password_verify($password, RESERVAS_PASSWORD_HASH)) {
        session_regenerate_id(true);
        $_SESSION['reservas_auth'] = true;
        header('Location: index.php');
        exit;
    }
    $error = 'Clave incorrecta. Intenta de nuevo.';
}

reservas_page_start('Iniciar sesión', false);
?>
<div class="mx-auto max-w-[1040px] gutter py-8 sm:py-16 grid gap-5 md:grid-cols-2">
    <div class="photo h-48 md:h-auto"><img src="img/tours/reserva-nacional-paracas.jpg" alt="Acantilados de la Reserva Nacional de Paracas al atardecer" width="1200" height="630"></div>
    <div class="panel p-6 sm:p-10">
        <img src="img/SolyMar-web.png" alt="SolyMar Paracas" width="310" height="100" class="h-12 w-auto mb-8">
        <h1 class="font-display text-heading-lg mb-2">Reservas</h1>
        <p class="text-on-surface-variant mb-6">Uso interno. Ingresa la clave de acceso del equipo.</p>

        <?php if ($error !== ''): ?>
            <p role="alert" class="rounded-chip border-2 border-on-surface px-4 py-3 mb-5"><?= htmlspecialchars($error, ENT_QUOTES) ?></p>
        <?php endif; ?>

        <form method="post" class="space-y-5">
            <div>
                <label for="password" class="block text-sm font-medium mb-1.5">Clave</label>
                <input type="password" id="password" name="password" required autofocus autocomplete="current-password" class="control">
            </div>
            <button type="submit" class="btn w-full">Entrar</button>
        </form>
    </div>
</div>
<?php
reservas_page_end();
