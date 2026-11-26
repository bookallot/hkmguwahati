with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs = f.read()

pos = cjs.find('Global click event listener')
print(cjs[pos:pos+1500])
