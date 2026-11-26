with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

# Check hero / slider / banner area in index.html
banner = soup.find(class_=lambda c: c and any(k in c for k in ['banner', 'slider', 'hero']) if isinstance(c, str) else False)
if banner:
    print("Found banner/slider container:")
    print(banner.prettify()[:1500])
    print("\nAll links inside banner:")
    for a in banner.find_all('a'):
        print(f"  {a.text.strip()} -> href={a.get('href')}")
else:
    print("No banner container found in index.html")
