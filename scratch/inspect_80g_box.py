with open('annadanam-seva.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Terms &amp; Conditions Apply')
print(text[max(0, idx-600):min(len(text), idx+600)])
