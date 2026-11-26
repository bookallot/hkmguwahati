import re

for fp in ['donate.html', 'sevas.html']:
    with open(fp, 'r', encoding='utf-8') as f:
        c = f.read()

    # Find buttons with class hkm-donate-card-btn
    c = c.replace(
        'class="btn w-100 fw-bold py-2 hkm-donate-card-btn"',
        'class="btn w-100 fw-bold py-2 hkm-donate-card-btn" data-bs-toggle="modal" data-bs-target="#liveDonationModal"'
    )

    with open(fp, 'w', encoding='utf-8') as f:
        f.write(c)
    print(f"Added modal data-bs attributes to {fp}")
