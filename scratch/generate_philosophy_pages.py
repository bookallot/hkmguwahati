import os

# Base template function
def build_page(page_id, page_title, subtitle, heading, breadcrumb_label, hero_image, article_body_html):
    img_html = ""
    if hero_image:
        img_html = f'''
      <div class="text-center mb-5">
        <img src="{hero_image}" alt="{heading}" class="img-fluid rounded-3 shadow-sm" style="max-height: 480px; width: auto; max-width: 100%; object-fit: cover;">
      </div>
'''

    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>{page_title} - HARE KRISHNA MANDIR</title>
  <meta name="description" content="{heading} - Learn about Gaudiya Vaishnavism philosophy and eternal wisdom at Hare Krishna Mandir Guwahati.">
  <link rel="icon" type="image/png" href="images/logo-color.jpg">

  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Poppins:wght@400;500;600;700&family=Urbanist:wght@400;500;600;700;800&family=Roboto:wght@400;500;700&display=swap" rel="stylesheet">

  <!-- Core Stylesheets -->
  <link rel="stylesheet" href="css/bootstrap.min.css">
  <link rel="stylesheet" href="css/all.css">
  <link rel="stylesheet" href="css/animate.css">
  <link rel="stylesheet" href="css/swiper-bundle.min.css">
  <link rel="stylesheet" href="css/conbix-style.css">
  <link rel="stylesheet" href="css/style.css">

  <style>
    /* Page Specific Clean Styling */
    .philosophy-breadcrumb-banner {{
      background: #fdfaf6;
      border-bottom: 1px solid #f0e6d6;
      padding: 18px 0;
      margin-bottom: 40px;
    }}
    .philosophy-breadcrumb-banner a {{
      color: #777777;
      text-decoration: none;
      font-size: 14px;
      font-weight: 600;
      letter-spacing: 0.5px;
      transition: color 0.2s ease;
    }}
    .philosophy-breadcrumb-banner a:hover {{
      color: #fca028;
    }}
    .philosophy-breadcrumb-banner span {{
      font-size: 14px;
      font-weight: 600;
    }}

    /* Subtitle with Two Orange Bars */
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

    /* Article text styling */
    .article-lead-p {{
      font-size: 1.12rem;
      line-height: 1.85;
      color: #222222;
      margin-bottom: 22px;
    }}
    .article-body-p {{
      font-size: 1.05rem;
      line-height: 1.85;
      color: #4a4a4a;
      margin-bottom: 22px;
    }}

    /* Shloka and Quote Callout */
    .shloka-callout {{
      background: #fffdf9;
      border-left: 4px solid #fca028;
      padding: 22px 28px;
      border-radius: 0 12px 12px 0;
      margin: 30px 0;
      box-shadow: 0 4px 15px rgba(252, 160, 40, 0.08);
    }}
    .shloka-callout p {{
      margin: 0;
    }}

    /* Initiatives Grid */
    .hk-initiative-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 28px;
      width: 100%;
      margin: 0;
      padding: 0;
      box-sizing: border-box;
    }}
    .hk-initiative-card {{
      background: #ffffff;
      border: 1px solid #eeeeee;
      border-radius: 14px;
      overflow: hidden;
      display: flex;
      flex-direction: column;
      box-shadow: 0 5px 18px rgba(0, 0, 0, 0.07);
      transition: transform 0.25s ease, box-shadow 0.25s ease;
      height: 100%;
    }}
    .hk-initiative-card:hover {{
      transform: translateY(-4px);
      box-shadow: 0 10px 28px rgba(0, 0, 0, 0.12);
    }}
    .hk-initiative-card .hk-card-img-link {{
      display: block;
      width: 100%;
      aspect-ratio: 720 / 480;
      overflow: hidden;
      line-height: 0;
      text-decoration: none;
      background: #f8f9fa;
    }}
    .hk-initiative-card .hk-card-img-link img {{
      display: block;
      width: 100%;
      height: 100%;
      object-fit: cover;
      object-position: center;
      transition: opacity 0.2s ease, transform 0.3s ease;
    }}
    .hk-initiative-card:hover .hk-card-img-link img {{
      transform: scale(1.03);
    }}
    .hk-initiative-card .hk-card-body {{
      padding: 20px 20px 14px;
      flex: 1;
      display: flex;
      flex-direction: column;
      text-align: center;
    }}
    .hk-initiative-card .hk-card-title {{
      font-size: 20px;
      line-height: 1.4;
      font-weight: 700;
      color: #222222;
      margin: 0 0 12px;
      text-decoration: none;
      transition: color 0.2s ease;
    }}
    .hk-initiative-card .hk-card-title:hover {{
      color: #1769e0;
    }}
    .hk-initiative-card .hk-card-desc {{
      font-size: 14.5px;
      line-height: 1.65;
      color: #666666;
      margin: 0;
      flex: 1;
    }}
    .hk-initiative-card .hk-action-btn {{
      display: block;
      width: calc(100% - 36px);
      margin: 0 18px 18px;
      padding: 11px 18px;
      background: #1769e0;
      color: #ffffff !important;
      text-align: center;
      text-decoration: none !important;
      font-size: 15px;
      font-weight: 600;
      line-height: 1.4;
      border-radius: 7px;
      box-sizing: border-box;
      transition: background 0.2s ease, transform 0.2s ease;
    }}
    .hk-initiative-card .hk-action-btn:hover {{
      background: #0d55bd;
      transform: translateY(-1px);
    }}

    @media (max-width: 991px) {{
      .hk-initiative-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 20px;
      }}
      .section-title {{
        font-size: 1.95rem;
      }}
    }}
    @media (max-width: 576px) {{
      .hk-initiative-grid {{
        grid-template-columns: 1fr;
        gap: 18px;
      }}
    }}
  </style>
