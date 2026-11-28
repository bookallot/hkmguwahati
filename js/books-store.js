/**
 * HKM Guwahati - Vedic Bookstore Engine
 * Powered by canonical books catalog from d:\Websites\book-store
 */

(function () {
  'use strict';

  var currentCategory = 'All';
  var currentLevel = 'All';
  var currentLanguage = 'All';
  var currentSearchQuery = '';
  var currentSort = 'featured';
  var cartItems = [];
  var wishlistIds = [];

  function loadStoreState() {
    try {
      var savedCart = localStorage.getItem('hkm_bookstore_cart');
      var savedWish = localStorage.getItem('hkm_bookstore_wishlist');
      if (savedCart) cartItems = JSON.parse(savedCart) || [];
      if (savedWish) wishlistIds = JSON.parse(savedWish) || [];
    } catch (e) {
      cartItems = [];
      wishlistIds = [];
    }
  }

  function saveStoreState() {
    try {
      localStorage.setItem('hkm_bookstore_cart', JSON.stringify(cartItems));
      localStorage.setItem('hkm_bookstore_wishlist', JSON.stringify(wishlistIds));
    } catch (e) {}
    updateStoreCounters();
  }

  function updateStoreCounters() {
    var totalQty = cartItems.reduce(function (sum, item) { return sum + (item.qty || 1); }, 0);
    var cartBadge = document.getElementById('hkmCartCountBadge');
    var wishBadge = document.getElementById('hkmWishlistCountBadge');
    if (cartBadge) cartBadge.textContent = totalQty;
    if (wishBadge) wishBadge.textContent = wishlistIds.length;
  }

  function initBookstore() {
    var booksContainer = document.getElementById('hkmBooksGrid');
    if (!booksContainer || typeof BOOKS_DATA === 'undefined') return;

    loadStoreState();
    updateStoreCounters();
    renderCategoryTabs();
    renderLevelPills();
    renderLanguagePills();
    renderBooks();
    setupEventListeners();
  }

  function getFilteredBooks() {
    var list = BOOKS_DATA.slice();

    // 1. Category Filter
    if (currentCategory !== 'All') {
      if (currentCategory === 'Books Combo') {
        list = list.filter(function (b) { return b.category === 'Books Combo'; });
      } else if (currentCategory === 'Books Set') {
        list = list.filter(function (b) { return b.category === 'Books Set'; });
      } else if (currentCategory === 'Single Book') {
        list = list.filter(function (b) { return b.category === 'Single Book'; });
      }
    }

    // 2. Level Filter (Beginner / Advanced)
    if (currentLevel !== 'All') {
      list = list.filter(function (b) {
        return (b.level || '').toLowerCase() === currentLevel.toLowerCase();
      });
    }

    // 3. Language Filter
    if (currentLanguage !== 'All') {
      list = list.filter(function (b) {
        return (b.language || '').toLowerCase() === currentLanguage.toLowerCase();
      });
    }

    // 3. Search Query Filter
    if (currentSearchQuery.trim()) {
      var q = currentSearchQuery.toLowerCase().trim();
      list = list.filter(function (b) {
        var matchTitle = (b.title || '').toLowerCase().indexOf(q) !== -1;
        var matchSub = (b.subtitle || '').toLowerCase().indexOf(q) !== -1;
        var matchDesc = (b.description || '').toLowerCase().indexOf(q) !== -1;
        var matchAuthor = (b.author || '').toLowerCase().indexOf(q) !== -1;
        var matchLang = (b.language || '').toLowerCase().indexOf(q) !== -1;
        var matchTags = (b.tags || []).some(function (t) { return t.toLowerCase().indexOf(q) !== -1; });
        return matchTitle || matchSub || matchDesc || matchAuthor || matchLang || matchTags;
      });
    }

    // 4. Sorting
    if (currentSort === 'price-low') {
      list.sort(function (a, b) { return a.price - b.price; });
    } else if (currentSort === 'price-high') {
      list.sort(function (a, b) { return b.price - a.price; });
    } else if (currentSort === 'title-az') {
      list.sort(function (a, b) { return a.title.localeCompare(b.title); });
    } else {
      // Featured / Bestseller default
      list.sort(function (a, b) {
        var scoreA = (a.isBestSeller ? 2 : 0) + (a.category === 'Books Combo' ? 1 : 0);
        var scoreB = (b.isBestSeller ? 2 : 0) + (b.category === 'Books Combo' ? 1 : 0);
        return scoreB - scoreA;
      });
    }

    return list;
  }

  function renderCategoryTabs() {
    var tabsWrap = document.getElementById('hkmCategoryTabs');
    if (!tabsWrap) return;

    var counts = {
      'All': BOOKS_DATA.length,
      'Books Combo': BOOKS_DATA.filter(function (b) { return b.category === 'Books Combo'; }).length,
      'Books Set': BOOKS_DATA.filter(function (b) { return b.category === 'Books Set'; }).length,
      'Single Book': BOOKS_DATA.filter(function (b) { return b.category === 'Single Book'; }).length
    };

    var categories = [
      { id: 'All', label: 'All Literatures', count: counts['All'] },
      { id: 'Books Combo', label: 'Spiritual Combos', count: counts['Books Combo'] },
      { id: 'Books Set', label: 'Multi-Volume Sets', count: counts['Books Set'] },
      { id: 'Single Book', label: 'Single Classics', count: counts['Single Book'] }
    ];

    var html = categories.map(function (c) {
      var activeClass = c.id === currentCategory ? 'active' : '';
      return '<button type="button" class="hkm-book-tab-btn ' + activeClass + '" data-category="' + c.id + '">' +
        c.label + ' <span class="badge">' + c.count + '</span></button>';
    }).join('');

    tabsWrap.innerHTML = html;
  }

  function renderLevelPills() {
    var levelWrap = document.getElementById('hkmLevelPills');
    if (!levelWrap) return;

    var begCount = BOOKS_DATA.filter(function (b) { return (b.level || '').toLowerCase() === 'beginner'; }).length;
    var advCount = BOOKS_DATA.filter(function (b) { return (b.level || '').toLowerCase() === 'advanced'; }).length;

    var levels = [
      { id: 'All', label: 'All Levels', count: BOOKS_DATA.length },
      { id: 'Beginner', label: 'Beginner', count: begCount },
      { id: 'Advanced', label: 'Advanced', count: advCount }
    ];

    var html = '<span class="small fw-bold text-muted me-1 text-uppercase" style="letter-spacing: 0.5px;">Level:</span>' +
      levels.map(function (lv) {
        var activeClass = lv.id === currentLevel ? 'active' : '';
        return '<button type="button" class="hkm-level-pill-btn ' + activeClass + '" data-level="' + lv.id + '">' +
          lv.label + ' <span class="badge">' + lv.count + '</span></button>';
      }).join('');

    levelWrap.innerHTML = html;
  }

  function renderLanguagePills() {
    var langWrap = document.getElementById('hkmLanguagePills');
    if (!langWrap) return;

    var langs = [
      { id: 'All', label: 'All Languages' },
      { id: 'English', label: 'English' },
      { id: 'Assamese', label: 'অসমীয়া (Assamese)' },
      { id: 'Bengali', label: 'বাংলা (Bengali)' },
      { id: 'Hindi', label: 'हिन्दी (Hindi)' }
    ];

    var html = langs.map(function (l) {
      var activeClass = l.id === currentLanguage ? 'active' : '';
      return '<button type="button" class="hkm-lang-pill-btn ' + activeClass + '" data-lang="' + l.id + '">' +
        l.label + '</button>';
    }).join('');

    langWrap.innerHTML = html;
  }

  function renderBooks() {
    var grid = document.getElementById('hkmBooksGrid');
    var countEl = document.getElementById('hkmBooksCount');
    if (!grid) return;

    var books = getFilteredBooks();
    if (countEl) {
      countEl.textContent = 'Showing ' + books.length + ' of ' + BOOKS_DATA.length + ' Spiritual Literatures';
    }

    if (books.length === 0) {
      grid.innerHTML = '<div class="col-12 py-5 text-center">' +
        '<div class="mb-3 text-warning"><i class="fas fa-book-open" style="font-size: 3.5rem;"></i></div>' +
        '<h4 class="fw-bold text-dark">No Books Found Matching Your Selection</h4>' +
        '<p class="text-muted">Try clearing search keywords or selecting "All Languages" / "All Literatures".</p>' +
        '<button type="button" class="btn btn-warning px-4 py-2 fw-bold text-white mt-2" onclick="resetBookstoreFilters()">' +
        'Reset All Filters</button>' +
        '</div>';
      return;
    }

    var html = books.map(function (book) {
      var discountBadge = book.discountPercent && book.discountPercent > 0
        ? '<span class="hkm-book-badge-discount">' + book.discountPercent + '% OFF</span>'
        : (book.isBestSeller ? '<span class="hkm-book-badge-bestseller">BESTSELLER</span>' : '');

      var strikePrice = book.originalPrice && book.originalPrice > book.price
        ? '<span class="text-muted text-decoration-line-through small me-2">₹ ' + book.originalPrice.toLocaleString('en-IN') + '</span>'
        : '';

      var waMsg = encodeURIComponent("Hare Krishna! I would like to order \"" + book.title + "\" (₹ " + book.price + ") from HKM Guwahati Bookstore. Please share payment & delivery details.");

      var isWishlisted = wishlistIds.indexOf(book.id) !== -1;
      var wishBtnHtml = '<button type="button" class="hkm-wishlist-btn ' + (isWishlisted ? 'active' : '') + '" ' +
        'onclick="toggleBookWishlist(\'' + book.id + '\', event)" title="' + (isWishlisted ? 'Remove from Wishlist' : 'Add to Wishlist') + '" aria-label="Toggle Wishlist">' +
        '<i class="' + (isWishlisted ? 'fas' : 'far') + ' fa-heart"></i></button>';

      return '<div class="col-xl-3 col-lg-4 col-md-6 col-sm-6 hkm-book-col mb-4">' +
        '<div class="hkm-book-card h-100 d-flex flex-column">' +
          '<div class="hkm-book-cover-wrap position-relative">' +
            discountBadge +
            '<span class="hkm-book-badge-lang">' + book.language + '</span>' +
            wishBtnHtml +
            '<img src="' + book.coverImage + '" alt="' + book.title + '" class="hkm-book-img" onerror="this.src=\'images/colored_logo_guw-1.jpg\'">' +
          '</div>' +
          '<div class="hkm-book-info p-3 d-flex flex-column flex-grow-1">' +
            '<div class="d-flex justify-content-between align-items-center mb-1">' +
              '<span class="hkm-book-cat-label">' + book.category + ' &bull; ' + (book.level || 'Beginner') + '</span>' +
              '<span class="hkm-book-rating text-warning small"><i class="fas fa-star"></i> 5.0</span>' +
            '</div>' +
            '<h5 class="hkm-book-title mb-1" title="' + book.title + '">' + book.title + '</h5>' +
            '<p class="hkm-book-author text-muted small mb-2"><i class="fas fa-feather-alt me-1 text-warning"></i> ' + (book.author.indexOf('Prabhupada') !== -1 ? 'Srila Prabhupada' : book.author) + '</p>' +
            '<p class="hkm-book-desc text-muted small flex-grow-1 mb-3">' + (book.subtitle || book.description).substring(0, 85) + '...</p>' +
            '<div class="d-flex align-items-baseline mb-3 pt-2 border-top">' +
              '<span class="hkm-book-price fw-bold text-dark fs-5">₹ ' + book.price.toLocaleString('en-IN') + '</span>' +
              strikePrice +
              '<span class="ms-auto small text-success fw-bold"><i class="fas fa-check-circle me-1"></i> In Stock</span>' +
            '</div>' +
            '<div class="hkm-book-actions d-grid gap-2">' +
              '<button type="button" class="btn btn-outline-warning btn-sm fw-bold w-100 py-2 hkm-book-preview-btn" onclick="openBookDetailModal(\'' + book.id + '\')">' +
                '<i class="fas fa-eye me-1"></i> Look Inside / Details' +
              '</button>' +
              '<div class="d-flex gap-2">' +
                '<a href="https://wa.me/917099039770?text=' + waMsg + '" target="_blank" class="btn btn-success btn-sm fw-bold flex-grow-1 py-2" title="Order on WhatsApp">' +
                  '<i class="fab fa-whatsapp me-1"></i> WhatsApp' +
                '</a>' +
                '<button type="button" class="btn btn-warning btn-sm fw-bold flex-grow-1 py-2 text-white" style="background: linear-gradient(135deg, #f5861f 0%, #d35400 100%); border: none;" onclick="buyBookOnline(\'' + book.id + '\')">' +
                  '<i class="fas fa-shopping-bag me-1"></i> Buy Online' +
                '</button>' +
              '</div>' +
            '</div>' +
          '</div>' +
        '</div>' +
      '</div>';
    }).join('');

    grid.innerHTML = html;
  }

  function setupEventListeners() {
    // Category click
    var tabsWrap = document.getElementById('hkmCategoryTabs');
    if (tabsWrap) {
      tabsWrap.addEventListener('click', function (e) {
        var btn = e.target.closest('.hkm-book-tab-btn');
        if (!btn) return;
        currentCategory = btn.getAttribute('data-category');
        renderCategoryTabs();
        renderBooks();
      });
    }

    // Level click
    var levelWrap = document.getElementById('hkmLevelPills');
    if (levelWrap) {
      levelWrap.addEventListener('click', function (e) {
        var btn = e.target.closest('.hkm-level-pill-btn');
        if (!btn) return;
        currentLevel = btn.getAttribute('data-level');
        renderLevelPills();
        renderBooks();
      });
    }

    // Language click
    var langWrap = document.getElementById('hkmLanguagePills');
    if (langWrap) {
      langWrap.addEventListener('click', function (e) {
        var btn = e.target.closest('.hkm-lang-pill-btn');
        if (!btn) return;
        currentLanguage = btn.getAttribute('data-lang');
        renderLanguagePills();
        renderBooks();
      });
    }

    // Search input
    var searchInput = document.getElementById('hkmBookstoreSearchInput');
    if (searchInput) {
      searchInput.addEventListener('input', function () {
        currentSearchQuery = this.value;
        renderBooks();
      });
    }

    // Sort select
    var sortSelect = document.getElementById('hkmBookstoreSortSelect');
    if (sortSelect) {
      sortSelect.addEventListener('change', function () {
        currentSort = this.value;
        renderBooks();
      });
    }
  }

  window.resetBookstoreFilters = function () {
    currentCategory = 'All';
    currentLevel = 'All';
    currentLanguage = 'All';
    currentSearchQuery = '';
    currentSort = 'featured';

    var searchInput = document.getElementById('hkmBookstoreSearchInput');
    if (searchInput) searchInput.value = '';
    var sortSelect = document.getElementById('hkmBookstoreSortSelect');
    if (sortSelect) sortSelect.value = 'featured';

    renderCategoryTabs();
    renderLevelPills();
    renderLanguagePills();
    renderBooks();
  };

  // Open rich Book Details / Look Inside Modal
  window.openBookDetailModal = function (bookId) {
    var book = BOOKS_DATA.find(function (b) { return b.id === bookId; });
    if (!book) return;

    var modalEl = document.getElementById('hkmBookDetailModal');
    if (!modalEl) return;

    document.getElementById('hkmModalBookTitle').textContent = book.title;
    document.getElementById('hkmModalBookSubtitle').textContent = book.subtitle || '';
    document.getElementById('hkmModalBookAuthor').textContent = book.author;
    document.getElementById('hkmModalBookPrice').textContent = '₹ ' + book.price.toLocaleString('en-IN');
    document.getElementById('hkmModalBookLang').textContent = book.language;
    document.getElementById('hkmModalBookPages').textContent = book.pages ? (book.pages + ' pages') : 'Canonical Edition';
    document.getElementById('hkmModalBookPublisher').textContent = book.publisher || 'The Bhaktivedanta Book Trust';
    document.getElementById('hkmModalBookIsbn').textContent = book.isbn || 'BBT Authorized';
    document.getElementById('hkmModalBookDesc').textContent = book.description;

    var imgEl = document.getElementById('hkmModalBookCover');
    if (imgEl) {
      imgEl.src = book.coverImage;
      imgEl.alt = book.title;
    }

    // What you will learn
    var learnWrap = document.getElementById('hkmModalBookLearn');
    if (learnWrap) {
      if (book.whatYouWillLearn && book.whatYouWillLearn.length > 0) {
        learnWrap.innerHTML = '<h6 class="fw-bold text-dark mb-2"><i class="fas fa-lightbulb text-warning me-2"></i>Key Spiritual Insights:</h6>' +
          '<ul class="small text-muted ps-3 mb-3">' +
          book.whatYouWillLearn.map(function (item) { return '<li class="mb-1">' + item + '</li>'; }).join('') +
          '</ul>';
      } else {
        learnWrap.innerHTML = '';
      }
    }

    // Included Books (for combos / sets)
    var incWrap = document.getElementById('hkmModalBookIncluded');
    if (incWrap) {
      if (book.includedBooks && book.includedBooks.length > 0) {
        incWrap.innerHTML = '<h6 class="fw-bold text-dark mb-2"><i class="fas fa-layer-group text-primary me-2"></i>Included in this Collection:</h6>' +
          '<div class="row g-2 mb-3">' +
          book.includedBooks.map(function (ib) {
            return '<div class="col-md-6"><div class="p-2 border rounded bg-light small">' +
              '<strong>' + ib.title + '</strong><br><span class="text-muted">' + ib.author + ' (' + ib.pages + ' pages)</span></div></div>';
          }).join('') +
          '</div>';
      } else {
        incWrap.innerHTML = '';
      }
    }

    // Sample Chapter excerpt
    var sampleWrap = document.getElementById('hkmModalBookSample');
    if (sampleWrap) {
      if (book.sampleChapters && book.sampleChapters.length > 0) {
        var sc = book.sampleChapters[0];
        sampleWrap.innerHTML = '<div class="p-3 border rounded bg-white mt-2" style="border-left: 4px solid #f5861f !important;">' +
          '<h6 class="fw-bold text-dark mb-1"><i class="fas fa-quote-left text-warning me-2"></i>Look Inside Excerpt: ' + sc.title + '</h6>' +
          (sc.pages && sc.pages.length > 0 ? '<p class="small text-muted mb-0 fst-italic">"' + sc.pages[0].content + '"</p>' : '') +
          '</div>';
      } else {
        sampleWrap.innerHTML = '';
      }
    }

    // Action buttons in modal
    var waBtn = document.getElementById('hkmModalBookWaBtn');
    if (waBtn) {
      var waMsg = encodeURIComponent("Hare Krishna! I would like to order \"" + book.title + "\" (₹ " + book.price + ") from HKM Guwahati Bookstore. Please share payment & delivery details.");
      waBtn.href = "https://wa.me/917099039770?text=" + waMsg;
    }

    var buyBtn = document.getElementById('hkmModalBookBuyBtn');
    if (buyBtn) {
      buyBtn.onclick = function () {
        if (window.bootstrap && bootstrap.Modal) {
          var bModal = bootstrap.Modal.getInstance(modalEl);
          if (bModal) bModal.hide();
        }
        setTimeout(function () {
          buyBookOnline(book.id);
        }, 250);
      };
    }

    if (window.bootstrap && bootstrap.Modal) {
      var modalInst = bootstrap.Modal.getOrCreateInstance(modalEl);
      modalInst.show();
    }
  };

  // Toggle Wishlist on Book Card or Inside Checkout
  window.toggleBookWishlist = function (bookId, ev) {
    if (ev && ev.stopPropagation) ev.stopPropagation();
    var idx = wishlistIds.indexOf(bookId);
    if (idx === -1) {
      wishlistIds.push(bookId);
    } else {
      wishlistIds.splice(idx, 1);
    }
    saveStoreState();
    renderBooks();
    if (document.getElementById('hkmBookCheckoutModal') && document.getElementById('hkmBookCheckoutModal').classList.contains('show')) {
      renderCheckoutModalContent();
    }
  };

  // Add item to Cart (or increment if already present)
  window.addToBookCart = function (bookId, incrementIfExists) {
    var book = BOOKS_DATA.find(function (b) { return b.id === bookId; });
    if (!book) return;
    var existing = cartItems.find(function (item) { return item.id === bookId; });
    if (existing) {
      if (incrementIfExists) existing.qty = (existing.qty || 1) + 1;
    } else {
      cartItems.push({ id: bookId, qty: 1 });
    }
    saveStoreState();
    renderCheckoutModalContent();
  };

  window.updateCartQty = function (bookId, delta) {
    var existing = cartItems.find(function (item) { return item.id === bookId; });
    if (!existing) return;
    existing.qty = (existing.qty || 1) + delta;
    if (existing.qty <= 0) {
      cartItems = cartItems.filter(function (item) { return item.id !== bookId; });
    }
    saveStoreState();
    renderCheckoutModalContent();
  };

  window.removeFromCart = function (bookId) {
    cartItems = cartItems.filter(function (item) { return item.id !== bookId; });
    saveStoreState();
    renderCheckoutModalContent();
  };

  window.moveWishlistToCart = function (bookId) {
    addToBookCart(bookId, true);
  };

  // Launch Bookstore Cart & Checkout Overlay on clicking "Buy Online"
  window.buyBookOnline = function (bookId) {
    addToBookCart(bookId, false);
    openBookCheckoutModal('cart');
  };

  window.openBookCheckoutModal = function (focusSection) {
    var modalEl = document.getElementById('hkmBookCheckoutModal');
    if (!modalEl) return;

    renderCheckoutModalContent();

    if (window.bootstrap && bootstrap.Modal) {
      var modalInst = bootstrap.Modal.getOrCreateInstance(modalEl);
      modalInst.show();
    } else {
      modalEl.classList.add('show');
      modalEl.style.display = 'block';
    }

    if (focusSection === 'wishlist') {
      setTimeout(function () {
        var wEl = document.getElementById('hkmCheckoutWishlistSection');
        if (wEl) wEl.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      }, 250);
    }
  };

  function getCartTotalAmount() {
    return cartItems.reduce(function (sum, item) {
      var b = BOOKS_DATA.find(function (bk) { return bk.id === item.id; });
      return sum + (b ? b.price * (item.qty || 1) : 0);
    }, 0);
  }

  window.renderCheckoutModalContent = function () {
    var cartWrap = document.getElementById('hkmCheckoutCartList');
    var wishWrap = document.getElementById('hkmCheckoutWishlistList');
    var relWrap = document.getElementById('hkmCheckoutRelatedList');
    var totalEl = document.getElementById('hkmCheckoutCartTotal');
    var btnTotalEl = document.getElementById('hkmCheckoutPayAmt');
    var cartCountEl = document.getElementById('hkmCheckoutCartItemCount');
    var wishCountEl = document.getElementById('hkmCheckoutWishCount');

    var totalAmt = getCartTotalAmount();
    var totalQty = cartItems.reduce(function (s, i) { return s + (i.qty || 1); }, 0);

    if (totalEl) totalEl.textContent = '₹ ' + totalAmt.toLocaleString('en-IN');
    if (btnTotalEl) btnTotalEl.textContent = '₹ ' + totalAmt.toLocaleString('en-IN');
    if (cartCountEl) cartCountEl.textContent = totalQty;
    if (wishCountEl) wishCountEl.textContent = wishlistIds.length;

    // 1. Render Cart Items
    if (cartWrap) {
      if (cartItems.length === 0) {
        cartWrap.innerHTML = '<div class="text-center py-4 bg-light rounded-3 border border-dashed">' +
          '<i class="fas fa-shopping-basket text-muted fs-2 mb-2"></i>' +
          '<p class="small text-muted mb-0">Your cart is currently empty. Add books from below or your wishlist.</p>' +
          '</div>';
      } else {
        cartWrap.innerHTML = cartItems.map(function (item) {
          var book = BOOKS_DATA.find(function (b) { return b.id === item.id; });
          if (!book) return '';
          var lineTotal = book.price * (item.qty || 1);
          return '<div class="p-2 mb-2 bg-white rounded-3 border shadow-xs" style="overflow: hidden; max-width: 100%;">' +
            '<div class="d-flex align-items-center gap-2">' +
              '<img src="' + book.coverImage + '" alt="' + book.title + '" style="width: 44px; height: 58px; object-fit: contain; background: #fff8f0; border-radius: 6px; padding: 2px; flex-shrink: 0;">' +
              '<div class="flex-grow-1 min-w-0" style="overflow: hidden;">' +
                '<div class="fw-bold text-dark text-truncate" style="font-size: 13.5px;" title="' + book.title + '">' + book.title + '</div>' +
                '<div class="small text-muted" style="font-size: 11.5px;">' + book.language + ' &bull; ₹ ' + book.price.toLocaleString('en-IN') + ' each</div>' +
                '<div class="d-flex align-items-center justify-content-between gap-2 mt-1 flex-wrap">' +
                  '<div class="btn-group btn-group-sm" role="group">' +
                    '<button type="button" class="btn btn-outline-secondary px-2 py-0" onclick="updateCartQty(\'' + book.id + '\', -1)">-</button>' +
                    '<span class="btn btn-light border px-2 py-0 fw-bold disabled" style="color: #1e293b; opacity: 1;">' + item.qty + '</span>' +
                    '<button type="button" class="btn btn-outline-secondary px-2 py-0" onclick="updateCartQty(\'' + book.id + '\', 1)">+</button>' +
                  '</div>' +
                  '<div class="d-flex align-items-center gap-2 ms-auto">' +
                    '<span class="fw-bold text-danger small">₹ ' + lineTotal.toLocaleString('en-IN') + '</span>' +
                    '<button type="button" class="btn btn-sm text-danger p-0" onclick="removeFromCart(\'' + book.id + '\')" title="Remove"><i class="fas fa-trash-alt"></i></button>' +
                  '</div>' +
                '</div>' +
              '</div>' +
            '</div>' +
          '</div>';
        }).join('');
      }
    }

    // 2. Render Wishlist Items
    if (wishWrap) {
      if (wishlistIds.length === 0) {
        wishWrap.innerHTML = '<div class="small text-muted py-2 px-3 bg-light rounded border">Tap the <i class="fas fa-heart text-danger"></i> icon on any book card to save items to your wishlist.</div>';
      } else {
        wishWrap.innerHTML = wishlistIds.map(function (wId) {
          var book = BOOKS_DATA.find(function (b) { return b.id === wId; });
          if (!book) return '';
          var inCart = cartItems.some(function (c) { return c.id === wId; });
          return '<div class="d-flex align-items-center gap-2 p-2 mb-2 bg-white rounded-3 border" style="overflow: hidden; max-width: 100%;">' +
            '<img src="' + book.coverImage + '" alt="' + book.title + '" style="width: 38px; height: 48px; object-fit: contain; background: #fff8f0; border-radius: 4px; flex-shrink: 0;">' +
            '<div class="flex-grow-1 min-w-0" style="overflow: hidden;">' +
              '<div class="fw-bold text-dark text-truncate" style="font-size: 13px;" title="' + book.title + '">' + book.title + '</div>' +
              '<div class="small text-danger fw-bold">₹ ' + book.price.toLocaleString('en-IN') + '</div>' +
            '</div>' +
            '<button type="button" class="btn btn-sm ' + (inCart ? 'btn-outline-success' : 'btn-warning text-white') + ' fw-bold px-2 py-1" style="font-size: 11.5px; white-space: nowrap; flex-shrink: 0;" onclick="moveWishlistToCart(\'' + book.id + '\')">' +
              (inCart ? '<i class="fas fa-plus"></i> Add 1' : '<i class="fas fa-cart-plus"></i> Add to Cart') +
            '</button>' +
            '<button type="button" class="btn btn-sm text-muted p-1 flex-shrink-0" onclick="toggleBookWishlist(\'' + book.id + '\')" title="Remove from Wishlist"><i class="fas fa-times"></i></button>' +
          '</div>';
        }).join('');
      }
    }

    // 3. Render Relatable Products (same category/language or bestsellers not in cart)
    if (relWrap) {
      var cartIds = cartItems.map(function (c) { return c.id; });
      var primaryBook = cartItems.length > 0 ? BOOKS_DATA.find(function (b) { return b.id === cartItems[0].id; }) : null;
      var candidates = BOOKS_DATA.filter(function (b) { return cartIds.indexOf(b.id) === -1; });
      candidates.sort(function (a, b) {
        var scoreA = (primaryBook && a.category === primaryBook.category ? 3 : 0) + (primaryBook && a.language === primaryBook.language ? 2 : 0) + (a.isBestSeller ? 1 : 0);
        var scoreB = (primaryBook && b.category === primaryBook.category ? 3 : 0) + (primaryBook && b.language === primaryBook.language ? 2 : 0) + (b.isBestSeller ? 1 : 0);
        return scoreB - scoreA;
      });
      var related = candidates.slice(0, 3);
      relWrap.innerHTML = related.map(function (book) {
        return '<div class="col-12 col-sm-4">' +
          '<div class="p-2 bg-white rounded-3 border h-100 d-flex flex-column" style="overflow: hidden; max-width: 100%;">' +
            '<div class="d-flex align-items-center gap-2 mb-2" style="min-width: 0; overflow: hidden;">' +
              '<img src="' + book.coverImage + '" alt="' + book.title + '" style="width: 38px; height: 50px; object-fit: contain; background: #fff8f0; border-radius: 4px; flex-shrink: 0;">' +
              '<div style="min-width: 0; flex: 1 1 auto; overflow: hidden;">' +
                '<div class="fw-bold text-dark text-truncate" style="font-size: 12px; max-width: 100%;" title="' + book.title + '">' + book.title + '</div>' +
                '<div class="small text-muted" style="font-size: 11px;">' + book.language + '</div>' +
                '<div class="fw-bold text-danger" style="font-size: 12.5px;">₹ ' + book.price.toLocaleString('en-IN') + '</div>' +
              '</div>' +
            '</div>' +
            '<button type="button" class="btn btn-sm btn-outline-warning fw-bold w-100 mt-auto py-1" style="font-size: 11.5px; color: #ea580c; border-color: #ea580c;" onclick="addToBookCart(\'' + book.id + '\', false)">' +
              '<i class="fas fa-plus me-1"></i> Add to Cart' +
            '</button>' +
          '</div>' +
        '</div>';
      }).join('');
    }
  };

  window.handleBookCheckoutSubmit = function (event) {
    event.preventDefault();
    if (cartItems.length === 0) {
      alert('Your cart is empty. Please add at least one book before proceeding to payment.');
      return false;
    }

    var name = (document.getElementById('hkmCheckoutName').value || '').trim();
    var email = (document.getElementById('hkmCheckoutEmail').value || '').trim();
    var contact = (document.getElementById('hkmCheckoutContact').value || '').trim();
    var address = (document.getElementById('hkmCheckoutAddress').value || '').trim();

    if (!name) { alert('Please enter your Full Name.'); return false; }
    if (!email) { alert('Please enter your Email Address.'); return false; }
    if (!contact || contact.length < 10) { alert('Please enter a valid 10-digit Contact Number.'); return false; }
    if (!address || address.length < 6) { alert('Please enter your complete Delivery Address.'); return false; }

    var totalAmt = getCartTotalAmount();
    var summary = cartItems.map(function (item) {
      var b = BOOKS_DATA.find(function (bk) { return bk.id === item.id; });
      return b ? (b.title + ' x' + item.qty) : '';
    }).filter(Boolean).join(', ');

    if (typeof triggerRazorpayCheckout === 'function') {
      triggerRazorpayCheckout({
        name: name,
        email: email,
        contact: contact,
        address: address,
        amount: totalAmt,
        seva: 'Vedic Bookstore Order: ' + summary
      });
    } else {
      alert('Proceeding to payment of ₹ ' + totalAmt.toLocaleString('en-IN') + ' for: ' + summary);
    }
    return false;
  };

  // Auto initialize on DOM ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initBookstore);
  } else {
    initBookstore();
  }
})();
