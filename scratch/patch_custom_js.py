import re

custom_js_path = 'js/custom.js'

with open(custom_js_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Define the new catalog and helper functions
new_section = '''// Standard Amounts: 5001, 11000, 21000, Custom Amount
var HKM_STANDARD_AMOUNTS = [
  { val: 5001, label: "₹ 5,001" },
  { val: 11000, label: "₹ 11,000" },
  { val: 21000, label: "₹ 21,000" }
];

// Scoped Category Definitions with Category-Specific Amounts
var HKM_SEVA_CATALOG = {
  "nitya": {
    "title": "Nitya Seva",
    "options": [
      { name: "Mangal Aarti", amt: 1100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Sandhya Aarti", amt: 11000 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (Mangal Aarti)" },
      { val: 2100, label: "₹ 2,100 (Shringar Aarti)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti)" },
      { val: 11000, label: "₹ 11,000 (Sandhya Aarti)" }
    ]
  },
  "special": {
    "title": "Special Seva",
    "options": [
      { name: "Narasimha Havan Seva", amt: 5100 },
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Festival Seva", amt: 5100 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 5100, label: "₹ 5,100 (Narasimha Havan / Festival Seva)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa Special Seva)" }
    ]
  },
  "charitable": {
    "title": "Charitable Seva",
    "options": [
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "Gokul School (Support Education)", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam / Hospital Meals)" },
      { val: 2000, label: "₹ 2,000 (25 Plates Annadanam)" },
      { val: 5001, label: "₹ 5,001 (Sponsor Education / Study Material)" },
      { val: 11000, label: "₹ 11,000 (Gokul School Education / Brick Seva)" }
    ]
  },
  "education": {
    "title": "Support Education (Gokul School)",
    "options": [
      { name: "Sponsor Complete Education for one Year", amt: 11000 },
      { name: "Sponsor Meals for one Year", amt: 11000 },
      { name: "Sponsor Study Material for one Year", amt: 5001 },
      { name: "Sponsor Uniform for one Year", amt: 5001 },
      { name: "Gokul School General Support", amt: 21000 }
    ],
    "amounts": [
      { val: 5001, label: "₹ 5,001 (Study Material / Uniform)" },
      { val: 11000, label: "₹ 11,000 (Complete Education / Meals for 1 Year)" },
      { val: 21000, label: "₹ 21,000 (Gokul School General Support)" }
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
      { val: 2000, label: "₹ 2,000 (25 Plates Annadanam)" },
      { val: 4000, label: "₹ 4,000 (50 Plates Annadanam)" },
      { val: 8000, label: "₹ 8,000 (100 Plates Annadanam)" },
      { val: 15000, label: "₹ 15,000 (Full Day Annadanam)" }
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
      { val: 1000, label: "₹ 1,000 (Ekadashi Geeta-Daan)" },
      { val: 1100, label: "₹ 1,100 (Ekadashi Arati Seva)" },
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 2500, label: "₹ 2,500 (Ekadashi Annadanam)" }
    ]
  },
  "brick": {
    "title": "Brick & Construction Seva",
    "options": [
      { name: "1 Brick Donation", amt: 1100 },
      { name: "5 Bricks Donation", amt: 5500 },
      { name: "10 Bricks Donation", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 },
      { name: "Silver Brick Sponsor", amt: 25000 },
      { name: "Gold Brick Sponsor", amt: 51000 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (1 Brick Donation)" },
      { val: 5500, label: "₹ 5,500 (5 Bricks Donation)" },
      { val: 11000, label: "₹ 11,000 (10 Bricks / Gokul School)" },
      { val: 25000, label: "₹ 25,000 (Silver Sponsor)" },
      { val: 51000, label: "₹ 51,000 (Gold Sponsor)" }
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
      { val: 2100, label: "₹ 2,100 (Daily Havan Puja)" },
      { val: 5100, label: "₹ 5,100 (Sri Narasimha Havan)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa Havan)" }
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
      { name: "General Devotional Offering", amt: 5001, group: "General" }
    ],
    "amounts": [
      { val: 5001, label: "₹ 5,001" },
      { val: 11000, label: "₹ 11,000" },
      { val: 21000, label: "₹ 21,000" }
    ]
  }
};

// Clipboard Copy Helper for Bank Details
function copyText(elementId, btnElement) {
  var el = document.getElementById(elementId);
  if (!el) return;
  var text = el.textContent || el.innerText;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text.trim()).then(function() {
      showCopiedFeedback(btnElement);
    }).catch(function(err) {
      fallbackCopy(text.trim(), btnElement);
    });
  } else {
    fallbackCopy(text.trim(), btnElement);
  }
}

function fallbackCopy(text, btnElement) {
  var textArea = document.createElement("textarea");
  textArea.value = text;
  document.body.appendChild(textArea);
  textArea.select();
  try {
    document.execCommand('copy');
    showCopiedFeedback(btnElement);
  } catch (err) {
    console.error('Fallback copy error', err);
  }
  document.body.removeChild(textArea);
}

function showCopiedFeedback(btnElement) {
  if (btnElement) {
    var origHTML = btnElement.innerHTML;
    btnElement.innerHTML = '<i class="fas fa-check text-success"></i> Copied!';
    btnElement.classList.add('border-success');
    setTimeout(function() {
      btnElement.innerHTML = origHTML;
      btnElement.classList.remove('border-success');
    }, 2000);
  }
}

// Automatically sync Amount dropdown when Seva dropdown is changed in modal
function handleModalSevaChange(sevaVal) {
  var amtSelect = document.getElementById('hkmModalAmountSelect');
  if (!amtSelect) return;

  var mappedAmt = null;
  var matchedCat = null;

  // Search across all catalog options
  for (var cat in HKM_SEVA_CATALOG) {
    if (cat === 'all') continue;
    var opts = HKM_SEVA_CATALOG[cat].options;
    for (var i = 0; i < opts.length; i++) {
      var optName = opts[i].name.toLowerCase().replace(/\\s+/g, ' ').trim();
      var sVal = sevaVal.toLowerCase().replace(/\\s+/g, ' ').trim();
      if (optName === sVal || optName.indexOf(sVal) !== -1 || sVal.indexOf(optName) !== -1) {
        mappedAmt = opts[i].amt;
        matchedCat = cat;
        break;
      }
    }
    if (mappedAmt) break;
  }

  // Populate amounts based on the matched category if found
  if (matchedCat && HKM_SEVA_CATALOG[matchedCat] && HKM_SEVA_CATALOG[matchedCat].amounts) {
    var targetList = HKM_SEVA_CATALOG[matchedCat].amounts;
    amtSelect.innerHTML = '';
    targetList.forEach(function(item) {
      var option = document.createElement('option');
      option.value = item.val;
      option.text = item.label;
      amtSelect.appendChild(option);
    });
    var customOpt = document.createElement('option');
    customOpt.value = 'custom';
    customOpt.text = 'Custom Amount';
    amtSelect.appendChild(customOpt);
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
  }
  toggleCustomAmountInput(amtSelect.value, 'hkmModalCustomAmountWrap');
}

// Toggle Custom Amount input: provides a blank amount input field
function toggleCustomAmountInput(selectedValue, targetContainerId) {
  var wrap = document.getElementById(targetContainerId);
  if (wrap) {
    if (selectedValue === 'custom') {
      wrap.style.display = 'block';
      var input = wrap.querySelector('input');
      if (input) {
        input.value = '';
        input.focus();
      }
    } else {
      wrap.style.display = 'none';
      var input = wrap.querySelector('input');
      if (input) input.value = '';
    }
  }
}

// In-Page Donation Form submission handler
function handleInpageDonationSubmit(event, suffix) {
  event.preventDefault();

  var name = document.getElementById('hkmInpageName_' + suffix).value.trim();
  var contact = document.getElementById('hkmInpageContact_' + suffix).value.trim();
  var email = document.getElementById('hkmInpageEmail_' + suffix).value.trim();
  var addressEl = document.getElementById('hkmInpageAddress_' + suffix);
  var address = addressEl ? addressEl.value.trim() : '';

  var sevaSelect = document.getElementById('hkmInpageSeva_' + suffix);
  var seva = sevaSelect ? sevaSelect.value : 'General Devotional Offering';

  if (!name) {
    alert("Please enter your Full Name.");
    return false;
  }
  if (!contact || contact.length < 10) {
    alert("Please enter a valid 10-digit Contact number.");
    return false;
  }

  var amtSelect = document.getElementById('hkmInpageAmountSelect_' + suffix);
  var amountSelectVal = amtSelect ? amtSelect.value : '0';
  var finalAmount = 0;
  if (amountSelectVal === 'custom') {
    var customInput = document.getElementById('hkmInpageCustomAmount_' + suffix);
    finalAmount = parseFloat(customInput ? customInput.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid donation amount (minimum ₹10).");
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelectVal);
    if (!finalAmount || finalAmount < 10) {
      alert("Please select a donation amount.");
      return false;
    }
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

// Overlay Modal Form submission handler
function handleOverlayDonationSubmit(event) {
  event.preventDefault();

  var name = document.getElementById('hkmModalDonorName').value.trim();
  var contact = document.getElementById('hkmModalDonorContact').value.trim();
  var email = document.getElementById('hkmModalDonorEmail').value.trim();
  var addressEl = document.getElementById('hkmModalDonorAddress');
  var address = addressEl ? addressEl.value.trim() : '';

  var sevaSelect = document.getElementById('hkmModalSeva');
  var seva = sevaSelect ? sevaSelect.value : 'Temple Devotional Seva';

  if (!name) {
    alert("Please enter your Full Name.");
    return false;
  }
  if (!contact || contact.length < 10) {
    alert("Please enter a valid 10-digit Contact number.");
    return false;
  }

  var amtSelect = document.getElementById('hkmModalAmountSelect');
  var amountSelectVal = amtSelect ? amtSelect.value : '0';
  var finalAmount = 0;
  if (amountSelectVal === 'custom') {
    var customInput = document.getElementById('hkmModalCustomAmount');
    finalAmount = parseFloat(customInput ? customInput.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid donation amount (minimum ₹10).");
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelectVal);
    if (!finalAmount || finalAmount < 10) {
      alert("Please select a donation amount.");
      return false;
    }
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

// Open modal with dynamic catalog scoping & category-specific amounts
function openHkmDonationModal(sevaName, amount, explicitCategory) {
  var modalEl = document.getElementById('liveDonationModal');
  if (!modalEl) return;

  var sevaSelect = document.getElementById('hkmModalSeva');
  var amtSelect = document.getElementById('hkmModalAmountSelect');

  // Detect category from explicit param, URL, or sevaName
  var cat = explicitCategory || null;
  var path = window.location.pathname.toLowerCase();

  if (!cat) {
    var sLower = (sevaName || '').toLowerCase();
    if (sLower.indexOf('mangal') !== -1 || sLower.indexOf('shringar') !== -1 || sLower.indexOf('bhog aarti') !== -1 || sLower.indexOf('sandhya aarti') !== -1) {
      cat = 'nitya';
    } else if (sLower.indexOf('narasimha') !== -1 || sLower.indexOf('havan') !== -1 || sLower.indexOf('festival') !== -1) {
      cat = 'special';
    } else if (sLower.indexOf('meals') !== -1 || sLower.indexOf('uniform') !== -1 || sLower.indexOf('study') !== -1 || sLower.indexOf('gokul') !== -1 || sLower.indexOf('education') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'education';
    } else if (sLower.indexOf('annadanam') !== -1 || sLower.indexOf('hospital') !== -1 || sLower.indexOf('pure for cure') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'annadanam';
    } else if (sLower.indexOf('brick') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'brick';
    } else if (sLower.indexOf('ekadashi') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'special' : 'ekadashi';
    } else if (path.indexOf('education') !== -1) {
      cat = 'education';
    } else if (path.indexOf('ekadashi') !== -1) {
      cat = 'ekadashi';
    } else if (path.indexOf('nitya') !== -1) {
      cat = 'nitya';
    } else if (path.indexOf('annadanam') !== -1 || path.indexOf('hospital') !== -1) {
      cat = 'annadanam';
    } else if (path.indexOf('brick') !== -1) {
      cat = 'brick';
    } else if (path.indexOf('havan') !== -1) {
      cat = 'havan';
    } else {
      cat = 'all';
    }
  }

  var catConfig = HKM_SEVA_CATALOG[cat] || HKM_SEVA_CATALOG['all'];

  // 1. Populate Seva Dropdown based on category
  if (sevaSelect) {
    sevaSelect.innerHTML = '';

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
          option.text = item.name;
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
        option.text = item.name;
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
        newOpt.text = sevaName;
        newOpt.selected = true;
        sevaSelect.appendChild(newOpt);
      }
    }
  }

  // 2. Populate Amount Dropdown strictly based on category options & rates
  if (amtSelect) {
    amtSelect.innerHTML = '';
    
    var amountList = (catConfig && catConfig.amounts) ? catConfig.amounts : HKM_STANDARD_AMOUNTS;
    amountList.forEach(function(item) {
      var option = document.createElement('option');
      option.value = item.val;
      option.text = item.label;
      amtSelect.appendChild(option);
    });

    // Custom Amount Option (provides blank input)
    var customOpt = document.createElement('option');
    customOpt.value = 'custom';
    customOpt.text = 'Custom Amount';
    amtSelect.appendChild(customOpt);

    // Determine target amount
    var targetAmt = amount ? parseFloat(amount) : null;
    if (!targetAmt && sevaSelect && sevaSelect.selectedOptions.length) {
      var attrAmt = sevaSelect.selectedOptions[0].getAttribute('data-amt');
      if (attrAmt) targetAmt = parseFloat(attrAmt);
    }

    if (targetAmt) {
      var aFound = false;
      for (var j = 0; j < amtSelect.options.length; j++) {
        if (parseFloat(amtSelect.options[j].value) === targetAmt) {
          amtSelect.selectedIndex = j;
          aFound = true;
          break;
        }
      }
      // If clicked card amount not in the list, insert it and select
      if (!aFound) {
        var newAmtOpt = document.createElement('option');
        newAmtOpt.value = targetAmt;
        newAmtOpt.text = "₹ " + targetAmt.toLocaleString('en-IN') + (sevaName ? " (" + sevaName + ")" : "");
        newAmtOpt.selected = true;
        amtSelect.insertBefore(newAmtOpt, amtSelect.options[amtSelect.options.length - 1]);
      }
    } else {
      amtSelect.selectedIndex = 0;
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
'''

# Find the start of var HKM_STANDARD_AMOUNTS and replace through the end of openHkmDonationModal
start_idx = content.find('var HKM_STANDARD_AMOUNTS = [')
end_marker = '// Global click event listener in capture phase for instant intercept'
end_idx = content.find(end_marker)

if start_idx != -1 and end_idx != -1:
    new_content = content[:start_idx] + new_section + '\n\n' + content[end_idx:]
    with open(custom_js_path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Successfully updated js/custom.js!")
else:
    print(f"Could not find indices: start_idx={start_idx}, end_idx={end_idx}")
