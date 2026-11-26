import glob, re

print("Searching for negative top margins in all CSS files:")
for f in glob.glob('css/*.css') + glob.glob('elementor/css/*.css'):
    content = open(f, encoding='utf-8', errors='ignore').read()
    # Find margin-top: -...
    matches = re.findall(r'([^{}]*)\{[^}]*margin-top:\s*-\s*(\d+)px[^}]*\}', content)
    # Filter for significant negative margins (> 30px)
    big_neg = [(sel.strip()[-60:], val) for sel, val in matches if int(val) >= 40]
    if big_neg:
        print(f"File {f}: {len(big_neg)} large negative margins")
        for sel, val in big_neg[:3]:
            print(f"   -{val}px: {sel}")
