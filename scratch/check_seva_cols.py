import os
import re

seva_pages = [
    'annadanam-seva.html',
    'brick-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'support-construction.html',
    'ekadashi-seva.html',
    'nitya-sevas.html',
    'support-education.html'
]

for sp in seva_pages:
    if os.path.exists(sp):
        with open(sp, 'r', encoding='utf-8') as f:
            content = f.read()
        has_webxdp = 'webxdp' in content
        # Find where webxdp or shortcode or elementor-widget-shortcode is
        shortcode_match = re.search(r'(<div[^>]*elementor-widget-shortcode.*?</form>\s*</div>\s*</div>\s*</div>)', content, re.DOTALL)
        parent_col = re.search(r'(<div[^>]*elementor-col-[^>]*>\s*<div[^>]*elementor-widget-wrap[^>]*>.*?webxdp.*?</form>\s*</div>\s*</div>\s*</div>\s*</div>\s*</div>)', content, re.DOTALL)
        print(f"{sp}: has_webxdp={has_webxdp}, found_shortcode={bool(shortcode_match)}, found_col={bool(parent_col)}")
    else:
        print(f"{sp}: NOT FOUND")
