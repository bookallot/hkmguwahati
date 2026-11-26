# Update index.html and contact-us.html with full view Maps and Get Directions button below

map_section_index = """  <!-- SECTION 10: To Get Divine Blessings / Visit Us (Full View Map & Directions as in hkmguwahati.org) -->
  <section class="section-padding bg-white" id="visit-us-section">
    <div class="container">
      <div class="team__area-title t-left mb-4">
        <span class="subtitle-two">TO GET DIVINE BLESSINGS</span>
        <h2>Visit Us</h2>
      </div>

      <!-- Full View Map (100% Width) -->
      <div class="rounded shadow-sm border overflow-hidden mb-3" style="height: 460px; width: 100%;">
        <iframe src="https://maps.google.com/maps?q=Hare%20Krishna%20Mandir%20Guwahati%2C%20Hare%20Krishna%20Mandir%20Road%20Ghorajan%2C%20opposite%20GNRC%20Medical%2C%20Guwahati%2C%20Assam%20781031&t=m&z=12&output=embed&iwloc=near" title="Hare Krishna Mandir Guwahati Location Map" style="width: 100%; height: 100%; border: 0;" allowfullscreen loading="lazy"></iframe>
      </div>

      <!-- Centered Get Directions Button Directly Below Map as in hkmguwahati.org -->
      <div class="text-center my-4">
        <a class="btn px-4 py-3 fs-6 fw-bold text-white text-uppercase rounded-pill shadow-sm" href="https://www.google.com/maps/dir//26.2048185,91.6952446/@26.204819,91.695245,10z?hl=en-GB" target="_blank" style="background: #f5861f; display: inline-flex; align-items: center; gap: 10px;">
          <i class="fas fa-arrow-alt-circle-right"></i> GET DIRECTIONS
        </a>
      </div>

      <!-- Mandir Address & Visiting Enquiries (from Reference 3) -->
      <div class="row g-4 mt-2 justify-content-center">
        <div class="col-md-6">
          <div class="p-4 bg-light rounded border h-100">
            <h5 class="fw-bold mb-2" style="color: #8e181b;"><i class="fas fa-map-marker-alt text-danger me-2"></i> Mandir Address</h5>
            <p class="text-muted mb-0">Hare Krishna Mandir, Charaimari, North Guwahati, Kamrup, Assam - 781030 (Opposite GNRC Medical, Ghorajan).</p>
          </div>
        </div>
        <div class="col-md-6">
          <div class="p-4 bg-light rounded border h-100">
            <h5 class="fw-bold mb-2" style="color: #0d6efd;"><i class="fas fa-phone-alt me-2"></i> Visiting Enquiries</h5>
            <p class="text-muted mb-0">Call: <a href="tel:+917099039770" class="fw-bold text-dark">+91 7099039770</a> / <a href="tel:+919678007305" class="fw-bold text-dark">+91 9678007305</a><br>Email: <a href="mailto:info@hkmguwahati.org" class="text-primary">info@hkmguwahati.org</a></p>
          </div>
        </div>
      </div>
    </div>
  </section>"""

