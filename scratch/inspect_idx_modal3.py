with open('index.html', 'r', encoding='utf-8') as f:
    idx = f.read()

pos = idx.find('<div class="modal fade" id="liveDonationModal"')
end_pos = idx.find('<!-- Footer -->', pos)
if end_pos == -1:
    end_pos = pos + 2500
print(idx[pos:end_pos])
