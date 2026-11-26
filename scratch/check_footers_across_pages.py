import glob

reach_us_pages = []
temple_timings_pages = []
no_footer_pages = []

for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    if 'Reach Us' in c:
        reach_us_pages.append(f)
    elif 'Temple Darshan Timings' in c:
        temple_timings_pages.append(f)
    else:
        no_footer_pages.append(f)

print(f"Pages with Reach Us (Home page footer): {len(reach_us_pages)}")
print(reach_us_pages)
print(f"\nPages with Temple Darshan Timings footer: {len(temple_timings_pages)}")
print(temple_timings_pages)
print(f"\nPages with no recognized footer: {len(no_footer_pages)}")
print(no_footer_pages)
