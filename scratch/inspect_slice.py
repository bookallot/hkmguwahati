with open('brick-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

pos = c.find('elementor-element-332c984')
wrap_pos = c.find('elementor-widget-wrap elementor-element-populated">', pos)
end_col = c.find('</section>', wrap_pos)
print("Brick column slice:")
print(repr(c[wrap_pos:end_col]))
