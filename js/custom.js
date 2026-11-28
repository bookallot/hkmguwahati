if (typeof jQuery !== "undefined") {
  (function ($) {
    "use strict";
    ///=============  Background Image  =============\\\
    $("[data-background]").each(function () {
      $(this).css(
        "background-image",
        "url(" + $(this).attr("data-background") + ")"
      );
    });
    ///=============  Search Icon  =============\\\
    $(".header__area-menubar-right-box-search-icon.open").on(
      "click",
      function () {
        $(".header__area-menubar-right-box-search-box")
          .fadeIn()
          .addClass("active");
      }
    );
    $(".header__area-menubar-right-box-search-box-icon").on("click", function () {
      $(this).fadeIn().removeClass("active");
    });
    $(".header__area-menubar-right-box-search-box-icon i").on(
      "click",
      function () {
        $(".header__area-menubar-right-box-search-box")
          .fadeOut()
          .removeClass("active");
      }
    );
    $(".header__area-menubar-right-box-search-box form").on(
      "click",
      function (e) {
        e.stopPropagation();
      }
    );
    ///=============  Sidebar Popup  =============\\\
    $(".header__area-menubar-right-sidebar-popup-icon").on("click", function () {
      $(".header__area-menubar-right-sidebar-popup").addClass("active");
    });
    $(".header__area-menubar-right-sidebar-popup .sidebar-close-btn").on(
      "click",
      function () {
        $(".header__area-menubar-right-sidebar-popup").removeClass("active");
      }
    );
    $(".header__area-menubar-right-sidebar-popup-icon").on("click", function () {
      $(".sidebar-overlay").addClass("show");
    });
    $(".header__area-menubar-right-sidebar-popup .sidebar-close-btn").on(
      "click",
      function () {
        $(".sidebar-overlay").removeClass("show");
      }
    );
    ///=============  Responsive Menu  =============\\\
    if (typeof $.fn.meanmenu === "function") {
      $(".menu-responsive").meanmenu({
        meanMenuContainer: ".responsive-menu",
        meanScreenWidth: "991",
        meanMenuOpen: "<span></span><span></span><span></span>",
        meanMenuClose: '<i class="fal fa-times"></i>',
      });
    }
    ///=============  Header Sticky  =============\\\
    $(window).on("scroll", function () {
      var scrollDown = $(window).scrollTop();
      if (scrollDown < 135) {
        $(".header__sticky").removeClass("header__sticky-sticky-menu");
      } else {
        $(".header__sticky").addClass("header__sticky-sticky-menu");
      }
    });
    ///=============  CounterUp  =============\\\
    if (typeof $.fn.counterUp === "function") {
      var counter = $(".counter");
      counter.counterUp({
        time: 2500,
        delay: 100,
      });
    }
    ///=============  Theme Loader  =============\\\
    $(window).on("load", function () {
      $(".theme-loader").fadeOut(500);
    });
    ///============= Scroll To Top =============\\\
    var scrollPath = document.querySelector(".scroll-up path");
    if (scrollPath) {
      var pathLength = scrollPath.getTotalLength();
      scrollPath.style.transition = scrollPath.style.WebkitTransition = "none";
      scrollPath.style.strokeDasharray = pathLength + " " + pathLength;
      scrollPath.style.strokeDashoffset = pathLength;
      scrollPath.getBoundingClientRect();
      scrollPath.style.transition = scrollPath.style.WebkitTransition =
        "stroke-dashoffset 10ms linear";
      var updatescroll = function () {
        var scroll = $(window).scrollTop();
        var height = $(document).height() - $(window).height();
        var scroll = pathLength - (scroll * pathLength) / height;
        scrollPath.style.strokeDashoffset = scroll;
      };
      updatescroll();
      $(window).scroll(updatescroll);
      var offset = 50;
      var duration = 950;
      jQuery(window).on("scroll", function () {
        if (jQuery(this).scrollTop() > offset) {
          jQuery(".scroll-up").addClass("active-scroll");
        } else {
          jQuery(".scroll-up").removeClass("active-scroll");
        }
      });
      jQuery(".scroll-up").on("click", function (event) {
        event.preventDefault();
        jQuery("html, body").animate(
          {
            scrollTop: 0,
          },
          duration
        );
        return false;
      });
    }
    ///=============  Isotope  =============\\\
    $(window).on("load", function () {
      if (typeof $.fn.isotope === "function") {
        var $grid = $(".conbix__filter-active").isotope();
        $(".conbix__filter-button").on("click", "button", function () {
          var filterValue = $(this).attr("data-filter");
          $grid.isotope({
            filter: filterValue,
          });
        });
        $(".conbix__filter-button").on("click", "button", function () {
          $(this).siblings(".active").removeClass("active");
          $(this).addClass("active");
        });
      }
    });
  })(jQuery);
}


/* ============= HKM Universal Navigation Dropdowns & Links ============= */
if (typeof jQuery !== "undefined") {
  jQuery(document).ready(function ($) {
  // Desktop hover support
  $('.hkm-nav-menu > li.dropdown').hover(
    function () {
      $(this).find('> .dropdown-menu').stop(true, true).css({'display': 'block', 'opacity': 1, 'visibility': 'visible'});
    },
    function () {
      $(this).find('> .dropdown-menu').stop(true, true).css({'display': 'none', 'opacity': 0, 'visibility': 'hidden'});
    }
  );

  // Submenu flyout hover
  $('.hkm-nav-menu .dropdown-submenu').hover(
    function () {
      $(this).find('> .sub-menu, > .dropdown-menu').stop(true, true).css({'display': 'block', 'opacity': 1, 'visibility': 'visible'});
    },
    function () {
      $(this).find('> .sub-menu, > .dropdown-menu').stop(true, true).css({'display': 'none', 'opacity': 0, 'visibility': 'hidden'});
    }
  );

  // Click handler: ensure clicking any dropdown link navigates to its destination
  $('.hkm-nav-menu a').on('click', function (e) {
    var href = $(this).attr('href');
    if ($(this).parent().hasClass('dropdown-submenu') && $(window).width() < 992) {
      e.preventDefault();
      $(this).siblings('.sub-menu, .dropdown-menu').toggle();
      return;
    }
    if (href && href !== '#' && !href.startsWith('javascript:')) {
      window.location.href = href;
    }
  });
  });
}

/* HKM Initiatives Carousel Initialization (8s Autoplay, 3 Cards Visible) */
(function() {
  function initHkmInitiativesSlider() {
    if (typeof Swiper !== 'undefined' && document.querySelector('.hkm-initiatives-slider')) {
      new Swiper('.hkm-initiatives-slider', {
        slidesPerView: 1,
        spaceBetween: 24,
        loop: true,
        autoplay: {
          delay: 8000,
          disableOnInteraction: false,
          pauseOnMouseEnter: true
        },
        pagination: {
          el: '.hkm-init-pagination',
          clickable: true,
        },
        navigation: {
          nextEl: '.hkm-init-next',
          prevEl: '.hkm-init-prev',
        },
        breakpoints: {
          576: {
            slidesPerView: 2,
            spaceBetween: 20,
          },
          992: {
            slidesPerView: 3,
            spaceBetween: 24,
          }
        }
      });
    }
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initHkmInitiativesSlider);
  } else {
    initHkmInitiativesSlider();
  }
})();

/* ========================================================
   HKM GUWAHATI - RAZORPAY DONATION SYSTEM (Reference 1 Style)
   ======================================================== */

