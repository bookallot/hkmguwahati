with open('contact-us.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('Find Us On Google Maps')
print(c[pos-100:pos+1200])
