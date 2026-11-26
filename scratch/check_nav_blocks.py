import glob, re

# Look for gallery dropdown in all files
files = glob.glob("*.html")
for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        c = f.read()
    g_match = re.search(r'<!-- GALLERY DROPDOWN.*?-->.*?</li>', c, re.DOTALL)
    if g_match:
        print(f"File {fpath} has standard gallery dropdown")
    else:
        # Check if it has id="galleryDrop"
        if 'id="galleryDrop"' in c:
            print(f"File {fpath} has id=galleryDrop")
