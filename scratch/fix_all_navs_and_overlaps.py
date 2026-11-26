import re, glob

# 1. Update remaining Sevas pages
sevas_files = [
    'brick-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'nitya-sevas.html',
    'support-construction.html',
    'support-education.html'
]

for f in sevas_files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    idx = c.find('id="breadcrumbs"')
    if idx != -1:
        sec_start = c.rfind('<section', 0, idx)
        sec_end = c.find('</section>', idx) + len('</section>')
        
        # Check if unlimited-elements-background-overlay follows
        overlay_idx = c.find('class="unlimited-elements-background-overlay"', sec_end)
        if overlay_idx != -1 and overlay_idx < sec_end + 100:
            template_end = c.find('</template>', overlay_idx)
            div_end = c.find('</div>', template_end) + len('</div>')
            removal_end = div_end
        else:
            removal_end = sec_end
            
        removed_len = removal_end - sec_start
        updated = c[:sec_start] + c[removal_end:]
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(updated)
        print(f"Updated {f}: removed {removed_len} chars of overlapping breadcrumb section")
    else:
        print(f"{f}: no inner breadcrumbs found")

# 2. Update philosophy pages: change <nav id="breadcrumbs"> to <div id="breadcrumbs" class="breadcrumbs-wrap">
philo_files = [
    'bhagavad-gita.html',
    'chaitanya-mahaprabhu.html',
    'krishna-consciousness.html',
    'krishna.html',
    'srila-prabhupada.html',
    'yugadharma.html'
]

for f in philo_files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    
    if '<nav id="breadcrumbs">' in c:
        updated = c.replace('<nav id="breadcrumbs">', '<div id="breadcrumbs" class="breadcrumbs-wrap">')
        # Replace the corresponding </nav> within the banner
        # find the breadcrumbs banner block
        banner_match = re.search(r'(class="[^"]*breadcrumb-banner[^"]*"[\s\S]*?)(</nav>)', updated)
        if banner_match:
            start_pos = banner_match.start(2)
            end_pos = banner_match.end(2)
            updated = updated[:start_pos] + '</div>' + updated[end_pos:]
        
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(updated)
        print(f"Updated {f}: converted secondary <nav id=\"breadcrumbs\"> to <div>")

# 3. Add global overlap prevention CSS in css/style.css
css_overlap_prevention = """
/* ==========================================================================
   Global Section Overlap Prevention & Clean Nav Protection
   ========================================================================== */
.elementor-section.elementor-top-section,
.elementor-top-section,
.elementor-section {
  margin-top: 0 !important;
}

.elementor-widget-breadcrumbs,
.elementor #breadcrumbs,
.elementor-widget-breadcrumbs .elementor-widget-container {
  display: none !important;
}
"""

with open('css/style.css', 'r', encoding='utf-8') as fp:
    css_content = fp.read()

if 'Global Section Overlap Prevention' not in css_content:
    with open('css/style.css', 'a', encoding='utf-8') as fp:
        fp.write(css_overlap_prevention)
    print("Appended Global Section Overlap Prevention to css/style.css")
else:
    print("Overlap prevention CSS already present in css/style.css")

print("\nAll files processed successfully!")
