with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'triggerRazorpayCheckout', text)]
print('Matches for triggerRazorpayCheckout:', matches)
for m in matches:
    print(text[m-20:m+80])
