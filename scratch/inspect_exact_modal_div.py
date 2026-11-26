with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('<div class="modal fade" id="liveDonationModal"')
print("BEFORE MODAL DIV:")
print(text[idx-100:idx])
print("MODAL DIV START:")
print(text[idx:idx+300])

# find the matching closing div for this modal
# The modal has class="modal fade" id="liveDonationModal"
# It ends with </div></div></div></div>
end_idx = text.find('<!-- Master Scroll Up -->', idx)
if end_idx == -1: end_idx = text.find('<!-- Scripts -->', idx)
if end_idx == -1: end_idx = text.find('</body>', idx)

print("AFTER MODAL DIV:")
print(text[end_idx-150:end_idx+50])
