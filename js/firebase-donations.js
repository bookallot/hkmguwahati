/**
 * HKM Guwahati - Firebase Real-Time Donations & Recent Contributors
 * Project: hkmguwahati-org
 */
(function (window) {
  'use strict';

  var _rtdb = null;

  function initFirebase() {
    if (_rtdb) return _rtdb;
    if (!window.firebase || !window.HKM_FIREBASE_CONFIG || !window.HKM_FIREBASE_CONFIG.apiKey) {
      return null;
    }
    try {
      if (!firebase.apps.length) {
        firebase.initializeApp(window.HKM_FIREBASE_CONFIG);
      }
      if (typeof firebase.database === 'function' && window.HKM_FIREBASE_CONFIG.databaseURL) {
        _rtdb = firebase.database();
      }
      return _rtdb;
    } catch (e) {
      console.warn('[HKM Firebase] Init skipped:', e.message);
      return null;
    }
  }

  function recordDonationToFirebase(donation) {
    var db = initFirebase();
    if (!db || !donation) return Promise.resolve(false);

    var safeName = String(donation.name || 'Devotee').trim();
    var seva = String(donation.seva || 'General Donation').trim();
    var amount = Number(donation.amount) || 0;
    var receiptRef = String(donation.receiptRef || '').trim();

    return db.ref('donations').push({
      name: safeName,
      seva: seva,
      amount: amount,
      receiptRef: receiptRef,
      createdAt: firebase.database.ServerValue.TIMESTAMP
    }).then(function () {
      return true;
    }).catch(function (err) {
      console.warn('[HKM Firebase] Write failed:', err.message);
      return false;
    });
  }

  function formatRelativeTime(ts) {
    if (!ts) return 'Recently';
    var diff = Math.max(0, Date.now() - Number(ts));
    var mins = Math.floor(diff / 60000);
    if (mins < 1) return 'Just now';
    if (mins < 60) return mins + ' min' + (mins > 1 ? 's' : '') + ' ago';
    var hrs = Math.floor(mins / 60);
    if (hrs < 24) return hrs + ' hour' + (hrs > 1 ? 's' : '') + ' ago';
    var days = Math.floor(hrs / 24);
    if (days < 7) return days + ' day' + (days > 1 ? 's' : '') + ' ago';
    var weeks = Math.floor(days / 7);
    return weeks + ' week' + (weeks > 1 ? 's' : '') + ' ago';
  }

  function renderContributorCards(items, container, sortMode, limitCount) {
    if (!items || !items.length) return;
    var sorted = items.slice();
    if (sortMode === 'generous') {
      sorted.sort(function (a, b) { return (Number(b.amount) || 0) - (Number(a.amount) || 0); });
    } else {
      sorted.sort(function (a, b) { return (Number(b.createdAt) || 0) - (Number(a.createdAt) || 0); });
    }

    var html = '<div class="row g-3 justify-content-center">';
    sorted.slice(0, limitCount || 9).forEach(function (d, idx) {
      var name = String(d.name || 'Devotee').trim();
      var initial = name.charAt(0).toUpperCase() || 'D';
      var amt = Number(d.amount || 0).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
      var seva = String(d.seva || 'Seva').trim();
      var timeStr = formatRelativeTime(d.createdAt);

      html += '<div class="col-lg-4 col-md-6 col-12">' +
        '<div class="bg-white rounded-3 shadow-sm p-3 h-100 text-start" style="border: 1px solid #f1f5f9; border-top: 3px solid #f5861f;">' +
          '<div class="d-flex align-items-start gap-3 pb-3 border-bottom">' +
            '<div class="position-relative flex-shrink-0">' +
              '<div class="rounded-circle d-flex align-items-center justify-content-center fw-bold text-white" style="width:46px;height:46px;background:linear-gradient(135deg,#f5861f,#ea580c);font-size:18px;">' + initial + '</div>' +
              '<span class="position-absolute bottom-0 end-0 badge rounded-pill bg-warning text-dark border border-white" style="font-size:10px;padding:2px 5px;">' + (idx + 1) + '</span>' +
            '</div>' +
            '<div class="flex-grow-1 min-w-0">' +
              '<div class="fw-bold text-dark text-truncate" style="font-size:15px;">' + name + '</div>' +
              '<div class="fw-bold" style="color:#ea580c;font-size:15px;">₹' + amt + '</div>' +
              '<span class="badge rounded-pill mt-1" style="background:#fff7ed;color:#ea580c;border:1px solid #fed7aa;font-size:11px;font-weight:600;">New Seva</span>' +
            '</div>' +
          '</div>' +
          '<div class="pt-2 small" style="color:#c2410c;font-weight:600;">' +
            '<i class="fas fa-hand-holding-heart me-1"></i> ' + seva +
          '</div>' +
          '<div class="text-muted mt-1" style="font-size:11.5px;"><i class="far fa-clock me-1"></i> ' + timeStr + '</div>' +
        '</div>' +
      '</div>';
    });
    html += '</div>';
    container.innerHTML = html;
  }

  function listenRecentContributors(sevaType, containerId, limitCount) {
    var db = initFirebase();
    var container = document.getElementById(containerId);
    if (!db || !container) return null;

    var currentSort = 'latest';
    var cachedItems = [];

    var latestBtn = document.getElementById('contribSortLatest');
    var generousBtn = document.getElementById('contribSortGenerous');

    function updateSortButtons() {
      if (latestBtn && generousBtn) {
        if (currentSort === 'latest') {
          latestBtn.style.background = 'linear-gradient(135deg,#f5861f,#ea580c)';
          latestBtn.style.color = '#ffffff';
          latestBtn.style.borderColor = '#ea580c';
          generousBtn.style.background = '#ffffff';
          generousBtn.style.color = '#334155';
          generousBtn.style.borderColor = '#e2e8f0';
        } else {
          generousBtn.style.background = 'linear-gradient(135deg,#f5861f,#ea580c)';
          generousBtn.style.color = '#ffffff';
          generousBtn.style.borderColor = '#ea580c';
          latestBtn.style.background = '#ffffff';
          latestBtn.style.color = '#334155';
          latestBtn.style.borderColor = '#e2e8f0';
        }
      }
    }

    if (latestBtn) {
      latestBtn.addEventListener('click', function () {
        currentSort = 'latest';
        updateSortButtons();
        renderContributorCards(cachedItems, container, currentSort, limitCount);
      });
    }
    if (generousBtn) {
      generousBtn.addEventListener('click', function () {
        currentSort = 'generous';
        updateSortButtons();
        renderContributorCards(cachedItems, container, currentSort, limitCount);
      });
    }

    var ref = db.ref('donations').orderByChild('createdAt').limitToLast(50);
    return ref.on('value', function (snapshot) {
      cachedItems = [];
      snapshot.forEach(function (child) {
        var d = child.val();
        if (!sevaType || d.seva === sevaType) {
          cachedItems.push(d);
        }
      });
      renderContributorCards(cachedItems, container, currentSort, limitCount);
    }, function (err) {
      console.warn('[HKM Firebase] Listener error:', err.message);
    });
  }

  window.HKMFirebase = {
    init: initFirebase,
    recordDonation: recordDonationToFirebase,
    listenRecentContributors: listenRecentContributors
  };
})(window);
