from bs4 import BeautifulSoup

with open('scratch/raw_pages/icvk.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')

widget = soup.find(id='csf_menu_list_widget-2')
if widget:
    print(widget.prettify())
else:
    for w in soup.find_all(class_='all__sidebar-item'):
        print(w.prettify()[:500])