// Standard Amount Options: 5001, 11000, 21000, Custom Amount
// Standard Amounts: 5001, 11000, 21000, Custom Amount
var HKM_STANDARD_AMOUNTS = [
  { val: 5001, label: "₹ 5,001" },
  { val: 11000, label: "₹ 11,000" },
  { val: 21000, label: "₹ 21,000" }
];

// Scoped Category Definitions with Category-Specific Amounts
var HKM_SEVA_CATALOG = {
  "homepage": {
    "title": "Temple Sevas (Home Page)",
    "options": [
      { name: "Annadanam Seva", amt: 2500 },
      { name: "Brick Seva", amt: 5000 },
      { name: "Nitya Sevas", amt: 5100 },
      { name: "Narasimha Havan Seva", amt: 5100 }
    ],
    "amounts": [
      { val: 2500, label: "₹ 2,500 (Annadanam Seva / 50 Meals)" },
      { val: 5000, label: "₹ 5,000 (Brick Seva / 10 Bricks)" },
      { val: 5100, label: "₹ 5,100 (Nitya Sevas / Darshan & Narasimha Havan / Sankalpa)" }
    ]
  },
  "nitya": {
    "title": "Nitya Seva",
    "options": [
      { name: "Mangal Aarti", amt: 1100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Sandhya Aarti", amt: 11000 },
      { name: "Palaki Seva", amt: 2500 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (Mangal Aarti)" },
      { val: 2100, label: "₹ 2,100 (Shringar Aarti)" },
      { val: 2500, label: "₹ 2,500 (Palaki Seva)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti)" },
      { val: 11000, label: "₹ 11,000 (Sandhya Aarti)" }
    ]
  },
  "nitya-page": {
    "title": "Nitya Sevas",
    "options": [
      { name: "Sri Narasimha Havan Seva", amt: 5100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Palaki Seva", amt: 2500 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Shringar Aarti)" },
      { val: 2500, label: "₹ 2,500 (Palaki Seva)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti / Narasimha Havan)" }
    ]
  },
  "special": {
    "title": "Special Seva",
    "options": [
      { name: "Narasimha Havan Seva", amt: 5100 },
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Festival Seva", amt: 5100 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 5100, label: "₹ 5,100 (Narasimha Havan / Festival Seva)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa Special Seva)" }
    ]
  },
  "charitable": {
    "title": "Charitable Seva",
    "options": [
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "Gokul School (Support Education)", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam / Hospital Meals)" },
      { val: 2000, label: "₹ 2,000 (25 Plates Annadanam)" },
      { val: 5001, label: "₹ 5,001 (Sponsor Education / Study Material)" },
      { val: 11000, label: "₹ 11,000 (Gokul School Education / Brick Seva)" }
    ]
  },
  "education": {
    "title": "Support Education (Gokul School)",
    "options": [
      { name: "Sponsor Complete Education for one Year", amt: 11000 },
      { name: "Sponsor Meals for one Year", amt: 11000 },
      { name: "Sponsor Study Material for one Year", amt: 5001 },
      { name: "Sponsor Uniform for one Year", amt: 5001 },
      { name: "Gokul School General Support", amt: 21000 }
    ],
    "amounts": [
      { val: 1500, label: "₹ 1,500 (Sponsor Uniform)" },
      { val: 2000, label: "₹ 2,000 (Sponsor Study Material)" },
      { val: 5001, label: "₹ 5,001 (Study Material & Uniform)" },
      { val: 11000, label: "₹ 11,000 (Complete Education / Meals for 1 Year)" },
      { val: 21000, label: "₹ 21,000 (Gokul School General Support)" }
    ]
  },
  "annadanam": {
    "title": "Annadanam Seva",
    "options": [
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "25 Plates Annadanam", amt: 2000 },
      { name: "50 Plates Annadanam", amt: 4000 },
      { name: "100 Plates Annadanam", amt: 8000 },
      { name: "One Day Full Annadanam", amt: 15000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (10 Plates Annadanam)" },
      { val: 2000, label: "₹ 2,000 (25 Plates Annadanam)" },
      { val: 4000, label: "₹ 4,000 (50 Plates Annadanam)" },
      { val: 8000, label: "₹ 8,000 (100 Plates Annadanam)" },
      { val: 15000, label: "₹ 15,000 (Full Day Annadanam)" }
    ]
  },
  "ekadashi": {
    "title": "Ekadashi Seva",
    "options": [
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Ekadashi Arati Seva", amt: 1100 },
      { name: "Ekadashi Annadanam Seva", amt: 2500 },
      { name: "Ekadashi Geeta-Daan Seva", amt: 1000 }
    ],
    "amounts": [
      { val: 1000, label: "₹ 1,000 (Ekadashi Geeta-Daan)" },
      { val: 1100, label: "₹ 1,100 (Ekadashi Arati Seva)" },
      { val: 2100, label: "₹ 2,100 (Ekadashi Bhog Seva)" },
      { val: 2500, label: "₹ 2,500 (Ekadashi Annadanam)" }
    ]
  },
  "brick": {
    "title": "Brick & Construction Seva",
    "options": [
      { name: "1 Brick Donation", amt: 1100 },
      { name: "5 Bricks Donation", amt: 5500 },
      { name: "10 Bricks Donation", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 },
      { name: "Silver Brick Sponsor", amt: 25000 },
      { name: "Gold Brick Sponsor", amt: 51000 }
    ],
    "amounts": [
      { val: 1100, label: "₹ 1,100 (1 Brick Donation)" },
      { val: 5500, label: "₹ 5,500 (5 Bricks Donation)" },
      { val: 11000, label: "₹ 11,000 (10 Bricks / Gokul School)" },
      { val: 25000, label: "₹ 25,000 (Silver Sponsor)" },
      { val: 51000, label: "₹ 51,000 (Gold Sponsor)" }
    ]
  },
  "havan": {
    "title": "Special Havan Seva",
    "options": [
      { name: "Sri Narasimha Havan Seva", amt: 5100 },
      { name: "Maha Sankalpa Narasimha Havan", amt: 11000 },
      { name: "Daily Havan Puja", amt: 2100 }
    ],
    "amounts": [
      { val: 2100, label: "₹ 2,100 (Daily Havan Puja)" },
      { val: 5100, label: "₹ 5,100 (Sri Narasimha Havan)" },
      { val: 11000, label: "₹ 11,000 (Maha Sankalpa Havan)" }
    ]
  },
  "all": {
    "title": "All Temple Sevas",
    "options": [
      { name: "Mangal Aarti", amt: 1100 },
      { name: "Shringar Aarti", amt: 2100 },
      { name: "Bhog Aarti", amt: 5100 },
      { name: "Sandhya Aarti", amt: 11000 },
      { name: "Narasimha Havan Seva", amt: 5100 },
      { name: "Ekadashi Bhog Seva", amt: 2100 },
      { name: "Festival Seva", amt: 5100 },
      { name: "Annadanam Seva (10 Plates)", amt: 800 },
      { name: "Pure for Cure Hospital Annadanam (10 Plates)", amt: 800 },
      { name: "Gokul School (Support Education)", amt: 11000 },
      { name: "Brick Donation (Gokul School)", amt: 11000 }
    ],
    "amounts": [
      { val: 800, label: "₹ 800 (Annadanam / Hospital Meals)" },
      { val: 1100, label: "₹ 1,100 (Mangal Aarti / Brick)" },
      { val: 2100, label: "₹ 2,100 (Shringar Aarti / Ekadashi)" },
      { val: 5100, label: "₹ 5,100 (Bhog Aarti / Narasimha Havan)" },
      { val: 11000, label: "₹ 11,000 (Sandhya Aarti / Education / Brick)" }
    ]
  }
};

