import os, re

files = [f for f in os.listdir('.') if f.endswith('.html')]
target_classes = ['elementor-element-adb844e', 'elementor-element-6883aaa', 'elementor-element-395d4e6', 
                  'elementor-element-06f8a45', 'elementor-element-5b46416', 'elementor-element-d9a4782',
                  'elementor-element-d05094c', 'elementor-element-3265a13', 'elementor-element-0e289cd',
                  'elementor-element-a3832f1', 'elementor-element-332c984']

matching_files = {}
for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        c = fp.read()
    found = [cls for cls in target_classes if cls in c]
    if found:
        matching_files[f] = found

print("Matching files count:", len(matching_files))
for k, v in matching_files.items():
    print(f"{k}: {v}")
