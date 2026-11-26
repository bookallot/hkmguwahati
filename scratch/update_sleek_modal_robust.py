import glob, re

UPDATED_SLEEK_MODAL = '''  <!-- Live Donation Modal (Reference 1 Style with 80G Tax Exemption & Razorpay Integration) -->
  <div class="modal fade" id="liveDonationModal" tabindex="-1" aria-labelledby="liveDonationModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered" style="max-width: 480px; margin: 1.75rem auto;">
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
              <strong style="color: #c92a2a;">80G Tax Exemption:</strong> All donations are tax exempted under Section 80G of IT Act, 1961.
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
            <div class="row g-2 mb-3">
              <div class="col-6">
                <label for="hkmModalDonorEmail" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                  Email Address <span class="text-danger">*</span>
                </label>
                <input type="email" class="form-control" id="hkmModalDonorEmail" placeholder="name@example.com" required style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14px;">
              </div>
              <div class="col-6">
                <label for="hkmModalDonorContact" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                  Contact Number <span class="text-danger">*</span>
                </label>
                <input type="tel" class="form-control" id="hkmModalDonorContact" placeholder="10-digit mobile" required pattern="[0-9]{10}" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14px;">
              </div>
            </div>

            <!-- Address (Optional) -->
            <div class="mb-3">
              <label for="hkmModalDonorAddress" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span>
              </label>
              <input type="text" class="form-control" id="hkmModalDonorAddress" placeholder="Your residential / city address" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
            </div>

            <!-- Donation Amount: 5001, 11000, 21000, Custom Amount -->
            <div class="mb-3">
              <label for="hkmModalAmountSelect" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Donation Amount <span class="text-danger">*</span>
              </label>
              <select class="form-select form-control" id="hkmModalAmountSelect" onchange="toggleCustomAmountInput(this.value, 'hkmModalCustomAmountWrap')" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 600;">
                <option value="5001">₹ 5,001</option>
                <option value="11000">₹ 11,000</option>
                <option value="21000">₹ 21,000</option>
                <option value="custom">Custom Amount</option>
              </select>
              <div id="hkmModalCustomAmountWrap" class="mt-2" style="display: none;">
                <div class="input-group">
                  <span class="input-group-text bg-white fw-bold" style="border: 1.5px solid #ced4da; border-right: none; border-radius: 8px 0 0 8px;">₹</span>
                  <input type="number" class="form-control" id="hkmModalCustomAmount" placeholder="Enter custom amount in ₹" value="" min="10" step="1" style="height: 48px; border: 1.5px solid #ced4da; border-left: none; border-radius: 0 8px 8px 0; font-size: 14.5px;">
                </div>
              </div>
            </div>

            <!-- CTA Button -->
            <button type="submit" class="btn w-100 py-3 mt-3 text-white fw-bold" id="hkmModalPayBtn" style="background: linear-gradient(135deg, #f5861f 0%, #d35400 100%); border: none; border-radius: 8px; font-size: 16px; letter-spacing: 0.5px; text-transform: uppercase; box-shadow: 0 4px 14px rgba(245, 134, 31, 0.4); cursor: pointer;">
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

# Update scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc_content = f.read()

pc_content = re.sub(
    r'<!-- Live Donation Modal.*?</div>\s*</div>\s*</div>\s*</div>',
    UPDATED_SLEEK_MODAL,
    pc_content,
    flags=re.DOTALL
)

with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
    f.write(pc_content)

# Update all 51 HTML files using robust marker search
files = glob.glob('*.html')
updated = 0
for hf in files:
    with open(hf, 'r', encoding='utf-8', errors='ignore') as f:
        text = f.read()

    # Find where modal starts
    start_idx = text.find('<!-- Live Donation Modal')
    if start_idx == -1:
        start_idx = text.find('<div class="modal fade" id="liveDonationModal"')
    
    if start_idx != -1:
        # Find where modal ends: after Razorpay script or 4 closing divs
        razor_idx = text.find('<!-- Razorpay Official Checkout SDK -->', start_idx)
        if razor_idx != -1:
            # find the end of modal before razorpay comment
            end_idx = razor_idx
            # replace the region from start_idx to end_idx with UPDATED_SLEEK_MODAL + '\n\n  '
            new_text = text[:start_idx] + UPDATED_SLEEK_MODAL + '\n\n  ' + text[end_idx:]
            with open(hf, 'w', encoding='utf-8') as f:
                f.write(new_text)
            updated += 1
        else:
            # fallback regex
            m = re.search(r'(?:<!-- Live Donation Modal.*?|)<div class="modal fade" id="liveDonationModal".*?</div>\s*</div>\s*</div>\s*</div>', text[start_idx:], re.DOTALL)
            if m:
                end_idx = start_idx + m.end()
                new_text = text[:start_idx] + UPDATED_SLEEK_MODAL + text[end_idx:]
                with open(hf, 'w', encoding='utf-8') as f:
                    f.write(new_text)
                updated += 1
            else:
                print(f"Could not find end of modal in {hf}")
    else:
        print(f"Modal start not found in {hf}")

print(f"Updated sleek modal in {updated}/{len(files)} HTML files!")
