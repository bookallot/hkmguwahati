with open('css/style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

print("style.css length:", len(css_content))
for term in ['hkm-main-header', 'topbar-two-tone', 'hkm-nav-menu', 'footer__two', 'dropdown-submenu', 'dropdown-menu']:
    print(f"'{term}' in style.css: {term in css_content}")
