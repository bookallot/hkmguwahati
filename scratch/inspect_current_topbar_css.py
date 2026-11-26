with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Let's find topbar section
start = css.find('/* ---------------- Topbar')
if start == -1:
    start = css.find('.topbar-two-tone')
end = css.find('/* ---------------- Main Header', start)

print("CURRENT TOPBAR CSS IN style.css:")
print(css[start:end])
