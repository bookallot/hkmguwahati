import glob, re

all_html = sorted(glob.glob('*.html'))

files_with_inner_breadcrumb_section = []
for f in all_html:
    c = open(f, encoding='utf-8', errors='ignore').read()
    
    # Check if there is an elementor section with breadcrumbs inside <main>
    main_match = re.search(r'<main[^>]*>([\s\S]*?)</main>', c)
    if main_match:
        main_content = main_match.group(1)
        if 'elementor-widget-breadcrumbs' in main_content or 'id="breadcrumbs"' in main_content:
            files_with_inner_breadcrumb_section.append(f)

print(f"Files with inner breadcrumbs inside <main>: {len(files_with_inner_breadcrumb_section)}")
for f in files_with_inner_breadcrumb_section:
    print(" -", f)
