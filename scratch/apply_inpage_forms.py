import re

seva_configs = [
    {
        'file': 'annadanam-seva.html',
        'col_id': 'd9a4782',
        'title': 'Annadanam Seva',
        'id': 'annadanam'
    },
    {
        'file': 'brick-seva.html',
        'col_id': '332c984',
        'title': 'Brick Seva',
        'id': 'brick'
    },
    {
        'file': 'hospital-feeding-seva.html',
        'col_id': '5b46416',
        'title': 'Hospital Feeding Seva',
        'id': 'hospital'
    },
    {
        'file': 'narasimha-havan-seva.html',
        'col_id': 'adb844e',
        'title': 'Sri Narasimha Havan Seva',
        'id': 'havan'
    },
    {
        'file': 'support-construction.html',
        'col_id': 'adb844e',
        'title': 'Support Construction',
        'id': 'construction'
    }
]

form_template = """<div class="hkm-inpage-donation-box p-3" style="background: #ffffff; border-radius: 8px;">
<div class="text-center mb-3">
<span class="badge px-3 py-2 text-uppercase mb-2" style="background: #fff3e0; color: #d35400; font-weight: 700; font-size: 12px; border: 1px solid #ffe0b2;">
<i class="fas fa-hand-holding-heart me-1"></i> Devotional Offering
</span>
<h3 class="fw-bold mb-1" style="color: #8e181b; font-size: 22px;">SEVA_TITLE</h3>
<p class="text-muted small mb-0" style="font-size: 12px; line-height: 1.5;">
*All Donations To This Institution Are Tax Exempted Under Section 80G Of IT Act, 1961. Terms &amp; Conditions Apply.
</p>
</div>
<hr class="my-3 text-muted opacity-25">
<form id="hkmInpageForm_SEVA_ID" onsubmit="return handleInpageDonationSubmit(event, 'SEVA_TITLE', 'SEVA_ID');">
<div class="mb-3">
<label class="form-label fw-bold text-dark small mb-1">Full Name <span class="text-danger">*</span></label>
<input type="text" class="form-control" id="hkmInpageName_SEVA_ID" placeholder="Enter your full name" required>
</div>

<div class="mb-3">
<label class="form-label fw-bold text-dark small mb-1">Email Address <span class="text-danger">*</span></label>
<input type="email" class="form-control" id="hkmInpageEmail_SEVA_ID" placeholder="name@example.com" required>
</div>

<div class="mb-3">
<label class="form-label fw-bold text-dark small mb-1">Contact Number <span class="text-danger">*</span></label>
<input type="tel" class="form-control" id="hkmInpageContact_SEVA_ID" placeholder="10-digit mobile number" required pattern="[0-9]{10}">
</div>

<div class="mb-3">
<label class="form-label fw-bold text-dark small mb-1">Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span></label>
<input type="text" class="form-control" id="hkmInpageAddress_SEVA_ID" placeholder="Your residential / city address">
</div>

<div class="mb-3">
<label class="form-label fw-bold text-dark small mb-1">Donation Amount <span class="text-danger">*</span></label>
<select class="form-select form-control" id="hkmInpageAmountSelect_SEVA_ID" onchange="toggleCustomAmountInput(this.value, 'hkmInpageCustomWrap_SEVA_ID')">
<option value="501" selected>₹ 501</option>
<option value="1001">₹ 1,001</option>
<option value="2001">₹ 2,001</option>
<option value="5001">₹ 5,001</option>
<option value="custom">Custom Amount</option>
</select>
<div id="hkmInpageCustomWrap_SEVA_ID" class="mt-2" style="display: none;">
<div class="input-group">
<span class="input-group-text bg-light fw-bold">₹</span>
<input type="number" class="form-control" id="hkmInpageCustomAmount_SEVA_ID" placeholder="Enter Custom Amount" min="10" step="1">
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
</div>"""

for item in seva_configs:
    fname = item['file']
    col_class = f"elementor-element-{item['col_id']}"
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    
    pos = content.find(col_class)
    if pos == -1:
        print(f"ERROR: {col_class} not found in {fname}")
        continue
    
    wrap_needle = 'elementor-widget-wrap elementor-element-populated">'
    wrap_pos = content.find(wrap_needle, pos)
    if wrap_pos == -1:
        print(f"ERROR: wrap_needle not found in {fname}")
        continue
    
    sec_pos = content.find('</section>', wrap_pos)
    # The wrap ends with </div></div> before </section>
    last_divs = content.rfind('</div>', 0, sec_pos)
    prev_div = content.rfind('</div>', 0, last_divs)
    end_pos = prev_div
    
    rendered_form = form_template.replace('SEVA_TITLE', item['title']).replace('SEVA_ID', item['id'])
    
    new_content = content[:wrap_pos + len(wrap_needle)] + "\n" + rendered_form + "\n" + content[end_pos:]
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print(f"Updated {fname} successfully with in-page donation form.")
