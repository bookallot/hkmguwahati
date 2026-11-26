import os
import re
import json
from bs4 import BeautifulSoup
from page_components import MASTER_HEADER

# Dedicated Gallery Footer (WITHOUT the 6-card Initiatives section as requested by the user!)
GALLERY_FOOTER = '''
  <!-- SUBSCRIBE / NEWSLETTER AREA -->
  <div class="subscribe__area">
    <div class="container custom__container">
      <div class="row align-items-center subscribe__area-bg">
        <div class="col-xl-5 col-lg-5 lg-mb-40">
          <div class="subscribe__area-left">
            <h2>Stay Connected With Hare Krishna Mandir</h2>
            <div class="subscribe__area-left-notification">
              <div class="subscribe__area-left-notification-icon">
                <i class="far fa-bell"></i>
              </div>
              <div class="subscribe__area-left-notification-text">
                <p>Receive darshan updates, festival announcements, and spiritual wisdom in your inbox.</p>
              </div>
            </div>
          </div>
        </div>
        <div class="col-xl-7 col-lg-7">
          <div class="subscribe__area-form">
            <form action="#">
              <input type="email" name="email" placeholder="Enter Your Email Address" required>
              <button class="btn" type="submit">Subscribe Now</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- FOOTER AREA (Exact Honeycomb Background & Layout from Index) -->
  <footer class="footer__two padding-top-none">
    <div class="container custom__container">
      <div class="row">
        <!-- Col 1: About HKM -->
        <div class="col-xl-4 col-lg-4 col-md-6 lg-mb-30">
          <div class="footer__two-widget">
            <div class="footer__two-widget-about">
              <a href="index.html">
                <img src="images/logo-footer.png" alt="HKM Guwahati Logo" style="max-height: 80px; margin-bottom: 20px;" onerror="this.src='images/colored_logo_guw-1.jpg'">
              </a>
              <p>Hare Krishna Mandir Guwahati is a branch of ISKCON Bangalore, committed to propagating Krishna consciousness, cultural preservation, and unconditional public welfare across Northeast India.</p>
              <div class="footer__two-widget-about-social">
                <ul>
                  <li><a href="https://www.facebook.com/HarekrishnamandirGuwahati" target="_blank" rel="noopener noreferrer"><i class="fab fa-facebook-f"></i></a></li>
                  <li><a href="https://www.instagram.com/hkm_guwahati/" target="_blank" rel="noopener noreferrer"><i class="fab fa-instagram"></i></a></li>
                  <li><a href="https://x.com/HKM_Guwahati" target="_blank" rel="noopener noreferrer" aria-label="Twitter"><i class="fab fa-x-twitter"></i></a></li>
                  <li><a href="https://www.youtube.com/@HKMGuwahati" target="_blank" rel="noopener noreferrer"><i class="fab fa-youtube"></i></a></li>
                </ul>
              </div>
            </div>
          </div>
        </div>

        <!-- Col 2: Mandir Timings -->
        <div class="col-xl-4 col-lg-4 col-md-6 md-mb-30">
          <div class="footer__two-widget footer-border">
            <h4>Temple Darshan Timings</h4>
            <div class="footer__two-widget-location">
              <div class="footer__two-widget-location-item">
                <div class="footer__two-widget-location-item-icon">
                  <i class="far fa-clock"></i>
                </div>
                <div class="footer__two-widget-location-item-info">
                  <p>Morning Darshan</p>
                  <span>04:30 AM – 01:00 PM</span>
                </div>
              </div>
              <div class="footer__two-widget-location-item">
                <div class="footer__two-widget-location-item-icon">
                  <i class="far fa-clock"></i>
                </div>
                <div class="footer__two-widget-location-item-info">
                  <p>Evening Darshan</p>
                  <span>04:00 PM – 08:30 PM</span>
                </div>
              </div>
              <div class="footer__two-widget-location-item">
                <div class="footer__two-widget-location-item-icon">
                  <i class="fas fa-map-marker-alt"></i>
                </div>
                <div class="footer__two-widget-location-item-info">
                  <p>Location</p>
                  <span>North Guwahati, Assam 781031</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Col 3: Quick Links & Contact -->
        <div class="col-xl-4 col-lg-4 col-md-6">
          <div class="footer__two-widget footer-border">
            <h4>Quick Links</h4>
            <div class="row">
              <div class="col-6">
                <ul class="list-unstyled" style="line-height: 2.2;">
                  <li><a href="index.html" class="text-white-50 text-decoration-none">Home</a></li>
                  <li><a href="about-us.html" class="text-white-50 text-decoration-none">About Us</a></li>
                  <li><a href="srila-prabhupada.html" class="text-white-50 text-decoration-none">Srila Prabhupada</a></li>
                  <li><a href="krishna.html" class="text-white-50 text-decoration-none">Philosophy</a></li>
                  <li><a href="culture-camp-2026.html" class="text-white-50 text-decoration-none">Gallery</a></li>
                </ul>
              </div>
              <div class="col-6">
                <ul class="list-unstyled" style="line-height: 2.2;">
                  <li><a href="pure-for-cure.html" class="text-white-50 text-decoration-none">Pure For Cure</a></li>
                  <li><a href="icvk.html" class="text-white-50 text-decoration-none">ICVK</a></li>
                  <li><a href="annadanam-seva.html" class="text-white-50 text-decoration-none">Annadanam Seva</a></li>
                  <li><a href="support-education.html" class="text-white-50 text-decoration-none">Support Education</a></li>
                  <li><a href="contact-us.html" class="text-white-50 text-decoration-none">Contact Us</a></li>
                </ul>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Copyright Bottom Bar -->
      <div class="footer__two-copyright mt-5 pt-4 border-top border-secondary text-center">
        <p class="mb-0 text-white-50">© 2026 Hare Krishna Mandir Guwahati. All Rights Reserved. Designed for Devotional Service.</p>
      </div>
    </div>
  </footer>

  <!-- Search Modal -->
  <div class="modal fade" id="headerSearchModal" tabindex="-1" aria-labelledby="headerSearchModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content">
        <div class="modal-header">
          <h5 class="modal-title" id="headerSearchModalLabel">Search Hare Krishna Mandir</h5>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body">
          <form action="#" method="get">
            <div class="input-group">
              <input type="text" class="form-control" placeholder="Search sevas, festivals, articles..." required>
              <button class="btn btn-warning text-white fw-bold" type="submit"><i class="fas fa-search"></i> Search</button>
            </div>
          </form>
        </div>
      </div>
    </div>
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
  <script src="js/custom.js"></script>
'''

