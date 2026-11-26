with open('about-us.html', 'r', encoding='utf-8') as f:
    t = f.read()

idx = t.find('liveDonationModal')
sub = t[idx:idx+6000]
print("In sub 6000:")
print("max-width: 480px:", 'max-width: 480px' in sub)
print("option value 5001:", '<option value="5001">₹ 5,001</option>' in sub)
print("option value 21000:", '<option value="21000">₹ 21,000</option>' in sub)
print("100% tax:", bool(re.search(r'100%\s*tax', sub, re.IGNORECASE)))
