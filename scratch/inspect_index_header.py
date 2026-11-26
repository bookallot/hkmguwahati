with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

header_start = content.find('<header')
header_end = content.find('</header>') + len('</header>')

print("HEADER IN INDEX.HTML:")
print(content[header_start:header_end])