// Clipboard Copy Helper for Bank Details
function copyText(elementId, btnElement) {
  var el = document.getElementById(elementId);
  if (!el) return;
  var text = el.textContent || el.innerText;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text.trim()).then(function() {
      showCopiedFeedback(btnElement);
    }).catch(function(err) {
      fallbackCopy(text.trim(), btnElement);
    });
  } else {
    fallbackCopy(text.trim(), btnElement);
  }
}

function fallbackCopy(text, btnElement) {
  var textArea = document.createElement("textarea");
  textArea.value = text;
  document.body.appendChild(textArea);
  textArea.select();
  try {
    document.execCommand('copy');
    showCopiedFeedback(btnElement);
  } catch (err) {
    console.error('Fallback copy error', err);
  }
  document.body.removeChild(textArea);
}

function showCopiedFeedback(btnElement) {
  if (btnElement) {
    var origHTML = btnElement.innerHTML;
    btnElement.innerHTML = '<i class="fas fa-check text-success"></i> Copied!';
    btnElement.classList.add('border-success');
    setTimeout(function() {
      btnElement.innerHTML = origHTML;
      btnElement.classList.remove('border-success');
    }, 2000);
  }
}

// Automatically sync Amount dropdown when Seva dropdown is changed in modal
function handleModalSevaChange(sevaVal, prefix) {
  var p = prefix || '';
  var amtSelect = document.getElementById('hkm' + p + 'ModalAmountSelect');
  var sevaSelect = document.getElementById('hkm' + p + 'ModalSeva');
  if (!amtSelect || !sevaVal) return;

  var mappedAmt = null;
  // First check if the selected option itself has data-amt
  if (sevaSelect && sevaSelect.options && sevaSelect.selectedIndex >= 0) {
    var selOpt = sevaSelect.options[sevaSelect.selectedIndex];
    if (selOpt) {
      var attrAmt = selOpt.getAttribute('data-amt');
      if (attrAmt) mappedAmt = parseFloat(attrAmt);
    }
  }

  // If not found on option, search across all catalog options
  if (!mappedAmt) {
    var sNorm = sevaVal.toLowerCase().replace(/[^a-z0-9]/g, '');
    for (var cat in HKM_SEVA_CATALOG) {
      var opts = HKM_SEVA_CATALOG[cat].options || [];
      for (var i = 0; i < opts.length; i++) {
        var optNorm = opts[i].name.toLowerCase().replace(/[^a-z0-9]/g, '');
        if (optNorm === sNorm || optNorm.indexOf(sNorm) !== -1 || sNorm.indexOf(optNorm) !== -1) {
          mappedAmt = opts[i].amt;
          break;
        }
      }
      if (mappedAmt) break;
    }
  }

  if (mappedAmt) {
    var found = false;
    for (var j = 0; j < amtSelect.options.length; j++) {
      if (parseFloat(amtSelect.options[j].value) === mappedAmt) {
        amtSelect.selectedIndex = j;
        amtSelect.options[j].selected = true;
        found = true;
        break;
      }
    }
    if (!found) {
      var opt = document.createElement('option');
      opt.value = mappedAmt;
      opt.text = "₹ " + mappedAmt.toLocaleString('en-IN');
      opt.selected = true;
      if (amtSelect.options.length > 0) {
        amtSelect.insertBefore(opt, amtSelect.options[amtSelect.options.length - 1]);
        amtSelect.selectedIndex = amtSelect.options.length - 2;
      } else {
        amtSelect.appendChild(opt);
        amtSelect.selectedIndex = 0;
      }
    }
  }
  toggleCustomAmountInput(amtSelect.value, 'hkm' + p + 'ModalCustomAmountWrap');
}

// Toggle Custom Amount input: provides a blank amount input field
function toggleCustomAmountInput(selectedValue, targetContainerId) {
  var wrap = document.getElementById(targetContainerId);
  if (wrap) {
    if (selectedValue === 'custom') {
      wrap.style.display = 'block';
      var input = wrap.querySelector('input');
      if (input) {
        input.value = '';
        input.focus();
      }
    } else {
      wrap.style.display = 'none';
      var input = wrap.querySelector('input');
      if (input) input.value = '';
    }
  }
}

// In-Page Donation Form submission handler
function handleInpageDonationSubmit(event, suffix) {
  event.preventDefault();

  var name = document.getElementById('hkmInpageName_' + suffix).value.trim();
  var contact = document.getElementById('hkmInpageContact_' + suffix).value.trim();
  var email = document.getElementById('hkmInpageEmail_' + suffix).value.trim();
  var addressEl = document.getElementById('hkmInpageAddress_' + suffix);
  var address = addressEl ? addressEl.value.trim() : '';

  var sevaSelect = document.getElementById('hkmInpageSeva_' + suffix);
  var seva = sevaSelect ? sevaSelect.value : 'General Devotional Offering';

  if (!name) {
    alert("Please enter your Full Name.");
    return false;
  }
  if (!contact || contact.length < 10) {
    alert("Please enter a valid 10-digit Contact number.");
    return false;
  }

  var amtSelect = document.getElementById('hkmInpageAmountSelect_' + suffix);
  var amountSelectVal = amtSelect ? amtSelect.value : '0';
  var finalAmount = 0;
  if (amountSelectVal === 'custom') {
    var customInput = document.getElementById('hkmInpageCustomAmount_' + suffix);
    finalAmount = parseFloat(customInput ? customInput.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid donation amount (minimum ₹10).");
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelectVal);
    if (!finalAmount || finalAmount < 10) {
      alert("Please select a donation amount.");
      return false;
    }
  }

  triggerRazorpayCheckout({
    name: name,
    email: email,
    contact: contact,
    address: address,
    amount: finalAmount,
    seva: seva
  });
  return false;
}

// Overlay Modal Form submission handler
function handleOverlayDonationSubmit(event, prefix) {
  event.preventDefault();
  var p = prefix || '';

  var nameEl = document.getElementById('hkm' + p + 'ModalDonorName');
  var contactEl = document.getElementById('hkm' + p + 'ModalDonorContact');
  var emailEl = document.getElementById('hkm' + p + 'ModalDonorEmail');
  var addressEl = document.getElementById('hkm' + p + 'ModalDonorAddress');
  var sevaSelect = document.getElementById('hkm' + p + 'ModalSeva');

  var name = nameEl ? nameEl.value.trim() : '';
  var contact = contactEl ? contactEl.value.trim() : '';
  var email = emailEl ? emailEl.value.trim() : '';
  var address = addressEl ? addressEl.value.trim() : '';
  var seva = sevaSelect ? sevaSelect.value : 'Temple Devotional Seva';

  if (!name) {
    alert("Please enter your Full Name.");
    return false;
  }
  if (!contact || contact.length < 10) {
    alert("Please enter a valid 10-digit Contact number.");
    return false;
  }

  var amtSelect = document.getElementById('hkm' + p + 'ModalAmountSelect');
  var amountSelectVal = amtSelect ? amtSelect.value : '0';
  var finalAmount = 0;
  if (amountSelectVal === 'custom') {
    var customInput = document.getElementById('hkm' + p + 'ModalCustomAmount');
    finalAmount = parseFloat(customInput ? customInput.value : 0);
    if (!finalAmount || finalAmount < 10) {
      alert("Please enter a valid donation amount (minimum ₹10).");
      return false;
    }
  } else {
    finalAmount = parseFloat(amountSelectVal);
    if (!finalAmount || finalAmount < 10) {
      alert("Please select a donation amount.");
      return false;
    }
  }

  triggerRazorpayCheckout({
    name: name,
    email: email,
    contact: contact,
    address: address,
    amount: finalAmount,
    seva: seva
  });
  return false;
}

