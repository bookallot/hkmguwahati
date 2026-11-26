import re

inpage_configs = {
    'annadanam-seva.html': {
        'title': 'Annadanam Seva',
        'options': [
            ('<option value="800" selected>₹ 800 (10 Plates Annadanam)</option>', 800),
            ('<option value="2000">₹ 2,000 (25 Plates Annadanam)</option>', 2000),
            ('<option value="5001">₹ 5,001 (Sponsor Day Meals)</option>', 5001),
            ('<option value="11000">₹ 11,000 (Grand Annadanam)</option>', 11000),
            ('<option value="custom">Custom Amount</option>', 'custom')
        ]
    },
    'hospital-feeding-seva.html': {
        'title': 'Pure for Cure Hospital Annadanam',
        'options': [
            ('<option value="800" selected>₹ 800 (10 Plates Hospital Meals)</option>', 800),
            ('<option value="2000">₹ 2,000 (25 Plates Hospital Meals)</option>', 2000),
            ('<option value="5001">₹ 5,001 (Sponsor Day Meals)</option>', 5001),
            ('<option value="11000">₹ 11,000 (Grand Patient Care Meals)</option>', 11000),
            ('<option value="custom">Custom Amount</option>', 'custom')
        ]
    },
    'narasimha-havan-seva.html': {
        'title': 'Sri Narasimha Havan Seva',
        'options': [
            ('<option value="2100">₹ 2,100 (Daily Havan Puja)</option>', 2100),
            ('<option value="5100" selected>₹ 5,100 (Sri Narasimha Havan)</option>', 5100),
            ('<option value="11000">₹ 11,000 (Maha Sankalpa Havan)</option>', 11000),
            ('<option value="21000">₹ 21,000 (Special Patron Havan)</option>', 21000),
            ('<option value="custom">Custom Amount</option>', 'custom')
        ]
    },
    'brick-seva.html': {
        'title': 'Brick Donation Seva',
        'options': [
            ('<option value="1100">₹ 1,100 (1 Inscribed Brick)</option>', 1100),
            ('<option value="5500">₹ 5,500 (5 Inscribed Bricks)</option>', 5500),
            ('<option value="11000" selected>₹ 11,000 (10 Bricks / Classroom Seva)</option>', 11000),
            ('<option value="21000">₹ 21,000 (Silver Sponsor)</option>', 21000),
            ('<option value="custom">Custom Amount</option>', 'custom')
        ]
    },
    'support-construction.html': {
        'title': 'Temple Construction Seva',
        'options': [
            ('<option value="1100">₹ 1,100 (1 Brick)</option>', 1100),
            ('<option value="5500">₹ 5,500 (5 Bricks)</option>', 5500),
            ('<option value="11000" selected>₹ 11,000 (10 Bricks / Classroom Seva)</option>', 11000),
            ('<option value="21000">₹ 21,000 (Silver Sponsor)</option>', 21000),
            ('<option value="custom">Custom Amount</option>', 'custom')
        ]
    }
}

for fp, cfg in inpage_configs.items():
    try:
        with open(fp, 'r', encoding='utf-8') as f:
            c = f.read()

        # Replace select options
        sel_pattern = re.compile(r'<select[^>]*id="hkmInpageAmountSelect_[^"]*"[^>]*>.*?</select>', re.DOTALL)
        m = sel_pattern.search(c)
        if m:
            full_sel = m.group(0)
            tag_start = full_sel[:full_sel.find('>') + 1]
            opts_html = '\n'.join([opt[0] for opt in cfg['options']])
            new_sel = tag_start + '\n' + opts_html + '\n</select>'
            c = c[:m.start()] + new_sel + c[m.end():]

        # Ensure form card style has top saffron/orange bar and sleek modern look
        c = re.sub(
            r'class="hkm-inpage-donation-box[^"]*"[^>]*style="[^"]*"',
            'class="hkm-inpage-donation-box p-4 shadow-sm" style="background: #ffffff; border-radius: 14px; border: 1.5px solid #fed7aa; border-top: 5px solid #ea580c !important; max-width: 480px; margin: 0 auto;"',
            c
        )

        with open(fp, 'w', encoding='utf-8') as f:
            f.write(c)
        print(f"Updated in-page form for {fp}")
    except Exception as e:
        print(f"Error on {fp}: {e}")
