with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('<!-- Live Donation Modal (80G Tax Exemption & Razorpay Integration) -->')
print(text[idx+7400:idx+7800])
