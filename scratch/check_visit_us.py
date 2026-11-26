with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos = idx.find('visit-us-section')
print(idx[pos:pos+2000])
