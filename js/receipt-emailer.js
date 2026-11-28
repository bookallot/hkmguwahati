/**
 * HKM Guwahati — Donation Receipt Generator & Email Sender
 * =========================================================
 * Uses jsPDF (client-side PDF) + Hostinger SMTP via api/send-receipt.php
 * Called from triggerRazorpayCheckout() handler after successful payment.
 *
 * Required CDN (loaded in HTML before this script):
 *   <script src="https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"></script>
 */

(function () {
  'use strict';

  /* ─── Org Constants ──────────────────────────────────────────────────── */
  var ORG = {
    name:         'HARE KRISHNA MOVEMENT, GUWAHATI',
    tagline:      'Serving the mission of His Divine Grace A.C. Bhaktivedanta Swami Prabhupada',
    pan:          'AAATH8871J',
    exemption80G: 'Donations to this institution are exempted u/s 80G Vide\n14/80G/CT/GHY II/2011 12/4751 06 DTD:29/02/2012',
    receiptPrefix:'HKMG-DR',
    logoUrl:      'https://hkmguwahati.org/wp-content/uploads/2024/11/colored_logo_guw-1.jpg',
    signatureUrl: 'https://hkmguwahati.org/wp-content/uploads/2025/12/sign_jd.png',
    signatoryName:'Janardhan Das',
    signatoryTitle:'President',
    phone:        '+917099039770',
    email:        'info@hkmguwahati.org',
    address:      'Hare Krishna Mandir Marg, Ghorajar, opposite GNRC Medical,\nNorth Guwahati, Assam, India  PIN: 781031',
    primaryColor: [234, 88, 12],   // saffron #ea580c
    accentColor:  [245, 134, 31],  // #f5861f
    darkText:     [51, 29, 5],
    lightBg:      [255, 248, 240]
  };

  // PHP endpoint (smart resolver: uses live Hostinger backend if on workers.dev or local)
  var isHkmLive = typeof window !== 'undefined' && window.location.hostname.indexOf('hkmguwahati.org') !== -1;
  var RECEIPT_ENDPOINT = isHkmLive ? 'api/send-receipt.php' : 'https://hkmguwahati.org/api/send-receipt.php';

  /* ─── Helpers ─────────────────────────────────────────────────────────── */
  function padZero(n) { return n < 10 ? '0' + n : '' + n; }

  function generateReceiptNo() {
    var d = new Date();
    var datePart = '' + d.getFullYear() + padZero(d.getMonth() + 1) + padZero(d.getDate());
    var rand = Math.floor(1000 + Math.random() * 9000);
    return ORG.receiptPrefix + '-' + datePart + '-' + rand;
  }

  function formatAmount(amt) {
    return '\u20b9' + Number(amt).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function formatDate(d) {
    var months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    return padZero(d.getDate()) + ' ' + months[d.getMonth()] + ' ' + d.getFullYear();
  }

  function formatTime(d) {
    var h = d.getHours(), m = d.getMinutes(), ampm = h >= 12 ? 'PM' : 'AM';
    h = h % 12 || 12;
    return padZero(h) + ':' + padZero(m) + ' ' + ampm;
  }

  /* ─── PDF Generation ─────────────────────────────────────────────────── */
  function generateReceiptPDF(donorData, paymentId, receiptNo) {
    return new Promise(function (resolve, reject) {
      try {
        var jsPDF = window.jspdf && window.jspdf.jsPDF;
        if (!jsPDF) { reject(new Error('jsPDF not loaded')); return; }

        var doc = new jsPDF({ orientation: 'portrait', unit: 'mm', format: 'a4' });
        var W = 210, now = new Date();
        var margin = 14;
        var col = ORG.primaryColor;

        /* ── Background ── */
        doc.setFillColor(ORG.lightBg[0], ORG.lightBg[1], ORG.lightBg[2]);
        doc.rect(0, 0, W, 297, 'F');

        /* ── Top saffron header bar ── */
        doc.setFillColor(col[0], col[1], col[2]);
        doc.rect(0, 0, W, 36, 'F');

        function afterLogo() {
          /* Org name & tagline in white */
          doc.setTextColor(255, 255, 255);
          doc.setFont('helvetica', 'bold');
          doc.setFontSize(14);
          doc.text(ORG.name, margin + 28, 13);
          doc.setFont('helvetica', 'normal');
          doc.setFontSize(7.5);
          doc.text(doc.splitTextToSize(ORG.tagline, W - margin - 30), margin + 28, 20);
          doc.setFontSize(7);
          doc.text('PAN: ' + ORG.pan, margin + 28, 32);

          /* ── DONATION RECEIPT stripe ── */
          doc.setFillColor(ORG.accentColor[0], ORG.accentColor[1], ORG.accentColor[2]);
          doc.rect(0, 36, W, 9, 'F');
          doc.setTextColor(255, 255, 255);
          doc.setFont('helvetica', 'bold');
          doc.setFontSize(11);
          doc.text('DONATION RECEIPT', W / 2, 42, { align: 'center' });

          /* ── Receipt meta row ── */
          var y = 54;
          doc.setTextColor(ORG.darkText[0], ORG.darkText[1], ORG.darkText[2]);
          doc.setFont('helvetica', 'bold');
          doc.setFontSize(9);
          doc.text('Receipt No.', margin, y);
          doc.text('Date', 130, y);
          doc.text('Time', 170, y);
          doc.setFont('helvetica', 'normal');
          doc.setFontSize(9);
          doc.text(receiptNo, margin, y + 6);
          doc.text(formatDate(now), 130, y + 6);
          doc.text(formatTime(now), 170, y + 6);

          y += 14;
          doc.setDrawColor(col[0], col[1], col[2]);
          doc.setLineWidth(0.5);
          doc.line(margin, y, W - margin, y);

          /* ── Section helper ── */
          function sectionHeader(title, yPos) {
            doc.setFillColor(col[0], col[1], col[2]);
            doc.setTextColor(255, 255, 255);
            doc.setFont('helvetica', 'bold');
            doc.setFontSize(9);
            doc.roundedRect(margin, yPos - 4, W - margin * 2, 7, 1.5, 1.5, 'F');
            doc.text(title, margin + 3, yPos + 0.5);
            return yPos + 10;
          }

          function detailRow(label, value, yPos) {
            doc.setFont('helvetica', 'bold');
            doc.setTextColor(100, 60, 20);
            doc.setFontSize(8.5);
            doc.text(label + ':', margin + 2, yPos);
            doc.setFont('helvetica', 'normal');
            doc.setTextColor(ORG.darkText[0], ORG.darkText[1], ORG.darkText[2]);
            var lines = doc.splitTextToSize(value || '\u2014', W - 66 - margin);
            doc.text(lines, margin + 50, yPos);
            return yPos + (lines.length > 1 ? lines.length * 5 : 7);
          }

          /* ── DONOR DETAILS ── */
          y += 7;
          y = sectionHeader('DONOR DETAILS', y);
          y = detailRow('Full Name',    donorData.name    || '', y);
          y = detailRow('Email',        donorData.email   || '', y);
          y = detailRow('Contact No.',  donorData.contact || '', y);
          y = detailRow('Address',      donorData.address || 'Not provided', y);

          y += 2;
          doc.setDrawColor(220, 180, 140);
          doc.setLineWidth(0.3);
          doc.line(margin, y, W - margin, y);

          /* ── DONATION DETAILS ── */
          y += 6;
          y = sectionHeader('DONATION DETAILS', y);
          y = detailRow('Seva / Purpose', donorData.seva  || 'Temple Devotional Offering', y);
          y = detailRow('Payment ID',     paymentId       || 'N/A', y);

          /* Amount highlighted */
          y += 4;
          doc.setFillColor(255, 237, 213);
          doc.setDrawColor(col[0], col[1], col[2]);
          doc.setLineWidth(0.6);
          doc.roundedRect(margin, y, W - margin * 2, 14, 2, 2, 'FD');
          doc.setFont('helvetica', 'bold');
          doc.setFontSize(13);
          doc.setTextColor(col[0], col[1], col[2]);
          doc.text('Amount Received: ' + formatAmount(donorData.amount), W / 2, y + 9, { align: 'center' });

          /* ── 80G box ── */
          y += 22;
          doc.setFillColor(240, 253, 244);
          doc.setDrawColor(34, 197, 94);
          doc.setLineWidth(0.4);
          doc.roundedRect(margin, y, W - margin * 2, 20, 2, 2, 'FD');
          doc.setFont('helvetica', 'bold');
          doc.setFontSize(8);
          doc.setTextColor(22, 101, 52);
          doc.text('80G TAX EXEMPTION', margin + 4, y + 6);
          doc.setFont('helvetica', 'normal');
          doc.setFontSize(7.5);
          doc.setTextColor(30, 70, 40);
          doc.text(doc.splitTextToSize(ORG.exemption80G, W - margin * 2 - 8), margin + 4, y + 12);

          /* ── Signature ── */
          y += 28;
          doc.setDrawColor(220, 180, 140);
          doc.setLineWidth(0.3);
          doc.line(margin, y, W - margin, y);
          y += 6;

          function afterSign() {
            doc.setFont('helvetica', 'bold');
            doc.setFontSize(8.5);
            doc.setTextColor(ORG.darkText[0], ORG.darkText[1], ORG.darkText[2]);
            doc.text(ORG.signatoryName,  W - margin - 35, y + 22, { align: 'center' });
            doc.setFont('helvetica', 'normal');
            doc.setFontSize(7.5);
            doc.setTextColor(100, 70, 30);
            doc.text(ORG.signatoryTitle, W - margin - 35, y + 27, { align: 'center' });
            doc.text(ORG.name,           W - margin - 35, y + 32, { align: 'center' });

            doc.setFont('helvetica', 'italic');
            doc.setFontSize(9);
            doc.setTextColor(col[0], col[1], col[2]);
            doc.text('Hare Krishna!', margin, y + 10);
            doc.setFont('helvetica', 'normal');
            doc.setFontSize(8);
            doc.setTextColor(ORG.darkText[0], ORG.darkText[1], ORG.darkText[2]);
            doc.text(doc.splitTextToSize(
              'Thank you for your generous offering. Your devotion helps us serve the mission of Srila Prabhupada.',
              80
            ), margin, y + 17);

            /* Bottom footer */
            var footerY = 275;
            doc.setFillColor(col[0], col[1], col[2]);
            doc.rect(0, footerY, W, 22, 'F');
            doc.setTextColor(255, 255, 255);
            doc.setFont('helvetica', 'normal');
            doc.setFontSize(7.5);
            doc.text(ORG.phone + '  |  ' + ORG.email, W / 2, footerY + 7, { align: 'center' });
            doc.text(ORG.address.replace(/\n/g, '  '), W / 2, footerY + 13, { align: 'center' });
            doc.setFontSize(6.5);
            doc.setTextColor(255, 220, 180);
            doc.text('This is a computer-generated receipt and is valid without a physical signature.', W / 2, footerY + 19, { align: 'center' });

            resolve(doc.output('datauristring'));
          }

          /* Load signature */
          try {
            var signImg = new Image();
            signImg.crossOrigin = 'anonymous';
            signImg.onload = function () {
              try { doc.addImage(signImg, 'PNG', W - margin - 55, y + 4, 40, 18); } catch (e) {}
              afterSign();
            };
            signImg.onerror = function () { afterSign(); };
            signImg.src = ORG.signatureUrl + '?t=' + Date.now();
          } catch (e) { afterSign(); }
        } // end afterLogo

        /* Load logo */
        try {
          var logoImg = new Image();
          logoImg.crossOrigin = 'anonymous';
          logoImg.onload = function () {
            try { doc.addImage(logoImg, 'JPEG', margin, 3, 24, 28); } catch (e) {}
            afterLogo();
          };
          logoImg.onerror = function () { afterLogo(); };
          logoImg.src = ORG.logoUrl + '?t=' + Date.now();
        } catch (e) { afterLogo(); }

      } catch (err) {
        reject(err);
      }
    });
  }

  /* ─── Send to PHP endpoint ───────────────────────────────────────────── */
  function sendReceiptToServer(donorData, paymentId, receiptNo, pdfDataUri) {
    // Strip the data URI prefix — PHP needs raw base64
    var rawBase64 = pdfDataUri.replace(/^data:application\/pdf;base64,/, '');

    var payload = {
      donor_name:    donorData.name    || '',
      donor_email:   donorData.email   || '',
      donor_contact: donorData.contact || '',
      donor_address: donorData.address || 'Not provided',
      seva:          donorData.seva    || 'Temple Devotional Offering',
      amount:        formatAmount(donorData.amount),
      payment_id:    paymentId         || 'N/A',
      receipt_no:    receiptNo,
      date:          formatDate(new Date()),
      pdf_base64:    rawBase64
    };

    fetch(RECEIPT_ENDPOINT, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    })
      .then(function (res) { return res.json(); })
      .then(function (json) {
        if (json.success) {
          console.log('[HKM Receipt] Email sent:', json.message);
        } else {
          console.error('[HKM Receipt] Server error:', json.error, json.debug || '');
        }
      })
      .catch(function (err) {
        console.error('[HKM Receipt] Network error:', err);
      });
  }

  /* ─── Public API ─────────────────────────────────────────────────────── */
  window.generateAndSendReceipt = function (donorData, paymentId) {
    var receiptNo = generateReceiptNo();

    showReceiptToast('Generating your donation receipt\u2026');

    generateReceiptPDF(donorData, paymentId, receiptNo)
      .then(function (pdfDataUri) {
        // 1. Send PDF to PHP mailer (Hostinger SMTP)
        sendReceiptToServer(donorData, paymentId, receiptNo, pdfDataUri);

        // 2. Auto-download locally as backup copy
        try {
          var link = document.createElement('a');
          link.href = pdfDataUri;
          link.download = receiptNo + '.pdf';
          document.body.appendChild(link);
          link.click();
          setTimeout(function () { document.body.removeChild(link); }, 1000);
        } catch (e) {
          console.warn('[HKM Receipt] Auto-download failed:', e);
        }

        showReceiptToast(
          '\u2713 Receipt emailed to ' + (donorData.email || 'you') + ' \u2014 PDF also downloaded!',
          'success'
        );
      })
      .catch(function (err) {
        console.error('[HKM Receipt] PDF generation error:', err);
        showReceiptToast('Receipt generation failed. Please contact info@hkmguwahati.org', 'error');
      });
  };

  /* ─── Toast Notification ─────────────────────────────────────────────── */
  function showReceiptToast(message, type) {
    var existing = document.getElementById('hkmReceiptToast');
    if (existing) existing.remove();

    var bg = type === 'success' ? '#16a34a' : type === 'error' ? '#dc2626' : '#ea580c';
    var toast = document.createElement('div');
    toast.id = 'hkmReceiptToast';
    toast.style.cssText = [
      'position:fixed', 'bottom:28px', 'right:24px', 'z-index:99999',
      'background:' + bg, 'color:#fff', 'padding:14px 20px 14px 16px',
      'border-radius:10px', 'font-size:14px', 'font-family:sans-serif',
      'box-shadow:0 4px 20px rgba(0,0,0,0.25)', 'max-width:360px',
      'line-height:1.5', 'transition:opacity 0.4s'
    ].join(';');
    toast.innerHTML = '\uD83C\uDFF5\uFE0F <strong>HKM Guwahati</strong><br>' + message;
    document.body.appendChild(toast);

    var delay = type === 'success' ? 6000 : type === 'error' ? 8000 : 3000;
    setTimeout(function () {
      toast.style.opacity = '0';
      setTimeout(function () { if (toast.parentNode) toast.remove(); }, 400);
    }, delay);
  }

})();
