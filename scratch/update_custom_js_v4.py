with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs = f.read()

start_marker = "/* ========================================================\n   HKM GUWAHATI - RAZORPAY DONATION SYSTEM"
if start_marker in cjs:
    base_js = cjs[:cjs.find(start_marker)]
else:
    base_js = cjs

new_donation_js = """/* ========================================================
   HKM GUWAHATI - RAZORPAY DONATION SYSTEM (Reference 1 Style)
   ======================================================== */

// Scoped Category Definitions
var HKM_SEVA_CATALOG = {
  "education": {
    "title": "Education Seva",
    "options": [
      { name: "Sponsor Complete Education for one Year", amt: 11000 },
      { name: "Sponsor Meals for one Year", amt: 11000 },
      { name: "Sponsor Study Material for one Year", amt: 2000 },
      { name: "Sponsor Uniform for one Year", amt: 1500 },
      { name: "Gokul School General Support", amt: 5000 }
    ],
    "amounts": [
      { val: 11000, label: "₹ 11,000 (Complete Education / Meals)" },
      { val: 5000, label: "₹ 5,000 (Half Year Support)" },
      { val: 2000, label: "₹ 2,000 (Study Material)" },
      { val: 1500, label: "₹ 1,500 (Uniform)" }
    ]
  },
  "ekadashi": {
    "title": "Ekadashi Seva",
    "options": [
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Ekadashi Arati Seva", amt: 1100 },
      { name: "Ekadashi Annadanam Seva", amt: 2500 },
      { name: "Ekadashi Geeta-Daan Seva", amt: 1000 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 1100, label: "₹ 1,100 (Ekadashi Arati Seva)" },
      { val: 2500, label: "₹ 2,500 (Ekadashi Annadanam)" },
      { val: 1000, label: "₹ 1,000 (Ekadashi Geeta-Daan)" }
    ]
  },
  "nitya": {
    "title": "Nitya Seva",
    "options": [
      { name: "Mangal Aarti", amt: 1100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Sandhya Aarti", amt: 11000 },
      { name: "Palaki Seva", amt: 2500 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (Mangal Aarti)" },
      { val: 2100, label: "₹ 2,100 (Shringar Aarti)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti)" },
      { val: 11000, label: "₹ 11,000 (Sandhya Aarti)" },
      { val: 2500, label: "₹ 2,500 (Palaki Seva)" }
    ]
  },
  "annadanam": {
    "title": "Annadanam Seva",
    "options": [
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "25 Plates Annadanam", amt: 2000 },
      { name: "50 Plates Annadanam", amt: 4000 },
      { name: "100 Plates Annadanam", amt: 8000 },
      { name: "One Day Full Annadanam", amt: 15000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam)" },
      { val: 2000, label: "₹ 2,000 (25 Plates)" },
      { val: 4000, label: "₹ 4,000 (50 Plates)" },
      { val: 8000, label: "₹ 8,000 (100 Plates)" },
      { val: 15000, label: "₹ 15,000 (Full Day Annadanam)" }
    ]
  },
  "brick": {
    "title": "Brick & Construction Seva",
    "options": [
      { name: "Brick Donation (10 Bricks)", amt: 5000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 },
      { name: "25 Inscribed Bricks", amt: 11000 },
      { name: "50 Inscribed Bricks", amt: 25000 },
      { name: "Temple Pillar Seva", amt: 50000 }
    ],
    "amounts": [
      { val: 5000, label: "₹ 5,000 (10 Bricks)" },
      { val: 11000, label: "₹ 11,000 (Gokul School / 25 Bricks)" },
      { val: 25000, label: "₹ 25,000 (50 Bricks)" },
      { val: 50000, label: "₹ 50,000 (Pillar Seva)" }
    ]
  },
  "havan": {
    "title": "Special Havan Seva",
    "options": [
      { name: "Sri Narasimha Havan Seva", amt: 5100 },
      { name: "Maha Sankalpa Narasimha Havan", amt: 11000 },
      { name: "Daily Havan Puja", amt: 2100 }
    ],
    "amounts": [
      { val: 5100, label: "₹ 5,100 (Sri Narasimha Havan)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa)" },
      { val: 2100, label: "₹ 2,100 (Daily Havan)" }
    ]
  },
  "all": {
    "title": "All Temple Sevas",
    "options": [
      { name: "Mangal Aarti", amt: 1100, group: "Nitya Seva" },
      { name: "Shringar Aarti", amt: 2100, group: "Nitya Seva" },
      { name: "Bhog Aarti", amt: 5100, group: "Nitya Seva" },
      { name: "Sandhya Aarti", amt: 11000, group: "Nitya Seva" },
      { name: "Narasimha Havan Seva", amt: 5100, group: "Special Seva" },
      { name: "Ekadashi Bhog Seva", amt: 2100, group: "Special Seva" },
      { name: "Festival Seva", amt: 5100, group: "Special Seva" },
      { name: "Annadanam Seva (10 Plates)", amt: 800, group: "Charitable Seva" },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800, group: "Charitable Seva" },
      { name: "Gokul School (Support Education)", amt: 11000, group: "Charitable Seva" },
      { name: "Brick Donation (Gokul School)", amt: 11000, group: "Charitable Seva" },
      { name: "General Devotional Offering", amt: 501, group: "General" }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam / Hospital Meals)" },
      { val: 1100, label: "₹ 1,100 (Mangal Aarti / Ekadashi Arati)" },
      { val: 2100, label: "₹ 2,100 (Shringar / Ekadashi Bhog)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti / Narasimha Havan / Festival)" },
      { val: 11000, label: "₹ 11,000 (Sandhya / Gokul School / Brick)" },
      { val: 501, label: "₹ 501 (General Offering)" }
    ]
  }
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

  var mappedAmt = null;
  // search across all catalog options
  for (var cat in HKM_SEVA_CATALOG) {
    var opts = HKM_SEVA_CATALOG[cat].options;
    for (var i = 0; i < opts.length; i++) {
      if (opts[i].name.toLowerCase() === sevaVal.toLowerCase() ||
          sevaVal.toLowerCase().indexOf(opts[i].name.toLowerCase()) !== -1 ||
          opts[i].name.toLowerCase().indexOf(sevaVal.toLowerCase()) !== -1) {
        mappedAmt = opts[i].amt;
        break;
      }
    }
    if (mappedAmt) break;
  }

  if (mappedAmt) {
    var found = false;
    for (var j = 0; j < amtSelect.options.length; j++) {
      if (parseFloat(amtSelect.options[j].value) === mappedAmt) {
        amtSelect.selectedIndex = j;
        found = true;
        break;
      }
    }
    if (!found) {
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

// Helper to open Modal with scoped options
function openHkmDonationModal(sevaName, amount, explicitCategory) {
  var modalEl = document.getElementById('liveDonationModal');
  if (!modalEl) return;

  var sevaSelect = document.getElementById('hkmModalSeva');
  var amtSelect = document.getElementById('hkmModalAmountSelect');

  // Detect category from explicit param, URL, or sevaName
  var cat = explicitCategory || null;
  var path = window.location.pathname.toLowerCase();

  if (!cat) {
    if (path.indexOf('education') !== -1 || (sevaName && /meals|uniform|study|education|school/i.test(sevaName))) {
      cat = 'education';
    } else if (path.indexOf('ekadashi') !== -1 || (sevaName && /ekadashi/i.test(sevaName))) {
      cat = 'ekadashi';
    } else if (path.indexOf('nitya') !== -1 || (sevaName && /mangal|shringar|bhog|sandhya|palaki/i.test(sevaName))) {
      cat = 'nitya';
    } else if (path.indexOf('annadanam') !== -1 || path.indexOf('hospital') !== -1 || (sevaName && /annadanam|hospital|pure for cure/i.test(sevaName))) {
      cat = 'annadanam';
    } else if (path.indexOf('brick') !== -1 || path.indexOf('construction') !== -1 || (sevaName && /brick|construction/i.test(sevaName))) {
      cat = 'brick';
    } else if (path.indexOf('havan') !== -1 || (sevaName && /havan/i.test(sevaName))) {
      cat = 'havan';
    } else {
      cat = 'all';
    }
  }

  // Populate Seva Dropdown based on category
  if (sevaSelect) {
    sevaSelect.innerHTML = '';
    var catConfig = HKM_SEVA_CATALOG[cat] || HKM_SEVA_CATALOG['all'];

    if (cat === 'all') {
      var groups = {};
      catConfig.options.forEach(function(opt) {
        var g = opt.group || 'Other';
        if (!groups[g]) groups[g] = [];
        groups[g].push(opt);
      });
      for (var gName in groups) {
        var optGroup = document.createElement('optgroup');
        optGroup.label = gName;
        groups[gName].forEach(function(item) {
          var option = document.createElement('option');
          option.value = item.name;
          option.text = item.name + (item.amt ? " — ₹" + item.amt.toLocaleString('en-IN') : "");
          option.setAttribute('data-amt', item.amt);
          optGroup.appendChild(option);
        });
        sevaSelect.appendChild(optGroup);
      }
    } else {
      // Scoped only to this card/category
      catConfig.options.forEach(function(item) {
        var option = document.createElement('option');
        option.value = item.name;
        option.text = item.name + (item.amt ? " — ₹" + item.amt.toLocaleString('en-IN') : "");
        option.setAttribute('data-amt', item.amt);
        sevaSelect.appendChild(option);
      });
    }

    // Preselect seva if passed
    if (sevaName) {
      var sFound = false;
      var sLower = sevaName.toLowerCase().replace(/\\s+/g, ' ').trim();
      for (var i = 0; i < sevaSelect.options.length; i++) {
        var valLower = sevaSelect.options[i].value.toLowerCase().replace(/\\s+/g, ' ').trim();
        if (valLower === sLower || valLower.indexOf(sLower) !== -1 || sLower.indexOf(valLower) !== -1) {
          sevaSelect.selectedIndex = i;
          sFound = true;
          break;
        }
      }
      if (!sFound) {
        var newOpt = document.createElement('option');
        newOpt.value = sevaName;
        newOpt.text = sevaName + (amount ? " — ₹" + parseFloat(amount).toLocaleString('en-IN') : "");
        newOpt.selected = true;
        sevaSelect.appendChild(newOpt);
      }
    }
  }

  // Populate Amount Dropdown based on category
  if (amtSelect) {
    amtSelect.innerHTML = '';
    var catConfig = HKM_SEVA_CATALOG[cat] || HKM_SEVA_CATALOG['all'];
    catConfig.amounts.forEach(function(item) {
      var option = document.createElement('option');
      option.value = item.val;
      option.text = item.label;
      amtSelect.appendChild(option);
    });
    // Add custom amount option
    var customOpt = document.createElement('option');
    customOpt.value = 'custom';
    customOpt.text = 'Custom Amount';
    amtSelect.appendChild(customOpt);

    // Preselect amount if passed or determined from seva
    var finalAmt = amount ? parseFloat(amount) : null;
    if (!finalAmt && sevaSelect && sevaSelect.selectedOptions.length) {
      finalAmt = parseFloat(sevaSelect.selectedOptions[0].getAttribute('data-amt'));
    }

    if (finalAmt) {
      var aFound = false;
      for (var j = 0; j < amtSelect.options.length; j++) {
        if (parseFloat(amtSelect.options[j].value) === finalAmt) {
          amtSelect.selectedIndex = j;
          aFound = true;
          break;
        }
      }
      if (!aFound) {
        var newAmtOpt = document.createElement('option');
        newAmtOpt.value = finalAmt;
        newAmtOpt.text = "₹ " + finalAmt.toLocaleString('en-IN');
        newAmtOpt.selected = true;
        amtSelect.insertBefore(newAmtOpt, amtSelect.options[amtSelect.options.length - 1]);
      }
    }
    toggleCustomAmountInput(amtSelect.value, 'hkmModalCustomAmountWrap');
  }

  // Show Modal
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

// Global click event listener in capture phase for instant intercept
document.addEventListener('click', function(e) {
  var target = e.target.closest('a, button');
  if (!target) return;

  // Close button check
  if (target.matches('[data-bs-dismiss="modal"], .btn-close')) {
    closeHkmDonationModal();
    return;
  }

  // IMPORTANT: If link navigates to donate.html, ALWAYS allow normal page navigation!
  var href = target.getAttribute('href');
  if (href && (href === 'donate.html' || href.endsWith('/donate.html') || href.indexOf('donate.html') !== -1)) {
    return; // Allow direct navigation to donate.html!
  }

  // Check if target is a Donate Now card CTA button
  var isCardBtn = target.classList.contains('hkm-donate-card-btn') || 
                  (target.classList.contains('elementskit-btn') && target.textContent.toLowerCase().indexOf('donate') !== -1) ||
                  target.getAttribute('data-action') === 'donate-card';

  if (isCardBtn) {
    e.preventDefault();
    e.stopPropagation();

    var seva = target.getAttribute('data-seva');
    var amt = target.getAttribute('data-amt');
    var cat = target.getAttribute('data-category');

    if (!seva) {
      var card = target.closest('.hkm-seva-card, .elementskit-info-image-box, .simple-card, .elementskit-card, .elementor-widget, .service__item, .seva-card, .col-lg-3, .col-md-6');
      var title = card ? card.querySelector('.elementskit-info-box-title, .seva-card-title, h2, h3, h4, h5, .title') : null;
      seva = title ? title.textContent.trim() : 'General Devotional Offering';
    }
    openHkmDonationModal(seva, amt, cat);
    return false;
  }
}, true);
"""

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(base_js.strip() + "\n\n" + new_donation_js)

print("Updated js/custom.js with scoped options, Reference 1 matching, and donate.html unintercepted routing.")
