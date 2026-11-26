import glob, re

target_gallery_old = r'''              <!-- GALLERY DROPDOWN -->
              <li class="dropdown">
                <a href="#gallery-section" class="dropdown-toggle" id="galleryDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">GALLERY \+</a>
                <ul class="dropdown-menu" aria-labelledby="galleryDrop">
                  <li class="dropdown-header text-muted fw-bold">EVENT GALLERY</li>
                  <li><a class="dropdown-item" href="#gallery-section">Culture Camp 2026</a></li>
                  <li><a class="dropdown-item" href="#gallery-section">PFC Kiosk Inauguration at BBCI</a></li>
                  <li><a class="dropdown-item" href="#gallery-section">SBI Guwahati Donates School Bus</a></li>
                  <li><a class="dropdown-item" href="#gallery-section">Food Distribution Kiosk at AIIMS</a></li>
                  <li><hr class="dropdown-divider"></li>
                  <li class="dropdown-header text-muted fw-bold">FESTIVALS GALLERY</li>
                  <li><a class="dropdown-item" href="deepotsava.html">Deepotsava</a></li>
                  <li><a class="dropdown-item" href="gita-daan.html">Gita Jayanti</a></li>
                  <li><a class="dropdown-item" href="#festivals-section">Sri Krishna Janmashtami 2026</a></li>
                  <li><a class="dropdown-item" href="#festivals-section">Sri Radhashtami 2026</a></li>
                  <li><a class="dropdown-item" href="#festivals-section">Govardhana Puja 2026</a></li>
                  <li><hr class="dropdown-divider"></li>
                  <li><a class="dropdown-item" href="#video-gallery-section">DIGNITARIES VISIT</a></li>
                  <li><a class="dropdown-item" href="video.html">VIDEO GALLERY</a></li>
                </ul>
              </li>'''

replacement_gallery = '''              <!-- GALLERY DROPDOWN (Aligned as per 1st Reference) -->
              <li class="dropdown">
                <a href="#gallery-section" class="dropdown-toggle" id="galleryDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">GALLERY +</a>
                <ul class="dropdown-menu" aria-labelledby="galleryDrop">
                  <li class="dropdown-submenu">
                    <a class="dropdown-item d-flex justify-content-between align-items-center" href="#gallery-section">
                      <span>EVENT GALLERY</span>
                      <span class="dropdown-plus">+</span>
                    </a>
                    <ul class="dropdown-menu sub-menu">
                      <li><a class="dropdown-item" href="#gallery-section">Culture Camp 2026</a></li>
                      <li><a class="dropdown-item" href="#gallery-section">PFC Kiosk Inauguration at BBCI</a></li>
                      <li><a class="dropdown-item" href="#gallery-section">SBI Guwahati Donates School Bus</a></li>
                      <li><a class="dropdown-item" href="#gallery-section">Food Distribution Kiosk at AIIMS</a></li>
                    </ul>
                  </li>
                  <li class="dropdown-submenu">
                    <a class="dropdown-item d-flex justify-content-between align-items-center" href="#festivals-section">
                      <span>FESTIVALS GALLERY</span>
                      <span class="dropdown-plus">+</span>
                    </a>
                    <ul class="dropdown-menu sub-menu">
                      <li><a class="dropdown-item" href="deepotsava.html">Deepotsava</a></li>
                      <li><a class="dropdown-item" href="gita-daan.html">Gita Jayanti</a></li>
                      <li><a class="dropdown-item" href="#festivals-section">Sri Krishna Janmashtami 2026</a></li>
                      <li><a class="dropdown-item" href="#festivals-section">Sri Radhashtami 2026</a></li>
                      <li><a class="dropdown-item" href="#festivals-section">Govardhana Puja 2026</a></li>
                    </ul>
                  </li>
                  <li><a class="dropdown-item" href="#video-gallery-section">DIGNITARIES VISIT</a></li>
                  <li><a class="dropdown-item" href="video.html">VIDEO GALLERY</a></li>
                </ul>
              </li>'''

replacement_philosophy = '''                  <li class="dropdown-submenu">
                    <a class="dropdown-item d-flex justify-content-between align-items-center fw-bold text-primary" href="about-us.html">
                      <span>PHILOSOPHY</span>
                      <span class="dropdown-plus">&raquo;</span>
                    </a>
                    <ul class="dropdown-menu sub-menu">
                      <li><a class="dropdown-item" href="krishna.html">KRISHNA</a></li>
                      <li><a class="dropdown-item" href="yugadharma.html">YUGADHARMA</a></li>
                      <li><a class="dropdown-item" href="bhagavad-gita.html">BHAGAVAD GITA</a></li>
                      <li><a class="dropdown-item" href="chaitanya-mahaprabhu.html">CHAITANYA MAHAPRABHU</a></li>
                      <li><a class="dropdown-item" href="krishna-consciousness.html">KRISHNA CONSCIOUSNESS</a></li>
                    </ul>
                  </li>'''

philosophy_old_pattern = r'''<li class="dropdown-submenu">\s*<a class="dropdown-item fw-bold text-primary" href="about-us\.html#about-philosophy">PHILOSOPHY\s*&raquo;</a>\s*<ul class="dropdown-menu sub-menu">.*?</ul>\s*</li>'''

files = glob.glob("*.html")
updated_files = []

for fpath in files:
    with open(fpath, "r", encoding="utf-8") as f:
        content = f.read()
    
    modified = False
    
    # Replace Gallery
    if re.search(target_gallery_old, content):
        content = re.sub(target_gallery_old, replacement_gallery, content)
        modified = True
        
    # Replace Philosophy Submenu
    if re.search(philosophy_old_pattern, content, re.DOTALL):
        content = re.sub(philosophy_old_pattern, replacement_philosophy, content, flags=re.DOTALL)
        modified = True
        
    if modified:
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(content)
        updated_files.append(fpath)

print(f"Updated navigation in {len(updated_files)} files:")
for uf in updated_files:
    print(" -", uf)
