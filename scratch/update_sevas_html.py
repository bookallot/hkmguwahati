import re

with open('donate.html', 'r', encoding='utf-8') as f:
    donate_content = f.read()

# Grab the search bar HTML and the script from donate.html and apply to sevas.html if needed
with open('sevas.html', 'r', encoding='utf-8') as f:
    sevas_content = f.read()

# Remove 100% from meta tag in sevas.html
sevas_content = sevas_content.replace('100% 80G Tax Exempt.', '80G Tax Exempt.')

# Sync card attributes
for cat_tuple in [
    ('Mangal Aarti', '1100', 'nitya'),
    ('Shringar Aarti', '2100', 'nitya'),
    ('Bhog Aarti', '5100', 'nitya'),
    ('Sandhya Aarti', '11000', 'nitya'),
    ('Narasimha Havan Seva', '5100', 'special'),
    ('Ekadashi Bhog Seva', '2100', 'special'),
    ('Festival Seva', '5100', 'special'),
    ('Annadanam Seva', '800', 'charitable'),
    ('Pure for Cure Hospital Annadanam', '800', 'charitable'),
]:
    seva, amt, cat = cat_tuple
    old_call = f"onclick=\"openHkmDonationModal('{seva}', '{amt}');\""
    new_call = f"data-category=\"{cat}\" onclick=\"openHkmDonationModal('{seva}', '{amt}', '{cat}');\""
    sevas_content = sevas_content.replace(old_call, new_call)

sevas_content = re.sub(
    r'onclick="openHkmDonationModal\(\x27Gokul School \(Support Education\)\x27,\s*\x2711000\x27\);"',
    'data-category="charitable" onclick="openHkmDonationModal(\'Gokul School (Support Education)\', \'11000\', \'charitable\');"',
    sevas_content
)
sevas_content = re.sub(
    r'onclick="openHkmDonationModal\(\x27Brick Donation \(Gokul School\)\x27,\s*\x2711000\x27\);"',
    'data-category="charitable" onclick="openHkmDonationModal(\'Brick Donation (Gokul School)\', \'11000\', \'charitable\');"',
    sevas_content
)

with open('sevas.html', 'w', encoding='utf-8') as f:
    f.write(sevas_content)
print("sevas.html updated successfully!")
