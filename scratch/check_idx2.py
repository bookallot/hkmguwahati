with open('about-us.html', 'r', encoding='utf-8') as f:
    t = f.read()

idx1 = t.find('liveDonationModal')
idx2 = t.find('hkmModalAmountSelect')
print("idx1:", idx1)
print("idx2:", idx2)
print("text at idx2:", t[idx2-50:idx2+150])
