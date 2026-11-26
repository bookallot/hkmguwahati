import os, re
for f in os.listdir('.'):
    if f.endswith('.html'):
        with open(f, 'r', encoding='utf-8') as fl:
            content = fl.read()
            a1 = len(re.findall(r'href=[\'"]about\.html', content))
            a2 = len(re.findall(r'href=[\'"]about-us\.html', content))
            if a1 > 0 or a2 > 0:
                print(f"{f}: about.html={a1}, about-us.html={a2}")
