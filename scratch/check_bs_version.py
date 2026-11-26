import os

for js_name in ['js/bootstrap.min.js', 'js/bootstrap.bundle.min.js']:
    if os.path.exists(js_name):
        with open(js_name, 'r', encoding='utf-8') as f:
            first_500 = f.read(500)
            print(f"=== {js_name} ===")
            print(first_500[:300])
