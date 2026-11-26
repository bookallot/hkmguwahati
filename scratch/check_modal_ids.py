with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('10-digit mob')
print(text[idx-50:idx+2000])
