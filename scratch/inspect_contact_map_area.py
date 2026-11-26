with open('contact-us.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('Google Map Embed')
print(c[pos-200:pos+800])
