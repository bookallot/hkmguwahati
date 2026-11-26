import glob, re

standard_search_modal = '''  <!-- Search Modal (Responsive with Direct Seva Search) -->
  <div class="modal fade" id="headerSearchModal" tabindex="-1" aria-labelledby="searchModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content border-0 shadow-lg" style="border-radius: 14px; overflow: hidden;">
        <div class="modal-header border-bottom py-3 px-4" style="background: linear-gradient(135deg, #fff7ed 0%, #ffedd5 100%);">
          <h5 class="modal-title fw-bold text-dark" id="searchModalLabel" style="font-size: 17px;">
            <i class="fas fa-search me-2" style="color: #ea580c;"></i> Search Temple Offerings &amp; Sevas
          </h5>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body p-4 bg-white">
          <form onsubmit="event.preventDefault(); var q = (this.querySelector('input').value || '').trim(); if(window.location.pathname.indexOf('donate.html') !== -1 && typeof filterSevaCards === 'function') { filterSevaCards(q); var m = bootstrap.Modal.getInstance(document.getElementById('headerSearchModal')); if(m) m.hide(); } else { window.location.href='donate.html?search=' + encodeURIComponent(q); }">
            <div class="input-group mb-3" style="border: 2px solid #fdba74; border-radius: 12px; overflow: hidden;">
              <input type="text" id="siteSearchInput" class="form-control form-control-lg border-0 fs-6 py-2 px-3" placeholder="Search Sevas (e.g. Nitya Seva, Mangal Aarti, Annadanam, Gokul School)..." required autofocus>
              <button class="btn px-4 text-white fw-bold border-0" style="background: #ea580c;" type="submit"><i class="fas fa-search"></i></button>
            </div>
          </form>
          <div class="small text-muted pt-1">
            <span class="fw-bold text-dark">Popular searches:</span>
            <a href="donate.html?search=Nitya+Seva" class="badge bg-light text-dark border me-1 text-decoration-none">Nitya Seva</a>
            <a href="donate.html?search=Mangal+Aarti" class="badge bg-light text-dark border me-1 text-decoration-none">Mangal Aarti</a>
            <a href="donate.html?search=Annadanam" class="badge bg-light text-dark border me-1 text-decoration-none">Annadanam</a>
            <a href="donate.html?search=Gokul+School" class="badge bg-light text-dark border me-1 text-decoration-none">Gokul School</a>
            <a href="donate.html?search=Narasimha+Havan" class="badge bg-light text-dark border me-1 text-decoration-none">Narasimha Havan</a>
            <a href="donate.html?search=Ekadashi" class="badge bg-light text-dark border me-1 text-decoration-none">Ekadashi</a>
          </div>
        </div>
      </div>
    </div>
  </div>'''

# Regex to find any headerSearchModal div block
modal_pattern = re.compile(r'<!--\s*(?:Header\s*)?Search\s*Modal.*?-->\s*<div\s+class="modal\s+fade"\s+id="headerSearchModal".*?</div>\s*</div>\s*</div>\s*</div>', re.DOTALL | re.IGNORECASE)

files = glob.glob('*.html') + ['scratch/page_components.py']
count = 0

for fp in files:
    with open(fp, 'r', encoding='utf-8') as f:
        content = f.read()

    if 'headerSearchModal' in content:
        if modal_pattern.search(content):
            content = modal_pattern.sub(standard_search_modal, content)
            with open(fp, 'w', encoding='utf-8') as f:
                f.write(content)
            count += 1
        else:
            # Fallback if comment pattern differed slightly
            sub_pattern = re.compile(r'<div\s+class="modal\s+fade"\s+id="headerSearchModal".*?</div>\s*</div>\s*</div>\s*</div>', re.DOTALL | re.IGNORECASE)
            if sub_pattern.search(content):
                content = sub_pattern.sub(standard_search_modal, content)
                with open(fp, 'w', encoding='utf-8') as f:
                    f.write(content)
                count += 1

print(f"Updated headerSearchModal across {count} files!")