</head>
<body>

  <!-- Topbar Two-Tone -->
  <div class="topbar-two-tone">
    <div class="topbar-container">
      <div class="topbar-left-orange">
        <a href="sevas.html">
          <i class="fas fa-coins me-2"></i> Donate Online
        </a>
      </div>
      <div class="topbar-right-blue">
        <a href="contact-us.html" class="topbar-contact-btn">
          <i class="fas fa-address-book"></i> contact us
        </a>
        <div class="topbar-socials">
          <a href="https://www.facebook.com/HarekrishnamandirGuwahati" target="_blank" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a>
          <a href="https://www.instagram.com/hkm_guwahati/" target="_blank" aria-label="Instagram"><i class="fab fa-instagram"></i></a>
          <a href="https://x.com/HKM_Guwahati" target="_blank" aria-label="X Twitter"><i class="fab fa-x-twitter"></i></a>
          <a href="https://www.youtube.com/@HKMGuwahati" target="_blank" aria-label="YouTube"><i class="fab fa-youtube"></i></a>
        </div>
      </div>
    </div>
  </div>

  <!-- Header Area -->
  <header class="hkm-main-header">
    <div class="hkm-header-container">
      <div class="hkm-logo-wrapper">
        <a href="index.html">
          <img src="images/colored_logo_guw-1.jpg" alt="Hare Krishna Movement Guwahati" class="hkm-logo-img">
        </a>
      </div>

      <nav class="hkm-main-nav">
        <ul class="hkm-nav-list">
          <li><a href="index.html">HOME</a></li>

          <!-- ABOUT DROPDOWN -->
          <li class="dropdown">
            <a href="about-us.html" class="dropdown-toggle" id="aboutDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">ABOUT +</a>
            <ul class="dropdown-menu" aria-labelledby="aboutDrop">
              <li><a class="dropdown-item" href="about-us.html">HKM GUWAHATI</a></li>
              <li><a class="dropdown-item" href="srila-prabhupada.html">OUR ACHARYA – SRILA PRABHUPADA</a></li>
              <li class="dropdown-submenu">
                <a class="dropdown-item d-flex justify-content-between align-items-center fw-bold text-primary" href="about-us.html">
                  <span>PHILOSOPHY</span>
                  <span class="dropdown-plus">&raquo;</span>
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

          <!-- GALLERY DROPDOWN (Aligned as per 1st Reference) -->
          <li class="dropdown">
            <a href="#gallery-section" class="dropdown-toggle" id="galleryDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">GALLERY +</a>
            <ul class="dropdown-menu" aria-labelledby="galleryDrop">
              <li class="dropdown-submenu">
                <a class="dropdown-item d-flex justify-content-between align-items-center" href="#gallery-section">
                  <span>EVENT GALLERY</span>
                  <span class="dropdown-plus">+</span>
                </a>
                <ul class="dropdown-menu sub-menu">
                  <li><a class="dropdown-item" href="#gallery-section">Culture Camp 2026</a></li>
                  <li><a class="dropdown-item" href="#gallery-section">PFC Kiosk Inauguration at BBCI</a></li>
                  <li><a class="dropdown-item" href="#gallery-section">SBI Guwahati Donates School Bus</a></li>
                  <li><a class="dropdown-item" href="#gallery-section">Food Distribution Kiosk at AIIMS</a></li>
                </ul>
              </li>
              <li class="dropdown-submenu">
                <a class="dropdown-item d-flex justify-content-between align-items-center" href="#festivals-section">
                  <span>FESTIVALS GALLERY</span>
                  <span class="dropdown-plus">+</span>
                </a>
                <ul class="dropdown-menu sub-menu">
                  <li><a class="dropdown-item" href="deepotsava.html">Deepotsava</a></li>
                  <li><a class="dropdown-item" href="gita-daan.html">Gita Jayanti</a></li>
                  <li><a class="dropdown-item" href="#festivals-section">Sri Krishna Janmashtami 2026</a></li>
                  <li><a class="dropdown-item" href="#festivals-section">Sri Radhashtami 2026</a></li>
                  <li><a class="dropdown-item" href="#festivals-section">Govardhana Puja 2026</a></li>
                </ul>
              </li>
              <li><a class="dropdown-item" href="#video-gallery-section">DIGNITARIES VISIT</a></li>
              <li><a class="dropdown-item" href="video.html">VIDEO GALLERY</a></li>
            </ul>
          </li>

          <!-- INITIATIVE DROPDOWN -->
          <li class="dropdown">
            <a href="services.html" class="dropdown-toggle" id="initDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">INITIATIVE +</a>
            <ul class="dropdown-menu" aria-labelledby="initDrop">
              <li><a class="dropdown-item" href="pure-for-cure.html">Pure for Cure (Hospital Feeding)</a></li>
              <li><a class="dropdown-item" href="krishna-aashraya.html">Krishna Aashraya (Home Satsang)</a></li>
              <li><a class="dropdown-item" href="gokul-school.html">Gokul School (Child Education)</a></li>
              <li><a class="dropdown-item" href="services.html#icvk">ICVK (Cultural &amp; Vedic Studies)</a></li>
              <li><a class="dropdown-item" href="services.html#tours">Spiritual Tours</a></li>
              <li><a class="dropdown-item" href="services.html#folk">Youth Empowerment (FOLK)</a></li>
            </ul>
          </li>

          <!-- SEVAS DROPDOWN -->
          <li class="dropdown">
            <a href="sevas.html" class="dropdown-toggle" id="sevasDrop" role="button" data-bs-toggle="dropdown" aria-expanded="false">SEVAS +</a>
            <ul class="dropdown-menu" aria-labelledby="sevasDrop">
              <li><a class="dropdown-item" href="sevas.html#annadanam">Support Annadanam</a></li>
              <li><a class="dropdown-item" href="sevas.html#hospital">Support Hospital Feeding</a></li>
              <li><a class="dropdown-item" href="sevas.html#construction">Support Construction / Brick Seva</a></li>
              <li><a class="dropdown-item" href="sevas.html#sringar">Nitya Sevas (Deity Sringar)</a></li>
              <li><a class="dropdown-item" href="sevas.html#havan">Narasimha Havan Seva</a></li>
              <li><a class="dropdown-item" href="sevas.html#education">Support Education</a></li>
              <li><a class="dropdown-item" href="deepotsava.html">Deepotsava Seva</a></li>
              <li><a class="dropdown-item" href="gita-daan.html">Gita Daan Mahotsav</a></li>
            </ul>
          </li>
        </ul>
      </nav>

      <!-- Right Section: Search Icon, Mandir Building Cutout & Donate Button -->
      <div class="hkm-header-right">
        <div class="hkm-search-box" title="Search" data-bs-toggle="modal" data-bs-target="#headerSearchModal">
          <i class="fas fa-search"></i>
        </div>
        <div class="hkm-mandir-graphic">
          <img src="images/mandir_colored.png" alt="Hare Krishna Mandir Cutout">
        </div>
        <a href="sevas.html" class="hkm-donate-orange-btn">
          DONATE NOW SAVE<br>TAX 80(G)
        </a>
      </div>
    </div>
  </header>

  <!-- Breadcrumbs Banner -->
  <div class="philosophy-breadcrumb-banner">
    <div class="container text-center">
      <nav id="breadcrumbs">
        <a href="index.html">HOME</a>
        <span class="mx-2 text-warning">&raquo;</span>
        <a href="about-us.html">PHILOSOPHY</a>
        <span class="mx-2 text-warning">&raquo;</span>
        <span class="text-dark fw-bold">{breadcrumb_label}</span>
      </nav>
    </div>
  </div>

  <!-- MAIN ARTICLE CONTENT SECTION -->
  <main class="site-main bg-white section-padding pt-0" id="primary">
    <div class="container">

      <!-- SECTION TITLE -->
      <div class="text-center mb-4">
        <span class="subtitle-two">{subtitle}</span>
        <h1 class="section-title">{heading}</h1>
      </div>

