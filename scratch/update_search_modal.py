import glob, re

files = glob.glob('*.html')
updated_count = 0

old_form_pattern = re.compile(r'<form\s+onsubmit="event\.preventDefault\(\);\s*window\.location\.href=\x27sevas\.html\x27;">.*?</form>', re.DOTALL)

new_form_template = '''<form onsubmit="event.preventDefault(); var q = (this.querySelector('input').value || '').trim(); if(window.location.pathname.indexOf('donate.html') !== -1 && typeof filterSevaCards === 'function') { filterSevaCards(q); var m = bootstrap.Modal.getInstance(document.getElementById('headerSearchModal')); if(m) m.hide(); } else { window.location.href='donate.html?search=' + encodeURIComponent(q); }">
            <div class="input-group mb-3" style="border: 2px solid #fdba74; border-radius: 10px; overflow: hidden;">
              <input type="text" id="siteSearchInput" class="form-control form-control-lg border-0" placeholder="Search Sevas (e.g. Nitya Seva, Mangal Aarti, Annadanam, Gokul School)..." required autofocus>
              <button class="btn btn-warning px-4 text-white fw-bold border-0" style="background: #ea580c;" type="submit"><i class="fas fa-search"></i></button>
            </div>
          </form>'''

popular_links_pattern = re.compile(r'<div class="small text-muted">\s*<span class="fw-bold text-dark">Popular searches:</span>.*?</div>\s*</div>\s*</div>\s*</div>', re.DOTALL)

new_popular_links = '''<div class="small text-muted">
            <span class="fw-bold text-dark">Popular searches:</span>
            <a href="donate.html?search=Nitya+Seva" class="badge bg-light text-dark border me-1">Nitya Seva</a>
            <a href="donate.html?search=Mangal+Aarti" class="badge bg-light text-dark border me-1">Mangal Aarti</a>
            <a href="donate.html?search=Annadanam" class="badge bg-light text-dark border me-1">Annadanam</a>
            <a href="donate.html?search=Gokul+School" class="badge bg-light text-dark border me-1">Gokul School</a>
            <a href="donate.html?search=Narasimha+Havan" class="badge bg-light text-dark border me-1">Narasimha Havan</a>
            <a href="donate.html?search=Ekadashi" class="badge bg-light text-dark border me-1">Ekadashi</a>
          </div>
        </div>
      </div>
    </div>'''

for f in files:
    with open(f, 'r', encoding='utf-8') as file:
        c = file.read()
    
    modified = False
    if 'headerSearchModal' in c:
        if old_form_pattern.search(c):
            c = old_form_pattern.sub(new_form_template, c)
            modified = True
        
        if popular_links_pattern.search(c):
            c = popular_links_pattern.sub(new_popular_links, c)
            modified = True

    if modified:
        with open(f, 'w', encoding='utf-8') as file:
            file.write(c)
        updated_count += 1

print(f"Updated headerSearchModal across {updated_count} files.")