GALLERY_PAGES_META = {
    # Event Gallery (7)
    "culture-camp-2026.html": {
        "title": "Culture Camp 2026",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "pfc-kiosk-inauguration.html": {
        "title": "PFC Kiosk Inauguration at BBCI",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "new-classroom-block-inauguration-at-great-india-talent-school.html": {
        "title": "New Classroom Block Inauguration At Great India Talent School",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "varshikotsav-2026.html": {
        "title": "Varshikotsav 2026",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "spiritual-retreat.html": {
        "title": "Spiritual Retreat",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "sbi-guwahati-donates-school-bus.html": {
        "title": "SBI Guwahati Donates School Bus",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html": {
        "title": "Inauguration of Satvik Food Distribution Kiosk at AIIMS",
        "category": "EVENT GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },

    # Festivals Gallery (10)
    "govardhana-puja-2026.html": {
        "title": "Govardhana Puja 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "vijaya-dashami-2026.html": {
        "title": "Vijaya Dashami 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "sri-radhashtami-2026.html": {
        "title": "Sri Radhashtami 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "sri-krishna-janmashtami-2026.html": {
        "title": "Sri Krishna Janmashtami 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "srila-prabhupada-appearance-day-2026.html": {
        "title": "Srila Prabhupada Appearance Day 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "sri-balram-purnima-2026.html": {
        "title": "Sri Balram Purnima 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "sri-jagannath-rath-yatra-2026.html": {
        "title": "Sri Jagannath Rath Yatra 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "narasimha-chaturdashi-2026.html": {
        "title": "Narasimha Chaturdashi 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "sri-ram-navami-2026.html": {
        "title": "Sri Ram Navami 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },
    "gaura-purnima-2026.html": {
        "title": "Gaura Purnima 2026",
        "category": "FESTIVALS GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    },

    # Dignitaries (1)
    "dignitaries-visit.html": {
        "title": "Dignitaries Visit",
        "category": "GALLERY",
        "subtitle": "HARE KRISHNA MANDIR GUWAHATI"
    }
}

raw_dir = os.path.join('scratch', 'raw_pages')

for filename, meta in GALLERY_PAGES_META.items():
    raw_path = os.path.join(raw_dir, filename)
    if not os.path.exists(raw_path):
        print(f"File not found: {raw_path}")
        continue

    with open(raw_path, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')

    page_title = meta['title']
    category = meta['category']
    subtitle = meta['subtitle']

    # Extract all high-res clean event/festival photos (strictly excluding logo and mandir assets)
    photos = []
    seen = set()
    skip_patterns = [
        'mandir_colored', 'prabhupada-rund', 'hkm-logo', 'colored_logo',
        'logo', 'white-blank', 'favicon', 'avatar', 'rzp_payment'
    ]
    for img in soup.find_all('img'):
        src = img.get('src') or img.get('data-image')
        if not src or 'wp-content/uploads' not in src:
            continue
        
        src_lower = src.lower()
        alt_lower = (img.get('alt') or '').lower()
        
        # Check against unwanted asset patterns
        if any(sp in src_lower for sp in skip_patterns):
            continue
        if any(sp in alt_lower for sp in ['logo', 'icon', 'hare krishna mandir']):
            continue
            
        if src.startswith('/'):
            src = 'https://hkmguwahati.org' + src
        elif not src.startswith('http'):
            src = 'https://hkmguwahati.org/' + src
        src = src.replace('http://', 'https://')
        
        if src not in seen:
            seen.add(src)
            alt = img.get('alt') or page_title
            photos.append({'src': src, 'alt': alt})

    # User explicitly requested: "Remove paragraph texts from gallery pages"
    # Keep intro_html empty so the page only displays the title and the slideshow theater
    intro_html = ""

    # Build the Slideshow Theater
    photos_json = json.dumps(photos)
    first_photo = photos[0]['src'] if photos else ''

    thumbs_html = ""
    for i, p in enumerate(photos):
        active_class = "active" if i == 0 else ""
        thumbs_html += f'''          <div class="hkm-theater-thumb {active_class}" data-index="{i}" onclick="jumpToSlide({i})">
            <img src="{p['src']}" alt="{p['alt']}" loading="lazy">
          </div>\n'''

    slideshow_html = f'''
    <!-- 5-Second Photo Slideshow Theater (Reference 3 Design) -->
    <div class="hkm-gallery-theater-wrap mb-5">
      <div class="hkm-theater-stage position-relative text-center" id="galleryTheater">
        <!-- Main Image Screen -->
        <div class="hkm-theater-screen">
          <img id="theaterMainImg" src="{first_photo}" alt="{page_title}" class="img-fluid">
        </div>

        <!-- Top Control Bar: Play/Pause, 5s Badge, Counter, Fullscreen -->
        <div class="hkm-theater-top-controls">
          <div class="d-flex align-items-center gap-3">
            <button class="hkm-theater-btn" id="theaterPlayPauseBtn" title="Play / Pause Slideshow">
              <i class="fas fa-pause" id="playPauseIcon"></i>
            </button>
            <span class="hkm-theater-counter">
              <span id="currentSlideNum">1</span> / <span id="totalSlideNum">{len(photos)}</span>
            </span>
            <div class="hkm-autoplay-badge d-none d-sm-block">
              <span class="badge bg-warning text-dark px-2 py-1"><i class="far fa-clock me-1"></i>5s Slideshow</span>
            </div>
          </div>
          <div>
            <button class="hkm-theater-btn" id="theaterFullscreenBtn" title="Toggle Fullscreen">
              <i class="fas fa-expand"></i>
            </button>
          </div>
        </div>

        <!-- Previous and Next Navigation Arrows -->
        <button class="hkm-theater-nav-btn prev" id="theaterPrevBtn" aria-label="Previous Photo">
          <i class="fas fa-chevron-left"></i>
        </button>
        <button class="hkm-theater-nav-btn next" id="theaterNextBtn" aria-label="Next Photo">
          <i class="fas fa-chevron-right"></i>
        </button>

        <!-- 5-Second Interval Progress Bar -->
        <div class="hkm-theater-progress">
          <div class="hkm-theater-progress-bar" id="theaterProgressBar"></div>
        </div>
      </div>

      <!-- Bottom Thumbnail Carousel Strip -->
      <div class="hkm-theater-thumbs-container mt-3">
        <div class="hkm-theater-thumbs-track" id="theaterThumbsTrack">
{thumbs_html}        </div>
      </div>
    </div>

    <!-- Slideshow Engine Script -->
    <script>
      (function() {{
        var photos = {photos_json};
        if (!photos || photos.length === 0) return;

        var currentIndex = 0;
        var isPlaying = true;
        var slideInterval = 5000; // 5 Seconds Interval
        var timer = null;

        var mainImg = document.getElementById('theaterMainImg');
        var currentNum = document.getElementById('currentSlideNum');
        var playPauseIcon = document.getElementById('playPauseIcon');
        var playPauseBtn = document.getElementById('theaterPlayPauseBtn');
        var prevBtn = document.getElementById('theaterPrevBtn');
        var nextBtn = document.getElementById('theaterNextBtn');
        var fullscreenBtn = document.getElementById('theaterFullscreenBtn');
        var theater = document.getElementById('galleryTheater');
        var progressBar = document.getElementById('theaterProgressBar');
        var thumbs = document.querySelectorAll('.hkm-theater-thumb');

        function updateSlide(index) {{
          if (index < 0) index = photos.length - 1;
          if (index >= photos.length) index = 0;
          currentIndex = index;

          mainImg.style.opacity = '0.35';
          mainImg.src = photos[currentIndex].src;
          mainImg.onload = function() {{
            mainImg.style.opacity = '1';
          }};

          if (currentNum) currentNum.textContent = (currentIndex + 1);

          thumbs.forEach(function(t, idx) {{
            if (idx === currentIndex) {{
              t.classList.add('active');
              t.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
            }} else {{
              t.classList.remove('active');
            }}
          }});

          resetTimer();
        }}

        function resetTimer() {{
          clearInterval(timer);
          if (isPlaying) {{
            startProgressBar();
            timer = setInterval(function() {{
              updateSlide(currentIndex + 1);
            }}, slideInterval);
          }} else {{
            if (progressBar) progressBar.style.width = '0%';
          }}
        }}

        function startProgressBar() {{
          if (!progressBar) return;
          progressBar.style.transition = 'none';
          progressBar.style.width = '0%';
          setTimeout(function() {{
            progressBar.style.transition = 'width ' + slideInterval + 'ms linear';
            progressBar.style.width = '100%';
          }}, 50);
        }}

        window.jumpToSlide = function(index) {{
          updateSlide(index);
        }};

        if (prevBtn) {{
          prevBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            updateSlide(currentIndex - 1);
          }});
        }}

        if (nextBtn) {{
          nextBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            updateSlide(currentIndex + 1);
          }});
        }}

        if (playPauseBtn) {{
          playPauseBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            isPlaying = !isPlaying;
            if (isPlaying) {{
              playPauseIcon.className = 'fas fa-pause';
              resetTimer();
            }} else {{
              playPauseIcon.className = 'fas fa-play';
              clearInterval(timer);
              if (progressBar) progressBar.style.width = '0%';
            }}
          }});
        }}

        if (fullscreenBtn) {{
          fullscreenBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            if (!document.fullscreenElement) {{
              if (theater.requestFullscreen) theater.requestFullscreen();
            }} else {{
              if (document.exitFullscreen) document.exitFullscreen();
            }}
          }});
        }}

        document.addEventListener('keydown', function(e) {{
          if (e.key === 'ArrowLeft') updateSlide(currentIndex - 1);
          if (e.key === 'ArrowRight') updateSlide(currentIndex + 1);
        }});

        resetTimer();
      }})();
    </script>
'''

    full_page_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>{page_title} - HARE KRISHNA MANDIR GUWAHATI</title>
  <meta name="description" content="{page_title} - Official Photo Gallery of Hare Krishna Mandir Guwahati.">
  <link rel="icon" type="image/png" href="images/favicon.png">

  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Poppins:wght@400;500;600;700&family=Urbanist:wght@400;500;600;700;800&family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">

  <!-- Core Theme Stylesheets -->
  <link rel="stylesheet" href="css/bootstrap.min.css">
  <link rel="stylesheet" href="css/all.css">
  <link rel="stylesheet" href="css/animate.css">
  <link rel="stylesheet" href="css/swiper-bundle.min.css">
  <link rel="stylesheet" href="css/conbix-style.css">
  <link rel="stylesheet" href="css/style.css">

  <style>
    .page-breadcrumb-banner {{
      background: #fdfaf6;
      border-bottom: 1px solid #f0e6d6;
      padding: 16px 0;
      margin-bottom: 25px;
    }}
    .page-breadcrumb-banner a {{
      color: #777777;
      text-decoration: none;
      font-size: 14px;
      font-weight: 600;
      letter-spacing: 0.5px;
      transition: color 0.2s ease;
    }}
    .page-breadcrumb-banner a:hover {{
      color: #fca028;
    }}
    .page-breadcrumb-banner span {{
      font-size: 14px;
      font-weight: 600;
    }}

    .subtitle-two {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      color: #fca028;
      font-size: 15px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 1.5px;
      margin-bottom: 10px;
    }}
    .subtitle-two::before,
    .subtitle-two::after {{
      content: "";
      display: inline-block;
      width: 28px;
      height: 2px;
      background: #fca028;
    }}

    .section-title {{
      font-family: 'Urbanist', sans-serif;
      font-size: 2.35rem;
      font-weight: 800;
      color: #1e73be;
      line-height: 1.3;
      margin-bottom: 25px;
    }}
  </style>
</head>
<body class="wp-singular page-template-default">

  {MASTER_HEADER}

  <!-- Breadcrumbs Banner matching Site Standard -->
  <div class="page-breadcrumb-banner">
    <div class="container custom__container">
      <div class="row">
        <div class="col-12">
          <ul style="display: flex; gap: 8px; list-style: none; margin: 0; padding: 0; align-items: center; font-size: 14px; font-weight: 600;">
            <li><a href="index.html">HOME</a></li>
            <li style="color: #bbb;">»</li>
            <li><a href="culture-camp-2026.html">{category}</a></li>
            <li style="color: #bbb;">»</li>
            <li style="color: #fca028;">{page_title.upper()}</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <!-- Page Header Title Section (Index Style) -->
  <div class="container custom__container pt-4 pb-2 text-center">
    <span class="subtitle-two">{subtitle}</span>
    <h1 class="section-title">{page_title}</h1>
  </div>

  <!-- Main Slideshow Content Area -->
  <main class="site-main py-3" id="primary">
    <div class="container custom__container">
      {intro_html}
      {slideshow_html}
    </div>
  </main>

  {GALLERY_FOOTER}
</body>
</html>
'''

    with open(filename, 'w', encoding='utf-8') as out:
        out.write(full_page_html)

    print(f"Generated Slideshow Gallery: {filename} with {len(photos)} photos")

print("\nAll 18 Gallery pages updated with 5s Slideshow Theater and Reference 1 section removed!")
