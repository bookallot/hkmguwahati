with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    html = f.read()

assert 'strict-origin-when-cross-origin' in html, 'Referrer policy missing'
assert 'youtube-nocookie.com' in html, 'youtube-nocookie domain missing'
assert 'EtWO3eghiOM' in html, 'Video ID missing'
assert 'referrerpolicy="strict-origin-when-cross-origin"' in html, 'Iframe referrerpolicy missing'
print('Verified srila-prabhupada.html configuration!')