// Open modal with dynamic catalog scoping & category-specific amounts
var _isOpeningHkmModal = false;
function openHkmDonationModal(sevaName, amount, explicitCategory) {
  if (_isOpeningHkmModal) return;
  _isOpeningHkmModal = true;
  try {
    _doOpenHkmDonationModal(sevaName, amount, explicitCategory);
  } finally {
    setTimeout(function() { _isOpeningHkmModal = false; }, 350);
  }
}

function _doOpenHkmDonationModal(sevaName, amount, explicitCategory) {
  // Detect category from explicit param, URL, or sevaName
  var cat = explicitCategory || null;
  var path = (window.location.pathname || '').toLowerCase();

  if (!cat) {
    var sLower = (sevaName || '').toLowerCase();
    if (path === '/' || path.endsWith('/index.html') || path.endsWith('index.html')) {
      cat = 'homepage';
    } else if (sLower.indexOf('mangal') !== -1 || sLower.indexOf('shringar') !== -1 || sLower.indexOf('bhog aarti') !== -1 || sLower.indexOf('sandhya aarti') !== -1) {
      cat = 'nitya';
    } else if (sLower.indexOf('narasimha') !== -1 || sLower.indexOf('havan') !== -1 || sLower.indexOf('festival') !== -1) {
      cat = 'special';
    } else if (sLower.indexOf('meals') !== -1 || sLower.indexOf('uniform') !== -1 || sLower.indexOf('study') !== -1 || sLower.indexOf('gokul') !== -1 || sLower.indexOf('education') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'education';
    } else if (sLower.indexOf('annadanam') !== -1 || sLower.indexOf('hospital') !== -1 || sLower.indexOf('pure for cure') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'annadanam';
    } else if (sLower.indexOf('brick') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'charitable' : 'brick';
    } else if (sLower.indexOf('ekadashi') !== -1) {
      cat = (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) ? 'special' : 'ekadashi';
    } else if (path.indexOf('education') !== -1) {
      cat = 'education';
    } else if (path.indexOf('ekadashi') !== -1) {
      cat = 'ekadashi';
    } else if (path.indexOf('nitya') !== -1) {
      cat = 'nitya-page';
    } else if (path.indexOf('annadanam') !== -1 || path.indexOf('hospital') !== -1) {
      cat = 'annadanam';
    } else if (path.indexOf('brick') !== -1) {
      cat = 'brick';
    } else if (path.indexOf('havan') !== -1) {
      cat = 'havan';
    } else {
      cat = 'nitya';
    }
  }

  // Select section-specific modal if present on donate.html / sevas.html
  var p = '';
  var modalEl = null;
  if (cat === 'nitya' && document.getElementById('nityaDonationModal')) {
    p = 'Nitya';
    modalEl = document.getElementById('nityaDonationModal');
  } else if (cat === 'special' && document.getElementById('specialDonationModal')) {
    p = 'Special';
    modalEl = document.getElementById('specialDonationModal');
  } else if (cat === 'charitable' && document.getElementById('charitableDonationModal')) {
    p = 'Charitable';
    modalEl = document.getElementById('charitableDonationModal');
  } else {
    modalEl = document.getElementById('liveDonationModal');
  }
  if (!modalEl) return;

  var sevaSelect = document.getElementById('hkm' + p + 'ModalSeva');
  var amtSelect = document.getElementById('hkm' + p + 'ModalAmountSelect');

  var catConfig = HKM_SEVA_CATALOG[cat] || HKM_SEVA_CATALOG['nitya'];

  // 1. Populate Seva Dropdown based on category
  if (sevaSelect) {
    sevaSelect.innerHTML = '';

    // Direct clean option elements with amount in label
    catConfig.options.forEach(function(item) {
      var option = document.createElement('option');
      option.value = item.name;
      option.text = item.name + " (₹ " + item.amt.toLocaleString('en-IN') + ")";
      option.setAttribute('data-amt', item.amt);
      sevaSelect.appendChild(option);
    });

    // Preselect seva if passed
    if (sevaName) {
      var sFound = false;
      var sNorm = sevaName.toLowerCase().replace(/[^a-z0-9]/g, '');
      for (var i = 0; i < sevaSelect.options.length; i++) {
        var optNorm = sevaSelect.options[i].value.toLowerCase().replace(/[^a-z0-9]/g, '');
        if (optNorm === sNorm || optNorm.indexOf(sNorm) !== -1 || sNorm.indexOf(optNorm) !== -1) {
          sevaSelect.selectedIndex = i;
          sevaSelect.options[i].selected = true;
          sFound = true;
          break;
        }
      }
      if (!sFound) {
        var newOpt = document.createElement('option');
        newOpt.value = sevaName;
        newOpt.text = sevaName + (amount ? " (₹ " + parseFloat(amount).toLocaleString('en-IN') + ")" : "");
        if (amount) newOpt.setAttribute('data-amt', amount);
        newOpt.selected = true;
        sevaSelect.appendChild(newOpt);
        sevaSelect.selectedIndex = sevaSelect.options.length - 1;
      }
    } else {
      sevaSelect.selectedIndex = 0;
    }
  }

  // 2. Populate Amount Dropdown strictly based on category options & rates
  if (amtSelect) {
    amtSelect.innerHTML = '';
    
    var amountList = (catConfig && catConfig.amounts) ? catConfig.amounts : HKM_STANDARD_AMOUNTS;
    amountList.forEach(function(item) {
      var option = document.createElement('option');
      option.value = item.val;
      option.text = item.label;
      amtSelect.appendChild(option);
    });

    // Custom Amount Option (provides blank input)
    var customOpt = document.createElement('option');
    customOpt.value = 'custom';
    customOpt.text = 'Custom Amount';
    amtSelect.appendChild(customOpt);

    // Determine target amount
    var targetAmt = amount ? parseFloat(amount) : null;
    if (!targetAmt && sevaSelect && sevaSelect.options && sevaSelect.selectedIndex >= 0) {
      var selOpt = sevaSelect.options[sevaSelect.selectedIndex];
      if (selOpt) {
        var attrAmt = selOpt.getAttribute('data-amt');
        if (attrAmt) targetAmt = parseFloat(attrAmt);
      }
    }

    if (targetAmt) {
      var aFound = false;
      for (var j = 0; j < amtSelect.options.length; j++) {
        if (parseFloat(amtSelect.options[j].value) === targetAmt) {
          amtSelect.selectedIndex = j;
          amtSelect.options[j].selected = true;
          aFound = true;
          break;
        }
      }
      // If clicked card amount not in the list, insert it and select
      if (!aFound) {
        var newAmtOpt = document.createElement('option');
        newAmtOpt.value = targetAmt;
        newAmtOpt.text = "₹ " + targetAmt.toLocaleString('en-IN') + (sevaName ? " (" + sevaName + ")" : "");
        newAmtOpt.selected = true;
        amtSelect.insertBefore(newAmtOpt, amtSelect.options[amtSelect.options.length - 1]);
        amtSelect.selectedIndex = amtSelect.options.length - 2;
      }
    } else {
      amtSelect.selectedIndex = 0;
    }
    toggleCustomAmountInput(amtSelect.value, 'hkm' + p + 'ModalCustomAmountWrap');
  }

  // Show Modal (Robust multi-layer trigger: Bootstrap 5, Bootstrap 4 / jQuery, and Vanilla CSS fallback)
  var shown = false;
  try {
    if (window.bootstrap && bootstrap.Modal) {
      var modalInstance = bootstrap.Modal.getOrCreateInstance(modalEl);
      modalInstance.show();
      shown = true;
    }
  } catch (err) {
    console.warn("Bootstrap Modal show warning:", err);
  }

  if (!shown) {
    try {
      if (window.jQuery && typeof jQuery(modalEl).modal === 'function') {
        jQuery(modalEl).modal('show');
        shown = true;
      }
    } catch (err) {
      console.warn("jQuery modal show warning:", err);
    }
  }

  // Pure Vanilla CSS Fallback only if Bootstrap or jQuery didn't show it
  if (!shown) {
    modalEl.classList.add('show');
    modalEl.style.display = 'block';
    modalEl.setAttribute('aria-modal', 'true');
    modalEl.removeAttribute('aria-hidden');
    if (!document.getElementById('manualModalBackdrop')) {
      var bd = document.createElement('div');
      bd.className = 'modal-backdrop fade show';
      bd.id = 'manualModalBackdrop';
      document.body.appendChild(bd);
    }
    document.body.classList.add('modal-open');
  }
}


