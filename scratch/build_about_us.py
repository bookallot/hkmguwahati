with open('scratch/extracted_header.html', 'r', encoding='utf-8') as f:
    header_html = f.read()

with open('scratch/extracted_footer.html', 'r', encoding='utf-8') as f:
    footer_html = f.read()

about_us_html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>About Us - Hare Krishna Mandir Guwahati</title>
  <meta name="description" content="Learn about Hare Krishna Mandir Guwahati, our history, Sri Sri Radha Shyamsundar deities, and social & spiritual welfare initiatives.">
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
  <link rel="stylesheet" href="css/style.css">

  <style>
    /* Section and card responsive styling */
    .about-overview-img {{
      width: 100%;
      max-height: 520px;
      object-fit: cover;
      border-radius: 14px;
      box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
      border: 1px solid #eeeeee;
      margin-bottom: 25px;
    }}

    .about-gallery-img {{
      width: 100%;
      height: 340px;
      object-fit: cover;
      border-radius: 12px;
      box-shadow: 0 5px 18px rgba(0, 0, 0, 0.07);
      border: 1px solid #f0f0f0;
      transition: transform 0.3s ease;
    }}
    .about-gallery-img:hover {{
      transform: translateY(-3px);
    }}

    /* Initiatives Card Grid - Exact User Specification */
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
    }}

    .hk-initiative-card .hk-card-title {{
      font-size: 20px;
      line-height: 1.4;
      font-weight: 700;
      color: #222222;
      margin: 0 0 10px;
      text-decoration: none;
      transition: color 0.2s ease;
    }}

    .hk-initiative-card .hk-card-title:hover {{
      color: #1769e0;
    }}

    .hk-initiative-card .hk-card-desc {{
      font-size: 15px;
      line-height: 1.6;
      color: #555555;
      margin: 0 0 18px;
      flex-grow: 1;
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

    /* Philosophy cards */
    .philo-card {{
      background: #ffffff;
      border: 1px solid #eeeeee;
      border-radius: 12px;
      padding: 24px;
      height: 100%;
      box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
      transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .philo-card:hover {{
      transform: translateY(-3px);
      box-shadow: 0 8px 20px rgba(0, 0, 0, 0.09);
    }}

    @media (max-width: 991px) {{
      .hk-initiative-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 20px;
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

  <!-- Page Banner with Breadcrumbs -->
  <div class="page-banner">
    <div class="container text-center">
      <h1>About Us</h1>
      <div class="breadcrumb-nav">
        <a href="index.html">Home</a> <span>»</span> <span>About Us</span>
      </div>
    </div>
  </div>

  <!-- SECTION 1: Temple Overview -->
  <section class="section-padding bg-white" id="about-overview">
    <div class="container">
      <div class="text-center mb-4">
        <span class="subtitle-two">Overview</span>
        <h2 class="section-title">Hare Krishna Mandir, North Guwahati</h2>
      </div>

      <!-- Main Temple Picture -->
      <div class="text-center mb-4">
        <img src="images/DSC_2377.jpg" alt="Hare Krishna Mandir North Guwahati Campus" class="about-overview-img">
      </div>

      <div class="row justify-content-center">
        <div class="col-lg-11">
          <p class="lead text-dark mb-3" style="font-size: 1.15rem; line-height: 1.8;">
            Hare Krishna Movement, Guwahati is a Non-profit charitable institution (spiritually mentored by ISKCON Bangalore) is dedicated to teach a simpler and more natural way of life to society at large through various Social and Spiritual Welfare activities.
          </p>
          <p class="text-muted mb-4" style="font-size: 1.02rem; line-height: 1.8;">
            Hare Krishna Mandir, a Temple project by Hare Krishna Movement Guwahati was formerly inaugurated on 15th March 2021 though its activities started way back in 2010 with a modest beginning from a rented bungalow in Uzan Bazar area of Guwahati. It was established to spread the sublime message of Krishna consciousness among the people of Guwahati by spreading the glories of Hare Krishna Maha-mantra, distribution of Srila Prabhupada’s books &amp; free distribution of food (prasadam). Today it stands as a brilliantly shining icon of spirituality, devotion, and culture. Located at the northern bank of the mighty Brahmaputra, it’s a perfect place to experience peace &amp; divinity. Holistic development programs and various spiritual activities are carried out to imbibe spiritual habits among people in general leading towards a better society. And ever since its inception the number of visitors is increasing day by day due to the temple’s natural ambience and spiritual sanctity.
          </p>
        </div>
      </div>
    </div>
  </section>

  <!-- SECTION 2: Presiding Deities & Spiritual Vision -->
  <section class="section-padding bg-white pt-0" id="about-deities">
    <div class="container">
      <div class="row g-4 mb-4">
        <div class="col-md-6">
          <img src="images/IMG-20230605-WA0108.jpg" alt="Sri Sri Radha Shyamsundar Altar Darshan" class="about-gallery-img">
        </div>
        <div class="col-md-6">
          <img src="images/IMG-20230605-WA0107.jpg" alt="Hare Krishna Mandir Guwahati Sanctum" class="about-gallery-img">
        </div>
      </div>

      <div class="row justify-content-center">
        <div class="col-lg-11">
          <div class="p-4 rounded-3 border bg-white shadow-sm">
            <p class="text-dark mb-3" style="font-size: 1.05rem; line-height: 1.8;">
              The presiding Deities of the temple are the most enchanting <strong>Sri Sri Radha Shyamsundar</strong>, <strong>Sri Sri Jagannath Baladev Subhadra Mai</strong> and <strong>Sri Sri Nitai Gauranga</strong>. Their beauty captivates the heart of every visitor and transfers him to the world of divine bliss. The temple is open throughout the year and is well known for its meticulous worship and vibrant festivals.
            </p>
            <p class="text-muted mb-0" style="font-size: 1.02rem; line-height: 1.8;">
              It is with the vision to follow in the footsteps of <strong>His Divine Grace A.C. Bhaktivedanta Swami Srila Prabhupada</strong>, Founder-Acharya of the worldwide Hare Krishna Movement, the devotees at HKM Guwahati conduct their activities based on the teachings of the Bhagavad Gita and the Vedas.
            </p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SECTION 3: Our Popular Initiatives (Cards in Exact 3:2 Ratio Grid) -->
  <section class="section-padding bg-white" id="about-initiatives">
    <div class="container">
      <div class="text-center mb-5">
        <span class="subtitle-two">Discover</span>
        <h2 class="section-title">Our Popular Initiatives</h2>
        <p class="text-muted mt-2 mx-auto" style="max-width: 650px;">
          Empowering society through spiritual education, compassionate food relief, values-based culture, and community welfare.
        </p>
      </div>

      <div class="hk-initiative-grid">
        <!-- 1. Pure for Cure -->
        <div class="hk-initiative-card">
          <a href="pure-for-cure.html" class="hk-card-img-link">
            <img src="images/WhatsApp-Image-2022-05-30-at-2.36.21-PM-1024x768.jpeg" alt="Pure for Cure Food Relief" loading="lazy">
          </a>
          <div class="hk-card-body">
            <a href="pure-for-cure.html" class="hk-card-title">Pure for Cure</a>
            <p class="hk-card-desc">
              Daily distribution of hygienic, wholesome, and sanctified vegetarian meals to needy cancer patients and attendants at GMCH, BBCI, and AIIMS.
            </p>
          </div>
          <a href="pure-for-cure.html" class="hk-action-btn">Learn More &raquo;</a>
        </div>

        <!-- 2. Krishna Aashraya -->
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

        <!-- 3. Gokul School -->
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

        <!-- 4. ICVK -->
        <div class="hk-initiative-card">
          <a href="services.html#icvk" class="hk-card-img-link">
            <img src="images/WhatsApp-Image-2023-04-24-at-17.47.39-1024x768.jpg" alt="ICVK Vedic Knowledge" loading="lazy">
          </a>
          <div class="hk-card-body">
            <a href="services.html#icvk" class="hk-card-title">ICVK</a>
            <p class="hk-card-desc">
              Institute of Cultural &amp; Vedic Knowledge conducting seminars, symposiums, and systematic research on Vedic cosmology, philosophy, and mind science.
            </p>
          </div>
          <a href="services.html#icvk" class="hk-action-btn">Learn More &raquo;</a>
        </div>

        <!-- 5. Spiritual Tours -->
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

        <!-- 6. Youth Empowerment Club -->
        <div class="hk-initiative-card">
          <a href="services.html#folk" class="hk-card-img-link">
            <img src="images/19-1024x681.jpg" alt="Youth Empowerment Club FOLK" loading="lazy">
          </a>
          <div class="hk-card-body">
            <a href="services.html#folk" class="hk-card-title">Youth Empowerment Club</a>
            <p class="hk-card-desc">
              Friends of Lord Krishna (FOLK) youth movement guiding college students and young professionals in concentration, values, and purposeful living.
            </p>
          </div>
          <a href="services.html#folk" class="hk-action-btn">Learn More &raquo;</a>
        </div>
      </div>
    </div>
  </section>

  <!-- SECTION 4: The Philosophy of Gaudiya Vaishnavism -->
  <section class="section-padding bg-white" id="about-philosophy">
    <div class="container">
      <div class="text-center mb-5">
        <span class="subtitle-two">Eternal Wisdom</span>
        <h2 class="section-title">The Philosophy of Gaudiya Vaishnavism</h2>
        <p class="text-muted mt-2 mx-auto" style="max-width: 650px;">
          Rooted in timeless Vedic literature and presented by Srila Prabhupada for peace, harmony, and transcendental self-realization in modern times.
        </p>
      </div>

      <div class="row g-4">
        <!-- Krishna -->
        <div class="col-lg-4 col-md-6" id="krishna">
          <div class="philo-card">
            <div class="d-flex align-items-center mb-3">
              <span class="badge bg-primary me-2 p-2"><i class="fas fa-om text-white fs-5"></i></span>
              <h4 class="mb-0 fw-bold fs-5">Lord Sri Krishna</h4>
            </div>
            <p class="text-muted small mb-0">
              Lord Krishna is the Supreme Personality of Godhead (<em>Svayam Bhagavan</em>), the fountainhead of all avatars, possessor of all opulences in full, and the eternal well-wishing friend of every living entity.
            </p>
          </div>
        </div>

        <!-- Harinam -->
        <div class="col-lg-4 col-md-6" id="yugadharma">
          <div class="philo-card">
            <div class="d-flex align-items-center mb-3">
              <span class="badge bg-warning me-2 p-2"><i class="fas fa-bell text-dark fs-5"></i></span>
              <h4 class="mb-0 fw-bold fs-5">Yugadharma: Harinam</h4>
            </div>
            <p class="text-muted small mb-0">
              In this age of Kali, the chanting of the Holy Names — <em>Hare Krishna Hare Krishna Krishna Krishna Hare Hare / Hare Rama Hare Rama Rama Rama Hare Hare</em> — is the prime benediction for humanity.
            </p>
          </div>
        </div>

        <!-- Gita -->
        <div class="col-lg-4 col-md-6" id="gita">
          <div class="philo-card">
            <div class="d-flex align-items-center mb-3">
              <span class="badge bg-danger me-2 p-2"><i class="fas fa-book-open text-white fs-5"></i></span>
              <h4 class="mb-0 fw-bold fs-5">Bhagavad Gita As It Is</h4>
            </div>
            <p class="text-muted small mb-0">
              The supreme manual of life, explaining the soul (<em>jiva</em>), supreme controller (<em>Ishvara</em>), material nature (<em>prakriti</em>), time (<em>kala</em>), and actions (<em>karma</em>), leading directly to bhakti-yoga.
            </p>
          </div>
        </div>

        <!-- Chaitanya Mahaprabhu -->
        <div class="col-lg-4 col-md-6" id="chaitanya">
          <div class="philo-card">
            <div class="d-flex align-items-center mb-3">
              <span class="badge bg-success me-2 p-2"><i class="fas fa-hands-praying text-white fs-5"></i></span>
              <h4 class="mb-0 fw-bold fs-5">Sri Chaitanya Mahaprabhu</h4>
            </div>
            <p class="text-muted small mb-0">
              Inaugurator of the worldwide Sankirtan movement, Sri Chaitanya Mahaprabhu distributed divine love of Godhead freely to all souls regardless of caste, creed, or nationality.
            </p>
          </div>
        </div>

        <!-- Bhakti in Daily Life -->
        <div class="col-lg-4 col-md-6" id="kc">
          <div class="philo-card">
            <div class="d-flex align-items-center mb-3">
              <span class="badge bg-info me-2 p-2"><i class="fas fa-heart text-white fs-5"></i></span>
              <h4 class="mb-0 fw-bold fs-5">Devotion in Daily Life</h4>
            </div>
            <p class="text-muted small mb-0">
              Bhakti-yoga is practical: purifying consciousness by performing one's daily duties with dedication to Krishna, honoring satvik prasadam, and cultivating compassionate community service.
            </p>
          </div>
        </div>

        <!-- Srila Prabhupada -->
        <div class="col-lg-4 col-md-6">
          <div class="philo-card">
            <div class="d-flex align-items-center mb-3">
              <span class="badge bg-dark me-2 p-2"><i class="fas fa-user-circle text-white fs-5"></i></span>
              <h4 class="mb-0 fw-bold fs-5">Founder-Acharya</h4>
            </div>
            <p class="text-muted small mb-2">
              His Divine Grace A.C. Bhaktivedanta Swami Prabhupada traveled across continents at the age of 70 to make Vedic wisdom accessible globally.
            </p>
            <a href="srila-prabhupada.html" class="fw-bold text-primary small">Read Biography &raquo;</a>
          </div>
        </div>
      </div>
    </div>
  </section>

{footer_html}
'''

with open('about-us.html', 'w', encoding='utf-8') as f:
    f.write(about_us_html)

with open('about.html', 'w', encoding='utf-8') as f:
    f.write(about_us_html)

print("Saved about-us.html and about.html successfully!")
