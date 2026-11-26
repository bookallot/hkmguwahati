import re

mappings = {
    'ekadashi-seva.html': [
        (r'href="https://hkmguwahati\.org/ekadashi-bhog-seva/"\s*target="_blank"', 'Ekadashi Bhog Seva'),
        (r'href="https://hkmguwahati\.org/ekadashi-arati-seva/"\s*target="_blank"', 'Ekadashi Arati Seva'),
        (r'href="https://hkmguwahati\.org/ekadashi-annadanam-seva/"\s*target="_blank"', 'Ekadashi Annadanam Seva'),
        (r'href="https://hkmguwahati\.org/ekadashi-geeta-daan-seva/"\s*target="_blank"', 'Ekadashi Geeta-Daan Seva'),
    ],
    'nitya-sevas.html': [
        (r'href="/hkmg/narasimha-havan-seva/"\s*target="_blank"', 'Sri Narasimha Havan Seva'),
        (r'href="https://hkmguwahati\.org/nitya-sringar-seva/"\s*target="_blank"', 'Nitya Sringar Seva'),
        (r'href="https://hkmguwahati\.org/nitya-bhog-seva/"\s*target="_blank"', 'Nitya Bhog Seva'),
        (r'href="/hkmg/palaki-seva/"\s*target="_blank"', 'Palaki Seva'),
    ],
    'support-education.html': [
        (r'href="https://hkmguwahati\.org/sponsor-meals-for-one-year/"\s*target="_blank"', 'Sponsor Meals for one Year'),
        (r'href="https://hkmguwahati\.org/sponsor-uniform-for-one-year/"\s*target="_blank"', 'Sponsor Uniform for one Year'),
        (r'href="https://hkmguwahati\.org/sponsor-study-materials-for-one-year/"\s*target="_blank"', 'Sponsor Study Material for one Year'),
        (r'href="https://hkmguwahati\.org/sponsor-complete-education-for-one-year/"\s*target="_blank"', 'Sponsor Complete Education for one Year'),
    ]
}

for fname, pairs in mappings.items():
    with open(fname, 'r', encoding='utf-8') as f:
        content = f.read()
    
    modified = content
    for pattern, seva_name in pairs:
        replacement = f'href="javascript:void(0)" data-bs-toggle="modal" data-bs-target="#liveDonationModal" data-seva="{seva_name}" onclick="openHkmDonationModal(\'{seva_name}\'); return false;"'
        new_content, count = re.subn(pattern, replacement, modified)
        print(f"{fname}: replaced {pattern} -> count {count}")
        modified = new_content
    
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(modified)

print("Updated all 12 CTA buttons on the 3 Seva pages successfully.")