{img_html}

      <!-- Narrative Body -->
      <div class="row justify-content-center">
        <div class="col-lg-10">
{article_body_html}
        </div>
      </div>

      <!-- OUR POPULAR INITIATIVES SECTION (Exact Reference Standard) -->
      <section class="pt-5 mt-5 border-top" id="initiatives">
        <div class="text-center mb-5">
          <span class="subtitle-two">DISCOVER</span>
          <h2 class="section-title">Our Popular Initiatives</h2>
        </div>

        <div class="hk-initiative-grid">
          <!-- 1. Youth Empowerment Club -->
          <div class="hk-initiative-card">
            <a href="services.html#folk" class="hk-card-img-link">
              <img src="images/19-1024x681.jpg" alt="Youth Empowerment Club FOLK" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="services.html#folk" class="hk-card-title">Youth Empowerment Club</a>
              <p class="hk-card-desc">
                Friends of Lord Krishna (FOLK) youth movement guiding college students and young professionals in focus, moral values, and purposeful living.
              </p>
            </div>
            <a href="services.html#folk" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 2. Pure for Cure -->
          <div class="hk-initiative-card">
            <a href="pure-for-cure.html" class="hk-card-img-link">
              <img src="images/WhatsApp-Image-2022-05-30-at-2.36.21-PM-1024x768.jpeg" alt="Pure for Cure Food Relief" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="pure-for-cure.html" class="hk-card-title">Pure for Cure</a>
              <p class="hk-card-desc">
                Daily hot, wholesome, and sanctified meals distributed to needy cancer patients and attendants across BBCI, GMCH, and AIIMS.
              </p>
            </div>
            <a href="pure-for-cure.html" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 3. Krishna Aashraya -->
          <div class="hk-initiative-card">
            <a href="krishna-aashraya.html" class="hk-card-img-link">
              <img src="images/dafdefgw.jpg" alt="Krishna Aashraya Satsang" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="krishna-aashraya.html" class="hk-card-title">Krishna Aashraya</a>
              <p class="hk-card-desc">
                Home-based devotional congregation connecting families across Assam through Harinam sankirtan, Bhagavad-gita study, and sacred association.
              </p>
            </div>
            <a href="krishna-aashraya.html" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 4. Gokul School -->
          <div class="hk-initiative-card">
            <a href="gokul-school.html" class="hk-card-img-link">
              <img src="images/DSC04792-1024x683.jpg" alt="Gokul School Cultural Education" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="gokul-school.html" class="hk-card-title">Gokul School</a>
              <p class="hk-card-desc">
                Weekend values-based cultural schooling for children aged 5 to 15, nurturing Vedic morals, shloka recitation, character, and Indian heritage.
              </p>
            </div>
            <a href="gokul-school.html" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 5. ICVK -->
          <div class="hk-initiative-card">
            <a href="services.html#icvk" class="hk-card-img-link">
              <img src="images/WhatsApp-Image-2023-04-24-at-17.47.39-1024x768.jpg" alt="ICVK Vedic Knowledge" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="services.html#icvk" class="hk-card-title">ICVK</a>
              <p class="hk-card-desc">
                Institute of Cultural &amp; Vedic Knowledge conducting seminars, symposiums, and research on Vedic cosmology, philosophy, and mind science.
              </p>
            </div>
            <a href="services.html#icvk" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 6. Spiritual Tours -->
          <div class="hk-initiative-card">
            <a href="services.html#tours" class="hk-card-img-link">
              <img src="images/SPIRITUAL-T-1024x768.jpeg" alt="Spiritual Tours Pilgrimage" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="services.html#tours" class="hk-card-title">Spiritual Tours</a>
              <p class="hk-card-desc">
                Enriching pilgrimage journeys to sacred Vedic holy places such as Sri Vrindavan, Mayapur, Jagannath Puri, and Dwarka with expert guidance.
              </p>
            </div>
            <a href="services.html#tours" class="hk-action-btn">Learn More &raquo;</a>
          </div>
        </div>
      </section>

    </div>
  </main>

  <!-- ========================================================
       SUBSCRIBE / NEWSLETTER AREA (Exact Standard)
       ======================================================== -->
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
                  <a href="tel:+917099039770">+917099039770</a> ;<br>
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

  <!-- Search Modal -->
  <div class="modal fade" id="headerSearchModal" tabindex="-1" aria-labelledby="searchModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
      <div class="modal-content border-0 shadow-lg" style="border-radius: 12px; overflow: hidden;">
        <div class="modal-header bg-light border-bottom">
          <h5 class="modal-title fw-bold" id="searchModalLabel"><i class="fas fa-search text-danger me-2"></i> Search Website</h5>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>
        <div class="modal-body p-4">
          <form onsubmit="event.preventDefault(); window.location.href='sevas.html';">
            <div class="input-group mb-3">
              <input type="text" id="siteSearchInput" class="form-control form-control-lg" placeholder="Search sevas, festivals, timings, philosophy..." required autofocus>
              <button class="btn btn-danger px-4" type="submit"><i class="fas fa-search"></i></button>
            </div>
          </form>
          <div class="small text-muted">
            <span class="fw-bold text-dark">Popular searches:</span>
            <a href="deepotsava.html" class="badge bg-light text-dark border me-1">Deepotsava</a>
            <a href="gita-daan.html" class="badge bg-light text-dark border me-1">Gita Jayanti</a>
            <a href="sevas.html#annadanam" class="badge bg-light text-dark border me-1">Annadanam</a>
            <a href="darshan.html" class="badge bg-light text-dark border me-1">Darshan Timings</a>
          </div>
        </div>
      </div>
    </div>
  </div>

  <!-- Floating WhatsApp with Red Badge 1 -->
  <div class="floating-whatsapp-container">
    <a href="https://wa.me/917099039770?text=Hare%20Krishna!%20I%20would%20like%20to%20know%20more%20about%20HKM%20Guwahati%20services." class="floating-whatsapp-btn" target="_blank" title="WhatsApp Chat">
      <i class="fab fa-whatsapp"></i>
      <span class="floating-whatsapp-badge">1</span>
    </a>
  </div>

  <!-- Scroll Top Button -->
  <a href="#top" class="scroll-top-round" title="Back to top">
    <i class="fas fa-chevron-up"></i>
  </a>

  <!-- Core JavaScript -->
  <script src="js/jquery.min.js"></script>
  <script src="js/bootstrap.min.js"></script>
  <script src="js/swiper-bundle.min.js"></script>
  <script src="js/webxdp.min.js"></script>
  <script src="js/main.js"></script>
