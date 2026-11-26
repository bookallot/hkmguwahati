<?php
/**
 * HKM Guwahati — Donation Receipt Email Sender
 * ==============================================
 * Endpoint: POST /api/send-receipt.php
 * Receives JSON payload from the browser after Razorpay payment.
 * Generates a personalized HTML email and attaches the PDF receipt.
 * Sends via Hostinger SMTP using PHPMailer.
 *
 * Required POST JSON fields:
 *   donor_name, donor_email, donor_contact, donor_address,
 *   seva, amount, payment_id, receipt_no, date, pdf_base64
 */

declare(strict_types=1);

// ── Bootstrap ──────────────────────────────────────────────────────────────
use PHPMailer\PHPMailer\PHPMailer;
use PHPMailer\PHPMailer\SMTP;
use PHPMailer\PHPMailer\Exception as MailException;

require_once __DIR__ . '/phpmailer/Exception.php';
require_once __DIR__ . '/phpmailer/PHPMailer.php';
require_once __DIR__ . '/phpmailer/SMTP.php';

$config = require __DIR__ . '/smtp-config.php';

// ── CORS Headers ───────────────────────────────────────────────────────────
$origin = $_SERVER['HTTP_ORIGIN'] ?? '';
if (in_array($origin, $config['allowed_origins'], true)) {
    header('Access-Control-Allow-Origin: ' . $origin);
}
header('Access-Control-Allow-Methods: POST, OPTIONS');
header('Access-Control-Allow-Headers: Content-Type');
header('Content-Type: application/json; charset=UTF-8');

// Handle preflight OPTIONS
if ($_SERVER['REQUEST_METHOD'] === 'OPTIONS') {
    http_response_code(204);
    exit;
}

// ── Only allow POST ────────────────────────────────────────────────────────
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['success' => false, 'error' => 'Method not allowed']);
    exit;
}

// ── Parse JSON body ────────────────────────────────────────────────────────
$raw  = file_get_contents('php://input');
$data = json_decode($raw, true);

if (!$data) {
    http_response_code(400);
    echo json_encode(['success' => false, 'error' => 'Invalid JSON payload']);
    exit;
}

// ── Validate required fields ───────────────────────────────────────────────
$required = ['donor_name', 'donor_email', 'amount', 'receipt_no'];
foreach ($required as $field) {
    if (empty($data[$field])) {
        http_response_code(400);
        echo json_encode(['success' => false, 'error' => "Missing required field: $field"]);
        exit;
    }
}

// ── Sanitise inputs ────────────────────────────────────────────────────────
function s(string $v): string { return htmlspecialchars(trim($v), ENT_QUOTES, 'UTF-8'); }

$donorName    = s($data['donor_name']    ?? '');
$donorEmail   = filter_var(trim($data['donor_email'] ?? ''), FILTER_VALIDATE_EMAIL);
$donorContact = s($data['donor_contact'] ?? '');
$donorAddress = s($data['donor_address'] ?? 'Not provided');
$seva         = s($data['seva']          ?? 'Temple Devotional Offering');
$amount       = s($data['amount']        ?? '');       // already formatted e.g. ₹5,100.00
$paymentId    = s($data['payment_id']    ?? 'N/A');
$receiptNo    = s($data['receipt_no']    ?? '');
$date         = s($data['date']          ?? date('d M Y'));
$pdfBase64    = $data['pdf_base64']      ?? '';         // raw base64 string (no data URI prefix)

if (!$donorEmail) {
    http_response_code(400);
    echo json_encode(['success' => false, 'error' => 'Invalid donor email address']);
    exit;
}

