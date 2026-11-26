with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('headerSearchModal', 30000)
print(text[idx-50:idx+1500])
