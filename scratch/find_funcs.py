with open('scratch/update_custom_js_v4.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
funcs = re.findall(r'function\s+([a-zA-Z0-9_]+)\s*\(', text)
print("Functions in update_custom_js_v4.py:", funcs)
