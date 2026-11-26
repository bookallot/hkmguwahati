with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="liveDonationModal"')
if idx != -1:
    print(text[idx-50:idx+800])
else:
    print("Not found by exact id")
