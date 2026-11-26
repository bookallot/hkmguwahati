with open('contact-us.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Google Map')
if idx == -1:
    idx = text.find('maps.google.com')
sec_start = text.rfind('<section', 0, idx)
sec_end = text.find('</section>', idx) + len('</section>')
print(text[sec_start:sec_end])
