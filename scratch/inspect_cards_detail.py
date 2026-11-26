with open('support-education.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('720x480-GS-meals')
print(text[idx-200:idx+1500])
