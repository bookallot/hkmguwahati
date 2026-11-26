with open('js/custom.js', 'r', encoding='utf-8') as f:
    text = f.read()

inline_search_js = '''
/* ==========================================================================
   Inline Menu-Positioned Search Functionality (No Overlay)
   ========================================================================== */
function toggleHeaderSearch(e) {
  if (e) {
    e.preventDefault();
    e.stopPropagation();
  }
  var wrap = document.getElementById('hkmMenuSearchWrap');
  if (!wrap) return;
  wrap.classList.toggle('active');
  if (wrap.classList.contains('active')) {
    var input = document.getElementById('hkmHeaderSearchInput');
    if (input) {
      input.focus();
      if (input.value.trim().length > 0) {
        showSearchSuggestions(input.value);
      }
    }
  } else {
    hideSearchSuggestions();
  }
}

function closeHeaderSearch(e) {
  if (e) {
    e.preventDefault();
    e.stopPropagation();
  }
  var wrap = document.getElementById('hkmMenuSearchWrap');
  if (wrap) wrap.classList.remove('active');
  hideSearchSuggestions();
}

function handleHeaderSearchSubmit(e) {
  e.preventDefault();
  var input = document.getElementById('hkmHeaderSearchInput');
  var q = input ? input.value.trim() : '';
  if (!q) return;

  hideSearchSuggestions();
  closeHeaderSearch();

  if (window.location.pathname.indexOf('donate.html') !== -1 && typeof filterSevaCards === 'function') {
    var donateInput = document.getElementById('donateCardsSearchInput');
    if (donateInput) donateInput.value = q;
    filterSevaCards(q);
    var targetSec = document.getElementById('section-nitya-seva') || document.querySelector('.seva-category-section');
    if (targetSec) targetSec.scrollIntoView({ behavior: 'smooth', block: 'start' });
  } else {
    window.location.href = 'donate.html?search=' + encodeURIComponent(q);
  }
}

function handleHeaderSearchInput(val) {
  var q = (val || '').trim().toLowerCase();
  if (window.location.pathname.indexOf('donate.html') !== -1 && typeof filterSevaCards === 'function') {
    filterSevaCards(q);
  }
  if (q.length >= 1) {
    showSearchSuggestions(q);
  } else {
    hideSearchSuggestions();
  }
}

function showSearchSuggestions(q) {
  var sug = document.getElementById('hkmSearchSuggestions');
  if (!sug) return;
  var items = sug.querySelectorAll('.hkm-search-suggestion-item');
  var query = (q || '').toLowerCase();
  var anyMatch = false;

  items.forEach(function(item) {
    var text = item.textContent.toLowerCase();
    if (query === '' || text.indexOf(query) !== -1) {
      item.style.display = 'flex';
      anyMatch = true;
    } else {
      item.style.display = 'none';
    }
  });

  if (anyMatch) {
    sug.classList.add('show');
  } else {
    sug.classList.remove('show');
  }
}

function hideSearchSuggestions() {
  var sug = document.getElementById('hkmSearchSuggestions');
  if (sug) sug.classList.remove('show');
}

// Close inline search & suggestions when clicking outside or pressing Escape
document.addEventListener('click', function(e) {
  var wrap = document.getElementById('hkmMenuSearchWrap');
  if (wrap && wrap.classList.contains('active')) {
    if (!wrap.contains(e.target)) {
      wrap.classList.remove('active');
      hideSearchSuggestions();
    }
  }
});

document.addEventListener('keydown', function(e) {
  if (e.key === 'Escape') {
    closeHeaderSearch();
  }
});
'''

if 'Inline Menu-Positioned Search Functionality (No Overlay)' not in text:
    text += '\n' + inline_search_js
    with open('js/custom.js', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Added inline search JS functions to js/custom.js!")
else:
    print("Already in custom.js")
