with open("srila-prabhupada.html", "r", encoding="utf-8") as f:
    sp_html = f.read()

# Extract topbar + header
start_tag = '<div class="topbar-two-tone">'
end_tag = '</header>'

sp_start = sp_html.find(start_tag)
sp_end = sp_html.find(end_tag) + len(end_tag)

assert sp_start != -1 and sp_end != -1, "Could not extract header from srila-prabhupada.html"
perfect_header = sp_html[sp_start:sp_end]

pages = [
    "krishna.html",
    "yugadharma.html",
    "bhagavad-gita.html",
    "chaitanya-mahaprabhu.html",
    "krishna-consciousness.html"
]

for p in pages:
    with open(p, "r", encoding="utf-8") as f:
        p_html = f.read()
    
    p_start = p_html.find(start_tag)
    p_end = p_html.find(end_tag) + len(end_tag)
    
    if p_start != -1 and p_end != -1:
        updated_html = p_html[:p_start] + perfect_header + p_html[p_end:]
        with open(p, "w", encoding="utf-8") as f:
            f.write(updated_html)
        print(f"Successfully updated header in {p}!")
    else:
        print(f"Failed to find markers in {p}")

print("All 5 pages updated with exact reference header!")
