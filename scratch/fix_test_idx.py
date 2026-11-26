with open('scratch/verify_all_updates.py', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace(
    "idx = t.find('liveDonationModal')",
    "idx = t.find('<div class=\"modal fade\" id=\"liveDonationModal\"')"
)

with open('scratch/verify_all_updates.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Fixed idx search in verify_all_updates.py!")