</body>
</html>
'''
    return html

# 1. KRISHNA
krishna_body = '''
          <p class="article-lead-p">
            Lord <strong>Sri Krishna</strong> is popularly known as, the charming blue bodied, flute bearing God who appeared on this planet about five thousand years ago to destroy the demons and reestablish religion. His glory is widespread as the disseminator of the matchless spiritual wisdom &ndash; <em>Srimad Bhagavad-gita</em> and performer of innumerable divine pastimes.
          </p>
          <p class="article-body-p">
            The true identity of Lord Krishna is not limited to just being a God with unmatched mystical power. The Vedic scriptures repeatedly assert that Krishna is <strong>&lsquo;Bhagavan&rsquo;</strong> &ndash; the Supreme Personality of Godhead. He is the original source of all material and spiritual worlds. He is the original source of all the Gods, demigods and living entities. He is the master and Supreme controller of all that be.
          </p>

          <div class="shloka-callout">
            <h5 class="fw-bold mb-2" style="color: #8e181b;"><i class="fas fa-om me-2"></i> Who is Bhagavan?</h5>
            <p class="fst-italic text-dark mb-0" style="font-size: 1.05rem; line-height: 1.75;">
              The word &lsquo;<strong>Bhagavan</strong>&rsquo; means one who is complete in six opulences &ndash; <strong>strength, intelligence, wealth, beauty, fame, and renunciation</strong>. A person who possesses all these six opulences in full is God, the Supreme Personality of Godhead. Krishna has all these six opulences in full, and this is confirmed by great spiritual authorities like Vyasadeva, Narada, and Asita.
            </p>
          </div>

          <p class="article-body-p">
            <strong>The original form of God:</strong> 5000 years ago Lord Krishna appeared in His original, eternal form to perform various pastimes or <em>lilas</em>. Vedic scriptures describe that the Lord possesses an eternal, blissful, spiritual body (&lsquo;<em>sac-cid-ananda vigraha</em>&rsquo;). He is not an ordinary mortal conditioned by material nature; rather, material nature is one of His multifarious energies working under His divine direction. By rendering loving devotional service unto Lord Sri Krishna, the living entity attains liberation from the cycle of birth and death and returns back home, back to Godhead.
          </p>
