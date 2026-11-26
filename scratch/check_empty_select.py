import glob
import re

missing_options = []
for f in sorted(glob.glob("*.html")):
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    if 'id="hkmModalSeva"' in c:
        m = re.search(r'<select[^>]*id="hkmModalSeva"[^>]*>(.*?)</select>', c, re.DOTALL)
        if m:
            opts = re.findall(r'<option[^>]*>', m.group(1))
            if len(opts) == 0:
                missing_options.append(f)

print(f"Files with empty hkmModalSeva: {len(missing_options)}")
if missing_options:
    print("Missing in:", missing_options)
else:
    print("ALL modal selects contain populated default options in static HTML!")
