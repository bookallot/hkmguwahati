with open('annadanam-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('webxdp')
if pos != -1:
    print(text[pos-400:pos+1000])
else:
    print("Not found webxdp directly")
