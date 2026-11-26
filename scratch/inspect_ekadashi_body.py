with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('class="page-breadcrumb-banner')
print(text[idx-100:idx+600])
