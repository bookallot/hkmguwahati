import re

with open('scratch/prabhupada_main.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's clean out scripts and styles to inspect section by section
sections = re.findall(r'<section\b[^>]*>(.*?)</section>', html, re.DOTALL)

with open('scratch/prabhupada_sections_detail.txt', 'w', encoding='utf-8') as out:
    for i in range(min(8, len(sections))):
        out.write(f"\n==================== SECTION {i+1} ====================\n")
        s = sections[i]
        # remove styles
        s_clean = re.sub(r'<style\b[^>]*>.*?</style>', '', s, flags=re.DOTALL)
        out.write(s_clean.strip() + "\n")

print("Saved scratch/prabhupada_sections_detail.txt")
