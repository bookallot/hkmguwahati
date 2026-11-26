import glob, re

files = glob.glob('*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    if 'slide-annadanam.png' in content:
        matches = re.findall(r'<a[^>]+>[^<]*<img[^>]+slide-annadanam\.png[^>]*>[^<]*</a>', content)
        print(f"{f}: {matches}")
