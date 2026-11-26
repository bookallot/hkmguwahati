import glob

files = glob.glob('*.html')
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    if 'slide-deepotsava.png' in c:
        print(f"Found slide-deepotsava.png in {f}")