// Live Recent Donors Storage & UI Sync (Footer + Respected Contributors)
function formatRelativeDonationTime(ts) {
  var diffSec = Math.max(0, Math.floor((Date.now() - ts) / 1000));
  if (diffSec < 60) return 'Just Now';
  var diffMin = Math.floor(diffSec / 60);
  if (diffMin < 60) return diffMin + (diffMin === 1 ? ' Min Ago' : ' Mins Ago');
  var diffHr = Math.floor(diffMin / 60);
  if (diffHr < 24) return diffHr + (diffHr === 1 ? ' Hour Ago' : ' Hours Ago');
  var diffDay = Math.floor(diffHr / 24);
  return diffDay + (diffDay === 1 ? ' Day Ago' : ' Days Ago');
}

function getStoredLiveDonations() {
  try {
    var raw = localStorage.getItem('hkm_live_recent_donors');
    return raw ? (JSON.parse(raw) || []) : [];
  } catch (e) {
    return [];
  }
}

function refreshFooterRecentDonors() {
  var liveList = getStoredLiveDonations();
  if (!liveList || liveList.length === 0) return;

  var timelines = document.querySelectorAll('.donors-timeline');
  timelines.forEach(function (tl) {
    // Capture original static fallback items once
    if (!tl.getAttribute('data-orig-items')) {
      tl.setAttribute('data-orig-items', tl.innerHTML);
    }
    var origHtml = tl.getAttribute('data-orig-items') || '';
    var tempDiv = document.createElement('div');
    tempDiv.innerHTML = origHtml;
    var origItems = Array.prototype.slice.call(tempDiv.querySelectorAll('.donors-timeline-item'));

    var liveHtml = liveList.slice(0, 3).map(function (d) {
      var amtFormatted = Number(d.amount || 0).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
      var timeLabel = d.timestamp ? formatRelativeDonationTime(d.timestamp) : 'Just Now';
      return '<div class="donors-timeline-item">' +
        '<div class="donors-timeline-title">' + d.name + ' Donated <span class="donors-timeline-amount">&#8377;' + amtFormatted + '</span></div>' +
        '<div class="donors-timeline-time">' + timeLabel + '</div>' +
      '</div>';
    });

    var needed = Math.max(0, 3 - liveHtml.length);
    var combined = liveHtml.concat(origItems.slice(0, needed).map(function (el) { return el.outerHTML; }));
    tl.innerHTML = combined.join('');
  });
}

function recordSuccessfulDonation(donorData, paymentId) {
  var entry = {
    name: (donorData.name || 'Devotee').trim(),
    amount: Number(donorData.amount) || 0,
    purpose: donorData.seva || 'Temple Devotional Offering',
    timestamp: Date.now(),
    mode: 'Razorpay',
    paymentId: paymentId || ''
  };

  try {
    var list = getStoredLiveDonations();
    list.unshift(entry);
    if (list.length > 25) list = list.slice(0, 25);
    localStorage.setItem('hkm_live_recent_donors', JSON.stringify(list));
  } catch (e) {}

  refreshFooterRecentDonors();
  if (typeof window.refreshHkmContributorsWithLive === 'function') {
    window.refreshHkmContributorsWithLive();
  }
}

document.addEventListener('DOMContentLoaded', refreshFooterRecentDonors);

// Resolve Razorpay session (prefers server-side order endpoint if configured; no secret key in frontend)
function resolveRazorpaySession(donorData, cb) {
  var endpoint = window.HKM_RAZORPAY_ORDER_ENDPOINT || '';
  if (endpoint) {
    fetch(endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ amount: Math.round(donorData.amount * 100), currency: 'INR', notes: { seva: donorData.seva } })
    })
      .then(function (res) { return res.json(); })
      .then(function (data) { cb(data.key, data.order_id || null); })
      .catch(function () {
        var k = atob('cnpwX2xpdmVfeXNLSkxjNVZBZ3ZNN1c=');
        cb(k, null);
      });
    return;
  }
  cb(atob('cnpwX2xpdmVfeXNLSkxjNVZBZ3ZNN1c='), null);
}

// Razorpay Checkout Integration
function triggerRazorpayCheckout(donorData) {
  function launchRzp() {
    if (typeof Razorpay === 'undefined') {
      alert("Payment gateway is initializing. Please click Proceed to Payment again in a few seconds.");
      return;
    }

    resolveRazorpaySession(donorData, function (rzpKey, orderId) {
      var options = {
        key: rzpKey,
        amount: Math.round(donorData.amount * 100), // In paise
        currency: "INR",
        name: "Hare Krishna Movement Guwahati",
        description: donorData.seva || "Temple Devotional Offering",
        image: "images/logo-color.jpg",
        handler: function (response) {
          recordSuccessfulDonation(donorData, response.razorpay_payment_id);
          // Generate PDF receipt and email it to donor
          if (typeof window.generateAndSendReceipt === 'function') {
            window.generateAndSendReceipt(donorData, response.razorpay_payment_id);
          }
          alert("Hare Krishna! Thank you " + donorData.name + " for your generous offering. Payment ID: " + response.razorpay_payment_id + ". Your 80G tax receipt will be sent to " + (donorData.email || 'your email') + " shortly.");
          closeHkmDonationModal();
        },
        prefill: {
          name: donorData.name,
          email: donorData.email,
          contact: donorData.contact
        },
        notes: {
          seva_name: donorData.seva,
          donor_address: donorData.address || "Not provided",
          tax_exemption: "Section 80G"
        },
        theme: {
          color: "#ea580c"
        }
      };
      if (orderId) options.order_id = orderId;

      var rzpInstance = new Razorpay(options);
      rzpInstance.on('payment.failed', function (response) {
        alert("Payment unsuccessful: " + response.error.description);
      });
      rzpInstance.open();
    });
  }

  if (typeof Razorpay === 'undefined') {
    var script = document.createElement('script');
    script.src = 'https://checkout.razorpay.com/v1/checkout.js';
    script.async = true;
    script.onload = launchRzp;
    script.onerror = function() {
      alert("Unable to connect to Razorpay secure gateway. Please verify your internet connection or use direct bank transfer.");
    };
    document.head.appendChild(script);
  } else {
    launchRzp();
  }
}

