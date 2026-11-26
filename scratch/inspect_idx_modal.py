with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos = idx.find('liveDonationModal')
print(idx[pos-50:pos+1500])
