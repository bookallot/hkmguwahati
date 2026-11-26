with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re

# find hero slider section
hero_idx = text.find('banner__area')
if hero_idx == -1:
    hero_idx = text.find('slider')
print("Hero slider around hero_idx:")
print(text[hero_idx:hero_idx+2000])