'''

# 2. YUGADHARMA
yugadharma_body = '''
          <div class="shloka-callout text-center py-4 mb-4">
            <h4 class="fw-bold mb-3" style="color: #8e181b; font-family: 'Urbanist', sans-serif;">The Maha-Mantra for the Kali Yuga</h4>
            <p class="fw-bold mb-2" style="font-size: 1.35rem; color: #1e73be; line-height: 1.6;">
              Hare Krishna Hare Krishna Krishna Krishna Hare Hare<br>
              Hare Rama Hare Rama Rama Rama Hare Hare
            </p>
            <p class="text-muted small fst-italic mt-2 mb-0">
              The Great Chanting for Deliverance prescribed across all Vedic scriptures
            </p>
          </div>

          <p class="article-lead-p">
            As per the Vedic scriptures there are four ages or &lsquo;yugas&rsquo; known as the <strong>Satya-yuga, Treta-yuga, Dvapara-yuga, and Kali-yuga</strong>. Just as the calendar year rotates through four seasons, these cosmic ages repeat in an eternal cycle.
          </p>

          <p class="article-body-p">
            The cycle of <strong>Satya-yuga</strong> is characterized by virtue, wisdom and religion, there being practically no ignorance and vice. In the <strong>Treta-yuga</strong> vice is introduced. In the <strong>Dvapara-yuga</strong> there is an even greater decline from virtue and religion, vice increasing. And in the <strong>Kali-yuga</strong> (the present age which began about 5,000 years ago) there is an abundance of quarrel, ignorance, irreligion and vice.
          </p>

          <p class="article-body-p">
            For each yuga there is a prescribed method of self-realization called <em>yugadharma</em>. The word <em>yuga</em> means age and <em>dharma</em> means the path of religion. Srimad-Bhagavatam (12.3.52) declares:
          </p>

          <div class="shloka-callout">
            <p class="fw-bold fst-italic mb-2" style="color: #8e181b; font-size: 1.1rem;">
              kṛte yad dhyāyato viṣṇuṁ tretāyāṁ yajato makhaiḥ<br>
              dvāpare paricaryāyāṁ kalau tad dhari-kīrtanāt
            </p>
            <p class="text-dark fst-italic mb-0" style="font-size: 1.02rem; line-height: 1.75;">
              &ldquo;Whatever result was obtained in Satya-yuga by meditating on Vishnu, in Treta-yuga by performing sacrifices and in Dvapara-yuga by serving the Lord&rsquo;s lotus feet, can be obtained in Kali-yuga simply by chanting the Hare Krishna Maha-mantra.&rdquo;
            </p>
          </div>

          <p class="article-body-p">
            It is specifically enjoined in the sacred <em>Kali-santarana Upanishad</em>:
          </p>

          <div class="shloka-callout">
            <p class="fw-bold fst-italic mb-2" style="color: #1e73be; font-size: 1.08rem;">
              hare kṛṣṇa hare kṛṣṇa kṛṣṇa kṛṣṇa hare hare<br>
              hare rāma hare rāma rāma rāma hare hare<br>
              iti ṣoḍaśakaṁ nāmnāṁ kali-kalmaṣa-nāśanaṁ<br>
              nātaḥ parataropāyaḥ sarva-vedeṣu dṛśyate
            </p>
            <p class="text-dark fst-italic mb-0" style="font-size: 1.02rem; line-height: 1.75;">
              &ldquo;These sixteen names composed of thirty-two syllables are the only means to counteract the evil effects of the Kali-yuga. In all the Vedas, there is no more sublime method found for this age.&rdquo;
            </p>
          </div>

          <p class="article-body-p">
            The Vedic scriptures inform that the chanting of this Hare Krishna Maha-mantra composed of sixteen words is the prime process of yoga for this age. It cleanses the mirror of the heart, extinguishes the fire of material suffering, and awakens pure love of Godhead (<em>prema pum-artho mahan</em>).
          </p>
