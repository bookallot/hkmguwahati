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

  /**
   * Save a completed donation to Firebase Realtime Database `donations` node (public-safe fields only).
   */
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

  /**
   * Listen in real-time to recent contributors for a specific seva (or all if sevaType is empty).
   */
  function listenRecentContributors(sevaType, containerId, limitCount) {
    var db = initFirebase();
    var container = document.getElementById(containerId);
    if (!db || !container) return null;

    var ref = db.ref('donations').orderByChild('createdAt').limitToLast(limitCount || 15);
    return ref.on('value', function (snapshot) {
      var items = [];
      snapshot.forEach(function (child) {
        var d = child.val();
        if (!sevaType || d.seva === sevaType) {
          items.push(d);
        }
      });
      items.reverse();
      if (!items.length) return;
      var html = '';
      items.slice(0, limitCount || 10).forEach(function (d) {
        var amt = Number(d.amount || 0).toLocaleString('en-IN');
        html += '<div class="d-flex justify-content-between align-items-center py-2 border-bottom">' +
          '<div><strong>' + (d.name || 'Devotee') + '</strong><br><small class="text-muted">' + (d.seva || 'Seva') + '</small></div>' +
          '<span class="badge bg-success rounded-pill px-3 py-2">₹ ' + amt + '</span>' +
          '</div>';
      });
      container.innerHTML = html;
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
