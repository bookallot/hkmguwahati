with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('<div id="hkmLiveCarousel"')
print(text[idx+1400:idx+2300])
