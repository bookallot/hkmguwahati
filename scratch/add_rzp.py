with open('js/custom.js', 'r', encoding='utf-8') as f:
    c = f.read()

target = '// Global click event listener in capture phase for instant intercept'
rzp_def = '''// Razorpay Checkout Integration
function triggerRazorpayCheckout(donorData) {
  var rzpKey = 'rzp_live_ysKJLc5VAgvM7W';

  function launchRzp() {
    if (typeof Razorpay === 'undefined') {
      alert("Payment gateway is initializing. Please click Proceed to Payment again in a few seconds.");
      return;
    }

    var options = {
      key: rzpKey,
      amount: Math.round(donorData.amount * 100), // In paise
      currency: "INR",
      name: "Hare Krishna Movement Guwahati",
      description: donorData.seva || "Temple Devotional Offering",
      image: "images/logo-color.jpg",
      handler: function (response) {
        alert("Hare Krishna! Thank you " + donorData.name + " for your generous offering. Payment ID: " + response.razorpay_payment_id + ". Your 80G tax receipt will be sent shortly.");
        closeHkmDonationModal();
      },
      prefill: {
        name: donorData.name,
        email: donorData.email,
        contact: donorData.contact
      },
      notes: {
        seva_name: donorData.seva,
        donor_address: donorData.address || "Not provided",
        tax_exemption: "Section 80G"
      },
      theme: {
        color: "#ea580c"
      }
    };

    var rzpInstance = new Razorpay(options);
    rzpInstance.on('payment.failed', function (response) {
      alert("Payment unsuccessful: " + response.error.description);
    });
    rzpInstance.open();
  }

  if (typeof Razorpay === 'undefined') {
    var script = document.createElement('script');
    script.src = 'https://checkout.razorpay.com/v1/checkout.js';
    script.async = true;
    script.onload = launchRzp;
    script.onerror = function() {
      alert("Unable to connect to Razorpay secure gateway. Please verify your internet connection or use direct bank transfer.");
    };
    document.head.appendChild(script);
  } else {
    launchRzp();
  }
}

// Close Modal Helper
function closeHkmDonationModal() {
  var modalEl = document.getElementById('liveDonationModal');
  if (!modalEl) return;
  if (window.bootstrap && bootstrap.Modal) {
    var modalInstance = bootstrap.Modal.getInstance(modalEl);
    if (modalInstance) modalInstance.hide();
  }
  modalEl.classList.remove('show');
  modalEl.style.display = 'none';
  modalEl.setAttribute('aria-hidden', 'true');
  modalEl.removeAttribute('aria-modal');
  var bd = document.getElementById('manualModalBackdrop');
  if (bd && bd.parentNode) bd.parentNode.removeChild(bd);
  document.body.classList.remove('modal-open');
}

'''

c = c.replace(target, rzp_def + target)
with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(c)
print("Added function definition of triggerRazorpayCheckout!")
