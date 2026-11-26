import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

print(f"Total HTML files in root: {len(html_files)}")

# Check for menu duplicates in all files
duplicate_found = False
for f in html_files:
    with open(f, 'r', encoding='utf-8') as fl:
        c = fl.read()
    
    # Check if repetitive menu pattern exists
    if re.search(r'SEVAS\s*\+.*?GALLERY\s*\+', c, re.IGNORECASE):
        print(f"DUPLICATE MENU DETECTED in: {f}")
        duplicate_found = True
    
    # Check if old darshan sub-menu exists under About
    about_match = re.search(r'ABOUT\s*\+\s*</a>\s*<ul class="dropdown-menu">([\s\S]*?)</ul>', c)
    if about_match:
        if 'darshan.html' in about_match.group(1):
            print(f"OLD DARSHAN LINK IN ABOUT MENU in: {f}")
            duplicate_found = True

if not duplicate_found:
    print("ALL HTML files have clean, non-duplicated menus and Darshan removed from About!")
else:
    print("Some menu issues need fixing!")
