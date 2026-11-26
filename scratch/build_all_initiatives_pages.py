import os
import re
import json
from bs4 import BeautifulSoup
from page_components import MASTER_HEADER

INITIATIVES_FOOTER = '''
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

def generate_initiatives_sidebar(active_slug):
    items = [
        ('pure-for-cure.html', 'Pure For Cure', 'pure-for-cure'),
        ('krishna-aashraya.html', 'Krishna Aashraya', 'krishna-aashraya'),
        ('gokul-school.html', 'Gokul School', 'gokul-school'),
        ('icvk.html', 'ICVK', 'icvk'),
        ('spiritual-tours.html', 'Spiritual Tours', 'spiritual-tours'),
        ('youth-empowerment-club.html', 'Youth Empowerment Club', 'youth-empowerment-club'),
    ]
    
    items_html = ""
    for url, label, slug in items:
        is_active = (slug == active_slug)
        active_cls = "active" if is_active else ""
        icon_html = '<span class="item-icon"><i class="fas fa-check-square me-2"></i></span>' if is_active else ''
        items_html += f'''          <li class="hkm-initiatives-sidebar-item {active_cls}">
            <a href="{url}">{icon_html}<span>{label}</span></a>
          </li>\n'''
          
    sidebar_html = f'''
        <div class="hkm-initiatives-sidebar-card">
          <h3 class="hkm-initiatives-sidebar-title">Our Initiatives</h3>
          <ul class="hkm-initiatives-sidebar-list">
{items_html}          </ul>
        </div>

        <div class="hkm-sidebar-contact-card">
          <h4>Join & Support</h4>
          <p>Get involved with our cultural, educational, and welfare programs across Guwahati and Assam.</p>
          <a href="annadanam-seva.html" class="contact-btn">
            <i class="fas fa-hand-holding-heart"></i> Donate Now
          </a>
        </div>
