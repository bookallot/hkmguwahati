with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('var HKM_STANDARD_AMOUNTS')
print(text[idx:])
