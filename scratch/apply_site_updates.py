import glob
import re

print("Applying site-wide updates...")

html_files = sorted(glob.glob('*.html'))
py_files = sorted(glob.glob('scratch/*.py'))
target_files = html_files + py_files

def update_content(c, is_html=True):
    # 1. Social Media URLs
    c = c.replace('https://x.com/HKM_Guwahati', 'https://x.com/HKM_Guwahati')
    c = c.replace('https://x.com/HKM_Guwahati', 'https://x.com/HKM_Guwahati')
    c = c.replace('https://x.com/HKM_Guwahati"', 'https://x.com/HKM_Guwahati"')
    c = c.replace("https://x.com/HKM_Guwahati'", "https://x.com/HKM_Guwahati'")
    
    c = c.replace('https://www.youtube.com/@HKMGuwahati', 'https://www.youtube.com/@HKMGuwahati')
    
    # Instagram with trailing slash
    c = c.replace('https://www.instagram.com/hkm_guwahati/"', 'https://www.instagram.com/hkm_guwahati/"')
    c = c.replace("https://www.instagram.com/hkm_guwahati/'", "https://www.instagram.com/hkm_guwahati/'")
    c = c.replace('https://www.instagram.com/hkm_guwahati/"', 'https://www.instagram.com/hkm_guwahati/"')
    c = c.replace("https://www.instagram.com/hkm_guwahati/'", "https://www.instagram.com/hkm_guwahati/'")
    
    # Facebook
    c = c.replace('https://www.facebook.com/HarekrishnamandirGuwahati', 'https://www.facebook.com/HarekrishnamandirGuwahati')

    # 2. Phone Numbers: Replace +91 7099039770 / +91 9678007305 and 9678007305 with +91 7099039770 and +91 9678007305
    # Footer phone block
    c = re.sub(
        r'<a\s+href="tel:\+917099039770">\+917099039770\s*;?</a>\s*<a\s+href="tel:\+91 9678007305">\+91 9678007305</a>',
        '<a href="tel:+917099039770">+91 7099039770</a>\n                  <a href="tel:+919678007305">+91 9678007305</a>',
        c
    )
    # Also if spaced
    c = re.sub(
        r'<a\s+href="tel:\+917099039770">\+91\s*7099039770\s*;?</a>\s*<a\s+href="tel:\+91 9678007305">\+91\s*9678007305</a>',
        '<a href="tel:+917099039770">+91 7099039770</a>\n                  <a href="tel:+919678007305">+91 9678007305</a>',
        c
    )
    # Any remaining 9678007305 in tel or text
    c = c.replace('tel:+919678007305', 'tel:+919678007305')
    c = c.replace('+91 9678007305', '+91 9678007305')
    c = c.replace('9678007305', '9678007305')

    # WhatsApp links with 9435010888
    c = c.replace('wa.me/917099039770', 'wa.me/917099039770')

    # Contact links in contact-us.html or index.html
    # <a href="tel:+917099039770" class="text-dark fw-bold">+91 7099039770</a> / <a href="tel:+919678007305" class="text-dark fw-bold">+91 9678007305</a>
    c = re.sub(
        r'<a\s+href="tel:\+919435010888"([^>]*)>\s*\+91\s*94350\s*10888\s*</a>',
        r'<a href="tel:+917099039770"\1>+91 7099039770</a> / <a href="tel:+919678007305"\1>+91 9678007305</a>',
        c
    )
    # plain tel link
    c = c.replace('tel:+917099039770', 'tel:+917099039770')

    # Remaining text "+91 7099039770 / +91 9678007305"
    c = c.replace('+91 7099039770 / +91 9678007305', '+91 7099039770 / +91 9678007305')
    c = c.replace('+91 7099039770 / +91 9678007305', '+91 7099039770 / +91 9678007305')
    c = c.replace('+91 7099039770 / +91 9678007305', '+91 7099039770 / +91 9678007305')
    c = c.replace('7099039770 / 9678007305', '7099039770 / 9678007305')

    # Fix any accidental double "+91" or weird combos
    c = c.replace('+91', '+91')
    c = c.replace('+91 7099039770', '+91 7099039770')

    # 3. Static Modal Select Box Options
    if is_html:
        old_empty_select = '<select class="form-select form-control" id="hkmModalSeva" onchange="handleModalSevaChange(this.value);" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 500;">\n                  <!-- Populated dynamically via JS based on category or full catalog -->\n                </select>'
        new_default_select = '''<select class="form-select form-control" id="hkmModalSeva" onchange="handleModalSevaChange(this.value);" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 500;">
                  <option value="Mangal Aarti" data-amt="1100">Mangal Aarti (₹ 1,100)</option>
                  <option value="Shringar Aarti" data-amt="2100">Shringar Aarti (₹ 2,100)</option>
                  <option value="Bhog Aarti" data-amt="5100">Bhog Aarti (₹ 5,100)</option>
                  <option value="Sandhya Aarti" data-amt="11000">Sandhya Aarti (₹ 11,000)</option>
                </select>'''
        if old_empty_select in c:
            c = c.replace(old_empty_select, new_default_select)
        else:
            # regex pattern match for empty select with id="hkmModalSeva"
            c = re.sub(
                r'(<select[^>]*id="hkmModalSeva"[^>]*>)\s*<!--[^>]*-->\s*(</select>)',
                r'\1\n                  <option value="Mangal Aarti" data-amt="1100">Mangal Aarti (₹ 1,100)</option>\n                  <option value="Shringar Aarti" data-amt="2100">Shringar Aarti (₹ 2,100)</option>\n                  <option value="Bhog Aarti" data-amt="5100">Bhog Aarti (₹ 5,100)</option>\n                  <option value="Sandhya Aarti" data-amt="11000">Sandhya Aarti (₹ 11,000)</option>\n                \2',
                c
            )

        # 4. Remove data-bs-toggle="modal" from card buttons so JS controls the opening with populated data
        # Only on hkm-donate-card-btn or btn-seva
        c = re.sub(r'(class="[^"]*(?:hkm-donate-card-btn|btn-seva)[^"]*")\s+data-bs-toggle="modal"', r'\1', c)
        c = re.sub(r'data-bs-toggle="modal"\s+(class="[^"]*(?:hkm-donate-card-btn|btn-seva)[^"]*")', r'\1', c)

    return c

updated_count = 0
for fname in target_files:
    is_html = fname.endswith('.html')
    with open(fname, 'r', encoding='utf-8', errors='ignore') as f:
        orig = f.read()
    new_c = update_content(orig, is_html=is_html)
    if new_c != orig:
        with open(fname, 'w', encoding='utf-8') as f:
            f.write(new_c)
        updated_count += 1
        print(f"Updated: {fname}")

print(f"\nTotal files updated: {updated_count}")
