with open('js/custom.js', 'r', encoding='utf-8') as f:
    cjs = f.read()
print("Length of custom.js:", len(cjs))
print("Last 500 chars of custom.js:\n", cjs[-500:])
