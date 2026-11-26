with open('index.html', 'r', encoding='utf-8') as f:
    c = f.read()

c = c.replace(
    '<a href="annadanam-seva.html" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Annadanam Seva" data-amt="2500">DONATE</a>',
    '<a href="javascript:void(0)" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Annadanam Seva" data-amt="2000" data-category="annadanam" onclick="openHkmDonationModal(\'Annadanam Seva\', 2000, \'annadanam\'); return false;">DONATE</a>'
)

c = c.replace(
    '<a href="brick-seva.html" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Brick Seva" data-amt="5000">DONATE</a>',
    '<a href="javascript:void(0)" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Brick Donation (Gokul School)" data-amt="11000" data-category="brick" onclick="openHkmDonationModal(\'Brick Donation (Gokul School)\', 11000, \'brick\'); return false;">DONATE</a>'
)

c = c.replace(
    '<a href="nitya-sevas.html" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Nitya Sevas" data-amt="1500">DONATE</a>',
    '<a href="javascript:void(0)" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Mangal Aarti" data-amt="1100" data-category="nitya" onclick="openHkmDonationModal(\'Mangal Aarti\', 1100, \'nitya\'); return false;">DONATE</a>'
)

c = c.replace(
    '<a href="narasimha-havan-seva.html" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Narasimha Havan Seva" data-amt="3000">DONATE</a>',
    '<a href="javascript:void(0)" class="btn btn-seva" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="Narasimha Havan Seva" data-amt="5100" data-category="special" onclick="openHkmDonationModal(\'Narasimha Havan Seva\', 5100, \'special\'); return false;" style="background: linear-gradient(135deg, #10b981 0%, #059669 100%); border: none;">DONATE</a>'
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated index.html card buttons!")
