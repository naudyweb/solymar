<?php
// Panel del personal: ver y responder las hojas del Libro de Reclamaciones.
require_once __DIR__ . '/auth.php';
require_once __DIR__ . '/db.php';
require_once __DIR__ . '/layout.php';
require_once __DIR__ . '/reclamos_lib.php';

$pdo = reservas_db();
$aviso = '';

if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    csrf_check();
    $respuesta = trim((string) ($_POST['respuesta'] ?? ''));
    if ($respuesta !== '') {
        // Una respuesta ya enviada no se sobrescribe.
        $stmt = $pdo->prepare("UPDATE reclamos SET respuesta = ?, respondido_at = ? WHERE id = ? AND respondido_at = ''");
        $stmt->execute([$respuesta, date('Y-m-d H:i:s'), (int) $_POST['id']]);
        if ($stmt->rowCount()) {
            $q = $pdo->prepare('SELECT * FROM reclamos WHERE id = ?');
            $q->execute([(int) $_POST['id']]);
            $r = $q->fetch(PDO::FETCH_ASSOC);
            $aviso = enviar_correo($r['email'], 'Respuesta a tu hoja ' . numero_hoja($r) . ' - SolyMar Paracas', hoja_texto($r))
                ? 'Respuesta guardada y enviada al cliente.'
                : 'Respuesta guardada, pero el correo NO salió: envíala tú a ' . $r['email'];
        }
    }
}

reservas_page_start('Libro de Reclamaciones');
?>
<div class="max-w-5xl mx-auto px-4 py-8">
    <h1 class="text-2xl font-bold mb-4">Libro de Reclamaciones</h1>
    <?php if ($aviso): ?><p class="mb-4 font-semibold"><?= h($aviso) ?></p><?php endif; ?>
    <?php $rows = $pdo->query('SELECT * FROM reclamos ORDER BY id DESC')->fetchAll(PDO::FETCH_ASSOC); ?>
    <?php if (!$rows): ?><p>No hay reclamos registrados.</p><?php endif; ?>
    <?php foreach ($rows as $r): ?>
    <details class="mb-3 bg-surface-container rounded-lg p-4">
        <summary class="cursor-pointer font-semibold">N.º <?= numero_hoja($r) ?> · <?= h($r['nombre']) ?> ·
            <?= $r['respondido_at'] ? 'Respondido' : 'Pendiente, responder antes del ' . fecha_limite($r['created_at']) ?></summary>
        <pre class="text-sm font-manrope" style="white-space:pre-wrap;overflow-wrap:anywhere;margin:.75rem 0"><?= h(hoja_texto($r)) ?></pre>
        <?php if (!$r['respondido_at']): ?>
        <form method="post">
            <?= csrf_field() ?>
            <input type="hidden" name="id" value="<?= (int) $r['id'] ?>">
            <label class="block text-sm font-medium">Respuesta (no se puede cambiar después de enviarla)
                <textarea name="respuesta" rows="4" required class="w-full mt-1 rounded border p-2 bg-white text-black"></textarea></label>
            <button class="mt-2 bg-primary text-white rounded px-4 py-2 cursor-pointer">Guardar y enviar</button>
        </form>
        <?php endif; ?>
    </details>
    <?php endforeach; ?>
</div>
<?php
reservas_page_end();
