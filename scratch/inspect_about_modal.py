with open('about-us.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('liveDonationModal')
print(text[idx-50:idx+300])
