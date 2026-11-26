import glob, re

files = glob.glob('*.html')
missing_files = set()

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        c = file.read()
    srcs = re.findall(r'<script[^>]*src=[\x22\x27]([^\x22\x27]+)[\x22\x27]', c)
    for s in srcs:
        if not s.startswith(('http://', 'https://', '//')):
            import os
            # clean query param
            clean_s = s.split('?')[0]
            if not os.path.exists(clean_s):
                missing_files.add((f, clean_s))

print(f'Total missing script references: {len(missing_files)}')
for page, m in sorted(missing_files):
    print(f'  {page} -> {m}')
