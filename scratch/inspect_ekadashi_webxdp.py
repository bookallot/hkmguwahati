with open('ekadashi-seva.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('webxdp')
print("Snippet around webxdp in ekadashi-seva.html:")
print(text[max(0, idx-200):min(len(text), idx+600)])
