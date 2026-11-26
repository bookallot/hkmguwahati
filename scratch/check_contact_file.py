with open('contact.html', 'r', encoding='utf-8') as f:
    c = f.read()
print("contact.html length:", len(c))
print(c[:300])
