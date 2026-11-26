with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('var HKM_SEVA_CATALOG')
print(text[idx:idx+1500])
