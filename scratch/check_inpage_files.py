import glob

files = glob.glob('*.html')
inpage_files = []
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        if 'hkm-inpage-donation-box' in file.read():
            inpage_files.append(f)

print('Files with inpage donation box:', len(inpage_files), inpage_files)