'''

# 3. BHAGAVAD-GITA
bhagavad_gita_body = '''
          <p class="article-lead-p">
            General understanding of the masses is that <strong>Bhagavad-Gita</strong> is a holy book of Hindu religion, an armchair book for the retirement years or an ancient scripture full of philosophical intricacies. All these opinions make the Gita seem more or less outdated in the modern context. But by learning from authorized spiritual sources, one understands that Bhagavad-gita is much more than this: <strong>it is a guide book to lead an enjoyable, purposeful, and blissful life</strong>. In other words, it is a user&rsquo;s manual to lead a meaningful human life.
          </p>

          <p class="article-body-p">
            Lord Krishna imparted this knowledge to Arjuna in the battlefield of Kurukshetra, when the latter was in a distressful condition, overcome by illusion and grief. Upon receiving this timeless knowledge, Arjuna became free from all doubts and returned to his happy, resolute, and stable position. All of us undergo difficult situations in life, and often become overwhelmed by those crises. The Bhagavad Gita provides the ultimate transcendental answers to elevate us beyond anxiety.
          </p>

          <div class="shloka-callout">
            <h5 class="fw-bold mb-2" style="color: #8e181b;"><i class="fas fa-book-open me-2"></i> How Relevant is the Gita in Modern Times?</h5>
            <p class="text-dark mb-2" style="font-size: 1.05rem; line-height: 1.75;">
              Everyone wants to be happy and everyone is constantly searching for that happiness. Whether a child or an old person, poor or rich, educated or illiterate, happiness is the common pursuit of all living entities.
            </p>
            <p class="text-dark mb-0" style="font-size: 1.05rem; line-height: 1.75;">
              Just like when we purchase a new gadget, a user&rsquo;s manual comes with it. The manual teaches us how to make the best use of that gadget and derive optimum performance from it. Similarly, God has created this material world and has given human beings a wonderful machine called the human body. To derive optimum happiness from this human life, God has provided the user&rsquo;s manual &ndash; the <strong>Bhagavad Gita</strong>.
            </p>
          </div>

          <p class="article-body-p">
            In modern times when people are more confused, stressed, and misdirected than ever, the Gita becomes all the more relevant for the individual as well as society. It explains the five basic truths:
          </p>
          <ul class="mb-4" style="line-height: 1.9; font-size: 1.05rem; color: #333;">
            <li><strong>Īśvara</strong> &ndash; The Supreme Controller (Lord Sri Krishna)</li>
            <li><strong>Jīva</strong> &ndash; The Living Entity (the eternal conscious soul)</li>
            <li><strong>Prakṛti</strong> &ndash; Material Nature (composed of three modes: goodness, passion, and ignorance)</li>
            <li><strong>Kāla</strong> &ndash; Eternal Time (the powerful factor causing change and dissolution)</li>
            <li><strong>Karma</strong> &ndash; Activities and their karmic reactions</li>
          </ul>
          <p class="article-body-p">
            By studying Bhagavad Gita As It Is under the guidance of Srila Prabhupada, one directly learns the science of self-realization, masters mind control, and attains unbroken inner peace.
          </p>
