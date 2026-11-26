with open('donate.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find("openHkmDonationModal('Mangal Aarti'")
print(text[idx-400:idx+300])
