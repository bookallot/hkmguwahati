with open('elementor/css/post-12103.css', 'r', encoding='utf-8') as f:
    text = f.read()

for term in ['2b5ae54', '2c78d8a', '9ab1dc5', 'site-main', 'team__area-title', 'subtitle-two']:
    pos = 0
    while True:
        pos = text.find(term, pos)
        if pos == -1:
            break
        print(f'post-12103.css {term}:')
        print(text[max(0, pos-40):min(len(text), pos+160)])
        pos += len(term)