map_section_contact = """      <!-- Full View Map & Directions (Exact Reference 3 & as in hkmguwahati.org) -->
      <div class="mt-5">
        <div class="team__area-title t-left mb-4">
          <span class="subtitle-two">TO GET DIVINE BLESSINGS</span>
          <h2>Find Us On Google Maps</h2>
        </div>

        <!-- Full View Map (100% Width) -->
        <div class="rounded shadow-sm border overflow-hidden mb-3" style="height: 460px; width: 100%;">
          <iframe src="https://maps.google.com/maps?q=Hare%20Krishna%20Mandir%20Guwahati%2C%20Hare%20Krishna%20Mandir%20Road%20Ghorajan%2C%20opposite%20GNRC%20Medical%2C%20Guwahati%2C%20Assam%20781031&t=m&z=12&output=embed&iwloc=near" title="Google Map" style="width: 100%; height: 100%; border: 0;" allowfullscreen loading="lazy"></iframe>
        </div>

        <!-- Centered Get Directions Button Directly Below Map as in hkmguwahati.org -->
        <div class="text-center my-4">
          <a class="btn px-4 py-3 fs-6 fw-bold text-white text-uppercase rounded-pill shadow-sm" href="https://www.google.com/maps/dir//26.2048185,91.6952446/@26.204819,91.695245,10z?hl=en-GB" target="_blank" style="background: #f5861f; display: inline-flex; align-items: center; gap: 10px;">
            <i class="fas fa-arrow-alt-circle-right"></i> GET DIRECTIONS
          </a>
        </div>

        <!-- Mandir Address & Visiting Enquiries (from Reference 3) -->
        <div class="row g-4 mt-2 justify-content-center">
          <div class="col-md-6">
            <div class="p-4 bg-light rounded border h-100">
              <h5 class="fw-bold mb-2" style="color: #8e181b;"><i class="fas fa-map-marker-alt text-danger me-2"></i> Mandir Address</h5>
              <p class="text-muted mb-0">Hare Krishna Mandir, Charaimari, North Guwahati, Kamrup, Assam - 781030 (Opposite GNRC Medical, Ghorajan).</p>
            </div>
          </div>
          <div class="col-md-6">
            <div class="p-4 bg-light rounded border h-100">
              <h5 class="fw-bold mb-2" style="color: #0d6efd;"><i class="fas fa-phone-alt me-2"></i> Visiting Enquiries</h5>
              <p class="text-muted mb-0">Call: <a href="tel:+917099039770" class="fw-bold text-dark">+91 7099039770</a> / <a href="tel:+919678007305" class="fw-bold text-dark">+91 9678007305</a><br>Email: <a href="mailto:info@hkmguwahati.org" class="text-primary">info@hkmguwahati.org</a></p>
            </div>
          </div>
        </div>
      </div>"""

import re

# Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pattern_index = r'(<!-- SECTION 10: To Get Divine Blessings / Visit Us.*?-->\s*<section[^>]*id="visit-us-section".*?</section>)'
m_idx = re.search(pattern_index, idx, re.DOTALL)
if m_idx:
    idx = idx[:m_idx.start()] + map_section_index + idx[m_idx.end():]
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(idx)
    print("Updated index.html map section successfully.")
else:
    # try matching <section id="visit-us-section" ... </section>
    pattern_index2 = r'(<section[^>]*id="visit-us-section".*?</section>)'
    m_idx2 = re.search(pattern_index2, idx, re.DOTALL)
    if m_idx2:
        idx = idx[:m_idx2.start()] + map_section_index + idx[m_idx2.end():]
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(idx)
        print("Updated index.html map section (v2) successfully.")

# Update contact-us.html
with open('contact-us.html', 'r', encoding='utf-8') as f:
    contact = f.read()

pattern_contact = r'(<!-- Google Map Embed -->\s*<div class="mt-5">.*?</div>\s*</div>)'
m_contact = re.search(pattern_contact, contact, re.DOTALL)
if m_contact:
    contact = contact[:m_contact.start()] + map_section_contact + contact[m_contact.end():]
    with open('contact-us.html', 'w', encoding='utf-8') as f:
        f.write(contact)
    print("Updated contact-us.html map section successfully.")
else:
    # try matching iframe container
    pattern_contact2 = r'(<div class="mt-5">\s*<div class="ratio ratio-21x9.*?</div>\s*</div>)'
    m_contact2 = re.search(pattern_contact2, contact, re.DOTALL)
    if m_contact2:
        contact = contact[:m_contact2.start()] + map_section_contact + contact[m_contact2.end():]
        with open('contact-us.html', 'w', encoding='utf-8') as f:
            f.write(contact)
        print("Updated contact-us.html map section (v2) successfully.")
