import re

with open('scratch/live_about_us.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's inspect ekit-card or whatever widget was used for the initiatives
cards = re.findall(r'<div[^>]*class=[\'"][^\'"]*ekit[^\'"]*[\'"][^>]*>.*?(?=<div[^>]*class=[\'"][^\'"]*ekit[^\'"]*[\'"]|\Z)', html, re.DOTALL)
print("Ekit blocks found:", len(cards))

# Let's search for "Learn more" in the live html and print surrounding 500 chars
for m in re.finditer(r'Learn more', html, re.IGNORECASE):
    start = max(0, m.start() - 300)
    end = min(len(html), m.end() + 200)
    print("--- LEARN MORE CONTEXT ---")
    print(html[start:end])