// ── Build HTML email body ──────────────────────────────────────────────────
ob_start();
?>
<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>Donation Receipt</title></head>
<body style="margin:0;padding:0;background:#f9f5f0;font-family:Arial,Helvetica,sans-serif;">
<table width="100%" cellpadding="0" cellspacing="0" style="background:#f9f5f0;padding:24px 0;">
  <tr><td align="center">
    <table width="600" cellpadding="0" cellspacing="0" style="max-width:600px;width:100%;background:#ffffff;border-radius:12px;overflow:hidden;box-shadow:0 4px 24px rgba(0,0,0,0.10);">

      <!-- ── Header ── -->
      <tr>
        <td style="background:linear-gradient(135deg,#ea580c 0%,#f5861f 100%);padding:28px 32px;text-align:center;">
          <img src="https://hkmguwahati.org/wp-content/uploads/2024/11/colored_logo_guw-1.jpg"
               alt="HKM Guwahati" height="64" style="border-radius:8px;margin-bottom:12px;display:block;margin-left:auto;margin-right:auto;"/>
          <h1 style="color:#ffffff;margin:0;font-size:20px;letter-spacing:0.5px;">HARE KRISHNA MOVEMENT</h1>
          <p style="color:#ffe0c0;margin:4px 0 0;font-size:12px;">GUWAHATI</p>
          <p style="color:#ffe0c0;margin:6px 0 0;font-size:11px;font-style:italic;">
            Serving the mission of His Divine Grace A.C. Bhaktivedanta Swami Prabhupada
          </p>
        </td>
      </tr>

      <!-- ── Receipt Title ── -->
      <tr>
        <td style="background:#f5861f;padding:10px 32px;text-align:center;">
          <h2 style="color:#ffffff;margin:0;font-size:14px;letter-spacing:2px;text-transform:uppercase;">
            🪷 Official Donation Receipt
          </h2>
        </td>
      </tr>

      <!-- ── Greeting ── -->
      <tr>
        <td style="padding:28px 32px 16px;">
          <p style="font-size:16px;color:#331d05;margin:0 0 8px;">
            Dear <strong><?= $donorName ?></strong>,
          </p>
          <p style="font-size:14px;color:#555;line-height:1.7;margin:0;">
            🙏 <em>Hare Krishna!</em> Thank you for your generous offering to <strong>Sri Sri Radha Damodara</strong>.
            Your contribution helps us continue the divine mission of His Divine Grace Srila Prabhupada —
            spreading Krishna consciousness and serving the community in Guwahati and beyond.
          </p>
        </td>
      </tr>

      <!-- ── Receipt Details ── -->
      <tr>
        <td style="padding:0 32px 20px;">
          <table width="100%" cellpadding="0" cellspacing="0" style="border-radius:8px;overflow:hidden;border:1px solid #f5dab5;">
            <tr style="background:#fff3e0;">
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;width:42%;border-bottom:1px solid #fde8c8;">Receipt Number</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;"><strong><?= $receiptNo ?></strong></td>
            </tr>
            <tr>
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;border-bottom:1px solid #fde8c8;">Date</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;"><?= $date ?></td>
            </tr>
            <tr style="background:#fff3e0;">
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;border-bottom:1px solid #fde8c8;">Donor Name</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;"><?= $donorName ?></td>
            </tr>
            <tr>
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;border-bottom:1px solid #fde8c8;">Contact</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;"><?= $donorContact ?></td>
            </tr>
            <tr style="background:#fff3e0;">
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;border-bottom:1px solid #fde8c8;">Address</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;"><?= $donorAddress ?></td>
            </tr>
            <tr>
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;border-bottom:1px solid #fde8c8;">Seva / Purpose</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;"><?= $seva ?></td>
            </tr>
            <tr style="background:#fff3e0;">
              <td style="padding:10px 16px;font-size:12px;font-weight:bold;color:#92400e;border-bottom:1px solid #fde8c8;">Payment ID</td>
              <td style="padding:10px 16px;font-size:12px;color:#331d05;border-bottom:1px solid #fde8c8;font-family:monospace;"><?= $paymentId ?></td>
            </tr>
            <!-- Amount row highlighted -->
            <tr>
              <td colspan="2" style="background:linear-gradient(135deg,#ea580c,#f5861f);padding:16px;text-align:center;border-radius:0 0 8px 8px;">
                <span style="color:#fff;font-size:11px;text-transform:uppercase;letter-spacing:1px;">Amount Received</span><br>
                <strong style="color:#ffffff;font-size:26px;"><?= $amount ?></strong>
              </td>
            </tr>
          </table>
        </td>
      </tr>

      <!-- ── 80G Exemption ── -->
      <tr>
        <td style="padding:0 32px 20px;">
          <div style="background:#f0fdf4;border:1px solid #86efac;border-left:4px solid #22c55e;border-radius:8px;padding:14px 16px;">
            <p style="margin:0 0 4px;font-size:12px;font-weight:bold;color:#166534;">📋 80G Tax Exemption Certificate</p>
            <p style="margin:0;font-size:11.5px;color:#166534;line-height:1.6;">
              Donations to this institution are exempted u/s 80G Vide<br>
              <strong>14/80G/CT/GHY II/2011 12/4751 06 DTD:29/02/2012</strong><br>
              <strong>PAN: AAATH8871J</strong>
            </p>
          </div>
        </td>
      </tr>

      <!-- ── Signature ── -->
      <tr>
        <td style="padding:0 32px 24px;">
          <table width="100%" cellpadding="0" cellspacing="0">
            <tr>
              <td style="width:55%;font-size:12px;color:#555;line-height:1.7;vertical-align:top;">
                <p style="margin:0;font-style:italic;color:#ea580c;font-size:14px;">Hare Krishna!</p>
                <p style="margin:6px 0 0;font-size:12px;color:#555;">
                  Your devotion helps us serve the mission<br>of Srila Prabhupada every day. This receipt<br>
                  is valid for 80G tax deduction purposes.
                </p>
              </td>
              <td style="width:45%;text-align:right;vertical-align:top;">
                <img src="https://hkmguwahati.org/wp-content/uploads/2025/12/sign_jd.png"
                     alt="Signature" height="50" style="display:block;margin-left:auto;"/>
                <p style="margin:4px 0 0;font-size:12px;font-weight:bold;color:#331d05;text-align:right;">Janardhan Das</p>
                <p style="margin:2px 0 0;font-size:11px;color:#777;text-align:right;">President</p>
                <p style="margin:2px 0 0;font-size:11px;color:#777;text-align:right;">Hare Krishna Movement, Guwahati</p>
              </td>
            </tr>
          </table>
        </td>
      </tr>

      <!-- ── PDF notice ── -->
      <tr>
        <td style="padding:0 32px 20px;">
          <div style="background:#fffbeb;border:1px solid #fde68a;border-radius:8px;padding:12px 16px;text-align:center;">
            <p style="margin:0;font-size:12px;color:#92400e;">
              📎 Your official PDF receipt is <strong>attached to this email</strong>. Please save it for your tax records.
            </p>
          </div>
        </td>
      </tr>

      <!-- ── Footer ── -->
      <tr>
        <td style="background:linear-gradient(135deg,#ea580c 0%,#f5861f 100%);padding:20px 32px;text-align:center;">
          <p style="color:#ffe0c0;margin:0;font-size:12px;">
            📞 +917099039770 &nbsp;|&nbsp; ✉ info@hkmguwahati.org
          </p>
          <p style="color:#ffe0c0;margin:6px 0 0;font-size:11px;">
            Hare Krishna Mandir Marg, Ghorajar, opposite GNRC Medical,<br>
            North Guwahati, Assam, India — PIN: 781031
          </p>
          <p style="color:#ffd4a0;margin:10px 0 0;font-size:10px;">
            This is a computer-generated receipt. Valid without physical signature.
          </p>
        </td>
      </tr>

    </table>
  </td></tr>
