import glob

files = glob.glob('*.html')
missing_custom = []

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        if 'custom.js' not in file.read():
            missing_custom.append(f)

print(f'{len(missing_custom)} files missing custom.js:')
for m in missing_custom:
    print(' ', m)
