import glob, re

target_files = [
    'index.html',
    'about-us.html',
    'about.html',
    'books.html',
    'contact-us.html',
    'darshan.html'
]

# Specifically target paragraphs below section titles in section headers
# Pattern 1: <h2 class="section-title[^"]*">...</h2>\s*<p class="(?:section-lead|text-muted|lead)[^"]*"[^>]*>.*?</p>
regex_section_lead = re.compile(
    r'(<h2 class="section-title[^"]*"[^>]*>(?:(?!</h2>).)*</h2>)\s*<p class="(?:section-lead|text-muted)[^"]*"[^>]*>[\s\S]*?</p>',
    re.IGNORECASE
)

for f in target_files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    matches = regex_section_lead.findall(c)
    if matches:
        print(f"Found {len(matches)} section-lead matches in {f}")
        updated = regex_section_lead.sub(r'\1', c)
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(updated)
        print(f"Updated {f}")
    else:
        print(f"No match in {f}")

# Also check any other files in the workspace with class="section-lead"
for f in sorted(glob.glob('*.html')):
    if f not in target_files:
        with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
            c = fp.read()
        if 'class="section-lead"' in c:
            updated = regex_section_lead.sub(r'\1', c)
            if updated != c:
                with open(f, 'w', encoding='utf-8') as fp:
                    fp.write(updated)
                print(f"Updated section-lead in {f}")

print("\nDone removing paragraph texts below section titles.")
