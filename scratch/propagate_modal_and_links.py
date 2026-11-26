import glob, os, re

modern_modal = """  <!-- Live Donation Modal (80G Tax Exemption & Razorpay Integration) -->
  <div class="modal fade" id="liveDonationModal" tabindex="-1" aria-labelledby="liveDonationModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered modal-lg">
      <div class="modal-content border-0 shadow-lg position-relative" style="border-radius: 18px; overflow: hidden; border-top: 6px solid #f5861f !important;">
        
        <!-- Top Saffron Header -->
        <div class="modal-header bg-white border-bottom px-4 pt-3 pb-3">
          <div class="d-flex align-items-center gap-3">
            <div style="width: 44px; height: 44px; border-radius: 12px; background: #fff3e0; display: flex; align-items: center; justify-content: center; color: #f5861f; font-size: 20px;">
              <i class="fas fa-hand-holding-heart"></i>
            </div>
            <div>
              <h5 class="modal-title fw-bold text-dark mb-0" id="liveDonationModalLabel" style="font-size: 19px;">Online Devotional Offering</h5>
              <span class="badge bg-success-subtle text-success border border-success-subtle mt-1" style="font-size: 11.5px; font-weight: 600;">
                <i class="fas fa-shield-alt me-1"></i> 100% Tax Exempted Under Section 80G
              </span>
            </div>
          </div>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>

        <div class="modal-body p-4 bg-light bg-opacity-50">
          <form id="hkmDonationModalForm" onsubmit="return handleOverlayDonationSubmit(event);">
            
            <div class="row g-3 mb-3">
              <!-- Seva Selection -->
              <div class="col-md-7">
                <label for="hkmModalSeva" class="form-label fw-bold text-dark small mb-1">
                  Select Seva / Devotional Offering <span class="text-danger">*</span>
                </label>
                <select class="form-select form-control" id="hkmModalSeva" onchange="handleModalSevaChange(this.value);" style="border-radius: 8px; font-weight: 500;">
                  <optgroup label="Nitya Seva (Daily Deity Worship)">
                    <option value="Mangal Aarti" data-amt="1100">Mangal Aarti — ₹1,100</option>
                    <option value="Shringar Aarti" data-amt="2100">Shringar Aarti — ₹2,100</option>
                    <option value="Bhog Aarti" data-amt="5100">Bhog Aarti — ₹5,100</option>
                    <option value="Sandhya Aarti" data-amt="11000">Sandhya Aarti — ₹11,000</option>
                  </optgroup>
                  <optgroup label="Special Seva">
                    <option value="Narasimha Havan Seva" data-amt="5100">Narasimha Havan Seva — ₹5,100</option>
                    <option value="Ekadashi Bhog Seva" data-amt="2100">Ekadashi Bhog Seva — ₹2,100</option>
                    <option value="Festival Seva" data-amt="5100">Festival Seva — ₹5,100</option>
                  </optgroup>
                  <optgroup label="Charitable Seva">
                    <option value="Annadanam Seva" data-amt="800">Annadanam Seva (10 Plates) — ₹800</option>
                    <option value="Pure for Cure Hospital Annadanam" data-amt="800">Pure for Cure Hospital Annadanam (10 Plates) — ₹800</option>
                    <option value="Gokul School (Support Education)" data-amt="11000">Gokul School (Support Education) — ₹11,000</option>
                    <option value="Brick Donation (Gokul School)" data-amt="11000">Brick Donation (Gokul School) — ₹11,000</option>
                  </optgroup>
                  <optgroup label="General">
                    <option value="General Devotional Offering" data-amt="501">General Devotional Offering</option>
                  </optgroup>
                </select>
              </div>

              <!-- Amount Selection -->
              <div class="col-md-5">
                <label for="hkmModalAmountSelect" class="form-label fw-bold text-dark small mb-1">
                  Offering Amount (₹) <span class="text-danger">*</span>
                </label>
                <select class="form-select form-control" id="hkmModalAmountSelect" onchange="toggleCustomAmountInput(this.value, 'hkmModalCustomAmountWrap')" style="border-radius: 8px; font-weight: 600; color: #b75500;">
                  <option value="800">₹ 800 (10 Plates Annadanam)</option>
                  <option value="1100">₹ 1,100 (Mangal Aarti)</option>
                  <option value="2100">₹ 2,100 (Shringar / Ekadashi Bhog)</option>
                  <option value="5100">₹ 5,100 (Bhog / Havan / Festival)</option>
                  <option value="11000">₹ 11,000 (Sandhya / Gokul / Brick)</option>
                  <option value="501">₹ 501</option>
                  <option value="custom">Custom Amount</option>
                </select>
                <div id="hkmModalCustomAmountWrap" class="mt-2" style="display: none;">
                  <div class="input-group">
                    <span class="input-group-text bg-white fw-bold">₹</span>
                    <input type="number" class="form-control" id="hkmModalCustomAmount" placeholder="Enter Amount" min="10" step="1">
                  </div>
                </div>
              </div>
            </div>

            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label for="hkmModalDonorName" class="form-label fw-bold text-dark small mb-1">Full Name <span class="text-danger">*</span></label>
                <input type="text" class="form-control" id="hkmModalDonorName" placeholder="Devotee's Name" required style="border-radius: 8px;">
              </div>
              <div class="col-md-6">
                <label for="hkmModalDonorContact" class="form-label fw-bold text-dark small mb-1">Mobile Contact <span class="text-danger">*</span></label>
                <input type="tel" class="form-control" id="hkmModalDonorContact" placeholder="10-digit mobile number" required pattern="[0-9]{10}" style="border-radius: 8px;">
              </div>
            </div>

            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label for="hkmModalDonorEmail" class="form-label fw-bold text-dark small mb-1">Email Address <span class="text-danger">*</span></label>
                <input type="email" class="form-control" id="hkmModalDonorEmail" placeholder="For sending 80G tax receipt" required style="border-radius: 8px;">
              </div>
              <div class="col-md-6">
                <label for="hkmModalDonorAddress" class="form-label fw-bold text-dark small mb-1">Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span></label>
                <input type="text" class="form-control" id="hkmModalDonorAddress" placeholder="City / Residential address" style="border-radius: 8px;">
              </div>
            </div>

            <div class="mt-4">
              <button type="submit" class="btn w-100 py-3 fw-bold text-white text-uppercase" style="background: linear-gradient(135deg, #f5861f, #d35400); border: none; border-radius: 10px; font-size: 16px; letter-spacing: 0.5px; box-shadow: 0 4px 14px rgba(245, 134, 31, 0.4);">
                Proceed to Payment <i class="fas fa-lock ms-2"></i>
              </button>
            </div>
            <div class="text-center mt-3 text-muted" style="font-size: 12.5px;">
              <i class="fas fa-shield-alt text-success me-1"></i> Secured 256-Bit SSL Payment via Razorpay Gateway
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>"""

