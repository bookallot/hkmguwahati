with open('css/style.css', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('.hkm-header-right')
print(text[idx:idx+1500])
