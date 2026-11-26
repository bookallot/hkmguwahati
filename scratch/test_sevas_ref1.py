import re

with open('support-education.html', 'r', encoding='utf-8') as f:
    c = f.read()

# 1. Replace breadcrumb banner
old_bread_pattern = re.compile(r'<!-- Breadcrumb Banner -->[\s\S]*?<!-- Page Header Title Section.*?-->[\s\S]*?</div>\s*</div>', re.DOTALL)

m = old_bread_pattern.search(c)
if m:
    print("Found old breadcrumb and duplicate header:")
    print(m.group(0)[:200])
    print("...")
    print(m.group(0)[-200:])
else:
    print("Pattern did not match directly, let us inspect boundaries.")
    idx1 = c.find('class="page-breadcrumb-banner"')
    idx2 = c.find('<main')
    print("Between page-breadcrumb-banner and main:")
    print(c[idx1:idx2])
