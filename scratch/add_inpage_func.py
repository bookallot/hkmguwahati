with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

inpage_code = """
// Submit handler for inpage donation forms
function handleInpageDonationSubmit(e, sevaName, suffix) {
  if (e && e.preventDefault) e.preventDefault();
  var nameEl = document.getElementById('hkmInpageName_' + suffix);
  var emailEl = document.getElementById('hkmInpageEmail_' + suffix);
  var contactEl = document.getElementById('hkmInpageContact_' + suffix);
  var addressEl = document.getElementById('hkmInpageAddress_' + suffix);
  
  if (!nameEl || !emailEl || !contactEl) return false;
  var name = nameEl.value.trim();
  var email = emailEl.value.trim();
  var contact = contactEl.value.trim();
  var address = addressEl ? addressEl.value.trim() : '';

  if (!name || !email || !contact) {
    alert("Please fill in your Name, Email, and 10-digit Contact number.");
    return false;
  }

  var amtSelect = document.getElementById('hkmInpageAmountSelect_' + suffix);
  var amountSelectVal = amtSelect ? amtSelect.value : '0';
  var finalAmount = 0;
  if (amountSelectVal === 'custom') {
    var customInput = document.getElementById('hkmInpageCustomAmount_' + suffix);
    finalAmount = parseFloat(customInput ? customInput.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid custom amount (minimum ₹10).");
      if (customInput) customInput.focus();
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelectVal);
  }

  triggerRazorpayCheckout({
    name: name,
    email: email,
    contact: contact,
    address: address,
    amount: finalAmount,
    seva: sevaName || 'Devotional Offering'
  });
  return false;
}
"""

if 'function handleInpageDonationSubmit' not in text:
    idx = text.find('function handleOverlayDonationSubmit')
    if idx != -1:
        text = text[:idx] + inpage_code + "\n" + text[idx:]
    else:
        text += "\n" + inpage_code

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("Added handleInpageDonationSubmit to js/custom.js!")
