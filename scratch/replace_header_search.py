import glob, re

new_inline_search = '''        <!-- Inline Menu-Positioned Search (No Overlay) -->
        <div class="hkm-search-wrap" id="hkmMenuSearchWrap">
          <button type="button" class="hkm-search-toggle-btn" id="hkmSearchToggleBtn" title="Search Temple Sevas" onclick="toggleHeaderSearch(event)">
            <i class="fas fa-search"></i>
          </button>
          <form class="hkm-search-form" id="hkmHeaderSearchForm" onsubmit="handleHeaderSearchSubmit(event)">
            <input type="text" class="hkm-search-input" id="hkmHeaderSearchInput" placeholder="Search Sevas (e.g. Nitya, Annadanam)..." autocomplete="off" oninput="handleHeaderSearchInput(this.value)">
            <button type="submit" class="hkm-search-submit" title="Search"><i class="fas fa-search"></i></button>
            <button type="button" class="hkm-search-close" onclick="closeHeaderSearch(event)" title="Close"><i class="fas fa-times"></i></button>
          </form>
          <!-- Suggestions Dropdown right under the search bar -->
          <div class="hkm-search-suggestions" id="hkmSearchSuggestions">
            <div class="hkm-search-suggestions-header">Quick Seva Suggestions</div>
            <a href="donate.html?search=Mangal+Aarti" class="hkm-search-suggestion-item"><span>Mangal Aarti</span><span class="hkm-search-suggestion-amt">₹ 1,100</span></a>
            <a href="donate.html?search=Shringar+Aarti" class="hkm-search-suggestion-item"><span>Shringar Aarti</span><span class="hkm-search-suggestion-amt">₹ 2,100</span></a>
            <a href="donate.html?search=Annadanam" class="hkm-search-suggestion-item"><span>Annadanam Seva</span><span class="hkm-search-suggestion-amt">₹ 800</span></a>
            <a href="donate.html?search=Narasimha+Havan" class="hkm-search-suggestion-item"><span>Narasimha Havan</span><span class="hkm-search-suggestion-amt">₹ 5,100</span></a>
            <a href="donate.html?search=Gokul+School" class="hkm-search-suggestion-item"><span>Gokul School Education</span><span class="hkm-search-suggestion-amt">₹ 11,000</span></a>
            <a href="donate.html?search=Ekadashi" class="hkm-search-suggestion-item"><span>Ekadashi Bhog Seva</span><span class="hkm-search-suggestion-amt">₹ 2,100</span></a>
          </div>
        </div>'''

# Search box pattern in header
old_search_box_pattern = re.compile(
    r'<div\s+class="hkm-search-box"[^>]*>.*?</div>',
    re.DOTALL
)

# Modal pattern to remove entirely
modal_remove_pattern = re.compile(
    r'<!--\s*(?:Search|Header\s*Search)\s*Modal.*?-->\s*<div\s+class="modal\s+fade"\s+id="headerSearchModal".*?</div>\s*</div>\s*</div>\s*</div>',
    re.DOTALL | re.IGNORECASE
)

files = glob.glob('*.html') + ['scratch/page_components.py']
replaced_header_count = 0
removed_modal_count = 0

for fp in files:
    with open(fp, 'r', encoding='utf-8') as f:
        c = f.read()

    modified = False

    # 1. Replace header search box with inline menu search
    if old_search_box_pattern.search(c):
        c = old_search_box_pattern.sub(new_inline_search, c)
        replaced_header_count += 1
        modified = True

    # 2. Remove headerSearchModal entirely
    if modal_remove_pattern.search(c):
        c = modal_remove_pattern.sub('', c)
        removed_modal_count += 1
        modified = True
    else:
        # Fallback if comment pattern differed
        sub_pattern = re.compile(
            r'<div\s+class="modal\s+fade"\s+id="headerSearchModal".*?</div>\s*</div>\s*</div>\s*</div>',
            re.DOTALL | re.IGNORECASE
        )
        if sub_pattern.search(c):
            c = sub_pattern.sub('', c)
            removed_modal_count += 1
            modified = True

    if modified:
        with open(fp, 'w', encoding='utf-8') as f:
            f.write(c)

print(f"Replaced header search in {replaced_header_count} files.")
print(f"Removed overlay search modal from {removed_modal_count} files.")
