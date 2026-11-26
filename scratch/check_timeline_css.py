with open('css/style.css', encoding='utf-8') as f:
    text = f.read()

print("donors-timeline in style.css:", 'donors-timeline' in text)
print("subscribe__area in style.css:", 'subscribe__area' in text)
