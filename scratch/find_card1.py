with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Card 1: Mangal Aarti')
print(text[idx:idx+1200])
