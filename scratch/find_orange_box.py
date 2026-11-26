import os
import re

for root, dirs, files in os.walk('.'):
    for f in files:
        if f.endswith(('.css', '.js', '.html')):
            path = os.path.join(root, f)
            try:
                with open(path, 'r', encoding='utf-8', errors='ignore') as fp:
                    content = fp.read()
                if 'Only One Donation Form' in content:
                    print("Found 'Only One Donation Form' in:", path)
                if 'Only One Donation' in content:
                    print("Found 'Only One Donation' in:", path)
            except Exception as e:
                pass
