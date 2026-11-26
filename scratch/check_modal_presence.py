import glob

files = glob.glob('*.html')
missing_modal = []
for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        if 'id="liveDonationModal"' not in file.read():
            missing_modal.append(f)

print(f"{len(missing_modal)} files missing liveDonationModal:")
for m in missing_modal:
    print(" ", m)
