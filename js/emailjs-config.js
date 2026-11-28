/**
 * HKM Guwahati — EmailJS Configuration
 * =====================================================
 * Fill in YOUR values after creating your EmailJS account.
 * See setup guide in the artifact or README for instructions.
 *
 * IMPORTANT: This file is NOT a secret — the EmailJS public key
 * is designed to be client-side. Never put your Razorpay secret
 * key here.
 *
 * Steps:
 *  1. Sign up at https://emailjs.com (free — 200 emails/month)
 *  2. Add Email Service → "SMTP" → use your info@hkmguwahati.org SMTP creds
 *     OR use Gmail personal for testing first.
 *  3. Create Email Template → paste the template from the setup guide.
 *  4. Copy SERVICE_ID, TEMPLATE_ID, PUBLIC_KEY from the EmailJS dashboard.
 *  5. Replace the placeholder strings below and save.
 */

window.HKM_EMAILJS_CONFIG = {
  serviceId:  'YOUR_SERVICE_ID',    // e.g. 'service_abc12345'
  templateId: 'YOUR_TEMPLATE_ID',   // e.g. 'template_xyz98765'
  publicKey:  'YOUR_PUBLIC_KEY'     // e.g. 'AbcDeFgHiJkLmNoP'
};
