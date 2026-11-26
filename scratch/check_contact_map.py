with open('contact-us.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('iframe')
if pos != -1:
    print(c[pos-300:pos+500])
