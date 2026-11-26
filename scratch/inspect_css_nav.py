with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Let's search for topbar and nav menu styles
for selector in ['.topbar-two-tone', '.hkm-nav-menu', '.dropdown-menu', '.dropdown-submenu', 'hover']:
    pos = 0
    print(f"\n--- Matches for {selector} ---")
    matches = 0
    while True:
        idx = css.find(selector, pos)
        if idx == -1 or matches > 5:
            break
        # Print surrounding 150 chars
        snippet = css[max(0, idx-20):min(len(css), idx+180)].replace('\n', ' ')
        print(f"  [{idx}]: {snippet[:140]}")
        pos = idx + len(selector)
        matches += 1
