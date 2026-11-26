with open('annadanam-seva.html', encoding='utf-8') as f:
    text = f.read()

idx = text.find('Only One Donation')
if idx != -1:
    print("Found 'Only One Donation' in annadanam-seva.html at", idx)
else:
    print("'Only One Donation' not literally in annadanam-seva.html. Let us inspect the section containing 80G text.")
    idx_80g = text.find('Terms &amp; Conditions Apply')
    sec_start = text.rfind('<section', 0, idx_80g)
    print("Section containing 80G start:", sec_start)
    print(text[sec_start:sec_start+1500])
