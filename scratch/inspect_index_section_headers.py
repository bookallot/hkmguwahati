c = open('index.html', encoding='utf-8').read()
import re

# Find all section headers in index.html
headers = re.findall(r'(<(?:div|header)[^>]*class="[^"]*(?:section-title|section-header|title|team__area-title|area-title)[^"]*"[^>]*>[\s\S]*?</(?:div|header)>)', c)
print(f"Found {len(headers)} header blocks in index.html:")
for h in headers:
    print("---")
    print(h)
