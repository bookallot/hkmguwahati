<?php
/**
 * HKM Guwahati — SMTP Email Configuration TEMPLATE
 * ==================================================
 * Copy this file to smtp-config.php and fill in your credentials.
 * smtp-config.php is in .gitignore and will NEVER be committed.
 *
 * HOW TO SET UP:
 *  1. Copy:  cp api/smtp-config.example.php api/smtp-config.php
 *  2. Open smtp-config.php and fill in your Hostinger email password
 *  3. Upload api/ folder to Hostinger public_html/
 */

return [
    // ── SMTP Server Settings ───────────────────────────────────────────────
    'smtp_host'       => 'mail.hostinger.com',
    'smtp_port'       => 465,                   // 465 = SSL | 587 = TLS
    'smtp_encryption' => 'ssl',
    'smtp_username'   => 'info@hkmguwahati.org',
    'smtp_password'   => 'YOUR_EMAIL_PASSWORD_HERE',  // ← FILL THIS IN

    // ── Sender Identity ────────────────────────────────────────────────────
    'from_email'      => 'info@hkmguwahati.org',
    'from_name'       => 'Hare Krishna Movement Guwahati',
    'reply_to_email'  => 'info@hkmguwahati.org',
    'reply_to_name'   => 'HKM Guwahati',

    // ── Allowed Origins (CORS) ────────────────────────────────────────────
    'allowed_origins' => [
        'https://hkmguwahati.org',
        'https://www.hkmguwahati.org',
        'https://hkmguwahati.harekrishnamandir-dm.workers.dev',
        'http://localhost',
        'http://127.0.0.1',
    ],
];
