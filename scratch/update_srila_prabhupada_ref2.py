with open('scratch/extracted_header.html', 'r', encoding='utf-8') as f:
    header_html = f.read()

with open('scratch/extracted_footer.html', 'r', encoding='utf-8') as f:
    footer_html = f.read()

# Build updated srila-prabhupada.html exactly matching Reference 2
srila_prabhupada_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>SRILA PRABHUPADA - HARE KRISHNA MANDIR</title>
  <meta name="description" content="Discover the divine life, global mission, and transcendental literary contributions of His Divine Grace A.C. Bhaktivedanta Swami Prabhupada, Founder-Acharya of the worldwide Hare Krishna Movement.">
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
    .prabhupada-breadcrumb-banner {{
      background: linear-gradient(180deg, #fff8ee 0%, #ffffff 100%);
      padding: 22px 0;
      border-bottom: 1px solid #f0e6d6;
    }}
    .prabhupada-breadcrumb-banner a {{
      color: #666666;
      font-size: 14px;
      letter-spacing: 0.5px;
      font-weight: 700;
      text-decoration: none;
      transition: color 0.2s ease;
    }}
    .prabhupada-breadcrumb-banner a:hover {{
      color: #fca028;
    }}
    .prabhupada-breadcrumb-banner span {{
      font-size: 14px;
      letter-spacing: 0.5px;
    }}

    .prabhupada-books-img {{
      width: 100%;
      max-width: 480px;
      border-radius: 12px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
      border: 1px solid #eeeeee;
      transition: transform 0.3s ease;
    }}
    .prabhupada-books-img:hover {{
      transform: translateY(-4px);
    }}

    .shloka-callout {{
      background: #fffdf9;
      border-left: 4px solid #fca028;
      padding: 18px 22px;
      border-radius: 0 10px 10px 0;
      margin: 22px 0;
      box-shadow: 0 2px 10px rgba(252, 160, 40, 0.06);
    }}

    /* Solution Area (Video Banner - Exact Reference 2) */
    .solution__area {{
      position: relative;
      overflow: hidden;
      background-position: center center;
      background-repeat: no-repeat;
      background-size: cover;
      border-radius: 14px;
      margin: 50px 0;
      padding: 70px 45px;
      z-index: 1;
    }}
    /* Disable default dark overlay from conbix-style.css to preserve the original Srila Prabhupada artwork */
    .solution__area::before {{
      display: none !important;
    }}
    .solution__area .container {{
      position: relative;
      z-index: 2;
    }}
    .solution__area-title h2 {{
      color: #ffffff;
      font-size: 2.4rem;
      font-weight: 700;
      line-height: 1.25;
      margin-bottom: 35px;
      font-family: 'Urbanist', sans-serif;
    }}

    /* WATCH NOW Button (Exact Reference 2) */
    .btn-watch-now {{
      display: inline-block;
      background: #fca028;
      color: #ffffff !important;
      font-size: 15px;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      padding: 13px 36px;
      border-radius: 30px;
      text-decoration: none !important;
      transition: background 0.3s ease, transform 0.2s ease, box-shadow 0.2s ease;
      box-shadow: 0 4px 15px rgba(252, 160, 40, 0.35);
    }}
    .btn-watch-now:hover {{
      background: #e68d18;
      transform: translateY(-2px);
      box-shadow: 0 6px 20px rgba(252, 160, 40, 0.5);
    }}

    /* White Play Button & Pulse Rings (Exact Reference 2) */
    .video-pulse-container {{
      position: relative;
      width: 78px;
      height: 78px;
      margin: 0 auto 16px auto;
      display: flex;
      align-items: center;
      justify-content: center;
    }}
    .video-pulse-container::before,
    .video-pulse-container::after {{
      content: "";
      position: absolute;
      top: -8px;
      left: -8px;
      right: -8px;
      bottom: -8px;
      border: 2px solid rgba(255, 255, 255, 0.45);
      border-radius: 50%;
      animation: pulse-ring 2.2s linear infinite;
    }}
    .video-pulse-container::after {{
      animation-delay: 1.1s;
    }}
    @keyframes pulse-ring {{
      0% {{ transform: scale(0.95); opacity: 0.8; }}
      50% {{ transform: scale(1.18); opacity: 0.35; }}
      100% {{ transform: scale(1.38); opacity: 0; }}
    }}
    .video-play-white-btn {{
      width: 72px;
      height: 72px;
      background: #ffffff;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      text-decoration: none !important;
      box-shadow: 0 8px 25px rgba(0, 0, 0, 0.2);
      transition: transform 0.25s ease;
      position: relative;
      z-index: 2;
    }}
    .video-play-white-btn:hover {{
      transform: scale(1.08);
    }}
    .video-play-white-btn i {{
      color: #fca028;
      font-size: 20px;
      margin-left: 4px;
    }}

    /* Initiatives Grid (Matching Screenshot 2 & Reference Standard) */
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
      .solution__area {{
        padding: 50px 25px;
      }}
      .solution__area-title h2 {{
        font-size: 1.85rem;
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

{header_html}

  <!-- Breadcrumbs Banner (Exact Reference Screenshot 1) -->
  <div class="prabhupada-breadcrumb-banner">
    <div class="container text-center">
      <nav id="breadcrumbs">
        <a href="index.html">HOME</a>
        <span class="mx-2 text-warning">»</span>
        <span class="text-dark fw-bold">SRILA PRABHUPADA</span>
      </nav>
    </div>
  </div>

  <!-- MAIN ACHARYA SECTION (Exact Reference Screenshot 1 & 2) -->
  <main class="site-main bg-white section-padding" id="primary">
    <div class="container">

      <!-- SECTION TITLE & SUBTITLE (Exact Reference Screenshot 1) -->
      <div class="text-center mb-5">
        <span class="subtitle-two">GET TO KNOW OUR ACHARYA</span>
        <h2 class="section-title mb-2">His Divine Grace Vishwaguru</h2>
        <h2 class="section-title fw-bold" style="font-size: 2.3rem; color: #1e73be; margin-top: 6px;">A. C. Bhaktivedanta Swami Prabhupada</h2>
      </div>

      <!-- ROW: Narrative & Srila Prabhupada with Books Photo -->
      <div class="row align-items-center mb-5 g-4">
        <div class="col-lg-7">
          <p class="lead text-dark mb-3" style="font-size: 1.08rem; line-height: 1.8;">
            Krishna in Bhagvad Gita says whenever there is decline in religion He appears in every Yuga to re-establish the principles of <strong>‘DHARMA’</strong>. And sometimes He sends His representative or ambassador to fulfill his objective.
          </p>
          <p class="text-secondary mb-3" style="font-size: 1.02rem; line-height: 1.8;">
            About 500 years ago when Krishna appeared in Kali Yuga as Chaitanya Mahaprabhu, His chief objective was to deliver the fallen souls by propagating His holy name. He established Sankirtan &amp; the chanting of Hare Krishna Mahamantra as the Yugadharma of this Yuga. He declared that the chanting of His holy names would spread beyond the shores of India to every town and village in the world.
          </p>

          <!-- Prophetic Shloka Quote -->
          <div class="shloka-callout">
            <p class="mb-1 fw-bold fst-italic" style="color: #8e181b; font-size: 1.12rem;">
              “pṛthivīte āche yata nagarādi grāma sarvatra pracāra haibe mora nām”
            </p>
            <p class="mb-0 text-muted fst-italic" style="font-size: 1.02rem;">
              – ‘In every town and village, the chanting of My name will be heard.’
            </p>
          </div>

          <p class="text-secondary mb-3" style="font-size: 1.02rem; line-height: 1.8;">
            He predicted that His commander-in-chief would appear to accomplish this mission. And Prabhupad appeared to fulfill this prophecy.
          </p>
          <p class="text-dark fw-bold mb-0" style="font-size: 1.02rem; line-height: 1.8;">
            Srila Prabhupada is the 32nd spiritual master descending in the glorious ‘Brahma Madhva Gaudiya Sampradaya’, which begins from Lord Krishna Himself.
          </p>
        </div>

        <div class="col-lg-5 text-center">
          <img src="images/s03-srila-prabhupada-books.jpg" alt="Srila Prabhupada with books" class="prabhupada-books-img img-fluid">
        </div>
      </div>

      <!-- FULL-WIDTH BIOGRAPHY NARRATIVE -->
      <div class="row justify-content-center mb-4">
        <div class="col-lg-12">
          <p class="text-secondary mb-4" style="font-size: 1.04rem; line-height: 1.85;">
            Srila Prabhupada was born on 1<sup>st</sup> September, 1896 in Calcutta Known as Abhay Charan. He was educated at the <a href="https://en.wikipedia.org/wiki/Scottish_Church_College" target="_blank" rel="noopener" class="text-primary fw-bold text-decoration-none">Scottish Church College</a>. While working at a small pharmaceutical business, he met and became a follower of <a href="https://en.wikipedia.org/wiki/Bhaktisiddhanta_Sarasvati" target="_blank" rel="noopener" class="text-primary fw-bold text-decoration-none">Bhaktisiddhanta Sarasvati</a>. In 1950, at the age of 54, he left his family to become a <em>sannyasi</em> and started writing commentaries on Vaishnava scriptures. Later it was instruction of his spiritual master Srila Bhaktisiddhant Sarasvati Thakur to ‘Preach Krishna consciousness to the English speaking world.’ Srila Prabhupada took these instructions as his life and soul.
          </p>

          <p class="text-secondary mb-4" style="font-size: 1.04rem; line-height: 1.85;">
            At the age of 69 Srila Prabhupada set out to America in 1965 and established the International Society for Krishna Consciousness. He travelled around the world fourteen times, established more than 100 temples of Krishna and initiated more than 10000 disciples into Krishna consciousness. To revive the Krishna conscious tradition, he envisioned God-centered self-sufficient farm communities based on the principles of Simple Living, High Thinking. In 1972, he started a gurukul in Dallas, Texas – an educational institution set up according to the traditional Vedic model. He established more than 108 temples and instructed his disciples that no one should go hungry within a 10 mile radius of an ISKCON temple.
          </p>
        </div>
      </div>

      <!-- FEATURE HIGHLIGHTS: PUBLIC EYE (Exact Reference 2) -->
      <div class="mb-4">
        <p class="text-dark fw-bold mb-3" style="font-size: 1.05rem;">
          Srila Prabhupada brought the Hare Krishna Movement to the public eye by:
        </p>
        <ul class="list-unstyled mb-0 ps-1">
          <li class="d-flex align-items-center mb-2" style="font-size: 1.02rem; color: #444;">
            <i class="fas fa-chevron-right me-3" style="font-size: 13px; color: #666;"></i>
            <span>Chanting in the parks</span>
          </li>
          <li class="d-flex align-items-center mb-2" style="font-size: 1.02rem; color: #444;">
            <i class="fas fa-chevron-right me-3" style="font-size: 13px; color: #666;"></i>
            <span>Distributing the Back to Godhead Magazine</span>
          </li>
          <li class="d-flex align-items-center mb-2" style="font-size: 1.02rem; color: #444;">
            <i class="fas fa-chevron-right me-3" style="font-size: 13px; color: #666;"></i>
            <span>Conducting love feasts</span>
          </li>
          <li class="d-flex align-items-center mb-2" style="font-size: 1.02rem; color: #444;">
            <i class="fas fa-chevron-right me-3" style="font-size: 13px; color: #666;"></i>
            <span>Delivering lectures from the Bhagavad-gita and Srimad Bhagavatam in a rented store-front</span>
          </li>
        </ul>
      </div>

      <!-- TRANSCENDENTAL LITERARY CONTRIBUTIONS (Exact Reference 2) -->
      <div class="my-4">
        <p class="text-secondary mb-3" style="font-size: 1.04rem; line-height: 1.85;">
          Srila Prabhupada’s most significant contributions, perhaps, are his books. He authored over 70 volumes on the Krishna tradition, which are highly respected by scholars for their authority, depth, fidelity to the tradition, and clarity. Several of his works are used as textbooks in numerous college courses. His writings have been translated into 76 languages. His most prominent works include:
        </p>

        <p class="mb-3 text-dark" style="font-size: 1.05rem; line-height: 1.8;">
          <strong>Bhagavad-gita As It Is, the 30-volume Srimad-Bhagavatam, and the 17-volume Sri Caitanya-caritamrita.</strong>
        </p>

        <p class="text-secondary mb-3" style="font-size: 1.04rem; line-height: 1.85;">
          These books are translated in most of the major languages and are widely distributed across the world. These books have changed the lives of millions.
        </p>
        <p class="text-secondary mb-0" style="font-size: 1.04rem; line-height: 1.85;">
          According to Srila Prabhupada, Krishna Consciousness is not an arm-chair philosophy or a part-time religion; it is a way of life. He presented the philosophy of Krishna Consciousness very extensively in his books and we request everyone to make it a habit to read Srila Prabhupada’s books and be benefited by them.
        </p>
      </div>

      <!-- VIDEO CALL-TO-ACTION BANNER (Exact Reference 2) -->
      <section class="solution__area" style="background-image: url('images/Srila-Prabhupada.jpg');">
        <div class="container">
          <div class="row align-items-center">
            <div class="col-xl-9 col-lg-8">
              <div class="solution__area-title text-start mb-0">
                <span class="subtitle-two text-warning mb-2 d-inline-block">A BRIEF BIOGRAPHY</span>
                <h2 class="text-white fw-bold mb-4" style="max-width: 650px;">
                  Discover The Inspiring Journey Of Srila Prabhupada: A Brief Biography
                </h2>
                <a class="btn-watch-now" href="https://www.youtube.com/watch?v=EtWO3eghiOM" target="_blank" rel="noopener">
                  WATCH NOW
                </a>
              </div>
            </div>
            <div class="col-xl-3 col-lg-4 text-center mt-4 mt-lg-0">
              <div class="solution__area-right-video">
                <div class="video-pulse-container">
                  <a class="video-play-white-btn" href="https://www.youtube.com/watch?v=EtWO3eghiOM" target="_blank" rel="noopener" aria-label="Watch Biography Video">
                    <i class="fas fa-play"></i>
                  </a>
                </div>
                <h6 class="text-white fw-bold mb-0 text-center" style="font-size: 15px; line-height: 1.4;">
                  Watch The<br>Biography<br>video
                </h6>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- OUR POPULAR INITIATIVES SECTION (Exact Reference Screenshot 2) -->
      <section class="py-5" id="initiatives">
        <div class="text-center mb-5">
          <span class="subtitle-two">DISCOVER</span>
          <h2 class="section-title">Our Popular Initiatives</h2>
        </div>

        <div class="hk-initiative-grid">
          <!-- 1. Youth Empowerment Club (Screenshot 2: Card 1) -->
          <div class="hk-initiative-card">
            <a href="services.html#folk" class="hk-card-img-link">
              <img src="images/19-1024x681.jpg" alt="Youth Empowerment Club FOLK" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="services.html#folk" class="hk-card-title">Youth Empowerment Club</a>
            </div>
            <a href="services.html#folk" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 2. Pure for Cure (Screenshot 2: Card 2) -->
          <div class="hk-initiative-card">
            <a href="pure-for-cure.html" class="hk-card-img-link">
              <img src="images/WhatsApp-Image-2022-05-30-at-2.36.21-PM-1024x768.jpeg" alt="Pure for Cure Satvik Food Distribution" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="pure-for-cure.html" class="hk-card-title">Pure For Cure</a>
            </div>
            <a href="pure-for-cure.html" class="hk-action-btn">Learn More &raquo;</a>
          </div>

          <!-- 3. Krishna Aashraya (Screenshot 2: Card 3) -->
          <div class="hk-initiative-card">
            <a href="krishna-aashraya.html" class="hk-card-img-link">
              <img src="images/dafdefgw.jpg" alt="Krishna Aashraya Home Satsang" loading="lazy">
            </a>
            <div class="hk-card-body">
              <a href="krishna-aashraya.html" class="hk-card-title">Krishna Aashraya</a>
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
            </div>
            <a href="services.html#tours" class="hk-action-btn">Learn More &raquo;</a>
          </div>
        </div>
      </section>

    </div>
  </main>

{footer_html}
'''

with open('srila-prabhupada.html', 'w', encoding='utf-8') as f:
    f.write(srila_prabhupada_html)

print("srila-prabhupada.html updated successfully matching Reference 2!")
