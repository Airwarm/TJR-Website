<?php
declare(strict_types=1);

function respond(int $status, string $message): void
{
    http_response_code($status);
    header('Cache-Control: no-store');
    header('X-Robots-Tag: noindex');
    $sent = $status === 200;
    if (strpos($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json') !== false) {
        header('Content-Type: application/json; charset=UTF-8');
        echo json_encode(['sent' => $sent, 'message' => $message], JSON_UNESCAPED_UNICODE);
        exit;
    }
    header('Content-Type: text/html; charset=UTF-8');
    $title = $sent ? 'Enquiry sent' : 'Enquiry could not be sent';
    $notice = htmlspecialchars($message, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
    echo <<<HTML
<!doctype html><html lang="en-GB"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{$title} | TJR Plumbing &amp; Tiling</title><link rel="stylesheet" href="/assets/style.css">
</head><body><main class="wrap section"><h1>{$title}</h1><p>{$notice}</p>
<p><a href="/contact">Back to contact</a> · <a href="tel:+447971599511">Call 07971 599511</a></p>
</main></body></html>
HTML;
    exit;
}

function field(string $name): string
{
    $value = $_POST[$name] ?? '';
    return is_string($value) ? trim($value) : '';
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Allow: POST');
    respond(405, 'Please use the contact form to send your enquiry.');
}

if (($_SERVER['HTTP_ORIGIN'] ?? '') !== 'https://tjrplumbingandtiling.co.uk') {
    respond(403, 'Please open the contact page and try again.');
}

if ((int) ($_SERVER['CONTENT_LENGTH'] ?? 0) > 16000) {
    respond(413, 'Please shorten your message and try again.');
}

$success = 'Thanks. Your enquiry has been sent to TJR.';
if (field('website') !== '') {
    respond(200, $success);
}

$name = field('name');
$email = field('email');
$phone = field('phone');
$postcode = strtoupper(field('postcode'));
$service = field('service');
$details = field('details');
$services = ['Full bathroom renovation', 'Wetroom', 'Bathroom tiling', 'Other bathroom project'];

if ($name === '' || strlen($name) > 400
    || strlen($email) > 254 || !filter_var($email, FILTER_VALIDATE_EMAIL)
    || preg_match('/[\r\n]/', $email)
    || ($phone !== '' && !preg_match('/^[+0-9(). -]{5,30}$/', $phone))
    || !preg_match('/^[A-Z0-9][A-Z0-9 ]{2,11}$/', $postcode)
    || !in_array($service, $services, true)
    || $details === '' || strlen($details) > 6000
) {
    respond(422, 'Please check your contact and project details, then try again.');
}

$message = implode("\r\n", [
    'New enquiry from the TJR website', '',
    'Name: ' . $name,
    'Email: ' . $email,
    'Phone: ' . ($phone !== '' ? $phone : 'Not provided'),
    'Postcode: ' . $postcode,
    'Project: ' . $service, '',
    $details,
]);
$headers = [
    'From' => 'TJR Website <no-reply@tjrplumbingandtiling.co.uk>',
    'Reply-To' => $email,
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8',
];
if (!function_exists('mail') || !mail('tjr@plumbershipley.co.uk', 'TJR website enquiry', $message, $headers)) {
    respond(503, 'We couldn’t send your enquiry just now. Please try again or give us a call.');
}
respond(200, $success);
