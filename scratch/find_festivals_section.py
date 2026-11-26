import glob, re

print("Searching for 'Our Upcoming Festivals':")
for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    if 'Our Upcoming Festivals' in c:
        idx = c.find('Our Upcoming Festivals')
        print(f"{f}:")
        print(c[idx-50:idx+300])