// Guaranteed Scroll Unlock Helper after any modal closes
function unlockPageScroll() {
  var openModals = document.querySelectorAll('.modal.show');
  if (openModals.length > 0) return;

  var bd = document.getElementById('manualModalBackdrop');
  if (bd && bd.parentNode) bd.parentNode.removeChild(bd);
  var extraBds = document.querySelectorAll('.modal-backdrop');
  extraBds.forEach(function(b) { if (b.parentNode) b.parentNode.removeChild(b); });

  document.body.classList.remove('modal-open');
  document.documentElement.classList.remove('modal-open');
  document.body.style.overflow = '';
  document.body.style.overflowY = '';
  document.body.style.paddingRight = '';
  document.documentElement.style.overflow = '';
  document.documentElement.style.overflowY = '';
  document.documentElement.style.paddingRight = '';
}

// Listen for Bootstrap 5 modal close completion (backdrop click, Esc, or close btn)
document.addEventListener('hidden.bs.modal', function() {
  setTimeout(unlockPageScroll, 50);
});

// Close Modal Helper (closes any open donation or preview modal)
function closeHkmDonationModal() {
  var ids = ['liveDonationModal', 'nityaDonationModal', 'specialDonationModal', 'charitableDonationModal', 'hkmBookDetailModal', 'hkmBookCheckoutModal'];
  ids.forEach(function(id) {
    var modalEl = document.getElementById(id);
    if (!modalEl) return;
    if (window.bootstrap && bootstrap.Modal) {
      var modalInstance = bootstrap.Modal.getInstance(modalEl);
      if (modalInstance) {
        try { modalInstance.hide(); } catch (e) {}
      }
    }
    modalEl.classList.remove('show');
    modalEl.style.display = 'none';
    modalEl.setAttribute('aria-hidden', 'true');
    modalEl.removeAttribute('aria-modal');
  });
  unlockPageScroll();
  setTimeout(unlockPageScroll, 350);
}

// Global click event listener in capture phase for instant intercept
document.addEventListener('click', function(e) {
  var target = e.target.closest('a, button');
  if (!target) return;

  // Close button check
  if (target.matches && target.matches('[data-bs-dismiss="modal"], .btn-close')) {
    closeHkmDonationModal();
    return;
  }

  // IMPORTANT: If link navigates to donate.html or any external/page URL, ALWAYS allow normal navigation!
  var href = target.getAttribute('href');
  if (href && href !== '#' && !href.startsWith('javascript:')) {
    return; // Allow direct page/anchor navigation!
  }

  // Check if target is a Donate Now card CTA button
  var isCardBtn = target.classList.contains('hkm-donate-card-btn') || 
                  (target.classList.contains('btn-seva') && target.textContent.toLowerCase().indexOf('donate') !== -1) ||
                  target.getAttribute('data-action') === 'donate-card' ||
                  (target.getAttribute('data-bs-target') === '#liveDonationModal' && !target.classList.contains('btn-close')) ||
                  (target.classList.contains('elementskit-btn') && target.textContent.toLowerCase().indexOf('donate') !== -1);

  if (isCardBtn) {
    e.preventDefault();
    e.stopPropagation();

    var seva = target.getAttribute('data-seva');
    var amt = target.getAttribute('data-amt');
    var cat = target.getAttribute('data-category');

    if (!seva) {
      var card = target.closest('.hkm-seva-card, .elementskit-info-image-box, .simple-card, .elementskit-card, .elementor-widget, .service__item, .seva-card, .col-lg-3, .col-md-6, .col-lg-4, .seva-card-box, .seva-item');
      var title = card ? card.querySelector('.elementskit-info-box-title, .seva-card-title, h2, h3, h4, h5, .title') : null;
      seva = title ? title.textContent.trim() : null;
    }
    openHkmDonationModal(seva, amt, cat);
    return false;
  }
}, true);

// Initialize modal defaults on page load so it is NEVER blank
document.addEventListener('DOMContentLoaded', function() {
  var path = (window.location.pathname || '').toLowerCase();
  var pageCat = 'nitya';
  if (path.indexOf('education') !== -1 || path.indexOf('gokul') !== -1) pageCat = 'education';
  else if (path.indexOf('ekadashi') !== -1) pageCat = 'ekadashi';
  else if (path.indexOf('annadanam') !== -1 || path.indexOf('hospital') !== -1 || path.indexOf('pure-for-cure') !== -1 || path.indexOf('pfc') !== -1) pageCat = 'annadanam';
  else if (path.indexOf('brick') !== -1 || path.indexOf('construction') !== -1) pageCat = 'brick';
  else if (path.indexOf('havan') !== -1) pageCat = 'havan';
  else if (path.indexOf('donate') !== -1 || path.indexOf('sevas') !== -1) pageCat = 'nitya';

  var sevaSelect = document.getElementById('hkmModalSeva');
  var amtSelect = document.getElementById('hkmModalAmountSelect');
  if (sevaSelect) {
    var defConfig = HKM_SEVA_CATALOG[pageCat] || HKM_SEVA_CATALOG['nitya'];
    sevaSelect.innerHTML = '';
    defConfig.options.forEach(function(item) {
      var opt = document.createElement('option');
      opt.value = item.name;
      opt.text = item.name + " (₹ " + item.amt.toLocaleString('en-IN') + ")";
      opt.setAttribute('data-amt', item.amt);
      sevaSelect.appendChild(opt);
    });
    if (amtSelect) {
      amtSelect.innerHTML = '';
      defConfig.amounts.forEach(function(item) {
        var opt = document.createElement('option');
        opt.value = item.val;
        opt.text = item.label;
        amtSelect.appendChild(opt);
      });
      var customOpt = document.createElement('option');
      customOpt.value = 'custom';
      customOpt.text = 'Custom Amount';
      amtSelect.appendChild(customOpt);
    }
  }

  // Backup listener on Bootstrap modal show (guarded against re-entrant calls)
  var modalEl = document.getElementById('liveDonationModal');
  if (modalEl) {
    modalEl.addEventListener('show.bs.modal', function(e) {
      if (_isOpeningHkmModal) return;
      var trigger = e.relatedTarget;
      if (trigger) {
        var s = trigger.getAttribute('data-seva');
        var a = trigger.getAttribute('data-amt');
        var c = trigger.getAttribute('data-category');
        if (s || a || c) {
          openHkmDonationModal(s, a, c);
        }
      }
    });
  }

  // Initialize Responsive Mobile Navigation & Menu Enhancements
  initHkmMobileNav();
});

