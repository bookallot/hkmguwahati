from bs4 import BeautifulSoup

with open('scratch/raw_pages/pure-for-cure.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

sidebar = soup.find(class_='all__sidebar')
parent = sidebar.parent
print("Sidebar parent:", parent.name, parent.get('class'))
row = parent.parent
print("Row:", row.name, row.get('class'))
for col in row.children:
    if col.name:
        print("  Col child:", col.name, col.get('class'))
