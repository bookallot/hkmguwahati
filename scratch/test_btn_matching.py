from bs4 import BeautifulSoup
import re

files = {
    'ekadashi-seva.html': [
        ('ekadashi-bhog-seva', 'Ekadashi Bhog Seva'),
        ('ekadashi-arati-seva', 'Ekadashi Arati Seva'),
        ('ekadashi-annadanam-seva', 'Ekadashi Annadanam Seva'),
        ('ekadashi-geeta-daan-seva', 'Ekadashi Geeta-Daan Seva')
    ],
    'nitya-sevas.html': [
        ('narasimha-havan-seva', 'Sri Narasimha Havan Seva'),
        ('nitya-sringar-seva', 'Nitya Sringar Seva'),
        ('nitya-bhog-seva', 'Nitya Bhog Seva'),
        ('palaki-seva', 'Palaki Seva')
    ],
    'support-education.html': [
        ('sponsor-meals-for-one-year', 'Sponsor Meals for one Year'),
        ('sponsor-uniform-for-one-year', 'Sponsor Uniform for one Year'),
        ('sponsor-study-materials-for-one-year', 'Sponsor Study Material for one Year'),
        ('sponsor-complete-education-for-one-year', 'Sponsor Complete Education for one Year')
    ]
}

for fname, mapping in files.items():
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()
    
    print(f"=== Checking {fname} ===")
    for slug, seva_title in mapping:
        # find matching <a> tag
        pattern = rf'<a[^>]*class="[^"]*elementskit-btn[^"]*"[^>]*href="[^"]*{slug}[^"]*"[^>]*>[\s\S]*?</a>'
        match = re.search(pattern, c)
        if match:
            print(f"  Found for {slug} -> {seva_title}")
        else:
            print(f"  NOT FOUND for {slug}")
