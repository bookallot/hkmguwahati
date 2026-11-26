with open('about-us.html', 'r', encoding='utf-8') as f:
    t = f.read()

idx1 = t.find('liveDonationModal')
idx2 = t.find('hkmModalAmountSelect')
print("Slice length:", idx2 - idx1)
print(t[idx1:idx1+200])
print("...")
print(t[idx2-200:idx2])
