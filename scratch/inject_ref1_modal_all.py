import glob, re

REFERENCE_1_MODAL = '''  <!-- Live Donation Modal (Reference 1 Style with 80G Tax Exemption & Razorpay Integration) -->
  <div class="modal fade" id="liveDonationModal" tabindex="-1" aria-labelledby="liveDonationModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered modal-lg">
      <div class="modal-content border-0 shadow-lg position-relative" style="border-radius: 16px; overflow: hidden; background: #ffffff;">
        
        <!-- Top Saffron/Orange Solid Header (Reference 1) -->
        <div class="modal-header px-4 py-3 border-0 d-flex align-items-center justify-content-between" style="background: linear-gradient(135deg, #f5861f 0%, #d35400 100%);">
          <div class="d-flex align-items-center gap-2">
            <i class="fas fa-hand-holding-heart" style="color: #ffffff; font-size: 22px;"></i>
            <h5 class="modal-title fw-bold text-white mb-0" id="liveDonationModalLabel" style="font-size: 19px; letter-spacing: 0.3px;">
              Support Temple Sevas (80G Tax Free)
            </h5>
          </div>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" aria-label="Close" onclick="closeHkmDonationModal()" style="filter: brightness(0) invert(1); opacity: 0.9; cursor: pointer;"></button>
        </div>

        <div class="modal-body p-4 bg-white">
          <!-- 80G Tax Exemption Notice Box -->
          <div style="background: #fff8ec; border: 1px solid #ffd8a8; border-radius: 8px; padding: 12px 16px; margin-bottom: 20px; font-size: 13.5px; color: #a34e00; display: flex; align-items: center; gap: 10px;">
            <i class="fas fa-certificate" style="color: #d9480f; font-size: 16px; flex-shrink: 0;"></i>
            <div style="line-height: 1.45;">
              <strong style="color: #c92a2a;">80G Tax Exemption:</strong> All donations are 100% tax exempted under Section 80G of IT Act, 1961.
            </div>
          </div>

          <form id="hkmDonationModalForm" onsubmit="return handleOverlayDonationSubmit(event);">
            <!-- Select Seva / Cause -->
            <div class="mb-3">
              <label for="hkmModalSeva" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Select Seva / Cause <span class="text-danger">*</span>
              </label>
              <select class="form-select form-control" id="hkmModalSeva" onchange="handleModalSevaChange(this.value);" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 500;">
                <!-- Populated dynamically via JS based on category or full catalog -->
              </select>
            </div>

            <!-- Full Name -->
            <div class="mb-3">
              <label for="hkmModalDonorName" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Full Name <span class="text-danger">*</span>
              </label>
              <input type="text" class="form-control" id="hkmModalDonorName" placeholder="Enter your full name" required style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
            </div>

            <!-- Email & Contact Number in 2 Columns -->
            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label for="hkmModalDonorEmail" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                  Email Address <span class="text-danger">*</span>
                </label>
                <input type="email" class="form-control" id="hkmModalDonorEmail" placeholder="name@example.com" required style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
              </div>
              <div class="col-md-6">
                <label for="hkmModalDonorContact" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                  Contact Number <span class="text-danger">*</span>
                </label>
                <input type="tel" class="form-control" id="hkmModalDonorContact" placeholder="10-digit mobile number" required pattern="[0-9]{10}" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
              </div>
            </div>

            <!-- Address (Optional) -->
            <div class="mb-3">
              <label for="hkmModalDonorAddress" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span>
              </label>
              <input type="text" class="form-control" id="hkmModalDonorAddress" placeholder="Your residential / city address" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
            </div>

            <!-- Donation Amount -->
            <div class="mb-3">
              <label for="hkmModalAmountSelect" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Donation Amount <span class="text-danger">*</span>
              </label>
              <select class="form-select form-control" id="hkmModalAmountSelect" onchange="toggleCustomAmountInput(this.value, 'hkmModalCustomAmountWrap')" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 600;">
                <!-- Populated dynamically via JS based on category -->
              </select>
              <div id="hkmModalCustomAmountWrap" class="mt-2" style="display: none;">
                <div class="input-group">
                  <span class="input-group-text bg-white fw-bold" style="border: 1.5px solid #ced4da; border-right: none; border-radius: 8px 0 0 8px;">₹</span>
                  <input type="number" class="form-control" id="hkmModalCustomAmount" placeholder="Enter custom amount in ₹" min="50" step="10" style="height: 48px; border: 1.5px solid #ced4da; border-left: none; border-radius: 0 8px 8px 0; font-size: 14.5px;">
                </div>
              </div>
            </div>

            <!-- CTA Button -->
            <button type="submit" class="btn w-100 py-3 mt-4 text-white fw-bold" id="hkmModalPayBtn" style="background: linear-gradient(135deg, #f5861f 0%, #d35400 100%); border: none; border-radius: 8px; font-size: 16px; letter-spacing: 0.5px; text-transform: uppercase; box-shadow: 0 4px 14px rgba(245, 134, 31, 0.4); cursor: pointer;">
              PROCEED TO PAYMENT <i class="fas fa-lock ms-2" style="margin-left: 6px;"></i>
            </button>

            <!-- Bottom Security Assurance -->
            <div class="text-center mt-3" style="font-size: 12.5px; color: #6c757d;">
              <i class="fas fa-shield-alt text-success me-1" style="color: #28a745; margin-right: 4px;"></i> Secured 256-Bit SSL Payment via Razorpay
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>'''

# 1. Update scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc_content = f.read()

# Fix topbar link if needed
pc_content = re.sub(
    r'<a[^>]+onclick="openHkmDonationModal[^"]*"[^>]*><i class="fas fa-coins me-2"></i>Donate Online</a>',
    r'<a href="donate.html"><i class="fas fa-coins me-2"></i>Donate Online</a>',
    pc_content
)

# Replace modal in MASTER_FOOTER
pc_content = re.sub(
    r'<!-- Live Donation Modal.*?</div>\s*</div>\s*</div>\s*</div>',
    REFERENCE_1_MODAL,
    pc_content,
    flags=re.DOTALL
)

with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
    f.write(pc_content)
print("Updated scratch/page_components.py!")

# 2. Update all HTML files in root
pattern = re.compile(r'<!-- Live Donation Modal.*?</div>\s*</div>\s*</div>\s*</div>', re.DOTALL)
html_files = glob.glob('*.html')
count = 0

for hf in html_files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()

    # Also clean topbar link in donate.html and sevas.html if present
    text = re.sub(
        r'<a[^>]+onclick="openHkmDonationModal[^"]*"[^>]*><i class="fas fa-coins me-2"></i>Donate Online</a>',
        r'<a href="donate.html"><i class="fas fa-coins me-2"></i>Donate Online</a>',
        text
    )

    if pattern.search(text):
        new_text = pattern.sub(REFERENCE_1_MODAL, text)
        with open(hf, 'w', encoding='utf-8') as f:
            f.write(new_text)
        count += 1
    else:
        print(f"Modal regex didn't match in {hf}")

print(f"Successfully injected Reference 1 modal into {count}/{len(html_files)} HTML files!")
