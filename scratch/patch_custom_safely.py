with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Guard line 133
text = text.replace('})(jQuery);', '})(window.jQuery || window.$ || function(){});')

# 2. Guard line 137
text = text.replace(
    'jQuery(document).ready(function ($) {',
    'if (typeof jQuery !== "undefined") {\n  jQuery(document).ready(function ($) {'
)
# Close the if block before HKM_STANDARD_AMOUNTS
idx_amounts = text.find('// Standard Amounts: 5001, 11000, 21000, Custom Amount')
if idx_amounts != -1:
    # Check if there is an ending
    part_before = text[:idx_amounts]
    if 'if (typeof jQuery !== "undefined") {' in part_before:
        # Find last }); before idx_amounts
        last_close = part_before.rfind('});')
        if last_close != -1:
            text = text[:last_close+3] + '\n}' + text[last_close+3:]

# 3. Enhance openHkmDonationModal showing logic
old_show_modal = '''  // Show Modal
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
  }'''

new_show_modal = '''  // Show Modal (Robust multi-layer trigger: Bootstrap 5, Bootstrap 4 / jQuery, and Vanilla CSS fallback)
  var shown = false;
  try {
    if (window.bootstrap && bootstrap.Modal) {
      var modalInstance = bootstrap.Modal.getOrCreateInstance(modalEl);
      modalInstance.show();
      shown = true;
    }
  } catch (err) {
    console.warn("Bootstrap Modal show warning:", err);
  }

  if (!shown) {
    try {
      if (window.jQuery && typeof jQuery(modalEl).modal === 'function') {
        jQuery(modalEl).modal('show');
        shown = true;
      }
    } catch (err) {
      console.warn("jQuery modal show warning:", err);
    }
  }

  // Pure Vanilla CSS Fallback & Guarantee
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
  document.body.classList.add('modal-open');'''

text = text.replace(old_show_modal, new_show_modal)

# 4. Enhance global click listener
old_click_listener = '''  // Check if target is a Donate Now card CTA button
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
  }'''

new_click_listener = '''  // Check if target is a Donate Now card CTA button
  var isCardBtn = target.classList.contains('hkm-donate-card-btn') || 
                  target.classList.contains('btn-seva') ||
                  target.getAttribute('data-bs-target') === '#liveDonationModal' ||
                  (target.classList.contains('elementskit-btn') && target.textContent.toLowerCase().indexOf('donate') !== -1) ||
                  target.getAttribute('data-action') === 'donate-card';

  if (isCardBtn) {
    e.preventDefault();

    var seva = target.getAttribute('data-seva');
    var amt = target.getAttribute('data-amt');
    var cat = target.getAttribute('data-category');

    if (!seva) {
      var card = target.closest('.hkm-seva-card, .elementskit-info-image-box, .simple-card, .elementskit-card, .elementor-widget, .service__item, .seva-card, .col-lg-3, .col-md-6, .col-lg-4, .seva-card-box, .seva-item');
      var title = card ? card.querySelector('.elementskit-info-box-title, .seva-card-title, h2, h3, h4, h5, .title') : null;
      seva = title ? title.textContent.trim() : 'General Devotional Offering';
    }
    openHkmDonationModal(seva, amt, cat);
    return false;
  }'''

text = text.replace(old_click_listener, new_click_listener)

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("custom.js successfully patched with safe jQuery guards and robust modal display!")
