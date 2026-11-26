import os
import re

post_ids = [
    '6531', '6527', '15793', '117', '12103', '7485', '3815', '14108',
    '10695', '3814', '8341', '3816', '12841', '10504', '15479', '11905',
    '15828', '3817', '13312', '7821', '3813', '16556', '13340', '16561',
    '16442', '12847', '16613', '12438', '11979', '12243', '12940', '3768'
]

elementor_css_dir = os.path.join('elementor', 'css')
missing = []
for pid in post_ids:
    css_file = f"post-{pid}.css"
    if not os.path.exists(os.path.join(elementor_css_dir, css_file)):
        missing.append(css_file)

print("Missing post css files:", missing)
