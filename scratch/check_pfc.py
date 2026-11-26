import re

with open('scratch/live_about_us.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's inspect the entire Pure for Cure widget
m = re.search(r'(<div[^>]*class="elementskit-info-box-wraper.*?</section>)', html, re.DOTALL)
if m:
    print("Found elementskit-info-box-wraper:")
    print(m.group(0)[:1500])
else:
    # Let's search by "Pure for Cure"
    pfc = html.find('Pure for Cure')
    if pfc != -1:
        print("Pure for cure block:")
        print(html[pfc-300:pfc+600])