# 1. Update scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc = f.read()

# Update header buttons to link to donate.html
pc = re.sub(r'<a href="[^"]*" class="hkm-donate-orange-btn"[^>]*>[\s\S]*?</a>',
            '<a href="donate.html" class="hkm-donate-orange-btn">\n          DONATE NOW<br>SAVE TAX (80G)\n        </a>',
            pc)

pc = re.sub(r'<a href="[^"]*">\s*<i class="fas fa-coins me-2"></i>Donate Online\s*</a>',
            '<a href="donate.html">\n              <i class="fas fa-coins me-2"></i>Donate Online\n            </a>',
            pc)

# Update modal in footer
pc = re.sub(r'<!-- Live Donation Modal.*?-->\s*<div class="modal fade" id="liveDonationModal"[\s\S]*?</div>\s*</div>\s*</div>\s*</div>',
            modern_modal.strip(),
            pc)

with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
    f.write(pc)

print("Updated scratch/page_components.py.")

# 2. Update all HTML files
html_files = glob.glob('*.html')
count_updated = 0

for hf in html_files:
    with open(hf, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    modified = c
    # Update header button
    modified = re.sub(r'<a href="[^"]*" class="hkm-donate-orange-btn"[^>]*>[\s\S]*?</a>',
                      '<a href="donate.html" class="hkm-donate-orange-btn">\n          DONATE NOW<br>SAVE TAX (80G)\n        </a>',
                      modified)
    
    # Update topbar button
    modified = re.sub(r'<a href="[^"]*"(?: data-bs-toggle="modal"[^>]*)?>\s*<i class="fas fa-coins me-2"></i>Donate Online\s*</a>',
                      '<a href="donate.html">\n              <i class="fas fa-coins me-2"></i>Donate Online\n            </a>',
                      modified)
    
    # Update modal to modern modal with top saffron line
    if 'id="liveDonationModal"' in modified:
        modified = re.sub(r'<!-- Live Donation Modal.*?-->\s*<div class="modal fade" id="liveDonationModal"[\s\S]*?</div>\s*</div>\s*</div>\s*</div>',
                          modern_modal.strip(),
                          modified)
    
    if modified != c:
        with open(hf, 'w', encoding='utf-8') as fp:
            fp.write(modified)
        count_updated += 1

print(f"Updated header/topbar links and modern modal across {count_updated} files.")
