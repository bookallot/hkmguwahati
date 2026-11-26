with open('about-us.html', 'r', encoding='utf-8') as f:
    t = f.read()

idx1 = t.find('liveDonationModal')
print(t[idx1+1500:idx1+3500])
