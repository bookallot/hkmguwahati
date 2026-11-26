import re

with open('about-us.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's inspect everything between header and footer
m = re.search(r'<!-- Page Banner.*?<!-- Footer Two Area Start -->', html, re.DOTALL)
if m:
    print("Found middle content, length:", len(m.group(0)))
    with open('scratch/current_about_us_middle.html', 'w', encoding='utf-8') as f2:
        f2.write(m.group(0))
else:
    print("Could not match page banner to footer")
