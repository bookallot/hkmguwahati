import re

with open('scratch/user_srila_prabhupada_input.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's extract the main element or sections inside <main id="primary"
m = re.search(r'<main id="primary"[^>]*>(.*?)</main>', text, re.DOTALL)
if m:
    main_content = m.group(1)
    print("Found <main> content, length:", len(main_content))
    with open('scratch/prabhupada_main.html', 'w', encoding='utf-8') as out:
        out.write(main_content)
    
    # Let's list all sections inside <main>
    sections = re.findall(r'<section\b[^>]*>(.*?)</section>', main_content, re.DOTALL)
    print(f"Total sections inside <main>: {len(sections)}")
    for i, s in enumerate(sections):
        # find headings
        headings = re.findall(r'<(h[1-6]|span|strong|p)\b[^>]*>(.*?)</\1>', s, re.DOTALL)
        imgs = re.findall(r'<img\b[^>]*src=[\'"]([^\'"]+)[\'"]', s)
        links = re.findall(r'<a\b[^>]*href=[\'"]([^\'"]+)[\'"][^>]*>(.*?)</a>', s, re.DOTALL)
        bg = re.findall(r'style=[\'"][^\'"]*background-image:[^\'"]*url\([&quot;\'"]*([^\'")&]+)[&quot;\'"]*\)', s)
        
        print(f"\n--- SECTION {i+1} ---")
        if bg:
            print("  Background image:", bg)
        if imgs:
            print("  Images:", imgs)
        if headings:
            clean_heads = [re.sub(r'<[^>]+>', ' ', h[1]).strip() for h in headings if len(h[1].strip()) < 80]
            print("  Headings/Text preview:", clean_heads[:5])
        if links:
            print("  Links:", [(l[0], re.sub(r'<[^>]+>', '', l[1]).strip()) for l in links[:3]])
else:
    print("Could not find <main id='primary'>")
