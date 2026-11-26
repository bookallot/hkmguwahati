import glob, re

pages_with_inline_topbar = []
for f in sorted(glob.glob('*.html')):
    c = open(f, encoding='utf-8', errors='ignore').read()
    styles = re.findall(r'<style[^>]*>([\s\S]*?)</style>', c)
    for st in styles:
        if '.top__bar' in st or 'topbar' in st:
            pages_with_inline_topbar.append(f)
            break

print(f"Pages with inline topbar styles: {len(pages_with_inline_topbar)}")
for p in pages_with_inline_topbar:
    print(" -", p)