'''

# 4. CHAITANYA MAHAPRABHU
chaitanya_body = '''
          <p class="article-lead-p">
            <strong>Sri Chaitanya Mahaprabhu</strong> appeared on 18th February, 1486 during the night of a full lunar eclipse in Mayapur, Navadvipa (West Bengal). Historically He is celebrated as the founder of the &lsquo;bhakti movement&rsquo; that revolutionized India. Lord Chaitanya Mahaprabhu gave the simplest and most sublime way of surrendering unto Lord Krishna: <strong>the congregational chanting of Krishna&rsquo;s holy names (Sankirtana)</strong>.
          </p>

          <p class="article-body-p">
            He is the inaugurator of the Sankirtana movement, which spread like wildfire across Bengal, Orissa, and South India. Later Lord Chaitanya personally propagated this divine love of Godhead in other parts of the country. Sankirtana refers to congregational singing of the holy names of the Lord with mridanga and kartalas.
          </p>

          <div class="shloka-callout">
            <h5 class="fw-bold mb-2" style="color: #8e181b;"><i class="fas fa-hands-praying me-2"></i> The Philosophy of Sri Chaitanya Mahaprabhu</h5>
            <p class="text-dark fst-italic mb-0" style="font-size: 1.05rem; line-height: 1.8;">
              The philosophy of Sri Chaitanya Mahaprabhu is to remain in whatever position we are and simply chant the <strong>Hare Krishna Maha-mantra</strong> with devotion. This will not only liberate us from the mires of material existence but also award us the rarest and highest attainment: pure, unalloyed love of Godhead (<em>Kṛṣṇa-prema</em>).
            </p>
          </div>

          <p class="article-body-p">
            Five thousand years ago, Lord Krishna appeared on earth for reestablishing the lost tenets of religion. He gave the message of Bhagavad-gita for the benefit of all humanity. At the conclusion of the Gita, Lord Krishna instructed: <em>&ldquo;Abandon all varieties of religion and just surrender unto Me. I shall deliver you from all sinful reactions. Do not fear.&rdquo;</em>
          </p>

          <p class="article-body-p">
            Lord Krishna gave this message at the end of Dvapara-yuga, and gradually Kali-yuga began. In this Kali-yuga people were not so qualified to understand or follow such a high standard of unconditional surrender. Therefore, the Supreme Lord Krishna Himself appeared again in the form of His own devotee &ndash; <strong>Sri Chaitanya Mahaprabhu</strong> &ndash; to personally demonstrate how to surrender to Krishna and taste the sweetness of pure devotional service.
          </p>