'''
    return sidebar_html

def get_clean_photos(filename, extra_files=[]):
    photos = []
    seen = set()
    files_to_check = [filename] + extra_files
    for fn in files_to_check:
        p = os.path.join('scratch', 'raw_pages', fn)
        if not os.path.exists(p):
            continue
        with open(p, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f.read(), 'html.parser')
        for img in soup.find_all('img'):
            src = img.get('src') or img.get('data-image')
            if not src or 'wp-content/uploads' not in src:
                continue
            src_lower = src.lower()
            if any(skip in src_lower for skip in ['mandir_colored', 'prabhupada-rund', 'hkm-logo', 'colored_logo', 'logo', 'white-blank', 'favicon', 'avatar', 'rzp_payment']):
                continue
            if any(skip in (img.get('alt') or '').lower() for skip in ['logo', 'icon', 'hare krishna mandir']):
                continue
            if src.startswith('/'):
                src = 'https://hkmguwahati.org' + src
            elif not src.startswith('http'):
                src = 'https://hkmguwahati.org/' + src
            src = src.replace('http://', 'https://')
            if src not in seen:
                seen.add(src)
                alt = img.get('alt') or fn.replace('.html', '').replace('-', ' ').title()
                photos.append({'src': src, 'alt': alt})
    return photos

INITIATIVES_CONFIG = {
    "icvk.html": {
        "title": "Indian Culture and Values for Kids (ICVK)",
        "category": "INITIATIVE",
        "slug": "icvk",
        "gallery_title": "A Few Sneak Peeks into ICVK Program",
        "extra_files": []
    },
    "pure-for-cure.html": {
        "title": "Pure for Cure (Hospital Feeding)",
        "category": "INITIATIVE",
        "slug": "pure-for-cure",
        "gallery_title": "A Few Sneak Peeks into Pure For Cure Program",
        "extra_files": ["pfc-kiosk-inauguration.html", "inauguration-of-of-satvik-food-distribution-kiosk-at-aiims.html"]
    },
    "krishna-aashraya.html": {
        "title": "Krishna Aashraya (Home Satsang)",
        "category": "INITIATIVE",
        "slug": "krishna-aashraya",
        "gallery_title": "Glimpses of Krishna Aashraya Satsang Program",
        "extra_files": []
    },
    "gokul-school.html": {
        "title": "Gokul School (Child Education)",
        "category": "INITIATIVE",
        "slug": "gokul-school",
        "gallery_title": "Some Glimpses of Gokul School",
        "extra_files": []
    },
    "spiritual-tours.html": {
        "title": "Spiritual Tours & Dham Yatras",
        "category": "INITIATIVE",
        "slug": "spiritual-tours",
        "gallery_title": "Glimpses of Pilgrimage & Dham Yatras",
        "extra_files": []
    },
    "youth-empowerment-club.html": {
        "title": "Youth Empowerment Club (FOLK)",
        "category": "INITIATIVE",
        "slug": "youth-empowerment-club",
        "gallery_title": "A Few Glimpses of FOLK (Friends Of Lord Krishna) Program",
        "extra_files": []
    }
}

raw_dir = os.path.join('scratch', 'raw_pages')

for filename, meta in INITIATIVES_CONFIG.items():
    raw_path = os.path.join(raw_dir, filename)
    if not os.path.exists(raw_path):
        print(f"File not found: {raw_path}")
        continue

    with open(raw_path, 'r', encoding='utf-8') as f:
        raw_soup = BeautifulSoup(f.read(), 'html.parser')

    page_title = meta['title']
    category = meta['category']
    slug = meta['slug']
    gallery_title = meta['gallery_title']

    col8 = raw_soup.find('div', class_=lambda c: c and 'col-lg-8' in c)
    if not col8:
        col8 = raw_soup.find('article') or raw_soup.find('main') or raw_soup.body

    # Clean embedded script/style
    for t in col8.find_all(['script', 'style', 'header', 'footer', 'nav']):
        t.decompose()
    # Remove old gallery widgets
    for g in col8.find_all(class_=re.compile(r'elementor-widget-stratum-masonry-gallery|stratum-masonry-gallery|gallery|unite', re.IGNORECASE)):
        g.decompose()

    # Remove duplicated H1/H2 identical to page title
    for h in col8.find_all(['h1', 'h2']):
        if h.text.strip().lower() in [page_title.lower(), 'our initiatives', 'initiatives']:
            h.decompose()

    # Fix image sources in col8
    for img in col8.find_all('img'):
        src = img.get('src') or ''
        if src.startswith('/'):
            img['src'] = 'https://hkmguwahati.org' + src
        elif not src.startswith('http'):
            img['src'] = 'https://hkmguwahati.org/' + src.lstrip('/')
        img['src'] = img['src'].replace('http://', 'https://')
        img['class'] = (img.get('class') or []) + ['img-fluid', 'rounded', 'mb-3']

    content_html = str(col8)

    # Safe Link replacement for known slugs only
    KNOWN_SLUGS = [
        'pure-for-cure', 'krishna-aashraya', 'gokul-school', 'icvk',
        'spiritual-tours', 'youth-empowerment-club', 'folk-friends-of-lord-krishna',
        'about-us', 'srila-prabhupada', 'krishna', 'yugadharma', 'bhagavad-gita',
        'chaitanya-mahaprabhu', 'krishna-consciousness', 'contact-us', 'services', 'sevas',
        'support-education', 'annadanam-seva', 'support-construction', 'hospital-feeding-seva',
        'narasimha-havan-seva', 'ekadashi-seva', 'nitya-sevas', 'brick-seva'
    ]
    for s in KNOWN_SLUGS:
        target = 'youth-empowerment-club' if s == 'folk-friends-of-lord-krishna' else s
        content_html = content_html.replace(f'https://hkmguwahati.org/{s}/', f'{target}.html')
        content_html = content_html.replace(f'https://hkmguwahati.org/{s}', f'{target}.html')
        content_html = content_html.replace(f'http://hkmguwahati.org/{s}/', f'{target}.html')
        content_html = content_html.replace(f'http://hkmguwahati.org/{s}', f'{target}.html')
        content_html = content_html.replace(f'https://hkmguwahati.org/service/{s}/', f'{target}.html')

    content_html = content_html.replace('https://hkmguwahati.org/', 'index.html')
    content_html = content_html.replace('wp-content.htmluploads/', 'https://hkmguwahati.org/wp-content/uploads/')

    # Get clean photos for the 3-column masonry gallery
    photos = get_clean_photos(filename, meta['extra_files'])
    photos_json = json.dumps(photos)

    # Build Masonry Items HTML (Reference 2)
    masonry_items_html = ""
    for idx, p in enumerate(photos):
        masonry_items_html += f'''          <div class="hkm-initiatives-masonry-item" data-index="{idx}" onclick="openPhotoOverlay({idx})">
            <img src="{p['src']}" alt="{p['alt']}" loading="lazy">
          </div>\n'''

    # Build Gallery Block HTML
    gallery_block_html = ""
    if photos:
        gallery_block_html = f'''
        <div class="mt-5 pt-4 border-top">
          <span class="subtitle-two">VISUAL HIGHLIGHTS</span>
          <h3 class="mb-4" style="font-family: 'Urbanist', sans-serif; font-size: 1.85rem; font-weight: 800; color: #1e73be;">{gallery_title}</h3>
          
          <!-- Reference 2: 3-Column Masonry Gallery with Natural Heights -->
          <div class="hkm-initiatives-masonry" id="initiativesMasonryGallery">
{masonry_items_html}          </div>
        </div>
