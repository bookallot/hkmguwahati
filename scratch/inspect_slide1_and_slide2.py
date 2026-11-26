with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('<!-- Slide 1: Deepotsava -->')
print(text[idx:idx+900])
