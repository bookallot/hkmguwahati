with open('scratch/page_components.py', encoding='utf-8') as f:
    text = f.read()

idx = text.find('class="top__bar"')
print(text[idx:idx+1200])
