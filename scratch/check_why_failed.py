with open('about-us.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('liveDonationModal')
sub = text[idx:idx+3000]

print("Has 'max-width: 480px':", 'max-width: 480px' in text)
print("Has '<option value=\"5001\">₹ 5,001</option>':", '<option value="5001">₹ 5,001</option>' in text)
print("Has '100%':", '100%' in sub)
if '100%' in sub:
    m = [m.start() for m in re.finditer('100%', sub)]
    for pos in m:
        print("  100% at:", sub[pos-30:pos+30])
