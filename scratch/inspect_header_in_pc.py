with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

import re
pos = text.find('MASTER_HEADER =')
print("Top bar in MASTER_HEADER:")
print(text[pos:pos+1500])

header_btn = re.findall(r'<a[^>]*class=["\'][^"\']*hkm-donate-orange-btn[^"\']*["\'][^>]*>[\s\S]*?</a>', text)
print("Header button in MASTER_HEADER:", header_btn)
