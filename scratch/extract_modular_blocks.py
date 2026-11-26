with open('srila-prabhupada.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's find topbar
topbar_start = html.find('<!-- Top Bar (Modern Two-Tone Design) -->')
if topbar_start == -1:
    topbar_start = html.find('<div class="topbar-two-tone">')

header_end = html.find('</header>') + len('</header>')
header_block = html[topbar_start:header_end]
print("HEADER BLOCK LENGTH:", len(header_block))

# Let's find breadcrumb banner
banner_start = html.find('<!-- Breadcrumbs Banner -->')
if banner_start == -1:
    banner_start = html.find('<div class="philosophy-breadcrumb-banner">')
banner_end = html.find('</div>', banner_start) + 6
banner_block = html[banner_start:banner_end]
print("BANNER BLOCK LENGTH:", len(banner_block))

# Let's find footer
footer_start = html.find('<!-- Footer Two Area Start -->')
if footer_start == -1:
    footer_start = html.find('<footer class="footer__two"')
footer_end = html.find('</html>')
footer_block = html[footer_start:footer_end]
print("FOOTER BLOCK LENGTH:", len(footer_block))