'''

    sidebar_html = generate_initiatives_sidebar(slug)

    # Build Full HTML Page
    full_page_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>{page_title} - HARE KRISHNA MANDIR GUWAHATI</title>
  <meta name="description" content="{page_title} - Official Initiatives of Hare Krishna Mandir Guwahati.">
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
            <li><a href="pure-for-cure.html">{category}</a></li>
            <li style="color: #bbb;">»</li>
            <li style="color: #fca028;">{page_title.upper()}</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <!-- Page Header Title Section (Index Style) -->
  <div class="container custom__container pt-3 pb-2">
    <span class="subtitle-two">HARE KRISHNA MANDIR GUWAHATI</span>
    <h1 class="section-title">{page_title}</h1>
  </div>

  <!-- Main Content Layout: Sidebar (Col 4) + Content & Masonry Gallery (Col 8) -->
  <main class="site-main py-4" id="primary">
    <div class="container custom__container">
      <div class="row">
        <!-- Sidebar Column (Order-last on mobile, First on desktop as per Reference 1) -->
        <div class="col-lg-4 order-last order-lg-first mb-4">
          {sidebar_html}
        </div>

        <!-- Main Content & Masonry Gallery Column -->
        <div class="col-lg-8 mb-4">
          <div class="hkm-initiative-content-area" style="font-size: 1.05rem; line-height: 1.85; color: #333;">
            {content_html}
            {gallery_block_html}
          </div>
        </div>
      </div>
    </div>
  </main>

  <!-- Photo Lightbox Overlay Modal (Opens as Overlay, NOT Fullscreen) -->
  <div class="hkm-overlay-lightbox" id="hkmPhotoOverlay" role="dialog" aria-modal="true" aria-label="Photo Overlay">
    <div class="hkm-overlay-backdrop" onclick="closePhotoOverlay()"></div>
    <div class="hkm-overlay-container">
      <div class="hkm-overlay-header">
        <div class="hkm-overlay-counter">
          <span id="overlayCurrentIndex">1</span> / <span id="overlayTotalCount">{len(photos)}</span>
        </div>
        <button class="hkm-overlay-close-btn" onclick="closePhotoOverlay()" aria-label="Close overlay">&times;</button>
      </div>
      <div class="hkm-overlay-body">
        <button class="hkm-overlay-nav-btn prev" onclick="changePhotoOverlaySlide(-1)" aria-label="Previous photo">
          <i class="fas fa-chevron-left"></i>
        </button>
        <div class="hkm-overlay-image-wrapper">
          <img id="overlayActiveImg" src="" alt="Enlarged view">
        </div>
        <button class="hkm-overlay-nav-btn next" onclick="changePhotoOverlaySlide(1)" aria-label="Next photo">
          <i class="fas fa-chevron-right"></i>
        </button>
      </div>
    </div>
  </div>

  <!-- Photo Overlay Engine Script -->
  <script>
    var overlayPhotos = {photos_json};
    var overlayCurrent = 0;
    var overlayElem = document.getElementById('hkmPhotoOverlay');
    var overlayImg = document.getElementById('overlayActiveImg');
    var overlayIndexText = document.getElementById('overlayCurrentIndex');
    var overlayTotalText = document.getElementById('overlayTotalCount');

    function openPhotoOverlay(index) {{
      if (!overlayPhotos || overlayPhotos.length === 0) return;
      if (index < 0) index = 0;
      if (index >= overlayPhotos.length) index = overlayPhotos.length - 1;
      overlayCurrent = index;
      overlayImg.src = overlayPhotos[overlayCurrent].src;
      overlayImg.alt = overlayPhotos[overlayCurrent].alt || "Photo";
      if (overlayIndexText) overlayIndexText.textContent = (overlayCurrent + 1);
      if (overlayTotalText) overlayTotalText.textContent = overlayPhotos.length;
      if (overlayElem) overlayElem.classList.add('active');
      document.body.style.overflow = 'hidden';
    }}

    function closePhotoOverlay() {{
      if (overlayElem) overlayElem.classList.remove('active');
      document.body.style.overflow = '';
    }}

    function changePhotoOverlaySlide(step) {{
      if (!overlayPhotos || overlayPhotos.length === 0) return;
      overlayCurrent += step;
      if (overlayCurrent < 0) overlayCurrent = overlayPhotos.length - 1;
      if (overlayCurrent >= overlayPhotos.length) overlayCurrent = 0;
      overlayImg.style.opacity = '0.35';
      overlayImg.src = overlayPhotos[overlayCurrent].src;
      overlayImg.onload = function() {{
        overlayImg.style.opacity = '1';
      }};
      if (overlayIndexText) overlayIndexText.textContent = (overlayCurrent + 1);
    }}

    document.addEventListener('keydown', function(e) {{
      if (!overlayElem || !overlayElem.classList.contains('active')) return;
      if (e.key === 'Escape') closePhotoOverlay();
      if (e.key === 'ArrowLeft') changePhotoOverlaySlide(-1);
      if (e.key === 'ArrowRight') changePhotoOverlaySlide(1);
    }});
  </script>

  {INITIATIVES_FOOTER}
</body>
</html>
'''

    with open(filename, 'w', encoding='utf-8') as out:
        out.write(full_page_html)

    print(f"Generated Initiative Page: {filename:<30} with {len(photos)} photos in 3-column masonry gallery")

print("\nAll 6 Initiatives pages successfully generated with Reference 1 Sidebar and Reference 2 Masonry Gallery + Overlay Lightbox!")
