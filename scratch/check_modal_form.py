with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="headerSearchModal"')
if idx != -1:
    print('Found modal at:', idx)
    print(text[idx-50:idx+800])
else:
    print('Modal not found as id="headerSearchModal"')
