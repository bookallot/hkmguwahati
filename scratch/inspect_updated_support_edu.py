with open('support-education.html', encoding='utf-8') as f:
    text = f.read()

idx1 = text.find('class="page-breadcrumb-banner')
idx2 = text.find('</main>')
print(text[idx1:idx1+1200])
