with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Topbar and Header
header_part = text[text.find('<div class="topbar-two-tone">') : text.find('</header>') + len('</header>')]
print("Header part length:", len(header_part))

# Footer and bottom
footer_part = text[text.find('<!-- ========================================== -->\n<!-- SUBSCRIBE / NEWSLETTER AREA') :]
print("Footer part length:", len(footer_part))

with open('scratch/extracted_header.html', 'w', encoding='utf-8') as f:
    f.write(header_part)

with open('scratch/extracted_footer.html', 'w', encoding='utf-8') as f:
    f.write(footer_part)

print("Saved scratch/extracted_header.html and scratch/extracted_footer.html")
