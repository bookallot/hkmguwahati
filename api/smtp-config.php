<?php
/**
 * HKM Guwahati — SMTP Email Configuration
 * =========================================
 * Fill in your Hostinger email credentials below.
 * This file must NEVER be publicly accessible.
 * Keep it in the api/ folder (protected by .htaccess).
 *
 * HOW TO FILL IN:
 *  1. Open your Hostinger hPanel → Emails → Manage
 *  2. Click on info@hkmguwahati.org → Email Settings
 *  3. Copy the SMTP host, port, and your email password.
 *  4. Paste values below and save.
 */

return [
    // ── SMTP Server Settings ───────────────────────────────────────────────
    'smtp_host'       => 'mail.hostinger.com',       // Hostinger SMTP host
    'smtp_port'       => 465,                         // 465 = SSL | 587 = TLS/STARTTLS
    'smtp_encryption' => 'ssl',                       // 'ssl' for port 465, 'tls' for port 587
    'smtp_username'   => 'info@hkmguwahati.org',      // Your full email address
    'smtp_password'   => 'YOUR_EMAIL_PASSWORD_HERE',  // ← FILL THIS IN

    // ── Sender Identity ────────────────────────────────────────────────────
    'from_email'      => 'info@hkmguwahati.org',
    'from_name'       => 'Hare Krishna Movement Guwahati',

    // ── Reply-To ──────────────────────────────────────────────────────────
    'reply_to_email'  => 'info@hkmguwahati.org',
    'reply_to_name'   => 'HKM Guwahati',

    // ── Security: Allowed Origins (CORS) ──────────────────────────────────
    // Add your website domain here to prevent unauthorised use of this endpoint
    'allowed_origins' => [
        'https://hkmguwahati.org',
        'https://www.hkmguwahati.org',
        'https://hkmguwahati.harekrishnamandir-dm.workers.dev',
        'http://localhost',               // for local dev testing
        'http://127.0.0.1',
    ],
];
