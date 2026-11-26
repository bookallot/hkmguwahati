overlay_modal_html = """
  <!-- Live Donation Modal (80G Tax Exemption & Razorpay Integration) -->
  <div class="modal fade" id="liveDonationModal" tabindex="-1" aria-labelledby="liveDonationModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content border-0 shadow-lg" style="border-radius: 16px; overflow: hidden;">
        <div class="modal-header text-white" style="background: linear-gradient(135deg, #f5861f, #d35400); padding: 18px 24px;">
          <h5 class="modal-title fw-bold" id="liveDonationModalLabel">
            <i class="fas fa-hand-holding-heart me-2"></i> Support Temple Sevas (80G Tax Free)
          </h5>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body p-4" style="background-color: #fdfdfd;">
          <div class="alert alert-warning py-2 px-3 small border-0 mb-3" style="background: #fff8eb; color: #b75500; border-radius: 8px;">
            <i class="fas fa-certificate me-1"></i> <strong>80G Tax Exemption:</strong> All donations are 100% tax exempted under Section 80G of IT Act, 1961.
          </div>
          <form id="hkmDonationModalForm" onsubmit="return handleOverlayDonationSubmit(event);">
            <div class="mb-3">
              <label for="hkmModalSeva" class="form-label fw-bold text-dark small mb-1">Select Seva / Cause</label>
              <select class="form-select form-control" id="hkmModalSeva">
                <option value="Annadanam Seva" selected>Annadanam Seva (Food Distribution)</option>
                <option value="Brick Seva">Brick Seva (Temple Construction)</option>
                <option value="Hospital Feeding Seva">Hospital Feeding Seva</option>
                <option value="Sri Narasimha Havan Seva">Sri Narasimha Havan Seva</option>
                <option value="Support Education">Support Education (Gokul School)</option>
                <option value="Ekadashi Seva">Ekadashi Special Seva</option>
                <option value="Nitya Sevas">Nitya Sevas (Daily Deity Puja)</option>
                <option value="General Devotional Offering">General Temple Offering</option>
              </select>
            </div>

            <div class="mb-3">
              <label for="hkmModalDonorName" class="form-label fw-bold text-dark small mb-1">Full Name <span class="text-danger">*</span></label>
              <input type="text" class="form-control" id="hkmModalDonorName" placeholder="Enter your full name" required>
            </div>

            <div class="row g-2 mb-3">
              <div class="col-md-6">
                <label for="hkmModalDonorEmail" class="form-label fw-bold text-dark small mb-1">Email Address <span class="text-danger">*</span></label>
                <input type="email" class="form-control" id="hkmModalDonorEmail" placeholder="name@example.com" required>
              </div>
              <div class="col-md-6">
                <label for="hkmModalDonorContact" class="form-label fw-bold text-dark small mb-1">Contact Number <span class="text-danger">*</span></label>
                <input type="tel" class="form-control" id="hkmModalDonorContact" placeholder="10-digit mobile number" required pattern="[0-9]{10}">
              </div>
            </div>

            <div class="mb-3">
              <label for="hkmModalDonorAddress" class="form-label fw-bold text-dark small mb-1">Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span></label>
              <input type="text" class="form-control" id="hkmModalDonorAddress" placeholder="Your residential / city address">
            </div>

            <div class="mb-3">
              <label for="hkmModalAmountSelect" class="form-label fw-bold text-dark small mb-1">Donation Amount <span class="text-danger">*</span></label>
              <select class="form-select form-control" id="hkmModalAmountSelect" onchange="toggleCustomAmountInput(this.value, 'hkmModalCustomAmountWrap')">
                <option value="501" selected>₹ 501</option>
                <option value="1001">₹ 1,001</option>
                <option value="2001">₹ 2,001</option>
                <option value="5001">₹ 5,001</option>
                <option value="custom">Custom Amount</option>
              </select>
              <div id="hkmModalCustomAmountWrap" class="mt-2" style="display: none;">
                <div class="input-group">
                  <span class="input-group-text bg-light fw-bold">₹</span>
                  <input type="number" class="form-control" id="hkmModalCustomAmount" placeholder="Enter Custom Amount" min="10" step="1">
                </div>
              </div>
            </div>

            <div class="mt-4">
              <button type="submit" class="btn w-100 py-3 fw-bold text-white text-uppercase" style="background: linear-gradient(135deg, #f5861f, #d35400); border: none; border-radius: 8px; font-size: 16px; box-shadow: 0 4px 12px rgba(245, 134, 31, 0.35);">
                Proceed to Payment <i class="fas fa-lock ms-2"></i>
              </button>
            </div>
            <div class="text-center mt-3 text-muted" style="font-size: 12px;">
              <i class="fas fa-shield-alt text-success me-1"></i> Secured 256-Bit SSL Payment via Razorpay
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>

  <!-- Razorpay Official Checkout SDK -->
  <script src="https://checkout.razorpay.com/v1/checkout.js"></script>
"""

import os, glob, re

# 1. Update scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc = f.read()

if 'checkout.razorpay.com' not in pc:
    # insert before <script src="js/custom.js"></script>
    needle = '<script src="js/custom.js"></script>'
    if needle in pc:
        pc = pc.replace(needle, overlay_modal_html.strip() + "\n  " + needle)
        with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
            f.write(pc)
        print("Updated scratch/page_components.py with overlay modal and Razorpay SDK.")

# 2. Update index.html (replace old liveDonationModal if present, or add)
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

if 'id="liveDonationModal"' in idx:
    # Replace existing liveDonationModal block
    pattern = r'(<!-- Live Donation Modal.*?-->\s*<div class="modal fade" id="liveDonationModal".*?</div>\s*</div>\s*</div>\s*</div>)'
    m = re.search(pattern, idx, re.DOTALL)
    if m:
        idx = idx[:m.start()] + overlay_modal_html.strip() + idx[m.end():]
        print("Replaced old liveDonationModal in index.html.")
    else:
        # try without leading comment
        pattern2 = r'(<div class="modal fade" id="liveDonationModal".*?</div>\s*</div>\s*</div>\s*</div>)'
        m2 = re.search(pattern2, idx, re.DOTALL)
        if m2:
            idx = idx[:m2.start()] + overlay_modal_html.strip() + idx[m2.end():]
            print("Replaced old liveDonationModal (v2) in index.html.")

if 'checkout.razorpay.com' not in idx:
    idx = idx.replace('</body>', '<script src="https://checkout.razorpay.com/v1/checkout.js"></script>\n</body>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(idx)

# 3. Add to all other HTML files that don't have liveDonationModal
html_files = glob.glob('*.html')
count_added = 0

for hf in html_files:
    if hf == 'index.html':
        continue
    with open(hf, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    changed = False
    if 'id="liveDonationModal"' not in c:
        # insert before <script src="js/custom.js"> or before </body>
        if '<script src="js/custom.js">' in c:
            c = c.replace('<script src="js/custom.js">', overlay_modal_html.strip() + '\n  <script src="js/custom.js">')
            changed = True
        elif '</body>' in c:
            c = c.replace('</body>', overlay_modal_html.strip() + '\n</body>')
            changed = True
        count_added += 1
    elif 'checkout.razorpay.com' not in c:
        c = c.replace('</body>', '<script src="https://checkout.razorpay.com/v1/checkout.js"></script>\n</body>')
        changed = True

    if changed:
        with open(hf, 'w', encoding='utf-8') as fp:
            fp.write(c)

print(f"Added overlay modal and Razorpay SDK to {count_added} HTML files.")
