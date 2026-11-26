c = open('deepotsava.html', encoding='utf-8').read()
import re
imgs = re.findall(r'<img[^>]+src=[\'"]([^\'"]+)[\'"]', c)
print('Total imgs in deepotsava.html:', len(imgs))
for img in imgs:
    if 'logo' not in img:
        print(img)
