with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

footer_part = "".join(lines[728:])
print("Footer part length:", len(footer_part))
print("Last 20 lines:")
for l in lines[-20:]:
    print(l, end='')
