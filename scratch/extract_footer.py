with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

sub_idx = text.find('class="subscribe__area"')
if sub_idx != -1:
    # go back to preceding comment or section
    start_idx = text.rfind('<!--', 0, sub_idx)
    footer_part = text[start_idx:]
    print("Found footer part, length:", len(footer_part))
    with open('scratch/extracted_footer.html', 'w', encoding='utf-8') as f:
        f.write(footer_part)
