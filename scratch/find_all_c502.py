import glob, re

matches_by_file = {}

for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    
    # 1. Check for elementor-widget-breadcrumbs
    bread_matches = re.findall(r'<div[^>]*class="[^"]*elementor-widget-breadcrumbs[^"]*"[^>]*>.*?</div>\s*</div>\s*</div>', c, re.DOTALL)
    
    # 2. Check for nav id="breadcrumbs"
    nav_bread = re.findall(r'<nav id="breadcrumbs">.*?</nav>', c, re.DOTALL)
    
    # 3. Check for section data-id="c502ea5"
    c502_match = re.findall(r'data-id="c502ea5"', c)
    
    # 4. Check for any top section inside <main> that is a banner / breadcrumb
    if bread_matches or nav_bread or c502_match:
        matches_by_file[f] = {
            'bread_matches': len(bread_matches),
            'nav_bread': len(nav_bread),
            'c502_match': len(c502_match)
        }

print(f"Total files with inner breadcrumbs/c502ea5: {len(matches_by_file)}")
for f, info in matches_by_file.items():
    print(f, info)
