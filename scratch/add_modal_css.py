with open('css/style.css', 'r', encoding='utf-8') as f:
    text = f.read()

modal_visibility_css = '''
/* ==========================================================================
   Guaranteed Visibility for Live Donation Modal
   ========================================================================== */
#liveDonationModal {
  z-index: 100050 !important;
}

#liveDonationModal.show {
  display: block !important;
  opacity: 1 !important;
}

.modal-backdrop.show {
  z-index: 100040 !important;
  opacity: 0.5 !important;
}
'''

if 'Guaranteed Visibility for Live Donation Modal' not in text:
    text += modal_visibility_css
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Added modal visibility guarantee CSS to css/style.css!")
else:
    print("Already in style.css")
