with open('css/style.css', 'r', encoding='utf-8') as f:
    css_text = f.read()

sleek_css = """
/* ==========================================================================
   Sleek Donation Modal (Reference 1 Style - Width & Responsive)
   ========================================================================== */
#liveDonationModal .modal-dialog {
  max-width: 480px !important;
  margin: 1.75rem auto !important;
}

@media (max-width: 576px) {
  #liveDonationModal .modal-dialog {
    max-width: calc(100% - 24px) !important;
    margin: 12px auto !important;
  }
}
"""

if '#liveDonationModal .modal-dialog' not in css_text:
    css_text += "\n" + sleek_css
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(css_text)
    print("Added sleek modal CSS to css/style.css!")
else:
    print("Sleek modal CSS already in css/style.css")
