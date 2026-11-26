with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('liveDonationModal')
if idx != -1:
    print(text[idx-50:idx+1500])
else:
    print("liveDonationModal not found in page_components.py")
