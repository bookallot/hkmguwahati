from bs4 import BeautifulSoup

with open('scratch/raw_pages/pure-for-cure.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

# Check layout containers
print("Checking service single or page layout:")
for div in soup.find_all('div', class_=lambda c: c and ('service' in c or 'sidebar' in c or 'solution' in c)):
    if 'container' in div.get('class', []):
        print("Container:", div.get('class'))
    if 'row' in div.get('class', []):
        print("Row:", div.get('class'))

# Check sidebar
sidebar = soup.find(class_='all__sidebar')
if sidebar:
    print("Found all__sidebar!")
    for item in sidebar.find_all(class_='all__sidebar-item'):
        h = item.find(['h2', 'h3', 'h4'])
        print("  Sidebar item:", h.text.strip() if h else 'No header')
else:
    print("No all__sidebar in pure-for-cure")
