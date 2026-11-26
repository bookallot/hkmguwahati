with open('annadanam-seva.html', encoding='utf-8') as f:
    text = f.read()

idx_80g = text.find('Terms &amp; Conditions Apply')
sec_start = text.rfind('<section', 0, idx_80g)
print(text[sec_start+1500:sec_start+3500])