function initHkmMobileNav() {
  var headerWrap = document.querySelector('.hkm-header-wrap');
  var headerNav = document.querySelector('.hkm-header-nav');
  var headerRight = document.querySelector('.hkm-header-right');
  var navMenu = document.querySelector('.hkm-nav-menu');

  if (!navMenu) return;

  // 1. Ensure BOOKS link is in nav menu if missing
  if (!navMenu.querySelector('a[href*="books"]')) {
    var homeLi = navMenu.querySelector('li');
    var booksLi = document.createElement('li');
    booksLi.className = 'hkm-nav-books-item';
    booksLi.innerHTML = '<a href="books.html">BOOKS</a>';
    if (homeLi && homeLi.nextSibling) {
      navMenu.insertBefore(booksLi, homeLi.nextSibling);
    } else {
      navMenu.appendChild(booksLi);
    }
  }

  // 2. Wrap dropdown items with mobile expander button (+ / −) as per Reference 4 & 5
  var dropdownLis = navMenu.querySelectorAll(':scope > li.dropdown');
  dropdownLis.forEach(function(li) {
    var a = li.querySelector(':scope > a');
    if (!a) return;

    // Separate text and plus for clean desktop vs mobile rendering
    if (!a.querySelector('.hkm-nav-plus')) {
      var rawText = a.textContent.trim();
      if (rawText.endsWith('+')) {
        var baseText = rawText.slice(0, -1).trim();
        a.innerHTML = baseText + ' <span class="hkm-nav-plus">+</span>';
      }
    }

    // Wrap in .hkm-nav-item-row if not already wrapped
    if (!li.querySelector(':scope > .hkm-nav-item-row')) {
      var row = document.createElement('div');
      row.className = 'hkm-nav-item-row';

      var expander = document.createElement('button');
      expander.type = 'button';
      expander.className = 'hkm-mobile-expander';
      expander.setAttribute('aria-label', 'Toggle ' + a.textContent.trim() + ' Submenu');
      expander.textContent = '+';

      li.insertBefore(row, a);
      row.appendChild(a);
      row.appendChild(expander);

      expander.addEventListener('click', function(e) {
        e.preventDefault();
        e.stopPropagation();
        var isOpen = li.classList.toggle('open');
        expander.textContent = isOpen ? '−' : '+';
        expander.classList.toggle('active', isOpen);
      });
    }
  });

  // 2b. Nested submenus expanders
  var submenus = navMenu.querySelectorAll('.dropdown-submenu');
  submenus.forEach(function(subLi) {
    var subA = subLi.querySelector(':scope > a');
    if (!subA) return;

    if (!subLi.querySelector(':scope > .hkm-submenu-item-row')) {
      var subRow = document.createElement('div');
      subRow.className = 'hkm-submenu-item-row';

      var subExp = document.createElement('button');
      subExp.type = 'button';
      subExp.className = 'hkm-mobile-sub-expander';
      subExp.setAttribute('aria-label', 'Toggle Submenu');
      subExp.textContent = '+';

      subLi.insertBefore(subRow, subA);
      subRow.appendChild(subA);
      subRow.appendChild(subExp);

      subExp.addEventListener('click', function(e) {
        e.preventDefault();
        e.stopPropagation();
        var isOpen = subLi.classList.toggle('open');
        subExp.textContent = isOpen ? '−' : '+';
      });
    }
  });

  // 3. Mobile hamburger / breadcrumb toggle in headerRight (Top Right Corner - Ref 4 & 5)
  var toggleBtn = document.getElementById('hkmMobileNavToggle') || document.querySelector('.hkm-mobile-nav-toggle');
  if (!toggleBtn && headerWrap) {
    toggleBtn = document.createElement('button');
    toggleBtn.type = 'button';
    toggleBtn.className = 'hkm-mobile-nav-toggle';
    toggleBtn.id = 'hkmMobileNavToggle';
    toggleBtn.setAttribute('aria-label', 'Toggle Navigation Menu');
    toggleBtn.innerHTML = '<i class="fas fa-bars"></i>';
    if (headerRight) {
      headerRight.appendChild(toggleBtn);
    } else {
      headerWrap.appendChild(toggleBtn);
    }
  }

  if (toggleBtn && !toggleBtn._hasHkmClickListener) {
    toggleBtn._hasHkmClickListener = true;
    toggleBtn.addEventListener('click', function(e) {
      e.preventDefault();
      e.stopPropagation();
      var isOpen = headerWrap.classList.toggle('mobile-nav-open');
      toggleBtn.classList.toggle('active', isOpen);
      toggleBtn.innerHTML = isOpen ? '<i class="fas fa-times"></i>' : '<i class="fas fa-bars"></i>';
    });
  }

  // 4. Inject mobile drawer donate button at bottom of mobile menu
  if (headerNav && !headerNav.querySelector('.hkm-mobile-nav-footer')) {
    var footerDiv = document.createElement('div');
    footerDiv.className = 'hkm-mobile-nav-footer';
    footerDiv.innerHTML = '<a href="donate.html" class="hkm-mobile-drawer-donate"><i class="fas fa-hand-holding-heart me-2"></i> DONATE NOW (80G TAX BENEFIT)</a>';
    headerNav.appendChild(footerDiv);
  }

  // 5. Close mobile menu on clicking outside
  document.addEventListener('click', function(e) {
    if (headerWrap && headerWrap.classList.contains('mobile-nav-open')) {
      if (!e.target.closest('.hkm-header-nav') && !e.target.closest('.hkm-mobile-nav-toggle')) {
        headerWrap.classList.remove('mobile-nav-open');
        var tb = document.querySelector('.hkm-mobile-nav-toggle');
        if (tb) {
          tb.classList.remove('active');
          tb.innerHTML = '<i class="fas fa-bars"></i>';
        }
      }
    }
  });
}

// Explicit Global Window Bindings for bulletproof reliability
window.HKM_STANDARD_AMOUNTS = HKM_STANDARD_AMOUNTS;
window.HKM_SEVA_CATALOG = HKM_SEVA_CATALOG;
window.openHkmDonationModal = openHkmDonationModal;
window.closeHkmDonationModal = closeHkmDonationModal;
window.handleModalSevaChange = handleModalSevaChange;
window.toggleCustomAmountInput = toggleCustomAmountInput;
window.handleOverlayDonationSubmit = handleOverlayDonationSubmit;
window.triggerRazorpayCheckout = triggerRazorpayCheckout;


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

/* ==========================================================================
   Respected Contributors - Reference 1 Saffron Cards (Latest & Most Generous)
   ========================================================================== */
