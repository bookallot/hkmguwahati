with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos = idx.find('<div class="modal fade" id="liveDonationModal"')
print(idx[pos:pos+1500])
