<?php
// AART enquiry handler: every form on the site posts here; mail goes to info@aartgroup.in
header('Content-Type: application/json; charset=utf-8');
header('X-Content-Type-Options: nosniff');
@ini_set('display_errors', '0');

// Any fatal error / exception is returned as JSON, so the website popup can show the real reason.
function aart_fail($detail) {
    if (!headers_sent()) { header('Content-Type: application/json; charset=utf-8'); http_response_code(500); }
    echo json_encode(['ok' => false, 'message' => 'The mail script hit a server error.', 'detail' => $detail]);
}
register_shutdown_function(function () {
    $e = error_get_last();
    if ($e && in_array($e['type'], [E_ERROR, E_PARSE, E_CORE_ERROR, E_COMPILE_ERROR, E_USER_ERROR], true)) {
        aart_fail($e['message'] . ' (' . basename($e['file']) . ':' . $e['line'] . ', PHP ' . PHP_VERSION . ')');
    }
});
set_exception_handler(function ($ex) {
    aart_fail(get_class($ex) . ': ' . $ex->getMessage() . ' (' . basename($ex->getFile()) . ':' . $ex->getLine() . ', PHP ' . PHP_VERSION . ')');
});

const TO_EMAIL = 'info@aartgroup.in';

function out($ok, $msg, $code = 200, $detail = '') {
    http_response_code($code);
    echo json_encode(['ok' => $ok, 'message' => $msg, 'detail' => $detail]);
    exit;
}
function pv($k, $d = '') { return isset($_POST[$k]) ? $_POST[$k] : $d; }
function cv($a, $k, $d = '') { return (is_array($a) && isset($a[$k])) ? $a[$k] : $d; }
function clean($v, $max = 2000) {
    $v = is_string($v) ? trim($v) : '';
    $v = str_replace(["\r", "\0"], '', $v);
    return mb_substr($v, 0, $max);
}
function oneline($v, $max = 200) {
    return preg_replace('/[\r\n]+/', ' ', clean($v, $max));
}

if ($_SERVER['REQUEST_METHOD'] !== 'POST') out(false, 'Method not allowed', 405);
if (!empty($_POST['website'])) out(true, 'OK'); // honeypot: pretend success

$name    = oneline(pv('name', ''), 120);
$phone   = oneline(pv('phone', ''), 40);
$email   = oneline(pv('email', ''), 160);
$topic   = oneline(pv('topic', 'General enquiry'), 80);
$page    = oneline(pv('page', ''), 160);
$message = clean(pv('message', ''), 3000);

$phone = preg_replace('/[\s-]+/', '', $phone);
if ($name === '' || !preg_match('/^(\+[0-9]{10,15}|[0-9]{10})$/', $phone) || !filter_var($email, FILTER_VALIDATE_EMAIL)) {
    out(false, 'Please enter your name, a valid phone number and a valid email.', 422);
}

$host    = preg_replace('/[^a-z0-9.\-]/i', '', cv($_SERVER, 'HTTP_HOST', 'aartgroup.in'));
$host    = preg_replace('/^www\./i', '', $host);
$subject = 'AART enquiry: ' . $topic;
$body    = "New enquiry from the AART website\n\n"
         . "Name:    $name\nPhone:   $phone\nEmail:   $email\nTopic:   $topic\n"
         . "\nMessage:\n" . ($message !== '' ? $message : '(none)') . "\n";

$cfg0 = is_file(__DIR__ . '/mail-config.php') ? (include __DIR__ . '/mail-config.php') : [];
$fromAddr = cv($cfg0, 'from_email', 'info@' . $host);
$headers = [
    'From' => 'AART Website <' . $fromAddr . '>',
    'Reply-To' => $name . ' <' . $email . '>',
    'MIME-Version' => '1.0',
    'Content-Type' => 'text/plain; charset=UTF-8',
    'X-Mailer' => 'PHP/' . phpversion(),
];
$encSubject = '=?UTF-8?B?' . base64_encode($subject) . '?=';

