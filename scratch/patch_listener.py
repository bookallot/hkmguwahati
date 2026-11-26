with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

old_block = '''  if (isCardBtn) {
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

new_block = '''  if (isCardBtn) {
    var onclickAttr = target.getAttribute('onclick') || '';
    if (onclickAttr.indexOf('openHkmDonationModal') !== -1) {
      // Inline onclick handler will execute openHkmDonationModal directly
      return;
    }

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

text = text.replace(old_block, new_block)

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(text)

print("custom.js click listener updated!")
