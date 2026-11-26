with open('annadanam-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

import re
m = re.search(r'(<div[^>]*elementor-widget-shortcode.*?</form>\s*</div>\s*</div>\s*</div>)', c, re.DOTALL)
if m:
    widget_html = m.group(1)
    print("Widget HTML length:", len(widget_html))
    print("Widget start:\n", widget_html[:500])
    print("...\nWidget end:\n", widget_html[-500:])