function smtp_send($c, $to, $subject, $body, $replyName, $replyEmail, &$err) {
    $secure = cv($c, 'secure', '');
    $remote = ($secure === 'ssl' ? 'ssl://' : 'tcp://') . $c['host'] . ':' . (int)$c['port'];
    $fp = @stream_socket_client($remote, $en, $es, 15, STREAM_CLIENT_CONNECT);
    if (!$fp) { $err = "Could not connect to SMTP server {$c['host']}:{$c['port']} ($es)"; return false; }
    stream_set_timeout($fp, 15);
    $read = function () use ($fp) {
        $r = '';
        while (($l = fgets($fp, 515)) !== false) { $r .= $l; if (strlen($l) < 4 || $l[3] === ' ') break; }
        return $r;
    };
    $cmd = function ($s, $ok) use ($fp, $read, &$err) {
        if ($s !== null) fwrite($fp, $s . "\r\n");
        $r = $read();
        if (substr($r, 0, 3) !== (string)$ok) { $err = trim($r) ?: 'No response from SMTP server'; return false; }
        return true;
    };
    $host = cv($_SERVER, 'HTTP_HOST', 'localhost');
    if (!$cmd(null, 220) || !$cmd('EHLO ' . $host, 250)) { fclose($fp); return false; }
    if ($secure === 'tls') {
        if (!$cmd('STARTTLS', 220)) { fclose($fp); return false; }
        if (!@stream_socket_enable_crypto($fp, true, STREAM_CRYPTO_METHOD_TLS_CLIENT)) { $err = 'TLS handshake with SMTP server failed'; fclose($fp); return false; }
        if (!$cmd('EHLO ' . $host, 250)) { fclose($fp); return false; }
    }
    if (cv($c, 'username', '') !== '') {
        if (!$cmd('AUTH LOGIN', 334) || !$cmd(base64_encode($c['username']), 334) || !$cmd(base64_encode($c['password']), 235)) {
            $err = 'SMTP login failed: ' . $err; fclose($fp); return false;
        }
    }
    $from = $c['from_email'];
    if (!$cmd("MAIL FROM:<$from>", 250) || !$cmd("RCPT TO:<$to>", 250) || !$cmd('DATA', 354)) { fclose($fp); return false; }
    $hdr = "Date: " . date('r') . "\r\n"
         . 'From: =?UTF-8?B?' . base64_encode(cv($c, 'from_name', 'AART Website')) . "?= <$from>\r\n"
         . "To: <$to>\r\n"
         . 'Reply-To: =?UTF-8?B?' . base64_encode($replyName) . "?= <$replyEmail>\r\n"
         . 'Subject: =?UTF-8?B?' . base64_encode($subject) . "?=\r\n"
         . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n";
    $data = $hdr . chunk_split(base64_encode($body));
    fwrite($fp, $data . "\r\n.\r\n");
    $ok = $cmd(null, 250);
    @fwrite($fp, "QUIT\r\n"); fclose($fp);
    return $ok;
}

$cfg = is_file(__DIR__ . '/mail-config.php') ? (include __DIR__ . '/mail-config.php') : [];
$to  = cv($cfg, 'to_email', TO_EMAIL);
if (!empty($cfg['host']) && !empty($cfg['username'])) {
    $err = '';
    if (!smtp_send($cfg, $to, $subject, $body, $name, $email, $err)) {
        error_log('AART send-mail SMTP failed: ' . $err);
        out(false, 'The mail server did not accept the message.', 500, $err);
    }
    out(true, 'Thank you. Our team will contact you shortly.');
}

$sent = @mail($to, $encSubject, $body, $headers, "-f" . $fromAddr);
if (!$sent) {
    $err = error_get_last();
    $detail = html_entity_decode(strip_tags(cv($err, 'message', 'mail() returned false')));
    error_log('AART send-mail failed: ' . $detail);
    out(false, 'The mail server did not accept the message.', 500, $detail);
}
out(true, 'Thank you. Our team will contact you shortly.');
