import glob

files = glob.glob('*.html')
added_count = 0

for fp in files:
    with open(fp, 'r', encoding='utf-8') as f:
        c = f.read()

    if 'custom.js' not in c:
        # Insert before </body>
        if '</body>' in c:
            c = c.replace('</body>', '  <script src="js/custom.js"></script>\n</body>')
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(c)
            added_count += 1

print(f"Added custom.js to {added_count} files!")
