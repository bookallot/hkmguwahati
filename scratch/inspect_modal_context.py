with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('liveDonationModal')
print("BEFORE:")
print(text[idx-100:idx])
print("AFTER:")
# find </div></div></div></div>
idx2 = text.find('liveDonationModal')
sub = text[idx2:]
# find where modal ends
end_idx = sub.find('<!--')
if end_idx == -1: end_idx = sub.find('</body>')
print(sub[end_idx-100:end_idx+150])
