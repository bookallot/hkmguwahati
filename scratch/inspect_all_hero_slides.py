with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('carousel-inner')
print(text[idx-200:idx+2500])
