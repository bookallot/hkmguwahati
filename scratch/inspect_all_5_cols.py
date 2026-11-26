import re

seva_info = [
    ('annadanam-seva.html', 'd9a4782', 'Annadanam Seva Offering', 'annadanam'),
    ('brick-seva.html', '332c984', 'Brick Seva Offering', 'brick'),
    ('hospital-feeding-seva.html', '5b46416', 'Hospital Feeding Seva Offering', 'hospital'),
    ('narasimha-havan-seva.html', 'adb844e', 'Sri Narasimha Havan Seva Offering', 'havan'),
    ('support-construction.html', 'adb844e', 'Support Construction Offering', 'construction'),
]

for filename, col_id, title, s_id in seva_info:
    with open(filename, 'r', encoding='utf-8') as f:
        c = f.read()
    col_str = f'elementor-element-{col_id}'
    pos = c.find(col_str)
    print(f"=== {filename} ({col_str}) pos={pos} ===")
    if pos != -1:
        # print first 300 chars of column wrap
        wrap_pos = c.find('elementor-widget-wrap', pos)
        end_col = c.find('</section>', wrap_pos)
        print("Length inside column:", end_col - wrap_pos)
        print(c[wrap_pos:wrap_pos+300])
