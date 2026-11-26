with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('DONATE NOW')
print(text[idx-50:idx+400])
