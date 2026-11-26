import glob, re

files = glob.glob('*.html')
count = 0
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    modified = c
    # Topbar link
    modified = re.sub(r'<a href="annadanam-seva\.html">\s*<i class="fas fa-coins me-2"></i>Donate Online\s*</a>',
                      r'<a href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#liveDonationModal" onclick="openHkmDonationModal(\'General Devotional Offering\'); return false;"><i class="fas fa-coins me-2"></i>Donate Online</a>',
                      modified)
    # Header button
    modified = re.sub(r'<a href="annadanam-seva\.html" class="hkm-donate-orange-btn">',
                      r'<a href="javascript:void(0)" class="hkm-donate-orange-btn" data-bs-toggle="modal" data-bs-target="#liveDonationModal" onclick="openHkmDonationModal(\'General Devotional Offering\'); return false;">',
                      modified)
    
    if modified != c:
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(modified)
        count += 1

print(f"Updated header and topbar donate triggers across {count} HTML files.")
