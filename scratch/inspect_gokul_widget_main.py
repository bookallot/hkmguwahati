with open('support-education.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Gokul School', text.find('<main'))
print(text[idx-400:idx+400])