'''

# 5. KRISHNA CONSCIOUSNESS
krishna_consciousness_body = '''
          <p class="article-lead-p">
            <strong>Krishna consciousness</strong> means to work in full knowledge of one&rsquo;s eternal relationship with the Supreme Absolute Truth, and the perfection of this consciousness is full knowledge of Krishna, the Supreme Personality of Godhead. A pure soul is the eternal servant of God as His fragmental part and parcel. We are all meant to serve the Lord in a transcendental loving relationship in the spiritual realm. When we forget this eternal constitutional position, we become entangled in the dualities of this material world.
          </p>

          <p class="article-body-p">
            <strong>Dharma</strong> means to abide by the divine laws of God. Just like a good citizen is he who knows his relationship with the state and abides by the laws of the country. One who doesn&rsquo;t care for or violates state laws is called a lawbreaker, and is put into a correctional house for reformation. Similarly, the living entities are part and parcel of God, and when they defy the laws of God, they are placed in this material universe to undergo reformation through karmic reactions.
          </p>

          <div class="shloka-callout">
            <h5 class="fw-bold mb-2" style="color: #8e181b;"><i class="fas fa-heart me-2"></i> Two Fundamental Principles of Krishna Consciousness</h5>
            <p class="text-dark mb-2" style="font-size: 1.05rem; line-height: 1.75;">
              1. <strong>Always remember Krishna:</strong> Aligning our thoughts, words, and daily activities in the joyful service of the Supreme Lord.
            </p>
            <p class="text-dark mb-0" style="font-size: 1.05rem; line-height: 1.75;">
              2. <strong>Never forget Krishna:</strong> Guarding our consciousness against illusion, greed, pride, and material entanglement through regular chanting and reading of Vedic literature.
            </p>
          </div>

          <p class="article-body-p">
            In this conditioned life of the material world, we are revolving through the cycle of 8,400,000 species of life and thus suffering in many ways. The rare human form of life is an opportunity to break free from this repeated cycle of birth, old age, disease, and death.
          </p>

          <p class="article-body-p">
            Krishna consciousness is a direct, practical, and scientific process of linking ourselves with the Supreme Lord by engaging in His loving devotional service (<em>Bhakti-yoga</em>). It stands on authorized Vedic authority and is open to everyone regardless of caste, creed, gender, or nationality. We should endeavor, therefore, to cultivate Krishna consciousness and make our human life a sublime success.
          </p>
'''

pages_data = [
    {
        "filename": "krishna.html",
        "title": "KRISHNA",
        "subtitle": "Learn More",
        "heading": "Who is Krishna? Unveiling the Divine Mystery!",
        "breadcrumb": "KRISHNA",
        "hero_image": "images/g03-krishna-with-cow.jpg",
        "body": krishna_body
    },
    {
        "filename": "yugadharma.html",
        "title": "YUGADHARMA",
        "subtitle": "Delve Deeper",
        "heading": "Yugadharma: The Dharma of Each Yuga",
        "breadcrumb": "YUGADHARMA",
        "hero_image": None,
        "body": yugadharma_body
    },
    {
        "filename": "bhagavad-gita.html",
        "title": "BHAGAVAD GITA",
        "subtitle": "Uncover More",
        "heading": "Unlock the Truth of the Bhagavad Gita",
        "breadcrumb": "BHAGAVAD GITA",
        "hero_image": "images/bhagavad-gita-jayanti.jpg",
        "body": bhagavad_gita_body
    },
    {
        "filename": "chaitanya-mahaprabhu.html",
        "title": "CHAITANYA MAHAPRABHU",
        "subtitle": "Dive into Chaitanya Mahaprabhu's life",
        "heading": "Sri Chaitanya Mahaprabhu",
        "breadcrumb": "CHAITANYA MAHAPRABHU",
        "hero_image": "images/lord-chaitanya.jpg",
        "body": chaitanya_body
    },
    {
        "filename": "krishna-consciousness.html",
        "title": "KRISHNA CONSCIOUSNESS",
        "subtitle": "Explore More",
        "heading": "Discover Krishna Consciousness",
        "breadcrumb": "KRISHNA CONSCIOUSNESS",
        "hero_image": None,
        "body": krishna_consciousness_body
    }
]

for p in pages_data:
    content = build_page(
        page_id=p["title"].lower().replace(' ', '-'),
        page_title=p["title"],
        subtitle=p["subtitle"],
        heading=p["heading"],
        breadcrumb_label=p["breadcrumb"],
        hero_image=p["hero_image"],
        article_body_html=p["body"]
    )
    with open(p["filename"], "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Generated {p['filename']} ({len(content)} bytes)")

print("All 5 philosophy pages generated successfully!")
