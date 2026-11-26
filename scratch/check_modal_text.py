with open('about-us.html', 'r', encoding='utf-8') as f:
    t = f.read()

idx1 = t.find('liveDonationModal')
idx2 = t.find('hkmModalAmountSelect')
print(t[idx1:idx1+1500])
