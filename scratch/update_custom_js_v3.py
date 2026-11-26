with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs = f.read()

start_marker = "/* ========================================================\n   HKM GUWAHATI - RAZORPAY DONATION SYSTEM"
if start_marker in cjs:
    base_js = cjs[:cjs.find(start_marker)]
else:
    base_js = cjs

new_donation_js = """/* ========================================================
   HKM GUWAHATI - RAZORPAY DONATION SYSTEM
   ======================================================== */

// Seva to Amount mapping table
var HKM_SEVA_RATES = {
  "Mangal Aarti": 1100,
  "Shringar Aarti": 2100,
  "Bhog Aarti": 5100,
  "Sandhya Aarti": 11000,
  "Narasimha Havan Seva": 5100,
  "Ekadashi Bhog Seva": 2100,
  "Festival Seva": 5100,
  "Annadanam Seva": 800,
  "Pure for Cure Hospital Annadanam": 800,
  "Gokul School (Support Education)": 11000,
  "Brick Donation (Gokul School)": 11000,
  "Brick Seva": 5000,
  "Support Construction": 11000,
  "General Devotional Offering": 501
};

// Clipboard Copy Helper for Bank Details
function copyText(elementId, btnElement) {
  var el = document.getElementById(elementId);
  if (!el) return;
  var text = el.textContent || el.innerText;
  navigator.clipboard.writeText(text.trim()).then(function() {
    if (btnElement) {
      var origHTML = btnElement.innerHTML;
      btnElement.innerHTML = '<i class="fas fa-check text-success"></i> Copied!';
      btnElement.classList.add('border-success');
      setTimeout(function() {
        btnElement.innerHTML = origHTML;
        btnElement.classList.remove('border-success');
      }, 2000);
    }
  }).catch(function(err) {
    console.error("Copy failed", err);
  });
}

// Automatically sync Amount dropdown when Seva dropdown changes in modal
function handleModalSevaChange(sevaVal) {
  var amtSelect = document.getElementById('hkmModalAmountSelect');
  if (!amtSelect) return;

  var mappedAmt = HKM_SEVA_RATES[sevaVal];
  if (!mappedAmt) {
    // fuzzy match
    var lower = sevaVal.toLowerCase();
    for (var k in HKM_SEVA_RATES) {
      if (lower.indexOf(k.toLowerCase()) !== -1 || k.toLowerCase().indexOf(lower) !== -1) {
        mappedAmt = HKM_SEVA_RATES[k];
        break;
      }
    }
  }

  if (mappedAmt) {
    var found = false;
    for (var i = 0; i < amtSelect.options.length; i++) {
      if (amtSelect.options[i].value == mappedAmt) {
        amtSelect.selectedIndex = i;
        found = true;
        break;
      }
    }
    if (!found) {
      // Add custom option for this specific rate if not in dropdown
      var opt = document.createElement('option');
      opt.value = mappedAmt;
      opt.text = "₹ " + mappedAmt.toLocaleString('en-IN');
      opt.selected = true;
      amtSelect.insertBefore(opt, amtSelect.options[amtSelect.options.length - 1]);
    }
    toggleCustomAmountInput(amtSelect.value, 'hkmModalCustomAmountWrap');
  }
}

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
      closeHkmDonationModal();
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

// Close Modal Helper
function closeHkmDonationModal() {
  var modalEl = document.getElementById('liveDonationModal');
  if (modalEl) {
    if (window.bootstrap && bootstrap.Modal) {
      var m = bootstrap.Modal.getInstance(modalEl);
      if (m) m.hide();
    }
    modalEl.classList.remove('show');
    modalEl.style.display = 'none';
    modalEl.setAttribute('aria-hidden', 'true');
    var bd = document.getElementById('manualModalBackdrop') || document.querySelector('.modal-backdrop');
    if (bd) bd.remove();
    document.body.classList.remove('modal-open');
    document.body.style.removeProperty('padding-right');
    document.body.style.removeProperty('overflow');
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

// Helper to open Modal with optional Seva & Amount preselection
function openHkmDonationModal(sevaName, amount) {
  var modalEl = document.getElementById('liveDonationModal');
  if (modalEl) {
    if (sevaName) {
      var sevaSelect = document.getElementById('hkmModalSeva');
      if (sevaSelect) {
        var found = false;
        var sName = sevaName.toLowerCase().replace(/\\s+/g, ' ').trim();
        for (var i = 0; i < sevaSelect.options.length; i++) {
          var optVal = sevaSelect.options[i].value.toLowerCase().replace(/\\s+/g, ' ').trim();
          if (optVal.indexOf(sName) !== -1 || sName.indexOf(optVal) !== -1) {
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

    // Set amount if provided or sync from Seva
    var amtSelect = document.getElementById('hkmModalAmountSelect');
    if (amtSelect) {
      var targetAmt = amount ? parseFloat(amount) : (sevaName ? HKM_SEVA_RATES[sevaName] : null);
      if (targetAmt) {
        var amtFound = false;
        for (var j = 0; j < amtSelect.options.length; j++) {
          if (parseFloat(amtSelect.options[j].value) === targetAmt) {
            amtSelect.selectedIndex = j;
            amtFound = true;
            break;
          }
        }
        if (!amtFound) {
          var amtOpt = document.createElement('option');
          amtOpt.value = targetAmt;
          amtOpt.text = "₹ " + targetAmt.toLocaleString('en-IN');
          amtOpt.selected = true;
          amtSelect.insertBefore(amtOpt, amtSelect.options[amtSelect.options.length - 1]);
        }
        toggleCustomAmountInput(amtSelect.value, 'hkmModalCustomAmountWrap');
      }
    }

    if (window.bootstrap && bootstrap.Modal) {
      var modalInstance = bootstrap.Modal.getOrCreateInstance(modalEl);
      modalInstance.show();
    } else {
      modalEl.classList.add('show');
      modalEl.style.display = 'block';
      modalEl.setAttribute('aria-modal', 'true');
      modalEl.removeAttribute('aria-hidden');
      if (!document.getElementById('manualModalBackdrop')) {
        var bd = document.createElement('div');
        bd.className = 'modal-backdrop fade show';
        bd.id = 'manualModalBackdrop';
        document.body.appendChild(bd);
      }
      document.body.classList.add('modal-open');
    }
  }
}

// Global click event listener in capture phase for instant intercept
document.addEventListener('click', function(e) {
  var target = e.target.closest('a, button');
  if (!target) return;

  // Close button check
  if (target.matches('[data-bs-dismiss="modal"], .btn-close')) {
    closeHkmDonationModal();
    return;
  }

  // If link explicitly navigates to donate.html, ALLOW normal page navigation!
  var href = target.getAttribute('href');
  if (href && (href === 'donate.html' || href.endsWith('/donate.html'))) {
    return; // Allow page navigation to donate.html!
  }

  // Check if target is a Donate Now card CTA button or modal trigger
  var isCardBtn = target.classList.contains('hkm-donate-card-btn') || 
                 target.getAttribute('data-bs-target') === '#liveDonationModal' ||
                 target.getAttribute('data-action') === 'donate-modal';

  if (isCardBtn) {
    e.preventDefault();
    e.stopPropagation();

    var seva = target.getAttribute('data-seva');
    var amt = target.getAttribute('data-amt');
    if (!seva) {
      var card = target.closest('.hkm-seva-card, .elementskit-info-image-box, .simple-card, .elementskit-card, .elementor-widget, .service__item, .seva-card, .col-lg-3, .col-md-6');
      var title = card ? card.querySelector('.elementskit-info-box-title, .seva-card-title, h2, h3, h4, h5, .title') : null;
      seva = title ? title.textContent.trim() : 'General Devotional Offering';
    }
    openHkmDonationModal(seva, amt);
    return false;
  }
}, true);
"""

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(base_js.strip() + "\n\n" + new_donation_js)

print("Updated js/custom.js with enhanced Seva rates and donate.html routing.")
