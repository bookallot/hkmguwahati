import re

with open('scratch/live_about_us.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's extract section contents
print("=== Sections in live page ===")
sections = re.findall(r'<section\b[^>]*>(.*?)</section>', html, re.DOTALL | re.IGNORECASE)
print(f"Total sections: {len(sections)}")

for idx, sec in enumerate(sections):
    clean = re.sub(r'<[^>]+>', ' ', sec)
    clean = ' '.join(clean.split())
    if len(clean) > 20:
        print(f"\n--- Section {idx+1} (length: {len(clean)}) ---")
        print(clean[:300])

# Also let's extract all image sources in the content
images = re.findall(r'<img\b[^>]*\bsrc=[\'"]([^\'"]+)[\'"]', html, re.IGNORECASE)
print(f"\nTotal images found: {len(images)}")
for img in set(images):
    if 'wp-content' in img:
        print("Image:", img)
