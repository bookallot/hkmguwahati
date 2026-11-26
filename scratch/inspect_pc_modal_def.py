with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="liveDonationModal"')
print(text[idx-50:idx+2500])
