import glob, re

# 1. Update the donate button across all HTML files
old_btn_pattern = re.compile(r'DONATE NOW SAVE\s*<br\s*/?>\s*TAX 80\(G\)', re.IGNORECASE)
new_btn = 'DONATE NOW<br>SAVE TAX (80G)'

files_updated_donate = 0
for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    
    if old_btn_pattern.search(content):
        updated = old_btn_pattern.sub(new_btn, content)
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(updated)
        files_updated_donate += 1

print(f"Updated donate button in {files_updated_donate} HTML files.")

# 2. Extract the new initiatives carousel section from scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as fp:
    pc_content = fp.read()

m_init = re.search(r'(<!-- Initiatives Section \(8s Auto-Rolling Carousel.*?)(?=<!-- SUBSCRIBE / NEWSLETTER AREA -->)', pc_content, re.DOTALL)
if not m_init:
    raise Exception("Could not find new initiatives section in scratch/page_components.py")

new_initiatives_section = m_init.group(1).strip() + "\n\n  "

# 3. Update all files containing Explore Our Social & Spiritual Initiatives
old_init_section_regex = re.compile(
    r'(?:<!-- Initiatives Section.*?-->\s*)?<section[^>]*class="[^"]*section-padding[^"]*"[^>]*>.*?Explore Our Social & Spiritual Initiatives.*?</section>',
    re.DOTALL | re.IGNORECASE
)

files_updated_init = 0
for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    
    if 'Explore Our Social & Spiritual Initiatives' in content:
        if old_init_section_regex.search(content):
            updated = old_init_section_regex.sub(new_initiatives_section.strip(), content)
            with open(f, 'w', encoding='utf-8') as fp:
                fp.write(updated)
            files_updated_init += 1
            print(f"Replaced initiatives section in {f}")
        else:
            print(f"WARNING: Regex did not match initiatives section in {f}")

print(f"Total files updated with new initiatives carousel: {files_updated_init}")
