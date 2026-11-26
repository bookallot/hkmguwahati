with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace onclicks and attributes for each of the 4 cards
# Card 1: Sponsor Meals for one Year (11000)
text = text.replace(
    'onclick="openHkmDonationModal(\'Sponsor Meals for one Year\'); return false;"',
    'data-seva="Sponsor Meals for one Year" data-amt="11000" data-category="education" onclick="openHkmDonationModal(\'Sponsor Meals for one Year\', 11000, \'education\'); return false;"'
)

# Card 2: Sponsor Uniform for one Year (1500)
text = text.replace(
    'onclick="openHkmDonationModal(\'Sponsor Uniform for one Year\'); return false;"',
    'data-seva="Sponsor Uniform for one Year" data-amt="1500" data-category="education" onclick="openHkmDonationModal(\'Sponsor Uniform for one Year\', 1500, \'education\'); return false;"'
)

# Card 3: Sponsor Study Material for one Year (2000)
text = text.replace(
    'onclick="openHkmDonationModal(\'Sponsor Study Material for one Year\'); return false;"',
    'data-seva="Sponsor Study Material for one Year" data-amt="2000" data-category="education" onclick="openHkmDonationModal(\'Sponsor Study Material for one Year\', 2000, \'education\'); return false;"'
)

# Card 4: Sponsor Complete Education for one Year (11000)
text = text.replace(
    'onclick="openHkmDonationModal(\'Sponsor Complete Education for one Year\'); return false;"',
    'data-seva="Sponsor Complete Education for one Year" data-amt="11000" data-category="education" onclick="openHkmDonationModal(\'Sponsor Complete Education for one Year\', 11000, \'education\'); return false;"'
)

with open('support-education.html', 'w', encoding='utf-8') as f:
    f.write(text)

print("Updated support-education.html card buttons with amounts and category!")
