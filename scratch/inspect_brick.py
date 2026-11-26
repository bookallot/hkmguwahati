with open('brick-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('Only one donation form per page allowed')
print("Surrounding 1500 chars in brick-seva.html:\n")
print(c[pos-300:pos+1200])
