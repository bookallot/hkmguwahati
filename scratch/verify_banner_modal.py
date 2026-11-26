with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    content = f.read()

assert 'prabhupadaVideoModal' in content, 'Modal ID missing'
assert 'prabhupadaVideoIframe' in content, 'Iframe ID missing'
assert 'EtWO3eghiOM' in content, 'Video ID missing'
assert 'aspect-ratio: 1440 / 736' in content, 'Aspect ratio missing'
assert 'min-height: 560px' in content, 'Min height missing'
assert 'data-bs-target="#prabhupadaVideoModal"' in content, 'Modal trigger missing'
print('All banner & modal assertions passed successfully in srila-prabhupada.html!')
