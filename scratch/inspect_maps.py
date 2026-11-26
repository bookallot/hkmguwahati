import os
import re

# Check index.html and contact-us.html for map sections
with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

m_map = re.search(r'(<!--.*?Visit Us.*?-->.*?)(?=<!--|$)', idx, re.DOTALL | re.I)
if not m_map:
    m_map = re.search(r'(<section[^>]*id=["\']visit-us-section["\'].*?</section>)', idx, re.DOTALL)
if m_map:
    print("Found visit-us section in index.html:\n", m_map.group(0)[:1200])

with open('contact-us.html', 'r', encoding='utf-8') as f:
    contact = f.read()

m_contact_map = re.search(r'(<iframe[^>]*google\.com/maps.*?</iframe>)', contact, re.DOTALL)
if m_contact_map:
    print("Found map in contact-us.html:\n", m_contact_map.group(0))
