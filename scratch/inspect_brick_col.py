with open('brick-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('Only one donation form per page allowed')
# find parent column
col_start = c.rfind('<div class="elementor-column', 0, pos)
col_end = c.find('</section>', pos)
print("=== Column in brick-seva.html ===")
print(c[col_start:pos+500])
