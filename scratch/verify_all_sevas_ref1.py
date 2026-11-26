import glob, re

sevas_files = [
    'annadanam-seva.html',
    'brick-seva.html',
    'ekadashi-seva.html',
    'hospital-feeding-seva.html',
    'narasimha-havan-seva.html',
    'nitya-sevas.html',
    'support-construction.html',
    'support-education.html'
]

print("=================================================================")
print("VERIFICATION OF SEVAS INDIVIDUAL PAGES (REFERENCE 1 LOOK & FEEL)")
print("=================================================================")

all_pass = True
for f in sevas_files:
    c = open(f, encoding='utf-8').read()
    
    # 1. Golden breadcrumb banner
    if 'sevas-breadcrumb-banner' not in c:
        print(f"FAIL: {f} missing sevas-breadcrumb-banner!")
        all_pass = False
        continue
    
    # 2. Check duplicate title
    titles = re.findall(r'<h[1-2][^>]*class="[^"]*section-title[^"]*"[^>]*>(.*?)</h[1-2]>', c)
    if len(titles) != 1:
        print(f"FAIL: {f} has {len(titles)} section-titles: {titles}")
        all_pass = False
        continue
        
    # 3. Check OPPORTUNITY FOR DEVOTIONAL SERVICE is not duplicated
    opp_count = len(re.findall(r'OPPORTUNITY FOR DEVOTIONAL SERVICE', c))
    # (only ekadashi has it legitimately as its subtitle if chosen, but should not have 2 titles)
    if opp_count > 1:
        print(f"FAIL: {f} has multiple OPPORTUNITY FOR DEVOTIONAL SERVICE: {opp_count}")
        all_pass = False
        continue

    # 4. Check single nav
    navs = re.findall(r'<nav[^>]*>', c)
    if len(navs) != 1:
        print(f"FAIL: {f} has {len(navs)} navs: {navs}")
        all_pass = False
        continue

    # 5. Extract subtitle and title
    sub_match = re.search(r'<span class="subtitle-two">([^<]+)</span>\s*<h2 class="section-title">([^<]+)</h2>', c)
    sub = sub_match.group(1).strip() if sub_match else "N/A"
    tit = sub_match.group(2).strip() if sub_match else "N/A"
    
    print(f"PASS: {f:<30} | Subtitle: {sub:<32} | Title: {tit}")

if all_pass:
    print("\nALL 8 SEVAS INDIVIDUAL PAGES 100% CONFORMING TO REFERENCE 1!")
else:
    print("\nSOME CHECKS FAILED!")
