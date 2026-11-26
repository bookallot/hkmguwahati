with open('scratch/page_components.py', encoding='utf-8') as f:
    text = f.read()

idx = text.find('MASTER_FOOTER =')
print("MASTER_FOOTER length from start:", len(text) - idx)
print(text[idx:idx+1500])
