with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

print("Contains liveDonationModal:", 'liveDonationModal' in text)
print("Contains checkout.razorpay.com:", 'checkout.razorpay.com' in text)
