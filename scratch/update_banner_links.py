with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Update banner slide links
html = html.replace('href="sevas.html#construction"', 'href="support-construction.html"')
html = html.replace('href="sevas.html#brick"', 'href="brick-seva.html"')
html = html.replace('href="sevas.html#havan"', 'href="narasimha-havan-seva.html"')
html = html.replace('href="sevas.html#annadanam"', 'href="annadanam-seva.html"')
html = html.replace('href="sevas.html#hospital"', 'href="hospital-feeding-seva.html"')
html = html.replace('href="sevas.html#education"', 'href="support-education.html"')
html = html.replace('href="sevas.html#sringar"', 'href="nitya-sevas.html"')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Updated index.html banner links!")
