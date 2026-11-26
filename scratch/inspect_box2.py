with open('annadanam-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('webx-donation-platform')
print(text[pos-500:pos+1500])
