with open('annadanam-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

main_idx = text.find('<main')
print(text[main_idx+3500:main_idx+6500])