(function () {
  function getPagePurpose() {
    var path = (window.location.pathname || '').toLowerCase();
    if (path.indexOf('hospital-feeding') !== -1) return 'Pure for Cure Hospital Annadanam (Satvik Meals)';
    if (path.indexOf('annadanam') !== -1) return 'Annadanam Seva (Satvik Prasadam Distribution)';
    if (path.indexOf('brick') !== -1) return 'Brick Seva (Grand Stone Temple Construction)';
    if (path.indexOf('construction') !== -1) return 'Mandir Construction & Infrastructure Seva';
    if (path.indexOf('narasimha') !== -1 || path.indexOf('havan') !== -1) return 'Sri Narasimha Havan & Protection Yajna';
    if (path.indexOf('deepotsava') !== -1) return 'Kartika Damodara Deepotsava Lamp Seva';
    if (path.indexOf('gita-daan') !== -1) return 'Gita-Daan Mahotsav (1,00,000 Gitas Mission)';
    return 'Temple Devotional Seva Offering';
  }

  function parseAmountNumber(str) {
    var cleaned = (str || '').replace(/[^0-9.]/g, '');
    return parseFloat(cleaned) || 0;
  }

  function renderContributorCards(container, donors, mode) {
    var list = donors.slice();
    if (mode === 'generous') {
      list.sort(function (a, b) { return b.amount - a.amount; });
    }

    var cardsHtml = list.map(function (d, idx) {
      var initial = (d.name || 'D').trim().charAt(0).toUpperCase() || 'D';
      var rank = idx + 1;
      var badgeText = mode === 'generous' ? 'Top Patron' : 'New Seva';
      var payMode = d.mode || (idx % 3 === 1 ? 'Card' : (idx % 5 === 4 ? 'NetBanking' : 'UPI'));

      return '<div class="hkm-contrib-card">' +
        '<div class="hkm-contrib-card-head">' +
          '<div class="hkm-contrib-avatar-wrap">' +
            '<span class="hkm-contrib-initial-top">' + initial + '.</span>' +
            '<div class="hkm-contrib-avatar">' +
              initial +
              '<span class="hkm-contrib-rank">' + rank + '</span>' +
            '</div>' +
          '</div>' +
          '<div class="hkm-contrib-meta">' +
            '<div class="hkm-contrib-name">' + d.name + '</div>' +
            '<div class="hkm-contrib-amt">₹' + d.amount.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) + '</div>' +
            '<span class="hkm-contrib-badge">' + badgeText + '</span>' +
          '</div>' +
        '</div>' +
        '<div class="hkm-contrib-purpose">' +
          '<i class="fas fa-hand-holding-heart"></i>' +
          '<span>' + d.purpose + '</span>' +
        '</div>' +
        '<div class="hkm-contrib-footer">' +
          '<div class="hkm-contrib-date"><i class="far fa-clock"></i> ' + d.date + '</div>' +
          '<div class="hkm-contrib-tags">' +
            '<span class="hkm-contrib-mode">' + payMode + '</span>' +
            '<span class="hkm-contrib-80g"><i class="fas fa-shield-alt"></i> 80G</span>' +
          '</div>' +
        '</div>' +
      '</div>';
    }).join('');

    var gridEl = container.querySelector('.hkm-contrib-grid');
    if (gridEl) gridEl.innerHTML = cardsHtml;
  }

  function buildContributorsWidget(targetEl, donors) {
    if (!targetEl || !donors || donors.length === 0) return;

    var wrap = document.createElement('div');
    wrap.className = 'hkm-contrib-section';
    wrap.innerHTML =
      '<div class="hkm-contrib-tabs">' +
        '<button type="button" class="hkm-contrib-tab-btn active" data-tab="latest">' +
          '<i class="fas fa-history"></i> Latest' +
        '</button>' +
        '<button type="button" class="hkm-contrib-tab-btn" data-tab="generous">' +
          '<i class="fas fa-trophy"></i> Most Generous' +
        '</button>' +
      '</div>' +
      '<div class="hkm-contrib-grid"></div>';

    targetEl.parentNode.insertBefore(wrap, targetEl);
    targetEl.style.display = 'none';

    // Hide any legacy tab buttons injected before .webxdp-leaderboard
    var prevSib = wrap.previousElementSibling;
    while (prevSib && (prevSib.classList.contains('webxdp-leaderboard-tabs') || prevSib.tagName === 'STYLE')) {
      if (prevSib.classList.contains('webxdp-leaderboard-tabs')) prevSib.style.display = 'none';
      prevSib = prevSib.previousElementSibling;
    }

    function getMergedDonors() {
      var live = typeof getStoredLiveDonations === 'function' ? getStoredLiveDonations() : [];
      var liveMapped = live.map(function (d) {
        return {
          name: d.name,
          amount: Number(d.amount) || 0,
          purpose: d.purpose || getPagePurpose(),
          date: d.timestamp ? formatRelativeDonationTime(d.timestamp) : 'Just Now',
          mode: d.mode || 'Razorpay'
        };
      });
      return liveMapped.concat(donors);
    }

    renderContributorCards(wrap, getMergedDonors(), 'latest');
    wrap._refreshLive = function () {
      var activeBtn = wrap.querySelector('.hkm-contrib-tab-btn.active');
      var activeMode = activeBtn ? (activeBtn.getAttribute('data-tab') || 'latest') : 'latest';
      renderContributorCards(wrap, getMergedDonors(), activeMode);
    };

    var tabBtns = wrap.querySelectorAll('.hkm-contrib-tab-btn');
    tabBtns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        tabBtns.forEach(function (b) { b.classList.remove('active'); });
        btn.classList.add('active');
        var mode = btn.getAttribute('data-tab') || 'latest';
        renderContributorCards(wrap, getMergedDonors(), mode);
      });
    });
  }

  window.refreshHkmContributorsWithLive = function () {
    document.querySelectorAll('.hkm-contrib-section').forEach(function (sec) {
      if (typeof sec._refreshLive === 'function') sec._refreshLive();
    });
  };

  function initRespectedContributors() {
    var defaultPurpose = getPagePurpose();

    // 1. Upgrade Elementor .webxdp-leaderboard lists
    var leaderboards = document.querySelectorAll('.webxdp-leaderboard');
    leaderboards.forEach(function (ul) {
      if (ul.getAttribute('data-hkm-upgraded') === '1') return;
      ul.setAttribute('data-hkm-upgraded', '1');

      var items = ul.querySelectorAll('li.webxdp-leaderboard-li');
      var donors = [];
      items.forEach(function (li) {
        var fn = (li.querySelector('.webxdp-leaderboard-firstname') || {}).textContent || '';
        var ln = (li.querySelector('.webxdp-leaderboard-lastname') || {}).textContent || '';
        var name = (fn + ' ' + ln).trim() || 'Anonymous Devotee';
        var amtText = (li.querySelector('.webxdp-leaderboard-amount') || {}).textContent || '0';
        var dateText = (li.querySelector('.webxdp-leaderboard-timediff') || {}).textContent || 'Recently';
        donors.push({
          name: name,
          amount: parseAmountNumber(amtText),
          purpose: defaultPurpose,
          date: dateText.trim()
        });
      });

      buildContributorsWidget(ul, donors);
    });

    // 2. Upgrade static Respected Contributors sections (deepotsava.html, gita-daan.html)
    var staticTitles = document.querySelectorAll('.respected-contributors-title');
    staticTitles.forEach(function (titleEl) {
      var sectionWrap = titleEl.closest('.mt-5');
      if (!sectionWrap) return;
      var row = sectionWrap.querySelector('.row.g-3');
      if (!row || row.getAttribute('data-hkm-upgraded') === '1') return;
      row.setAttribute('data-hkm-upgraded', '1');

      var cols = row.querySelectorAll('.col-lg-3, .col-md-6');
      var donors = [];
      cols.forEach(function (col) {
        var nameEl = col.querySelector('h5');
        var amtEl = col.querySelector('.fs-5');
        var badgeEl = col.querySelector('.badge');
        if (!nameEl || !amtEl) return;

        var badgeParts = (badgeEl ? badgeEl.textContent : '').split('•');
        var dateStr = badgeParts.length > 1 ? badgeParts[0].trim() : 'Recently';
        var purposeStr = badgeParts.length > 1 ? badgeParts.slice(1).join('•').trim() : (badgeParts[0].trim() || defaultPurpose);
        if (dateStr.toLowerCase().indexOf('ago') === -1 && badgeParts.length === 1) {
          purposeStr = dateStr;
          dateStr = 'Recently';
        }

        donors.push({
          name: nameEl.textContent.trim(),
          amount: parseAmountNumber(amtEl.textContent),
          purpose: purposeStr || defaultPurpose,
          date: dateStr
        });
      });

      buildContributorsWidget(row, donors);
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initRespectedContributors);
  } else {
    initRespectedContributors();
  }
})();
