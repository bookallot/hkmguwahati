with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Mangal Aarti')
print(text[idx-200:idx+800])
