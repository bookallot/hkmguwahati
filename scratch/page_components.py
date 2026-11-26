import os
import re
from bs4 import BeautifulSoup

# Define master dictionary of all 32 pages
PAGES_CONFIG = {
    # Gallery - Event Gallery (7)
    "culture-camp-2026.html": {
        "title": "Culture Camp 2026",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "15793"
    },
    "pfc-kiosk-inauguration.html": {
        "title": "PFC Kiosk Inauguration at BBCI",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "15828"
    },
    "new-classroom-block-inauguration-at-great-india-talent-school.html": {
        "title": "New Classroom Block Inauguration At Great India Talent School",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "15479"
    },
    "varshikotsav-2026.html": {
        "title": "Varshikotsav 2026",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "12243"
    },
    "spiritual-retreat.html": {
        "title": "Spiritual Retreat",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "7821"
    },
    "sbi-guwahati-donates-school-bus.html": {
        "title": "SBI Guwahati Donates School Bus",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "13312"
    },
    "inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html": {
        "title": "Inauguration of Satvik Food Distribution Kiosk at AIIMS",
        "category": "GALLERY",
        "category_url": "culture-camp-2026.html",
        "sub_category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "8341"
    },

    # Gallery - Festivals Gallery (10)
    "govardhana-puja-2026.html": {
        "title": "Govardhana Puja 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "14108"
    },
    "vijaya-dashami-2026.html": {
        "title": "Vijaya Dashami 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "12940"
    },
    "sri-radhashtami-2026.html": {
        "title": "Sri Radhashtami 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "16442"
    },
    "sri-krishna-janmashtami-2026.html": {
        "title": "Sri Krishna Janmashtami 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "16561"
    },
    "srila-prabhupada-appearance-day-2026.html": {
        "title": "Srila Prabhupada Appearance Day 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "16613"
    },
    "sri-balram-purnima-2026.html": {
        "title": "Sri Balram Purnima 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "16556"
    },
    "sri-jagannath-rath-yatra-2026.html": {
        "title": "Sri Jagannath Rath Yatra 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "13340"
    },
    "narasimha-chaturdashi-2026.html": {
        "title": "Narasimha Chaturdashi 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "12841"
    },
    "sri-ram-navami-2026.html": {
        "title": "Sri Ram Navami 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "12847"
    },
    "gaura-purnima-2026.html": {
        "title": "Gaura Purnima 2026",
        "category": "GALLERY",
        "category_url": "govardhana-puja-2026.html",
        "sub_category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "7485"
    },

    # Gallery - Dignitaries (1)
    "dignitaries-visit.html": {
        "title": "Dignitaries Visit",
        "category": "GALLERY",
        "category_url": "dignitaries-visit.html",
        "sub_category": "DIGNITARIES VISIT",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI",
        "post_id": "117"
    },

    # Initiatives (6)
    "icvk.html": {
        "title": "Indian Culture and Values for Kids (ICVK)",
        "category": "INITIATIVES",
        "category_url": "icvk.html",
        "sub_category": "ICVK",
        "subtitle": "OUR INITIATIVES",
        "post_id": "3814"
    },
    "pure-for-cure.html": {
        "title": "Pure for Cure (Hospital Feeding)",
        "category": "INITIATIVES",
        "category_url": "pure-for-cure.html",
        "sub_category": "PURE FOR CURE",
        "subtitle": "OUR INITIATIVES",
        "post_id": "3817"
    },
    "spiritual-tours.html": {
        "title": "Spiritual Tours & Yatra",
        "category": "INITIATIVES",
        "category_url": "spiritual-tours.html",
        "sub_category": "SPIRITUAL TOURS",
        "subtitle": "OUR INITIATIVES",
        "post_id": "3813"
    },
    "krishna-aashraya.html": {
        "title": "Krishna Aashraya (Home Satsang)",
        "category": "INITIATIVES",
        "category_url": "krishna-aashraya.html",
        "sub_category": "KRISHNA AASHRAYA",
        "subtitle": "OUR INITIATIVES",
        "post_id": "3816"
    },
    "gokul-school.html": {
        "title": "Gokul School (Child Education)",
        "category": "INITIATIVES",
        "category_url": "gokul-school.html",
        "sub_category": "GOKUL SCHOOL",
        "subtitle": "OUR INITIATIVES",
        "post_id": "3815"
    },
    "youth-empowerment-club.html": {
        "title": "Youth Empowerment Club (FOLK)",
        "category": "INITIATIVES",
        "category_url": "youth-empowerment-club.html",
        "sub_category": "FOLK",
        "subtitle": "OUR INITIATIVES",
        "post_id": "3768"
    },

    # Sevas (8)
    "support-education.html": {
        "title": "Support Education",
        "category": "SEVAS",
        "category_url": "support-education.html",
        "sub_category": "SUPPORT EDUCATION",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "11979"
    },
    "annadanam-seva.html": {
        "title": "Support Annadanam",
        "category": "SEVAS",
        "category_url": "annadanam-seva.html",
        "sub_category": "ANNADANAM SEVA",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "6531"
    },
    "support-construction.html": {
        "title": "Support Construction",
        "category": "SEVAS",
        "category_url": "support-construction.html",
        "sub_category": "TEMPLE CONSTRUCTION",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "12438"
    },
    "hospital-feeding-seva.html": {
        "title": "Support Hospital Feeding",
        "category": "SEVAS",
        "category_url": "hospital-feeding-seva.html",
        "sub_category": "HOSPITAL FEEDING",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "10695"
    },
    "narasimha-havan-seva.html": {
        "title": "Narasimha Havan Seva",
        "category": "SEVAS",
        "category_url": "narasimha-havan-seva.html",
        "sub_category": "NARASIMHA HAVAN",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "10504"
    },
    "ekadashi-seva.html": {
        "title": "Ekadashi Seva",
        "category": "SEVAS",
        "category_url": "ekadashi-seva.html",
        "sub_category": "EKADASHI SEVA",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "12103"
    },
    "nitya-sevas.html": {
        "title": "Nitya Sevas (Deity Sringar)",
        "category": "SEVAS",
        "category_url": "nitya-sevas.html",
        "sub_category": "NITYA SEVAS",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "11905"
    },
    "brick-seva.html": {
        "title": "Brick Seva",
        "category": "SEVAS",
        "category_url": "brick-seva.html",
        "sub_category": "BRICK SEVA",
        "subtitle": "OPPORTUNITY FOR DEVOTIONAL SERVICE",
        "post_id": "6527"
    }
}

