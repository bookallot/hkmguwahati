code_to_add = '''
/* ========================================================
   HKM GUWAHATI - RAZORPAY DONATION SYSTEM
   ======================================================== */

// Toggle Custom Amount input
function toggleCustomAmountInput(selectedValue, targetContainerId) {
  var wrap = document.getElementById(targetContainerId);
  if (wrap) {
    if (selectedValue === 'custom') {
      wrap.style.display = 'block';
      var input = wrap.querySelector('input');
      if (input) input.focus();
    } else {
      wrap.style.display = 'none';
    }
  }
}

// Global Razorpay Checkout Trigger
function triggerRazorpayCheckout(paymentData) {
  var amt = parseFloat(paymentData.amount);
  if (!amt || amt <= 0) {
    alert("Please enter a valid donation amount.");
    return;
  }
  var paise = Math.round(amt * 100);

  if (typeof Razorpay === 'undefined') {
    alert("Payment gateway is initializing. Please check your internet connection or try again in a few seconds.");
    return;
  }

  var options = {
    key: "rzp_live_ysKJLc5VAgvM7W",
    amount: paise,
    currency: "INR",
    name: "Hare Krishna Mandir Guwahati",
    description: paymentData.seva || "Devotional Offering (80G Tax Exemption)",
    image: "assets/img/logo.png",
    handler: function (response) {
      alert("Hare Krishna! Thank you, " + paymentData.name + ", for your generous devotional offering.\\n\\nPayment ID: " + response.razorpay_payment_id + "\\nAn 80G Tax Exemption receipt will be sent to " + paymentData.email);
      // Close overlay modal if open
      var modalEl = document.getElementById('liveDonationModal');
      if (modalEl && window.bootstrap && bootstrap.Modal) {
        var m = bootstrap.Modal.getInstance(modalEl);
        if (m) m.hide();
      }
    },
    prefill: {
      name: paymentData.name,
      email: paymentData.email,
      contact: paymentData.contact
    },
    notes: {
      address: paymentData.address || "Not provided",
      seva: paymentData.seva || "General Donation"
    },
    theme: {
      color: "#f5861f"
    }
  };

  try {
    var rzp = new Razorpay(options);
    rzp.on('payment.failed', function (response) {
      alert("Payment could not be completed: " + (response.error ? response.error.description : 'Transaction cancelled'));
    });
    rzp.open();
  } catch (err) {
    console.error("Razorpay error:", err);
    alert("Could not open payment gateway. Please try again.");
  }
}

// Handle Overlay Modal Form Submit
function handleOverlayDonationSubmit(e) {
  if (e && e.preventDefault) e.preventDefault();
  var sevaEl = document.getElementById('hkmModalSeva');
  var seva = sevaEl ? sevaEl.value : 'Devotional Offering';
  var nameEl = document.getElementById('hkmModalDonorName');
  var emailEl = document.getElementById('hkmModalDonorEmail');
  var contactEl = document.getElementById('hkmModalDonorContact');
  var addressEl = document.getElementById('hkmModalDonorAddress');
  
  if (!nameEl || !emailEl || !contactEl) return false;
  var name = nameEl.value.trim();
  var email = emailEl.value.trim();
  var contact = contactEl.value.trim();
  var address = addressEl ? addressEl.value.trim() : '';

  if (!name || !email || !contact) {
    alert("Please fill in your Name, Email, and 10-digit Contact number.");
    return false;
  }

  var amountSelect = document.getElementById('hkmModalAmountSelect').value;
  var finalAmount = 0;
  if (amountSelect === 'custom') {
    var customInput = document.getElementById('hkmModalCustomAmount');
    finalAmount = parseFloat(customInput ? customInput.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid custom amount (minimum ₹10).");
      if (customInput) customInput.focus();
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelect);
  }

  triggerRazorpayCheckout({
    name: name,
    email: email,
    contact: contact,
    address: address,
    amount: finalAmount,
    seva: seva
  });
  return false;
}

// Handle In-page Donation Form Submit
function handleInpageDonationSubmit(e, sevaName, sevaId) {
  if (e && e.preventDefault) e.preventDefault();
  var nameEl = document.getElementById('hkmInpageName_' + sevaId);
  var emailEl = document.getElementById('hkmInpageEmail_' + sevaId);
  var contactEl = document.getElementById('hkmInpageContact_' + sevaId);
  var addressEl = document.getElementById('hkmInpageAddress_' + sevaId);

  if (!nameEl || !emailEl || !contactEl) return false;
  var name = nameEl.value.trim();
  var email = emailEl.value.trim();
  var contact = contactEl.value.trim();
  var address = addressEl ? addressEl.value.trim() : '';

  if (!name || !email || !contact) {
    alert("Please fill in your Name, Email, and 10-digit Contact number.");
    return false;
  }

  var amountSelect = document.getElementById('hkmInpageAmountSelect_' + sevaId).value;
  var finalAmount = 0;
  if (amountSelect === 'custom') {
    var customEl = document.getElementById('hkmInpageCustomAmount_' + sevaId);
    finalAmount = parseFloat(customEl ? customEl.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid custom amount (minimum ₹10).");
      if (customEl) customEl.focus();
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelect);
  }

  triggerRazorpayCheckout({
    name: name,
    email: email,
    contact: contact,
    address: address,
    amount: finalAmount,
    seva: sevaName
  });
  return false;
}

// Helper to open Modal with optional Seva preselection
function openHkmDonationModal(sevaName) {
  var modalEl = document.getElementById('liveDonationModal');
  if (modalEl) {
    if (sevaName) {
      var sevaSelect = document.getElementById('hkmModalSeva');
      if (sevaSelect) {
        var found = false;
        for (var i = 0; i < sevaSelect.options.length; i++) {
          if (sevaSelect.options[i].value.toLowerCase().indexOf(sevaName.toLowerCase()) !== -1) {
            sevaSelect.selectedIndex = i;
            found = true;
            break;
          }
        }
        if (!found) {
          // Add as custom option and select
          var opt = document.createElement('option');
          opt.value = sevaName;
          opt.text = sevaName;
          opt.selected = true;
          sevaSelect.appendChild(opt);
        }
      }
    }
    if (window.bootstrap && bootstrap.Modal) {
      var modalInstance = bootstrap.Modal.getOrCreateInstance(modalEl);
      modalInstance.show();
    } else {
      modalEl.classList.add('show');
      modalEl.style.display = 'block';
    }
  }
}

// Wire up global click triggers for Donate Now buttons
document.addEventListener('DOMContentLoaded', function() {
  document.addEventListener('click', function(e) {
    var target = e.target.closest('a, button');
    if (!target) return;

    // Check if target is a Donate Now button or trigger
    var isDonateBtn = target.classList.contains('hkm-donate-orange-btn') ||
                      target.hasAttribute('data-bs-target') && target.getAttribute('data-bs-target') === '#liveDonationModal' ||
                      target.getAttribute('data-action') === 'donate' ||
                      (target.classList.contains('elementskit-btn') && target.textContent.toLowerCase().indexOf('donate') !== -1) ||
                      (target.getAttribute('href') && (target.getAttribute('href').indexOf('donate') !== -1 || target.getAttribute('href').indexOf('annadanam-seva') !== -1) && target.closest('.top__bar-left, .header__action, .mobile-donate-btn, .hkm-cta-box'));

    // Special check: If user clicked an in-page seva button on seva cards (e.g. ekadashi-bhog-seva, sponsor-meals, etc.)
    var isSevaCardBtn = target.classList.contains('elementskit-btn') || target.classList.contains('btn-seva');
    var isTopDonate = target.closest('.top__bar-left') && target.textContent.toLowerCase().indexOf('donate') !== -1;

    if (target.getAttribute('data-bs-target') === '#liveDonationModal') {
      // Handled natively by Bootstrap
      var seva = target.getAttribute('data-seva');
      if (seva) openHkmDonationModal(seva);
      return;
    }

    if (isTopDonate) {
      e.preventDefault();
      openHkmDonationModal('General Temple Offering');
      return;
    }

    if (isSevaCardBtn) {
      // Find card title if available
      var card = target.closest('.elementskit-card, .elementor-widget, .service__item, .seva-card, .col-lg-3, .col-md-6');
      var title = card ? card.querySelector('h2, h3, h4, h5, .title') : null;
      var sevaTitle = title ? title.textContent.trim() : target.textContent.trim();
      if (sevaTitle.toLowerCase().indexOf('donate') === -1 && sevaTitle.length > 2) {
        e.preventDefault();
        openHkmDonationModal(sevaTitle);
      }
    }
  });
});
'''

with open('js/custom.js', 'r', encoding='utf-8') as f:
    orig = f.read()

# Only append if not already present
if 'handleOverlayDonationSubmit' not in orig:
    with open('js/custom.js', 'w', encoding='utf-8') as f:
        f.write(orig + "\n\n" + code_to_add)
    print("Added donation system to js/custom.js successfully.")
else:
    print("Donation system already in js/custom.js.")