</table>
</body>
</html>
<?php
$htmlBody = ob_get_clean();

// ── Plain text fallback ────────────────────────────────────────────────────
$textBody = <<<TEXT
Hare Krishna, {$donorName}!

Thank you for your generous donation to Hare Krishna Movement Guwahati.

DONATION RECEIPT
----------------
Receipt No. : {$receiptNo}
Date        : {$date}
Donor Name  : {$donorName}
Contact     : {$donorContact}
Address     : {$donorAddress}
Seva        : {$seva}
Payment ID  : {$paymentId}
Amount Paid : {$amount}

80G Exemption: Donations are exempted u/s 80G Vide 14/80G/CT/GHY II/2011 12/4751 06 DTD:29/02/2012
PAN: AAATH8871J

Your PDF receipt is attached. Keep it for tax records.

With blessings,
Janardhan Das
President, HKM Guwahati
+917099039770 | info@hkmguwahati.org
Hare Krishna Mandir Marg, Ghorajar, North Guwahati — 781031
TEXT;

// ── Send email via PHPMailer ───────────────────────────────────────────────
$mail = new PHPMailer(true);
try {
    // Server settings
    $mail->isSMTP();
    $mail->Host        = $config['smtp_host'];
    $mail->SMTPAuth    = true;
    $mail->Username    = $config['smtp_username'];
    $mail->Password    = $config['smtp_password'];
    $mail->SMTPSecure  = $config['smtp_encryption'];   // 'ssl' or 'tls'
    $mail->Port        = $config['smtp_port'];

    // Sender
    $mail->setFrom($config['from_email'], $config['from_name']);
    $mail->addReplyTo($config['reply_to_email'], $config['reply_to_name']);

    // Recipient
    $mail->addAddress($donorEmail, $donorName);

    // BCC to org for internal records (optional — remove if not needed)
    $mail->addBCC($config['from_email'], 'HKM Records');

    // Content
    $mail->isHTML(true);
    $mail->CharSet  = 'UTF-8';
    $mail->Subject  = "Donation Receipt {$receiptNo} — Hare Krishna Movement Guwahati";
    $mail->Body     = $htmlBody;
    $mail->AltBody  = $textBody;

    // ── Attach PDF receipt ─────────────────────────────────────────────────
    if (!empty($pdfBase64)) {
        $pdfBinary = base64_decode($pdfBase64);
        if ($pdfBinary !== false) {
            $mail->addStringAttachment(
                $pdfBinary,
                "Donation-Receipt-{$receiptNo}.pdf",
                PHPMailer::ENCODING_BASE64,
                'application/pdf'
            );
        }
    }

    $mail->send();

    echo json_encode([
        'success'    => true,
        'message'    => 'Receipt sent to ' . $donorEmail,
        'receipt_no' => $receiptNo,
    ]);

} catch (MailException $e) {
    http_response_code(500);
    echo json_encode([
        'success' => false,
        'error'   => 'Email could not be sent.',
        'debug'   => $mail->ErrorInfo,   // remove this line in production if you want to hide details
    ]);
}
