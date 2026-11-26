import glob, re

new_gallery_html = '''              <!-- GALLERY DROPDOWN (Exactly 4 Items - Distributed as per References) -->
              <li class="dropdown">
                <a href="#gallery-section" class="dropdown-toggle" id="galleryDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">GALLERY +</a>
                <ul class="dropdown-menu" aria-labelledby="galleryDrop">
                  <!-- 1. EVENT GALLERY (Opens 7 items flyout) -->
                  <li class="dropdown-submenu">
                    <a class="dropdown-item d-flex justify-content-between align-items-center" href="#gallery-section">
                      <span>EVENT GALLERY</span>
                      <span class="dropdown-plus"></span>
                    </a>
                    <ul class="dropdown-menu sub-menu">
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/culture-camp-2026/">CULTURE CAMP 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/pfc-kiosk-inauguration/">PFC KIOSK INAUGURATION AT BBCI</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/new-classroom-block-inauguration-at-great-india-talent-school/">New Classroom Block Inauguration At Great India Talent School</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/varshikotsav-2026/">VARSHIKOTSAV 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/spiritual-retreat/">SPIRITUAL RETREAT</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/sbi-guwahati-donates-school-bus/">SBI GUWAHATI DONATES SCHOOL BUS</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/inauguration-of-of-satvik-food-distribution-kiosk-at-aiims/">INAUGURATION OF SATVIK FOOD DISTRIBUTION KIOSK AT AIIMS</a></li>
                    </ul>
                  </li>

                  <!-- 2. FESTIVALS GALLERY (Opens 10 items flyout) -->
                  <li class="dropdown-submenu">
                    <a class="dropdown-item d-flex justify-content-between align-items-center" href="#festivals-section">
                      <span>FESTIVALS GALLERY</span>
                      <span class="dropdown-plus"></span>
                    </a>
                    <ul class="dropdown-menu sub-menu">
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/govardhana-puja-2026/">Govardhana Puja 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/vijaya-dashami-2026/">Vijaya Dashami 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/sri-radhashtami-2026/">Sri Radhashtami 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/sri-krishna-janmashtami-2026/">Sri Krishna Janmashtami 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/srila-prabhupada-appearance-day-2026/">Srila Prabhupada Appearance Day 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/sri-balram-purnima-2026/">SRI Balram Purnima 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/sri-jagganath-rath-yatra-2026/">SRI JAGANNATH RATH YATRA 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/narasimha-chaturdashi-2026/">NARASIMHA CHATURDASHI 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/sri-ram-navami-2026/">SRI RAM NAVAMI 2026</a></li>
                      <li><a class="dropdown-item" href="https://hkmguwahati.org/gaura-purnima-2026/">GAURA PURNIMA 2026</a></li>
                    </ul>
                  </li>

                  <!-- 3. DIGNITARIES VISIT -->
                  <li><a class="dropdown-item" href="https://hkmguwahati.org/dignitaries-visit/">DIGNITARIES VISIT</a></li>

                  <!-- 4. VIDEO GALLERY -->
                  <li><a class="dropdown-item" href="video.html">VIDEO GALLERY</a></li>
                </ul>
              </li>'''

gallery_pattern = r'''<!-- GALLERY DROPDOWN.*?-->\s*<li class="dropdown">\s*<a href="#gallery-section"[^>]*>GALLERY \+</a>\s*<ul class="dropdown-menu" aria-labelledby="galleryDrop">.*?</ul>\s*</li>'''

files = glob.glob("*.html")
updated = []

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        c = f.read()
    
    if re.search(gallery_pattern, c, re.DOTALL):
        new_c = re.sub(gallery_pattern, new_gallery_html, c, flags=re.DOTALL)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(new_c)
        updated.append(fpath)
    else:
        # Check if galleryDrop is present
        if 'id="galleryDrop"' in c:
            print(f"Warning: id=galleryDrop matched but pattern didn't in {fpath}")

print(f"Updated Gallery Dropdown in {len(updated)} files:")
for u in updated:
    print(" -", u)
