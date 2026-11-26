import glob
import re

print("Checking liveDonationModal occurrences across all files:")
for f in sorted(glob.glob('*.html')):
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    cnt = c.count('id="liveDonationModal"')
    if cnt > 1:
        print(f"WARNING: {f} has {cnt} liveDonationModal IDs!")
    elif cnt == 0 and ('hkm-donate-card-btn' in c or 'btn-seva' in c):
        print(f"NOTE: {f} has card buttons but NO liveDonationModal defined!")

print("\nDone checking modal IDs.")
