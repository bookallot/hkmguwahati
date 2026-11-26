with open('index.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Temple Location Map')
print(text[idx-200:idx+800])
