with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace('data-seva="Ekadashi Bhog Seva"', 'data-seva="Ekadashi Bhog Seva" data-amt="2100" data-category="ekadashi"')
c = c.replace('data-seva="Ekadashi Arati Seva"', 'data-seva="Ekadashi Arati Seva" data-amt="1100" data-category="ekadashi"')
c = c.replace('data-seva="Ekadashi Annadanam Seva"', 'data-seva="Ekadashi Annadanam Seva" data-amt="2500" data-category="ekadashi"')
c = c.replace('data-seva="Ekadashi Geeta-Daan Seva"', 'data-seva="Ekadashi Geeta-Daan Seva" data-amt="1000" data-category="ekadashi"')

with open('ekadashi-seva.html', 'w', encoding='utf-8') as f:
    f.write(c)

with open('nitya-sevas.html', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace('data-seva="Sri Narasimha Havan Seva"', 'data-seva="Sri Narasimha Havan Seva" data-amt="5100" data-category="special"')
c = c.replace('data-seva="Nitya Sringar Seva"', 'data-seva="Shringar Aarti" data-amt="2100" data-category="nitya"')
c = c.replace('data-seva="Nitya Bhog Seva"', 'data-seva="Bhog Aarti" data-amt="5100" data-category="nitya"')
c = c.replace('data-seva="Palaki Seva"', 'data-seva="Palaki Seva" data-amt="2500" data-category="nitya"')

with open('nitya-sevas.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated data-amt and data-category on ekadashi-seva.html and nitya-sevas.html!")
