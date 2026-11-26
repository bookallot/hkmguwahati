import re, os

seva_pages = [
    ('annadanam-seva.html', 'Annadanam Seva'),
    ('brick-seva.html', 'Brick Seva'),
    ('hospital-feeding-seva.html', 'Hospital Feeding Seva'),
    ('narasimha-havan-seva.html', 'Sri Narasimha Havan Seva'),
    ('support-construction.html', 'Support Construction'),
    ('ekadashi-seva.html', 'Ekadashi Seva'),
    ('nitya-sevas.html', 'Nitya Sevas'),
    ('support-education.html', 'Support Education')
]

for fname, seva_name in seva_pages:
    if not os.path.exists(fname):
        continue
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update header button
    old_btn = r'<a href="annadanam-seva\.html" class="hkm-donate-orange-btn">'
    new_btn = f'<a href="javascript:void(0)" class="hkm-donate-orange-btn" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="{seva_name}" onclick="openHkmDonationModal(\'{seva_name}\'); return false;">'
    content = re.sub(old_btn, new_btn, content)
    
    # 2. Update topbar donate link
    old_top = r'<a href="annadanam-seva\.html">\s*<i class="fas fa-coins me-2"></i>Donate Online\s*</a>'
    new_top = f'<a href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="{seva_name}" onclick="openHkmDonationModal(\'{seva_name}\'); return false;"><i class="fas fa-coins me-2"></i>Donate Online</a>'
    content = re.sub(old_top, new_top, content)
    
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated header/topbar buttons in {fname} for {seva_name}.")

# Update MASTER_HEADER in scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc = f.read()

pc = re.sub(r'<a href="annadanam-seva\.html" class="hkm-donate-orange-btn">',
            r'<a href="javascript:void(0)" class="hkm-donate-orange-btn" data-bs-toggle="modal" data-bs-target="#liveDonationModal" onclick="openHkmDonationModal(\'General Devotional Offering\'); return false;">',
            pc)

pc = re.sub(r'<a href="annadanam-seva\.html">\s*<i class="fas fa-coins me-2"></i>Donate Online\s*</a>',
            r'<a href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#liveDonationModal" onclick="openHkmDonationModal(\'General Devotional Offering\'); return false;"><i class="fas fa-coins me-2"></i>Donate Online</a>',
            pc)

with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
    f.write(pc)
print("Updated scratch/page_components.py MASTER_HEADER.")