# Master Header HTML
MASTER_HEADER = '''
  <!-- Top Bar (Exact Reference 2 Design from hkmguwahati.org) -->
  <div class="top__bar">
    <div class="container custom__container">
      <div class="row align-items-center">
        <!-- Left Orange Section: Donate Online -->
        <div class="col-xl-5 col-md-6 col-sm-6 col-12">
          <div class="top__bar-left">
            <a href="donate.html"><i class="fas fa-coins me-2"></i>Donate Online</a>
          </div>
        </div>

        <!-- Right Blue Section: Contact Us + Social Media Channels -->
        <div class="col-xl-7 col-md-6 col-sm-6 col-12">
          <div class="top__bar-right">
            <a href="contact-us.html">
              <i class="fas fa-address-book me-2"></i>contact us
            </a>
            <div class="top__bar-right-social">
              <ul>
                <li><a href="https://www.facebook.com/HarekrishnamandirGuwahati" target="_blank" rel="noopener noreferrer" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a></li>
                <li><a href="https://www.instagram.com/hkm_guwahati/" target="_blank" rel="noopener noreferrer" aria-label="Instagram"><i class="fab fa-instagram"></i></a></li>
                <li><a href="https://x.com/HKM_Guwahati" target="_blank" rel="noopener noreferrer" aria-label="Twitter"><i class="fab fa-x-twitter"></i></a></li>
                <li><a href="https://www.youtube.com/@HKMGuwahati" target="_blank" rel="noopener noreferrer" aria-label="YouTube"><i class="fab fa-youtube"></i></a></li>
              </ul>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Header Area with Authentic Layout & Functional Dropdowns -->
  <header class="hkm-main-header">
    <div class="hkm-header-wrap">
      <!-- Left: Logo -->
      <div class="hkm-header-left">
        <a href="index.html" class="hkm-logo-link">
          <img src="images/colored_logo_guw-1.jpg" alt="HARE KRISHNA MANDIR GUWAHATI" class="hkm-logo-img">
        </a>
      </div>

      <!-- Center: Clean Aligned Navigation Menu (Hover & Click Enabled) -->
      <nav class="hkm-header-nav">
        <div class="menu-responsive">
          <ul class="hkm-nav-menu">
            <li><a href="index.html">HOME</a></li>

            <!-- ABOUT DROPDOWN -->
            <li class="dropdown">
              <a href="about-us.html" class="dropdown-toggle" id="aboutDrop">ABOUT +</a>
              <ul class="dropdown-menu" aria-labelledby="aboutDrop">
                <li><a class="dropdown-item" href="about-us.html">HKM GUWAHATI</a></li>
                <li><a class="dropdown-item" href="srila-prabhupada.html">OUR ACHARYA – SRILA PRABHUPADA</a></li>
                <li class="dropdown-submenu">
                  <a class="dropdown-item d-flex justify-content-between align-items-center fw-bold text-primary" href="krishna.html">
                    <span>PHILOSOPHY</span>
                    <span class="dropdown-plus">»</span>
                  </a>
                  <ul class="dropdown-menu sub-menu">
                    <li><a class="dropdown-item" href="krishna.html">KRISHNA</a></li>
                    <li><a class="dropdown-item" href="yugadharma.html">YUGADHARMA</a></li>
                    <li><a class="dropdown-item" href="bhagavad-gita.html">BHAGAVAD GITA</a></li>
                    <li><a class="dropdown-item" href="chaitanya-mahaprabhu.html">CHAITANYA MAHAPRABHU</a></li>
                    <li><a class="dropdown-item" href="krishna-consciousness.html">KRISHNA CONSCIOUSNESS</a></li>
                  </ul>
                </li>
              </ul>
            </li>

            <!-- GALLERY DROPDOWN (Exactly 4 Items - Distributed as per References) -->
            <li class="dropdown">
              <a href="culture-camp-2026.html" class="dropdown-toggle" id="galleryDrop">GALLERY +</a>
              <ul class="dropdown-menu" aria-labelledby="galleryDrop">
                <!-- 1. EVENT GALLERY (Opens 7 items flyout) -->
                <li class="dropdown-submenu">
                  <a class="dropdown-item d-flex justify-content-between align-items-center" href="culture-camp-2026.html">
                    <span>EVENT GALLERY</span>
                    <span class="dropdown-plus">+</span>
                  </a>
                  <ul class="dropdown-menu sub-menu">
                    <li><a class="dropdown-item" href="culture-camp-2026.html">CULTURE CAMP 2026</a></li>
                    <li><a class="dropdown-item" href="pfc-kiosk-inauguration.html">PFC KIOSK INAUGURATION AT BBCI</a></li>
                    <li><a class="dropdown-item" href="new-classroom-block-inauguration-at-great-india-talent-school.html">New Classroom Block Inauguration At Great India Talent School</a></li>
                    <li><a class="dropdown-item" href="varshikotsav-2026.html">VARSHIKOTSAV 2026</a></li>
                    <li><a class="dropdown-item" href="spiritual-retreat.html">SPIRITUAL RETREAT</a></li>
                    <li><a class="dropdown-item" href="sbi-guwahati-donates-school-bus.html">SBI GUWAHATI DONATES SCHOOL BUS</a></li>
                    <li><a class="dropdown-item" href="inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html">INAUGURATION OF SATVIK FOOD DISTRIBUTION KIOSK AT AIIMS</a></li>
                  </ul>
                </li>

                <!-- 2. FESTIVALS GALLERY (Opens 10 items flyout) -->
                <li class="dropdown-submenu">
                  <a class="dropdown-item d-flex justify-content-between align-items-center" href="govardhana-puja-2026.html">
                    <span>FESTIVALS GALLERY</span>
                    <span class="dropdown-plus">+</span>
                  </a>
                  <ul class="dropdown-menu sub-menu">
                    <li><a class="dropdown-item" href="govardhana-puja-2026.html">Govardhana Puja 2026</a></li>
                    <li><a class="dropdown-item" href="vijaya-dashami-2026.html">Vijaya Dashami 2026</a></li>
                    <li><a class="dropdown-item" href="sri-radhashtami-2026.html">Sri Radhashtami 2026</a></li>
                    <li><a class="dropdown-item" href="sri-krishna-janmashtami-2026.html">Sri Krishna Janmashtami 2026</a></li>
                    <li><a class="dropdown-item" href="srila-prabhupada-appearance-day-2026.html">Srila Prabhupada Appearance Day 2026</a></li>
                    <li><a class="dropdown-item" href="sri-balram-purnima-2026.html">SRI Balram Purnima 2026</a></li>
                    <li><a class="dropdown-item" href="sri-jagannath-rath-yatra-2026.html">SRI JAGANNATH RATH YATRA 2026</a></li>
                    <li><a class="dropdown-item" href="narasimha-chaturdashi-2026.html">NARASIMHA CHATURDASHI 2026</a></li>
                    <li><a class="dropdown-item" href="sri-ram-navami-2026.html">SRI RAM NAVAMI 2026</a></li>
                    <li><a class="dropdown-item" href="gaura-purnima-2026.html">GAURA PURNIMA 2026</a></li>
                  </ul>
                </li>

                <!-- 3. DIGNITARIES VISIT -->
                <li><a class="dropdown-item" href="dignitaries-visit.html">DIGNITARIES VISIT</a></li>

                <!-- 4. VIDEO GALLERY -->
                <li><a class="dropdown-item" href="video.html">VIDEO GALLERY</a></li>
              </ul>
            </li>

            <!-- INITIATIVE DROPDOWN -->
            <li class="dropdown">
              <a href="pure-for-cure.html" class="dropdown-toggle" id="initDrop">INITIATIVE +</a>
              <ul class="dropdown-menu" aria-labelledby="initDrop">
                <li><a class="dropdown-item" href="icvk.html">ICVK (Indian Culture & Values for Kids)</a></li>
                <li><a class="dropdown-item" href="pure-for-cure.html">Pure for Cure (Hospital Feeding)</a></li>
                <li><a class="dropdown-item" href="spiritual-tours.html">Spiritual Tours & Yatra</a></li>
                <li><a class="dropdown-item" href="krishna-aashraya.html">Krishna Aashraya (Home Satsang)</a></li>
                <li><a class="dropdown-item" href="gokul-school.html">Gokul School (Child Education)</a></li>
                <li><a class="dropdown-item" href="youth-empowerment-club.html">Youth Empowerment Club (FOLK)</a></li>
              </ul>
            </li>

            <!-- SEVAS DROPDOWN -->
            <li class="dropdown">
              <a href="annadanam-seva.html" class="dropdown-toggle" id="sevasDrop">SEVAS +</a>
              <ul class="dropdown-menu" aria-labelledby="sevasDrop">
                <li><a class="dropdown-item" href="support-education.html">Support Education</a></li>
                <li><a class="dropdown-item" href="annadanam-seva.html">Support Annadanam</a></li>
                <li><a class="dropdown-item" href="support-construction.html">Support Construction</a></li>
                <li><a class="dropdown-item" href="hospital-feeding-seva.html">Support Hospital Feeding</a></li>
                <li><a class="dropdown-item" href="narasimha-havan-seva.html">Narasimha Havan Seva</a></li>
                <li><a class="dropdown-item" href="ekadashi-seva.html">Ekadashi Seva</a></li>
                <li><a class="dropdown-item" href="nitya-sevas.html">Nitya Sevas</a></li>
                <li><a class="dropdown-item" href="brick-seva.html">Brick Seva</a></li>
              </ul>
            </li>
          </ul>
        </div>
      </nav>

      <!-- Right Section: Search Icon, Mandir Building Cutout & Donate Button -->
      <div class="hkm-header-right">
                <!-- Inline Menu-Positioned Search (No Overlay) -->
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
        </div>
        <div class="hkm-mandir-graphic">
          <img src="images/mandir_colored.png" alt="Hare Krishna Mandir Cutout">
        </div>
        <a href="donate.html" class="hkm-donate-orange-btn">
          DONATE NOW<br>SAVE TAX (80G)
        </a>
      </div>
    </div>
  </header>
'''

