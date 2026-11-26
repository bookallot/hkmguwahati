import glob, re

target = '<li><a class="dropdown-item" href="darshan.html">TEMPLE DARSHAN &amp; TIMINGS</a></li>'
files = glob.glob("*.html")
modified = []

for fpath in files:
    with open(fpath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if target in content:
        # Check if it's inside the about dropdown
        new_content = content.replace(target + '\n', '').replace(target, '')
        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(new_content)
        modified.append(fpath)

print(f"Removed Temple Darshan & Timings from ABOUT dropdown in {len(modified)} files:")
for m in modified:
    print(" -", m)
