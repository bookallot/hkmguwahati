with open('index.html', encoding='utf-8') as f:
    text = f.read()

idx1 = text.find('<div class="subscribe__area">')
idx2 = text.find('</footer>') + len('</footer>')

print("Newsletter and footer in index.html (length = ", idx2 - idx1, "):")
print(text[idx1:idx2])
