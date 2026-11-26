with open('index.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Temple Location Map')
sec_start = text.rfind('<section', 0, idx)
sec_end = text.find('</section>', idx) + len('</section>')
print(text[sec_start:sec_end])
