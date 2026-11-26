import os
import re
from bs4 import BeautifulSoup

init_files = [
    'pure-for-cure.html',
    'krishna-aashraya.html',
    'gokul-school.html',
    'icvk.html',
    'spiritual-tours.html',
    'youth-empowerment-club.html'
]

for f in init_files:
    if not os.path.exists(f):
        print(f"MISSING: {f}")
        continue
    with open(f, 'r', encoding='utf-8') as fl:
        soup = BeautifulSoup(fl.read(), 'html.parser')
    
    title = soup.title.string if soup.title else 'No Title'
    h1 = soup.find('h1')
    h1_text = h1.text.strip() if h1 else 'No H1'
    
    imgs = soup.find_all('img')
    wp_imgs = [img.get('src') for img in imgs if img.get('src') and 'wp-content/uploads' in img.get('src')]
    
    sidebars = soup.find_all(class_=re.compile(r'sidebar|widget'))
    
    print(f"=== {f} ===")
    print(f"Title: {title}")
    print(f"H1: {h1_text}")
    print(f"Total WP Upload Images: {len(wp_imgs)}")
    if wp_imgs:
        print(f"Sample images: {wp_imgs[:3]}")
    print(f"Sidebar elements: {len(sidebars)}")
