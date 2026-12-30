<?php
// Textos bilingues usados en el voucher y en el resto de la herramienta.

const RESERVAS_STRINGS = [
    'voucher_title'    => ['es' => 'Voucher de Reserva', 'en' => 'Booking Voucher'],
    'code'             => ['es' => 'Código de reserva', 'en' => 'Booking code'],
    'client_details'   => ['es' => 'Datos del cliente', 'en' => 'Client details'],
    'client'           => ['es' => 'Nombre', 'en' => 'Name'],
    'phone'            => ['es' => 'Teléfono / WhatsApp', 'en' => 'Phone / WhatsApp'],
    'date'             => ['es' => 'Fecha', 'en' => 'Date'],
    'time'             => ['es' => 'Hora', 'en' => 'Time'],
    'time_hint'        => ['es' => 'Inicio del tour', 'en' => 'Activity start'],
    'meeting_point'    => ['es' => 'Punto de encuentro / Horario', 'en' => 'Meeting point / Schedule'],
    'hotel'            => ['es' => 'Hotel', 'en' => 'Hotel'],
    'pickup_time'      => ['es' => 'Recojo', 'en' => 'Pick-up'],
    'pickup_hint'      => ['es' => 'En tu hotel', 'en' => 'At your hotel'],
    'num_people'       => ['es' => 'Personas', 'en' => 'People'],
    'payment'          => ['es' => 'Pago', 'en' => 'Payment'],
    'price_total'      => ['es' => 'Precio total', 'en' => 'Total price'],
    'notes'            => ['es' => 'Notas', 'en' => 'Notes'],
    'issued_on'        => ['es' => 'Emitido el', 'en' => 'Issued on'],
    'footer_note'      => [
        'es' => 'Presenta este voucher, impreso o en tu celular, el día de tu actividad.',
        'en' => 'Show this voucher, printed or on your phone, on the day of your activity.',
    ],
    'footer_contact'   => ['es' => 'Consultas por WhatsApp: +51 961 542 547', 'en' => 'Questions on WhatsApp: +51 961 542 547'],
    'payment_pagado'   => ['es' => 'Pagado', 'en' => 'Paid'],
    'payment_pendiente'=> ['es' => 'Pendiente', 'en' => 'Pending'],
    'payment_parcial'  => ['es' => 'Pago parcial', 'en' => 'Partial payment'],
];

function t(string $key, string $lang): string
{
    $lang = $lang === 'en' ? 'en' : 'es';
    return RESERVAS_STRINGS[$key][$lang] ?? $key;
}

function payment_status_label(string $status, string $lang): string
{
    return t('payment_' . $status, $lang);
}

// Completa un precio tipeado a mano con el simbolo de moneda y dos decimales
// (price_total es texto libre: los tours con calculo automatico ya llegan
// como "S/ 160.00", pero uno escrito a mano -como en Traslado VIP- puede
// llegar como "280", sin simbolo ni decimales). Si no es un monto simple
// (texto libre, un rango, etc.) se deja tal cual.
// Se usa al guardar, para que el dato en la BD quede completo desde el origen.
function reservas_normalize_price(string $priceTotal, string $currency): string
{
    $priceTotal = trim($priceTotal);
    if ($priceTotal === '') {
        return '';
    }

    $amount = $priceTotal;
    if (str_starts_with($amount, 'S/')) {
        $amount = trim(substr($amount, 2));
    } elseif (str_starts_with($amount, '$')) {
        $amount = trim(substr($amount, 1));
    }

    if (!is_numeric($amount)) {
        return $priceTotal;
    }

    $symbol = $currency === 'USD' ? '$' : 'S/';
    return $symbol . ' ' . number_format((float) $amount, 2, '.', '');
}

// Formatea el precio para mostrar (voucher/historial), cubriendo tambien
// reservas guardadas antes de que reservas_normalize_price existiera.
function reservas_format_price(string $priceTotal, string $currency): string
{
    $priceTotal = reservas_normalize_price(trim($priceTotal), $currency);
    if ($priceTotal === '') {
        $symbol = $currency === 'USD' ? '$' : 'S/';
        return $symbol . ' —';
    }

    return $priceTotal;
}

