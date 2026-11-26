with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('breadcrumb')
print(text[idx-200:idx+800])