# Master Footer & Modals HTML
MASTER_FOOTER = '''
  <!-- SUBSCRIBE / NEWSLETTER AREA -->
  <div class="subscribe__area">
    <div class="container">
      <div class="row align-items-center subscribe__area-bg">
        <div class="col-xl-5 col-lg-5 mb-4 mb-lg-0">
          <div class="subscribe__area-left">
            <h2>Stay Connected</h2>
            <div class="subscribe__area-left-notification">
              <h6>Get All Notifications</h6>
              <div class="subscribe__area-left-notification-icon">
                <i class="fas fa-bell"></i>
              </div>
            </div>
          </div>
        </div>
        <div class="col-xl-7 col-lg-7">
          <div class="subscribe__area-form">
            <form onsubmit="event.preventDefault(); alert('Hare Krishna! Thank you for subscribing to HKM Guwahati notifications.'); this.reset();">
              <div class="input-group">
                <input type="email" class="form-control" placeholder="Enter Your Email Address..." required>
                <button class="btn" type="submit">Subscribe Now</button>
              </div>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
  <!-- Subscribe Area End -->

  <!-- ========================================================
       FOOTER AREA (Exact Honeycomb Background & Layout from Reference 1)
       ======================================================== -->
  <footer class="footer__two padding-top-none">
    <div class="container">
      <div class="row g-4">
        <!-- Col 1: Srila Prabhupada & Mission -->
        <div class="col-xl-4 col-lg-4 col-md-6">
          <div class="footer__two-widget">
            <div class="footer__two-widget-about">
              <a href="srila-prabhupada.html">
                <img src="images/Prabhupada-Rund-pzyy29je2ohz2m1a4n34kusq01lsw7jgih7wkwe1fc.png" alt="Srila Prabhupada">
              </a>
              <p>His Divine Grace<br>A.C. Bhaktivedanta Swami Prabhupada<br>Founder- Acharya of the world wide Hare<br>Krishna Movement</p>
              <div class="footer__two-widget-about-social">
                <ul>
                  <li><a href="https://www.facebook.com/HarekrishnamandirGuwahati" target="_blank" title="Facebook"><i class="fab fa-facebook-f"></i></a></li>
                  <li><a href="https://www.instagram.com/hkm_guwahati/" target="_blank" title="Instagram"><i class="fab fa-instagram"></i></a></li>
                  <li><a href="https://x.com/HKM_Guwahati" target="_blank" title="X / Twitter"><i class="fab fa-x-twitter"></i></a></li>
                  <li><a href="https://www.youtube.com/@HKMGuwahati" target="_blank" title="YouTube"><i class="fab fa-youtube"></i></a></li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        <!-- Col 2: Reach Us -->
        <div class="col-xl-4 col-lg-4 col-md-6">
          <div class="footer__two-widget footer-border">
            <h4>Reach Us</h4>
            <div class="footer__two-widget-location">
              <h6>Address</h6>
              <div class="footer__two-widget-location-item">
                <div class="footer__two-widget-location-item-icon">
                  <i class="fas fa-map-pin"></i>
                </div>
                <div class="footer__two-widget-location-item-info">
                  <a href="contact-us.html">Hare Krishna Mandir Marg,<br>Ghorajan, Near IIT Guwahati,<br>North Guwahati, Assam, India.<br>PIN-781031.</a>
                </div>
              </div>

              <h6>Reception Desk</h6>
              <div class="footer__two-widget-location-item">
                <div class="footer__two-widget-location-item-icon">
                  <i class="fas fa-phone-alt"></i>
                </div>
                <div class="footer__two-widget-location-item-info">
                  <a href="tel:+917099039770">+91 7099039770</a>
                  <a href="tel:+919678007305">+91 9678007305</a>
                </div>
              </div>

              <h6>E-Mail</h6>
              <div class="footer__two-widget-location-item">
                <div class="footer__two-widget-location-item-icon">
                  <i class="fas fa-envelope"></i>
                </div>
                <div class="footer__two-widget-location-item-info">
                  <a href="mailto:Info@Hkmguwahati.Org">Info@Hkmguwahati.Org</a>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Col 3: Recent Donors Timeline -->
        <div class="col-xl-4 col-lg-4 col-md-6">
          <div class="footer__two-widget footer-border">
            <h4>Recent Donors</h4>
            <div class="donors-timeline">
              <div class="donors-timeline-item">
                <div class="donors-timeline-title">Manjita Daimary Rabha Donated <span class="donors-timeline-amount">&#8377;1,100.00</span></div>
                <div class="donors-timeline-time">3 Days Ago</div>
              </div>
              <div class="donors-timeline-item">
                <div class="donors-timeline-title">PUJA BANGJANG Donated <span class="donors-timeline-amount">&#8377;510.00</span></div>
                <div class="donors-timeline-time">3 Days Ago</div>
              </div>
              <div class="donors-timeline-item">
                <div class="donors-timeline-title">Anonymous Donated <span class="donors-timeline-amount">&#8377;501.00</span></div>
                <div class="donors-timeline-time">3 Days Ago</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Copyright Bar -->
    <div class="copyright__two">
      <div class="container">
        <div class="row">
          <div class="col-xl-12">
            <span><strong><span>Copyright 2024 - All Rights Reserved. |</span></strong></span>
            <strong><a href="contact-us.html">Privacy Policy</a></strong>
            <span><strong><span>| <a href="contact-us.html">Terms &amp; Conditions</a> | <a href="sevas.html">Refund Policy</a> | <a href="contact-us.html#faq">FAQs</a></span></strong></span>
          </div>
        </div>
      </div>
    </div>
  </footer>

    
  </div>

  <!-- WhatsApp Floating Widget -->
  <div class="floating-whatsapp" style="position: fixed; bottom: 25px; right: 25px; z-index: 9999;">
    <a href="https://wa.me/919957173663?text=Hare%20Krishna" target="_blank" rel="noopener noreferrer" style="display: flex; align-items: center; justify-content: center; width: 56px; height: 56px; background-color: #25d366; color: #fff; border-radius: 50%; box-shadow: 0 4px 15px rgba(37,211,102,0.4); text-decoration: none; font-size: 30px;">
      <i class="fab fa-whatsapp"></i>
    </a>
  </div>

  <!-- Core Scripts -->
  <script src="js/jquery-3.6.0.min.js"></script>
  <script src="js/bootstrap.bundle.min.js"></script>
  <script src="js/swiper-bundle.min.js"></script>
        <!-- Live Donation Modal (Reference 1 Style with 80G Tax Exemption & Razorpay Integration) -->
  <div class="modal fade" id="liveDonationModal" tabindex="-1" aria-labelledby="liveDonationModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered" style="max-width: 480px; margin: 1.75rem auto;">
      <div class="modal-content border-0 shadow-lg position-relative" style="border-radius: 16px; overflow: hidden; background: #ffffff;">
        
        <!-- Top Saffron/Orange Solid Header (Reference 1) -->
        <div class="modal-header px-4 py-3 border-0 d-flex align-items-center justify-content-between" style="background: linear-gradient(135deg, #f5861f 0%, #d35400 100%);">
          <div class="d-flex align-items-center gap-2">
            <i class="fas fa-hand-holding-heart" style="color: #ffffff; font-size: 22px;"></i>
            <h5 class="modal-title fw-bold text-white mb-0" id="liveDonationModalLabel" style="font-size: 19px; letter-spacing: 0.3px;">
              Support Temple Sevas (80G Tax Free)
            </h5>
          </div>
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" aria-label="Close" onclick="closeHkmDonationModal()" style="filter: brightness(0) invert(1); opacity: 0.9; cursor: pointer;"></button>
        </div>

        <div class="modal-body p-4 bg-white">
          <!-- 80G Tax Exemption Notice Box -->
          <div style="background: #fff8ec; border: 1px solid #ffd8a8; border-radius: 8px; padding: 12px 16px; margin-bottom: 20px; font-size: 13.5px; color: #a34e00; display: flex; align-items: center; gap: 10px;">
            <i class="fas fa-certificate" style="color: #d9480f; font-size: 16px; flex-shrink: 0;"></i>
            <div style="line-height: 1.45;">
              <strong style="color: #c92a2a;">80G Tax Exemption:</strong> All donations are tax exempted under Section 80G of IT Act, 1961.
            </div>
          </div>

          <form id="hkmDonationModalForm" onsubmit="return handleOverlayDonationSubmit(event);">
            <!-- Select Seva / Cause -->
            <div class="mb-3">
              <label for="hkmModalSeva" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Select Seva / Cause <span class="text-danger">*</span>
              </label>
              <select class="form-select form-control" id="hkmModalSeva" onchange="handleModalSevaChange(this.value);" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 500;">
                <!-- Populated dynamically via JS based on category or full catalog -->
              </select>
            </div>

            <!-- Full Name -->
            <div class="mb-3">
              <label for="hkmModalDonorName" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Full Name <span class="text-danger">*</span>
              </label>
              <input type="text" class="form-control" id="hkmModalDonorName" placeholder="Enter your full name" required style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
            </div>

            <!-- Email & Contact Number in 2 Columns -->
            <div class="row g-2 mb-3">
              <div class="col-6">
                <label for="hkmModalDonorEmail" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                  Email Address <span class="text-danger">*</span>
                </label>
                <input type="email" class="form-control" id="hkmModalDonorEmail" placeholder="name@example.com" required style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14px;">
              </div>
              <div class="col-6">
                <label for="hkmModalDonorContact" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                  Contact Number <span class="text-danger">*</span>
                </label>
                <input type="tel" class="form-control" id="hkmModalDonorContact" placeholder="10-digit mobile" required pattern="[0-9]{10}" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14px;">
              </div>
            </div>

            <!-- Address (Optional) -->
            <div class="mb-3">
              <label for="hkmModalDonorAddress" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span>
              </label>
              <input type="text" class="form-control" id="hkmModalDonorAddress" placeholder="Your residential / city address" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px;">
            </div>

            <!-- Donation Amount: 5001, 11000, 21000, Custom Amount -->
            <div class="mb-3">
              <label for="hkmModalAmountSelect" class="form-label text-dark fw-bold mb-1" style="font-size: 13.5px;">
                Donation Amount <span class="text-danger">*</span>
              </label>
              <select class="form-select form-control" id="hkmModalAmountSelect" onchange="toggleCustomAmountInput(this.value, 'hkmModalCustomAmountWrap')" style="height: 48px; border-radius: 8px; border: 1.5px solid #ced4da; font-size: 14.5px; color: #212529; font-weight: 600;">
                <option value="5001">₹ 5,001</option>
                <option value="11000">₹ 11,000</option>
                <option value="21000">₹ 21,000</option>
                <option value="custom">Custom Amount</option>
              </select>
              <div id="hkmModalCustomAmountWrap" class="mt-2" style="display: none;">
                <div class="input-group">
                  <span class="input-group-text bg-white fw-bold" style="border: 1.5px solid #ced4da; border-right: none; border-radius: 8px 0 0 8px;">₹</span>
                  <input type="number" class="form-control" id="hkmModalCustomAmount" placeholder="Enter custom amount in ₹" value="" min="10" step="1" style="height: 48px; border: 1.5px solid #ced4da; border-left: none; border-radius: 0 8px 8px 0; font-size: 14.5px;">
                </div>
              </div>
            </div>

            <!-- CTA Button -->
            <button type="submit" class="btn w-100 py-3 mt-3 text-white fw-bold" id="hkmModalPayBtn" style="background: linear-gradient(135deg, #f5861f 0%, #d35400 100%); border: none; border-radius: 8px; font-size: 16px; letter-spacing: 0.5px; text-transform: uppercase; box-shadow: 0 4px 14px rgba(245, 134, 31, 0.4); cursor: pointer;">
              PROCEED TO PAYMENT <i class="fas fa-lock ms-2" style="margin-left: 6px;"></i>
            </button>

            <!-- Bottom Security Assurance -->
            <div class="text-center mt-3" style="font-size: 12.5px; color: #6c757d;">
              <i class="fas fa-shield-alt text-success me-1" style="color: #28a745; margin-right: 4px;"></i> Secured 256-Bit SSL Payment via Razorpay
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>

            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label for="hkmModalDonorName" class="form-label fw-bold text-dark small mb-1">Full Name <span class="text-danger">*</span></label>
                <input type="text" class="form-control" id="hkmModalDonorName" placeholder="Devotee's Name" required style="border-radius: 8px;">
              </div>
              <div class="col-md-6">
                <label for="hkmModalDonorContact" class="form-label fw-bold text-dark small mb-1">Mobile Contact <span class="text-danger">*</span></label>
                <input type="tel" class="form-control" id="hkmModalDonorContact" placeholder="10-digit mobile number" required pattern="[0-9]{10}" style="border-radius: 8px;">
              </div>
            </div>

            <div class="row g-3 mb-3">
              <div class="col-md-6">
                <label for="hkmModalDonorEmail" class="form-label fw-bold text-dark small mb-1">Email Address <span class="text-danger">*</span></label>
                <input type="email" class="form-control" id="hkmModalDonorEmail" placeholder="For sending 80G tax receipt" required style="border-radius: 8px;">
              </div>
              <div class="col-md-6">
                <label for="hkmModalDonorAddress" class="form-label fw-bold text-dark small mb-1">Address <span class="text-muted fw-normal">(Optional, for 80G Tax Receipt)</span></label>
                <input type="text" class="form-control" id="hkmModalDonorAddress" placeholder="City / Residential address" style="border-radius: 8px;">
              </div>
            </div>

            <div class="mt-4">
              <button type="submit" class="btn w-100 py-3 fw-bold text-white text-uppercase" style="background: linear-gradient(135deg, #f5861f, #d35400); border: none; border-radius: 10px; font-size: 16px; letter-spacing: 0.5px; box-shadow: 0 4px 14px rgba(245, 134, 31, 0.4);">
                Proceed to Payment <i class="fas fa-lock ms-2"></i>
              </button>
            </div>
            <div class="text-center mt-3 text-muted" style="font-size: 12.5px;">
              <i class="fas fa-shield-alt text-success me-1"></i> Secured 256-Bit SSL Payment via Razorpay Gateway
            </div>
          </form>
        </div>
      </div>
    </div>
  </div>

  <!-- Razorpay Official Checkout SDK -->
  <script src="https://checkout.razorpay.com/v1/checkout.js"></script>
  <script src="js/custom.js"></script>
'''

print("MASTER_HEADER length:", len(MASTER_HEADER))
print("MASTER_FOOTER length:", len(MASTER_FOOTER))
