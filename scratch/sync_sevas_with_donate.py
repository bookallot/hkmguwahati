with open('donate.html', 'r', encoding='utf-8') as f:
    donate_content = f.read()

with open('sevas.html', 'w', encoding='utf-8') as f:
    f.write(donate_content)

print("Synchronized sevas.html with donate.html!")
