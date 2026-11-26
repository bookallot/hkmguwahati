with open('scratch/update_sleek_modal_robust.py', 'r', encoding='utf-8') as f:
    text = f.read()

# Extract UPDATED_SLEEK_MODAL
idx1 = text.find("UPDATED_SLEEK_MODAL = '''") + len("UPDATED_SLEEK_MODAL = '''")
idx2 = text.find("'''\n\n# Update scratch/page_components.py")
UPDATED_SLEEK_MODAL = text[idx1:idx2]

for fname in ['ekadashi-seva.html', 'index.html', 'nitya-sevas.html', 'support-education.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    
    start_idx = content.find('<!-- Live Donation Modal (Reference 1 Style with 80G Tax Exemption & Razorpay Integration) -->')
    end_idx = content.find('<!-- Razorpay Official Checkout SDK -->', start_idx)
    
    if start_idx != -1 and end_idx != -1:
        new_content = content[:start_idx] + UPDATED_SLEEK_MODAL.strip() + '\n\n  ' + content[end_idx:]
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {fname}!")
    else:
        print(f"Could not find indices in {fname}")
