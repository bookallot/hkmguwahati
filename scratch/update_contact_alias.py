import re

with open('contact.html', 'r', encoding='utf-8') as f:
    c = f.read()

c = re.sub(r'<a href="[^"]*" class="hkm-donate-orange-btn"[^>]*>[\s\S]*?</a>',
           '<a href="donate.html" class="hkm-donate-orange-btn">\n          DONATE NOW<br>SAVE TAX (80G)\n        </a>', c)
c = re.sub(r'<a href="[^"]*"(?: data-bs-toggle="modal"[^>]*)?>\s*<i class="fas fa-coins me-2"></i>Donate Online\s*</a>',
           '<a href="donate.html">\n              <i class="fas fa-coins me-2"></i>Donate Online\n            </a>', c)

with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated contact.html successfully.")
