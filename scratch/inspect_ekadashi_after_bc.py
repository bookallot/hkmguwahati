with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('sevas-breadcrumb-banner')
print(text[idx:idx+1500])