// Minusculas y sin tildes, para buscar y ordenar nombres (sin depender de mbstring ni intl).
function reservas_plain(string $text): string
{
    return strtolower(strtr($text, [
        'á' => 'a', 'à' => 'a', 'â' => 'a', 'ã' => 'a', 'ä' => 'a', 'Á' => 'a', 'À' => 'a', 'Â' => 'a', 'Ã' => 'a', 'Ä' => 'a',
        'é' => 'e', 'è' => 'e', 'ê' => 'e', 'ë' => 'e', 'É' => 'e', 'È' => 'e', 'Ê' => 'e', 'Ë' => 'e',
        'í' => 'i', 'ì' => 'i', 'î' => 'i', 'ï' => 'i', 'Í' => 'i', 'Ì' => 'i', 'Î' => 'i', 'Ï' => 'i',
        'ó' => 'o', 'ò' => 'o', 'ô' => 'o', 'õ' => 'o', 'ö' => 'o', 'Ó' => 'o', 'Ò' => 'o', 'Ô' => 'o', 'Õ' => 'o', 'Ö' => 'o',
        'ú' => 'u', 'ù' => 'u', 'û' => 'u', 'ü' => 'u', 'Ú' => 'u', 'Ù' => 'u', 'Û' => 'u', 'Ü' => 'u',
        'ñ' => 'n', 'Ñ' => 'n', 'ç' => 'c', 'Ç' => 'c',
    ]));
}

// Busca en nombre, codigo y telefono: todas las palabras, en cualquier orden.
// Un numero se compara con el telefono sin espacios, guiones ni "+".
function reservas_matches(array $r, string $q): bool
{
    if (preg_match('/^[\d\s()+.-]+$/', $q) && ($digits = preg_replace('/\D/', '', $q)) !== ''
        && str_contains(preg_replace('/\D/', '', $r['client_phone']), $digits)) {
        return true;
    }
    $text = reservas_plain("{$r['client_name']} {$r['code']} {$r['client_phone']}");
    foreach (preg_split('/\s+/', reservas_plain(trim($q))) as $word) {
        if (!str_contains($text, $word)) {
            return false;
        }
    }
    return true;
}

const RESERVAS_MONTHS = [
    'es' => ['enero', 'febrero', 'marzo', 'abril', 'mayo', 'junio', 'julio', 'agosto', 'septiembre', 'octubre', 'noviembre', 'diciembre'],
    'en' => ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'],
];

const RESERVAS_WEEKDAYS = [
    'es' => ['Domingo', 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado'],
    'en' => ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
];

// Fecha corta y dia de la semana para la franja del voucher: ['10 ene 2027', 'Domingo'].
function format_date_short(string $dateStr, string $lang): array
{
    $ts = strtotime($dateStr);
    if ($ts === false) {
        return [$dateStr, ''];
    }
    $month = substr(RESERVAS_MONTHS[$lang][(int) date('n', $ts) - 1], 0, 3);
    $date = $lang === 'en' ? $month . date(' j, Y', $ts) : date('j ', $ts) . $month . date(' Y', $ts);

    return [$date, RESERVAS_WEEKDAYS[$lang][(int) date('w', $ts)]];
}

// Formatea una fecha Y-m-d (o una fecha/hora ISO) sin depender de la extension intl.
function format_date(string $dateStr, string $lang): string
{
    if ($dateStr === '') {
        return '';
    }
    $ts = strtotime($dateStr);
    if ($ts === false) {
        return $dateStr;
    }
    $day = (int) date('j', $ts);
    $month = RESERVAS_MONTHS[$lang === 'en' ? 'en' : 'es'][(int) date('n', $ts) - 1];
    $year = date('Y', $ts);

    return $lang === 'en' ? "{$month} {$day}, {$year}" : "{$day} de {$month} de {$year}";
}
