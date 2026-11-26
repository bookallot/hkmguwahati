import glob
import re

print("================ FINAL VERIFICATION ================")

# 1. Phone numbers check
phone_94350_found = []
phone_302_found = []
new_phone_1_count = 0
new_phone_2_count = 0

for f in glob.glob("*.html") + glob.glob("js/*.js"):
    with open(f, "r", encoding="utf-8", errors="ignore") as fp:
        c = fp.read()
    if "94350" in c:
        phone_94350_found.append(f)
    if "9678007302" in c:
        phone_302_found.append(f)
    if "7099039770" in c:
        new_phone_1_count += 1
    if "9678007305" in c:
        new_phone_2_count += 1

print(f"Old phone 94350 in files: {len(phone_94350_found)} (Expected: 0)")
print(f"Old phone 9678007302 in files: {len(phone_302_found)} (Expected: 0)")
print(f"New phone +91 7099039770 present in {new_phone_1_count} files")
print(f"New phone +91 9678007305 present in {new_phone_2_count} files")

# 2. Social Media URLs
social_urls = set()
for f in glob.glob("*.html"):
    with open(f, "r", encoding="utf-8", errors="ignore") as fp:
        c = fp.read()
    for m in re.finditer(r'href=["\']([^"\']*(?:facebook|instagram|youtube|twitter|x\.com)[^"\']*)["\']', c, re.I):
        social_urls.add(m.group(1))

print("\nSocial Media URLs:")
for u in sorted(social_urls):
    print("  ", u)

# 3. Razorpay Key check
with open("js/custom.js", "r", encoding="utf-8") as fp:
    cjs = fp.read()

rzp_match = "rzp_live_ysKJLc5VAgvM7W" in cjs
print(f"\nRazorpay live key 'rzp_live_ysKJLc5VAgvM7W' in custom.js: {rzp_match}")

# 4. Check liveDonationModal empty select check
empty_selects = []
for f in glob.glob("*.html"):
    with open(f, "r", encoding="utf-8") as fp:
        c = fp.read()
    if 'id="hkmModalSeva"' in c:
        m = re.search(r'<select[^>]*id="hkmModalSeva"[^>]*>(.*?)</select>', c, re.DOTALL)
        if m:
            opts = re.findall(r'<option[^>]*>', m.group(1))
            if len(opts) == 0:
                empty_selects.append(f)

print(f"Empty static modal selects: {len(empty_selects)} (Expected: 0)")

print("\n================ VERIFICATION COMPLETED ================")
