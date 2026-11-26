import re

def update_donate_html():
    with open('donate.html', 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove 100% from meta tag
    content = content.replace('100% 80G Tax Exempt.', '80G Tax Exempt.')

    # 2. Add classes and data-category to all 11 cards
    # Mangal Aarti
    content = content.replace(
        "onclick=\"openHkmDonationModal('Mangal Aarti', '1100');\"",
        "data-category=\"nitya\" onclick=\"openHkmDonationModal('Mangal Aarti', '1100', 'nitya');\""
    )
    # Shringar Aarti
    content = content.replace(
        "onclick=\"openHkmDonationModal('Shringar Aarti', '2100');\"",
        "data-category=\"nitya\" onclick=\"openHkmDonationModal('Shringar Aarti', '2100', 'nitya');\""
    )
    # Bhog Aarti
    content = content.replace(
        "onclick=\"openHkmDonationModal('Bhog Aarti', '5100');\"",
        "data-category=\"nitya\" onclick=\"openHkmDonationModal('Bhog Aarti', '5100', 'nitya');\""
    )
    # Sandhya Aarti
    content = content.replace(
        "onclick=\"openHkmDonationModal('Sandhya Aarti', '11000');\"",
        "data-category=\"nitya\" onclick=\"openHkmDonationModal('Sandhya Aarti', '11000', 'nitya');\""
    )
    # Narasimha Havan Seva
    content = content.replace(
        "onclick=\"openHkmDonationModal('Narasimha Havan Seva', '5100');\"",
        "data-category=\"special\" onclick=\"openHkmDonationModal('Narasimha Havan Seva', '5100', 'special');\""
    )
    # Ekadashi Bhog Seva
    content = content.replace(
        "onclick=\"openHkmDonationModal('Ekadashi Bhog Seva', '2100');\"",
        "data-category=\"special\" onclick=\"openHkmDonationModal('Ekadashi Bhog Seva', '2100', 'special');\""
    )
    # Festival Seva
    content = content.replace(
        "onclick=\"openHkmDonationModal('Festival Seva', '5100');\"",
        "data-category=\"special\" onclick=\"openHkmDonationModal('Festival Seva', '5100', 'special');\""
    )
    # Annadanam Seva
    content = content.replace(
        "onclick=\"openHkmDonationModal('Annadanam Seva', '800');\"",
        "data-category=\"charitable\" onclick=\"openHkmDonationModal('Annadanam Seva', '800', 'charitable');\""
    )
    # Pure for Cure Hospital Annadanam
    content = content.replace(
        "onclick=\"openHkmDonationModal('Pure for Cure Hospital Annadanam', '800');\"",
        "data-category=\"charitable\" onclick=\"openHkmDonationModal('Pure for Cure Hospital Annadanam', '800', 'charitable');\""
    )
    # Gokul School
    content = re.sub(
        r'onclick="openHkmDonationModal\(\x27Gokul School \(Support Education\)\x27,\s*\x2711000\x27\);"',
        'data-category="charitable" onclick="openHkmDonationModal(\'Gokul School (Support Education)\', \'11000\', \'charitable\');"',
        content
    )
    # Brick Donation
    content = re.sub(
        r'onclick="openHkmDonationModal\(\x27Brick Donation \(Gokul School\)\x27,\s*\x2711000\x27\);"',
        'data-category="charitable" onclick="openHkmDonationModal(\'Brick Donation (Gokul School)\', \'11000\', \'charitable\');"',
        content
    )

    # Add card wrapper tags for easy filtering
    # Nitya cards
    content = content.replace('<!-- Card 1: Mangal Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 1: Mangal Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="nitya" data-title="Mangal Aarti" data-keywords="mangal aarti nitya morning worship 1100">')
    content = content.replace('<!-- Card 2: Shringar Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 2: Shringar Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="nitya" data-title="Shringar Aarti" data-keywords="shringar aarti nitya deity dress flower garland 2100">')
    content = content.replace('<!-- Card 3: Bhog Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 3: Bhog Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="nitya" data-title="Bhog Aarti" data-keywords="bhog aarti nitya rajbhog prasadam pure desi ghee 5100">')
    content = content.replace('<!-- Card 4: Sandhya Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 4: Sandhya Aarti -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="nitya" data-title="Sandhya Aarti" data-keywords="sandhya aarti nitya evening gaur aarti ghee lamps 11000">')

    # Special Seva cards
    content = content.replace('<!-- Card 1: Sri Narasimha Havan -->\n          <div class="col-lg-4 col-md-6 col-sm-6">',
                              '<!-- Card 1: Sri Narasimha Havan -->\n          <div class="col-lg-4 col-md-6 col-sm-6 hkm-card-col" data-category="special" data-title="Narasimha Havan Seva" data-keywords="narasimha havan seva special protection obstacles yajna 5100">')
    content = content.replace('<!-- Card 2: Ekadashi Bhog Seva -->\n          <div class="col-lg-4 col-md-6 col-sm-6">',
                              '<!-- Card 2: Ekadashi Bhog Seva -->\n          <div class="col-lg-4 col-md-6 col-sm-6 hkm-card-col" data-category="special" data-title="Ekadashi Bhog Seva" data-keywords="ekadashi bhog seva special vrat fruits dryfruits fasting feast 2100">')
    content = content.replace('<!-- Card 3: Festival Seva -->\n          <div class="col-lg-4 col-md-6 col-sm-6">',
                              '<!-- Card 3: Festival Seva -->\n          <div class="col-lg-4 col-md-6 col-sm-6 hkm-card-col" data-category="special" data-title="Festival Seva" data-keywords="festival seva special janmashtami radhashtami celebrations 5100">')

    # Charitable Seva cards
    content = content.replace('<!-- Card 1: Annadanam Seva -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 1: Annadanam Seva -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="charitable" data-title="Annadanam Seva" data-keywords="annadanam seva charitable free satvik meals food distribution hungry 800 10 plates">')
    content = content.replace('<!-- Card 2: Pure for Cure Hospital Annadanam -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 2: Pure for Cure Hospital Annadanam -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="charitable" data-title="Pure for Cure Hospital Annadanam" data-keywords="pure for cure hospital annadanam charitable patients caregivers satvik nutritious meals 800 10 plates">')
    content = content.replace('<!-- Card 3: Gokul School Education -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 3: Gokul School Education -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="charitable" data-title="Gokul School (Support Education)" data-keywords="gokul school support education charitable underprivileged children meals uniforms books values 11000">')
    content = content.replace('<!-- Card 4: Brick Donation -->\n          <div class="col-lg-3 col-md-6 col-sm-6">',
                              '<!-- Card 4: Brick Donation -->\n          <div class="col-lg-3 col-md-6 col-sm-6 hkm-card-col" data-category="charitable" data-title="Brick Donation (Gokul School)" data-keywords="brick donation gokul school charitable permanent classroom construction building education 11000">')

    # Tag the 3 section tags with id
    content = content.replace('<section class="seva-category-section mb-5">', '<section class="seva-category-section mb-5" id="section-nitya-seva" data-section-category="nitya">', 1)
    content = content.replace('<section class="seva-category-section mb-5">', '<section class="seva-category-section mb-5" id="section-special-seva" data-section-category="special">', 1)
    content = content.replace('<section class="seva-category-section mb-5">', '<section class="seva-category-section mb-5" id="section-charitable-seva" data-section-category="charitable">', 1)

    # Insert Search Bar above Section 1
    search_bar_html = '''      <!-- ========================================================
           RESPONSIVE SEARCH & LIVE CARD FILTER BAR
           ======================================================== -->
      <div class="card border-0 shadow-sm rounded-4 mb-5 p-3 p-md-4" style="background: #ffffff; border: 1.5px solid #fed7aa !important;">
        <div class="row align-items-center g-3">
          <div class="col-lg-7 col-md-6">
            <div class="input-group input-group-lg" style="box-shadow: 0 2px 8px rgba(0,0,0,0.04); border-radius: 12px; overflow: hidden; border: 1.5px solid #fdba74;">
              <span class="input-group-text bg-white border-0 text-muted px-3"><i class="fas fa-search" style="color: #ea580c;"></i></span>
              <input type="text" id="donateCardsSearchInput" class="form-control border-0 fs-6 py-2" placeholder="Search Sevas (e.g. Nitya Seva, Mangal Aarti, Annadanam, Gokul School)..." oninput="filterSevaCards(this.value)">
              <button class="btn btn-white border-0 text-muted px-3" type="button" onclick="clearSevaCardsSearch()" title="Clear Search"><i class="fas fa-times-circle"></i></button>
            </div>
          </div>
          <div class="col-lg-5 col-md-6 d-flex gap-2 justify-content-md-end flex-wrap">
            <button type="button" class="btn btn-sm px-3 py-2 rounded-pill fw-bold filter-chip active-chip" onclick="filterByChip('all', this)" style="background: #ea580c; color: #fff; border: 1.5px solid #ea580c;">All Sevas (11)</button>
            <button type="button" class="btn btn-sm px-3 py-2 rounded-pill fw-bold filter-chip" onclick="filterByChip('nitya', this)" style="background: #fff; color: #7c2d12; border: 1.5px solid #fed7aa;">Nitya Seva (4)</button>
            <button type="button" class="btn btn-sm px-3 py-2 rounded-pill fw-bold filter-chip" onclick="filterByChip('special', this)" style="background: #fff; color: #7c2d12; border: 1.5px solid #fed7aa;">Special Seva (3)</button>
            <button type="button" class="btn btn-sm px-3 py-2 rounded-pill fw-bold filter-chip" onclick="filterByChip('charitable', this)" style="background: #fff; color: #7c2d12; border: 1.5px solid #fed7aa;">Charitable (4)</button>
          </div>
        </div>
        <div id="searchActiveNotice" class="small text-muted mt-2 ps-1" style="display: none;">
          Showing search results for "<span id="activeSearchQueryText" class="fw-bold text-dark"></span>" &mdash; <a href="javascript:void(0)" onclick="clearSevaCardsSearch()" class="text-primary text-decoration-none fw-semibold">Reset to all 11 sevas</a>
        </div>
      </div>

      <!-- No Sevas Found Alert State -->
      <div id="noSevasFoundAlert" class="card border-0 shadow-sm rounded-4 text-center py-5 mb-5 px-3" style="display: none; background: #fffaf0; border: 1px dashed #fbd38d !important;">
        <div class="mb-3">
          <i class="fas fa-search-minus fa-3x" style="color: #dd6b20;"></i>
        </div>
        <h4 class="fw-bold text-dark mb-2">No Matching Sevas Found</h4>
        <p class="text-muted mb-4 mx-auto" style="max-width: 500px;">
          We couldn't find any devotional offering matching your search. Please check the spelling or browse through our complete seva list below.
        </p>
        <div>
          <button type="button" class="btn px-4 py-2 text-white fw-bold rounded-pill shadow-sm" style="background: #ea580c;" onclick="clearSevaCardsSearch()">
            <i class="fas fa-redo-alt me-2"></i> View All 11 Offerings
          </button>
        </div>
      </div>
'''

    # Place above SECTION 1
    section_marker = '<!-- ========================================================\n           SECTION 1: NITYA SEVA'
    if section_marker in content:
        content = content.replace(section_marker, search_bar_html + '\n      ' + section_marker)
    else:
        # Fallback search
        idx_sec1 = content.find('DAILY DEITY WORSHIP')
        if idx_sec1 != -1:
            idx_sec_start = content.rfind('<section', 0, idx_sec1)
            content = content[:idx_sec_start] + search_bar_html + '\n      ' + content[idx_sec_start:]

    # Add JavaScript for search and filtering right before </body>
    filter_js = '''
  <script>
    // Live Filter Seva Cards on donate.html
    function filterSevaCards(query) {
      var q = (query || '').toLowerCase().trim();
      var cardCols = document.querySelectorAll('.hkm-card-col');
      var sections = document.querySelectorAll('.seva-category-section');
      var notice = document.getElementById('searchActiveNotice');
      var querySpan = document.getElementById('activeSearchQueryText');
      var noResultAlert = document.getElementById('noSevasFoundAlert');

      if (notice && querySpan) {
        if (q.length > 0) {
          notice.style.display = 'block';
          querySpan.textContent = query;
        } else {
          notice.style.display = 'none';
        }
      }

      var totalVisible = 0;

      cardCols.forEach(function(col) {
        var title = (col.getAttribute('data-title') || '').toLowerCase();
        var category = (col.getAttribute('data-category') || '').toLowerCase();
        var keywords = (col.getAttribute('data-keywords') || '').toLowerCase();
        var text = col.textContent.toLowerCase();

        var matches = (q === '') || 
                      (title.indexOf(q) !== -1) || 
                      (category.indexOf(q) !== -1) || 
                      (keywords.indexOf(q) !== -1) || 
                      (text.indexOf(q) !== -1);

        if (matches) {
          col.style.display = '';
          totalVisible++;
        } else {
          col.style.display = 'none';
        }
      });

      // Update Section Header Visibility
      sections.forEach(function(sec) {
        var visibleInSec = sec.querySelectorAll('.hkm-card-col:not([style*="display: none"])');
        if (visibleInSec.length > 0) {
          sec.style.display = '';
        } else {
          sec.style.display = 'none';
        }
      });

      if (noResultAlert) {
        if (totalVisible === 0) {
          noResultAlert.style.display = 'block';
        } else {
          noResultAlert.style.display = 'none';
        }
      }
    }

    // Filter by Chip (All, Nitya, Special, Charitable)
    function filterByChip(cat, btn) {
      document.querySelectorAll('.filter-chip').forEach(function(b) {
        b.style.background = '#fff';
        b.style.color = '#7c2d12';
        b.style.borderColor = '#fed7aa';
        b.classList.remove('active-chip');
      });
      if (btn) {
        btn.style.background = '#ea580c';
        btn.style.color = '#fff';
        btn.style.borderColor = '#ea580c';
        btn.classList.add('active-chip');
      }

      var searchInput = document.getElementById('donateCardsSearchInput');
      if (searchInput) searchInput.value = '';

      var notice = document.getElementById('searchActiveNotice');
      if (notice) notice.style.display = 'none';

      var cardCols = document.querySelectorAll('.hkm-card-col');
      var sections = document.querySelectorAll('.seva-category-section');
      var noResultAlert = document.getElementById('noSevasFoundAlert');
      if (noResultAlert) noResultAlert.style.display = 'none';

      cardCols.forEach(function(col) {
        var colCat = (col.getAttribute('data-category') || '').toLowerCase();
        if (cat === 'all' || colCat === cat) {
          col.style.display = '';
        } else {
          col.style.display = 'none';
        }
      });

      sections.forEach(function(sec) {
        var secCat = (sec.getAttribute('data-section-category') || '').toLowerCase();
        if (cat === 'all' || secCat === cat) {
          sec.style.display = '';
        } else {
          sec.style.display = 'none';
        }
      });
    }

    function clearSevaCardsSearch() {
      var searchInput = document.getElementById('donateCardsSearchInput');
      if (searchInput) {
        searchInput.value = '';
        searchInput.focus();
      }
      var allChip = document.querySelector('.filter-chip');
      filterByChip('all', allChip);
    }

    // Auto-filter on page load if ?search= query param is provided
    document.addEventListener('DOMContentLoaded', function() {
      var params = new URLSearchParams(window.location.search);
      var searchQuery = params.get('search');
      if (searchQuery) {
        var input = document.getElementById('donateCardsSearchInput');
        if (input) {
          input.value = searchQuery;
          filterSevaCards(searchQuery);
          // Smooth scroll to search bar
          input.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
      }
    });
  </script>
'''
    content = content.replace('</body>', filter_js + '\n</body>')

    with open('donate.html', 'w', encoding='utf-8') as f:
        f.write(content)
    print("donate.html successfully updated with responsive search bar and dynamic card filters!")

update_donate_html()
