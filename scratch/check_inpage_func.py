with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

print("'handleInpageDonationSubmit' in js/custom.js?", 'handleInpageDonationSubmit' in text)
