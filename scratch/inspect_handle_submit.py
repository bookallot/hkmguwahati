with open('scratch/update_custom_js_v4.py', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('function handleOverlayDonationSubmit')
print(text[idx:idx+1500])
