with open('nitya-sevas.html', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace("openHkmDonationModal('Sri Narasimha Havan Seva')", "openHkmDonationModal('Sri Narasimha Havan Seva', 5100, 'special')")
c = c.replace("openHkmDonationModal('Nitya Sringar Seva')", "openHkmDonationModal('Shringar Aarti', 2100, 'nitya')")
c = c.replace("openHkmDonationModal('Nitya Bhog Seva')", "openHkmDonationModal('Bhog Aarti', 5100, 'nitya')")
c = c.replace("openHkmDonationModal('Palaki Seva')", "openHkmDonationModal('Palaki Seva', 2500, 'nitya')")

with open('nitya-sevas.html', 'w', encoding='utf-8') as f:
    f.write(c)

with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace("openHkmDonationModal('Ekadashi Bhog Seva')", "openHkmDonationModal('Ekadashi Bhog Seva', 2100, 'ekadashi')")
c = c.replace("openHkmDonationModal('Ekadashi Arati Seva')", "openHkmDonationModal('Ekadashi Arati Seva', 1100, 'ekadashi')")
c = c.replace("openHkmDonationModal('Ekadashi Annadanam Seva')", "openHkmDonationModal('Ekadashi Annadanam Seva', 2500, 'ekadashi')")
c = c.replace("openHkmDonationModal('Ekadashi Geeta-Daan Seva')", "openHkmDonationModal('Ekadashi Geeta-Daan Seva', 1000, 'ekadashi')")

with open('ekadashi-seva.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated nitya-sevas.html and ekadashi-seva.html modal calls!")
