<?php
// Comun al formulario publico (reclamaciones.php) y al panel (reclamos.php).
date_default_timezone_set('America/Lima');

function h(string $s): string
{
    return htmlspecialchars($s, ENT_QUOTES, 'UTF-8');
}

function empresa(): array
{
    return json_decode((string) file_get_contents(__DIR__ . '/empresa.json'), true) ?: [];
}

function numero_hoja(array $r): string
{
    return str_pad((string) $r['id'], 6, '0', STR_PAD_LEFT) . '-' . substr($r['created_at'], 0, 4);
}

// shortcut: solo salta sabados y domingos; con feriados el plazo real es algo mayor, asi que esta fecha nunca se pasa.
function fecha_limite(string $desde): string
{
    $d = new DateTime($desde);
    for ($n = 0; $n < 15;) {
        $d->modify('+1 day');
        if ($d->format('N') < 6) {
            $n++;
        }
    }
    return $d->format('d/m/Y');
}

// Texto de la hoja, para el correo de constancia y de respuesta.
function hoja_texto(array $r): string
{
    $e = empresa();
    return "HOJA DE RECLAMACION N. " . numero_hoja($r) . "\nFecha: {$r['created_at']}\n"
        . "Proveedor: {$e['razon_social']} - RUC {$e['ruc']} - {$e['direccion']}\n\n"
        . "Consumidor: {$r['nombre']} ({$r['tipo_doc']} {$r['num_doc']})\nDomicilio: {$r['domicilio']}\n"
        . "Telefono: {$r['telefono']}\nCorreo: {$r['email']}\n"
        . ($r['apoderado'] !== '' ? "Padre, madre o apoderado: {$r['apoderado']}\n" : '')
        . "\nBien contratado: {$r['bien']} - {$r['descripcion']}\nMonto reclamado: {$r['monto']}\n"
        . "Tipo: {$r['tipo']}\nDetalle: {$r['detalle']}\nPedido: {$r['pedido']}\n"
        . ($r['respuesta'] !== '' ? "\nRespuesta del proveedor ({$r['respondido_at']}):\n{$r['respuesta']}\n" : '');
}

// $to ya viene validado (FILTER_VALIDATE_EMAIL), sin saltos de linea.
function enviar_correo(string $to, string $subject, string $body): bool
{
    $from = empresa()['correo'] ?? '';
    if (!filter_var($from, FILTER_VALIDATE_EMAIL)) {
        return false;
    }
    $headers = "From: SolyMar Paracas <{$from}>\r\nContent-Type: text/plain; charset=UTF-8";
    return @mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers);
}
