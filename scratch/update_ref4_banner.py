for fname in ['donate.html', 'sevas.html']:
    with open(fname, 'r', encoding='utf-8') as f:
        text = f.read()

    old_h4 = '100% Tax Exemption Under Section 80G'
    new_h4 = 'Tax Exemption Under Section 80G'
    if old_h4 in text:
        text = text.replace(old_h4, new_h4)
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"Updated {fname}: '100% Tax Exemption Under Section 80G' -> 'Tax Exemption Under Section 80G'")
    else:
        print(f"{old_h4} not found in {fname}")
