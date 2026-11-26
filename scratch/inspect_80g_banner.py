with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('100% Tax Exemption Under Section 80G')
print(text[idx-200:idx+600])
