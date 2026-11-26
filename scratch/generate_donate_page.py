import os

with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc = f.read()

# Extract MASTER_HEADER
h_start = pc.find("MASTER_HEADER = '''") + len("MASTER_HEADER = '''")
h_end = pc.find("'''", h_start)
master_header = pc[h_start:h_end]

# Extract MASTER_FOOTER
f_start = pc.find("MASTER_FOOTER = '''") + len("MASTER_FOOTER = '''")
f_end = pc.find("'''", f_start)
master_footer = pc[f_start:f_end]

# Ensure header and topbar link directly to donate.html
master_header = master_header.replace('href="annadanam-seva.html" class="hkm-donate-orange-btn"', 'href="donate.html" class="hkm-donate-orange-btn"')
master_header = master_header.replace('href="javascript:void(0)" class="hkm-donate-orange-btn"', 'href="donate.html" class="hkm-donate-orange-btn"')
master_header = master_header.replace('onclick="openHkmDonationModal(\'General Devotional Offering\'); return false;"', '')
master_header = master_header.replace('data-bs-toggle="modal" data-bs-target="#liveDonationModal"', '')

# Topbar link
master_header = master_header.replace('href="annadanam-seva.html"><i class="fas fa-coins me-2"></i>Donate Online</a>', 'href="donate.html"><i class="fas fa-coins me-2"></i>Donate Online</a>')
master_header = master_header.replace('href="javascript:void(0)"><i class="fas fa-coins me-2"></i>Donate Online</a>', 'href="donate.html"><i class="fas fa-coins me-2"></i>Donate Online</a>')

donate_body = """
  <!-- Breadcrumb Banner matching Site Standard -->
  <div class="page-breadcrumb-banner" style="background: #fdfaf6; border-bottom: 1px solid #f0e6d6; padding: 18px 0; margin-bottom: 30px;">
    <div class="container custom__container">
      <div class="d-flex align-items-center justify-content-between flex-wrap gap-2">
        <div>
          <span style="font-size: 13px; font-weight: 700; color: #b75500; text-transform: uppercase; letter-spacing: 1px;">HARE KRISHNA MANDIR GUWAHATI</span>
          <h1 class="h3 fw-bold mb-0 text-dark" style="font-family: 'Urbanist', sans-serif;">Online Devotional &amp; Charitable Offerings</h1>
        </div>
        <div>
          <a href="index.html" style="color: #64748b; text-decoration: none; font-size: 14px; font-weight: 600;">HOME</a> 
          <span class="mx-2 text-muted">&raquo;</span> 
          <span class="text-warning fw-bold" style="font-size: 14px;">DONATE ONLINE</span>
        </div>
      </div>
    </div>
  </div>

  <main class="site-main py-2" id="primary">
    <div class="container custom__container">

      <!-- 80G Tax Exemption Notice Banner -->
      <div class="alert alert-warning border-0 p-4 mb-5 rounded-4 shadow-sm" style="background: linear-gradient(135deg, #fff8eb 0%, #fff1d6 100%); border-left: 6px solid #f5861f !important;">
        <div class="row align-items-center">
          <div class="col-lg-8 col-md-7 mb-3 mb-md-0">
            <div class="d-flex align-items-center gap-3">
              <div style="width: 52px; height: 52px; border-radius: 12px; background: #f5861f; color: #fff; display: flex; align-items: center; justify-content: center; font-size: 24px;">
                <i class="fas fa-certificate"></i>
              </div>
              <div>
                <h4 class="fw-bold mb-1" style="color: #8e181b; font-size: 20px;">100% Tax Exemption Under Section 80G</h4>
                <p class="mb-0 text-dark small" style="line-height: 1.5;">
                  All donations to <strong>Hare Krishna Movement Guwahati</strong> are tax-exempted under Section 80G of the Income Tax Act, 1961. Receipts with 80G certificate are sent promptly via email and WhatsApp.
                </p>
              </div>
            </div>
          </div>
          <div class="col-lg-4 col-md-5 text-md-end">
            <button type="button" class="btn btn-warning px-4 py-3 fw-bold text-white text-uppercase rounded-pill shadow-sm" style="background: linear-gradient(135deg, #f5861f, #d35400); border: none;" onclick="openHkmDonationModal('General Devotional Offering', '1100');">
              <i class="fas fa-hand-holding-heart me-2"></i> Custom Offering
            </button>
          </div>
        </div>
      </div>

      <!-- ========================================================
           SECTION 1: NITYA SEVA (Daily Deity Worship)
           ======================================================== -->
      <section class="seva-category-section mb-5">
        <div class="team__area-title t-left mb-4">
          <span class="subtitle-two">DAILY DEITY WORSHIP</span>
          <h2>Nitya Seva</h2>
        </div>

        <div class="row g-4">
          <!-- Card 1: Mangal Aarti -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/mangal-aarti.jpg" alt="Mangal Aarti Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(245, 134, 31, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Nitya Seva</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Mangal Aarti</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 1,100
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor the auspicious pre-dawn Mangal Aarti ceremony and receive divine blessings for peace, health, and spiritual prosperity.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Mangal Aarti" data-amt="1100"
                          onclick="openHkmDonationModal('Mangal Aarti', '1100');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 2: Shringar Aarti -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/card-nitya-sringar.webp" alt="Shringar Aarti Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(245, 134, 31, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Nitya Seva</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Shringar Aarti</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 2,100
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Offer opulent fresh fragrant flower garlands, sacred tulasi, silken attire, and ornaments to Sri Sri Radha Govinda.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Shringar Aarti" data-amt="2100"
                          onclick="openHkmDonationModal('Shringar Aarti', '2100');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 3: Bhog Aarti -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/bhog-aarti.jpg" alt="Bhog Aarti Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(245, 134, 31, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Nitya Seva</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Bhog Aarti</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 5,100
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor the grand midday Rajbhog offering prepared with pure desi ghee, organic grains, seasonal fruits, and love.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Bhog Aarti" data-amt="5100"
                          onclick="openHkmDonationModal('Bhog Aarti', '5100');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 4: Sandhya Aarti -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/fest-deepotsava.png" alt="Sandhya Aarti Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(245, 134, 31, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Nitya Seva</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Sandhya Aarti</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 11,000
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor the serene evening Sandhya Gaur Aarti with illuminated ghee lamps, fragrant incense, and blissful sankirtan.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Sandhya Aarti" data-amt="11000"
                          onclick="openHkmDonationModal('Sandhya Aarti', '11000');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ========================================================
           SECTION 2: SPECIAL SEVA (Auspicious Occasions & Havan)
           ======================================================== -->
      <section class="seva-category-section mb-5">
        <div class="team__area-title t-left mb-4">
          <span class="subtitle-two">AUSPICIOUS OCCASIONS &amp; HAVAN</span>
          <h2>Special Seva</h2>
        </div>

        <div class="row g-4">
          <!-- Card 1: Narasimha Havan Seva -->
          <div class="col-lg-4 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 210px; overflow: hidden; background: #fdfaf6;">
                <img src="images/card-narasimha-homa.png" alt="Narasimha Havan Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(220, 38, 38, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Special Havan</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Narasimha Havan Seva</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 5,100
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Perform sacred fire yajna to Lord Sri Narasimhadeva for divine protection, removal of debts, and spiritual well-being.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Narasimha Havan Seva" data-amt="5100"
                          onclick="openHkmDonationModal('Narasimha Havan Seva', '5100');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 2: Ekadashi Bhog Seva -->
          <div class="col-lg-4 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 210px; overflow: hidden; background: #fdfaf6;">
                <img src="images/ekadashi-bhog-seva.png" alt="Ekadashi Bhog Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(14, 165, 233, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Fasting Vrata</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Ekadashi Bhog Seva</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 2,100
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor grain-free satvik feast offerings to Lord Krishna on the twice-monthly sacred fasting day of Ekadashi.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Ekadashi Bhog Seva" data-amt="2100"
                          onclick="openHkmDonationModal('Ekadashi Bhog Seva', '2100');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 3: Festival Seva -->
          <div class="col-lg-4 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 210px; overflow: hidden; background: #fdfaf6;">
                <img src="images/festival-janmashtami.png" alt="Festival Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(168, 85, 247, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Grand Utsav</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Festival Seva</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 5,100
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Contribute to mega Vaishnava festivals like Janmashtami, Gaura Purnima, Ratha Yatra, and Radhashtami celebrations.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Festival Seva" data-amt="5100"
                          onclick="openHkmDonationModal('Festival Seva', '5100');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ========================================================
           SECTION 3: CHARITABLE SEVA (Humanitarian & Educational)
           ======================================================== -->
      <section class="seva-category-section mb-5">
        <div class="team__area-title t-left mb-4">
          <span class="subtitle-two">HUMANITARIAN &amp; EDUCATIONAL RELIEF</span>
          <h2>Charitable Seva</h2>
        </div>

        <div class="row g-4">
          <!-- Card 1: Annadanam Seva -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/card-annadanam.jpg" alt="Annadanam Seva" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(16, 185, 129, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Food Relief</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Annadanam Seva</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 800 <small class="fw-normal" style="font-size: 12px;">/ 10 Plates</small>
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor hot, sanctified khichadi &amp; meals served unconditionally to visiting devotees, pilgrims, and the needy.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Annadanam Seva" data-amt="800"
                          onclick="openHkmDonationModal('Annadanam Seva', '800');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 2: Pure for Cure Hospital Annadanam (Exact Image 1) -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/pfc-satvik-kiosk.jpg" alt="Pure for Cure Hospital Annadanam" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(16, 185, 129, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Hospital Kiosk</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Pure for Cure Hospital Annadanam</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 800 <small class="fw-normal" style="font-size: 12px;">/ 10 Plates</small>
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Provide pure, hygienic satvik diet meals to indoor patients and struggling attendants at AIIMS &amp; Guwahati hospitals.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Pure for Cure Hospital Annadanam" data-amt="800"
                          onclick="openHkmDonationModal('Pure for Cure Hospital Annadanam', '800');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 3: Gokul School (Support Education) -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/720x480-GS-Education-front_.png" alt="Gokul School Support Education" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(59, 130, 246, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Education</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Gokul School (Support Education)</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 11,000 <small class="fw-normal" style="font-size: 12px;">/ Child / Year</small>
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor 1 child's complete annual education, school uniforms, textbooks, study materials, and mid-day nutritional meals.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Gokul School (Support Education)" data-amt="11000"
                          onclick="openHkmDonationModal('Gokul School (Support Education)', '11000');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Card 4: Brick Donation (Gokul School) -->
          <div class="col-lg-3 col-md-6 col-sm-6">
            <div class="hkm-seva-card h-100 bg-white rounded-3 shadow-sm border overflow-hidden d-flex flex-column">
              <div class="hkm-seva-card-img position-relative" style="height: 200px; overflow: hidden; background: #fdfaf6;">
                <img src="images/card-brick-seva.png" alt="Brick Donation Gokul School" style="width: 100%; height: 100%; object-fit: cover;">
                <span class="position-absolute top-0 end-0 badge m-2 px-2 py-1 text-uppercase" style="background: rgba(245, 134, 31, 0.95); color: #fff; font-size: 11px; font-weight: 700;">Infrastructure</span>
              </div>
              <div class="p-3 d-flex flex-column flex-grow-1 text-center">
                <h4 class="fw-bold mb-1" style="font-size: 17px; color: #1e293b; min-height: 44px; display: flex; align-items: center; justify-content: center;">Brick Donation (Gokul School)</h4>
                <div class="my-2">
                  <span class="badge px-3 py-2 fs-6 fw-bold text-white rounded-pill" style="background: linear-gradient(135deg, #f5861f, #d35400);">
                    ₹ 11,000
                  </span>
                </div>
                <p class="text-muted small mb-3 flex-grow-1" style="font-size: 12.5px; line-height: 1.4;">
                  Sponsor consecrated bricks for the construction of permanent classrooms and science labs at Great India Talent School.
                </p>
                <div class="mt-auto">
                  <button type="button" class="btn w-100 fw-bold py-2 hkm-donate-card-btn" 
                          style="color: #f5861f; background: #ffffff; border: 2px solid #f5861f; border-radius: 8px;" 
                          data-seva="Brick Donation (Gokul School)" data-amt="11000"
                          onclick="openHkmDonationModal('Brick Donation (Gokul School)', '11000');">
                    Donate Now
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ========================================================
           SECTION 4: DIRECT BANK TRANSFER (Exact Match Image 2)
           ======================================================== -->
      <section class="bank-transfer-section my-5">
        <div class="row justify-content-center">
          <div class="col-lg-8 col-md-10">
            <div class="bg-white shadow-sm border p-4 p-md-5 position-relative" style="border-top: 6px solid #10b981 !important; border-radius: 18px;">
              
              <div class="d-flex align-items-center gap-3 mb-3">
                <div style="width: 50px; height: 50px; border-radius: 14px; background: #e6f8f0; display: flex; align-items: center; justify-content: center; color: #10b981; font-size: 22px;">
                  <i class="fas fa-university"></i>
                </div>
                <div>
                  <span class="badge px-3 py-1 text-uppercase" style="background: #e6f8f0; color: #059669; font-weight: 700; font-size: 11px; letter-spacing: 0.5px; border-radius: 20px;">
                    <i class="fas fa-shield-alt me-1"></i> OFFICIAL BANK ACCOUNT
                  </span>
                  <h3 class="fw-bold text-dark mt-1 mb-0" style="font-size: 22px;">Direct Bank Transfer (NEFT / RTGS)</h3>
                </div>
              </div>
              
              <p class="text-muted small mb-4">
                For large sponsorships, institutional CSR contributions, or direct bank transfer:
              </p>

              <!-- Account Name Box -->
              <div class="p-3 mb-3 rounded-3" style="background: #f8fafc; border: 1px solid #edf2f7;">
                <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
                  <div class="d-flex align-items-center gap-2">
                    <i class="fas fa-user-circle text-muted"></i>
                    <span class="text-muted small fw-bold">Account Name</span>
                  </div>
                  <div class="d-flex align-items-center gap-2">
                    <span class="fw-bold text-dark" id="bankAccName">Hare Krishna Movement Guwahati</span>
                    <button type="button" class="btn btn-sm btn-light border py-1 px-2" onclick="copyText('bankAccName', this);" title="Copy Account Name">
                      <i class="far fa-copy"></i>
                    </button>
                  </div>
                </div>
              </div>

              <!-- Bank Name Box -->
              <div class="p-3 mb-3 rounded-3" style="background: #f8fafc; border: 1px solid #edf2f7;">
                <div class="d-flex justify-content-between align-items-center">
                  <div class="d-flex align-items-center gap-2">
                    <i class="fas fa-building-columns text-muted"></i>
                    <span class="text-muted small fw-bold">Bank Name</span>
                  </div>
                  <span class="fw-bold text-dark">State Bank of India</span>
                </div>
              </div>

              <!-- Account Number Box -->
              <div class="p-3 mb-3 rounded-3" style="background: #f0fdf4; border: 1px solid #bbf7d0;">
                <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
                  <div class="d-flex align-items-center gap-2">
                    <span class="text-success fw-bold">#</span>
                    <span class="text-muted small fw-bold">Account Number</span>
                  </div>
                  <div class="d-flex align-items-center gap-2">
                    <span class="fw-bold text-success fs-5" id="bankAccNum">31490589334</span>
                    <button type="button" class="btn btn-sm btn-white border py-1 px-2 shadow-sm" onclick="copyText('bankAccNum', this);" style="background:#fff;" title="Copy Account Number">
                      <i class="far fa-copy me-1"></i> Copy
                    </button>
                  </div>
                </div>
              </div>

              <!-- IFS Code Box -->
              <div class="p-3 mb-3 rounded-3" style="background: #f8fafc; border: 1px solid #edf2f7;">
                <div class="d-flex justify-content-between align-items-center flex-wrap gap-2">
                  <div class="d-flex align-items-center gap-2">
                    <span class="text-muted fw-bold">&lt;/&gt;</span>
                    <span class="text-muted small fw-bold">IFS Code</span>
                  </div>
                  <div class="d-flex align-items-center gap-2">
                    <span class="fw-bold text-dark fs-5" id="bankIfsc">SBIN0009201</span>
                    <button type="button" class="btn btn-sm btn-white border py-1 px-2 shadow-sm" onclick="copyText('bankIfsc', this);" style="background:#fff;" title="Copy IFSC">
                      <i class="far fa-copy me-1"></i> Copy
                    </button>
                  </div>
                </div>
              </div>

              <!-- Branch Box -->
              <div class="p-3 rounded-3" style="background: #f8fafc; border: 1px solid #edf2f7;">
                <div class="d-flex justify-content-between align-items-center">
                  <div class="d-flex align-items-center gap-2">
                    <i class="fas fa-map-marker-alt text-muted"></i>
                    <span class="text-muted small fw-bold">Branch</span>
                  </div>
                  <span class="fw-bold text-dark">North Guwahati</span>
                </div>
              </div>

              <div class="mt-4 p-3 rounded-3 alert alert-warning border-0 small mb-0 d-flex align-items-center gap-3" style="background: #fff8eb; color: #b75500;">
                <i class="fas fa-info-circle fs-4 flex-shrink-0"></i>
                <div>After completing a direct bank transfer, please share transaction reference details via WhatsApp to <strong>+91 99571 73663</strong> or email <strong>info@hkmguwahati.org</strong> for 80G tax receipt generation.</div>
              </div>

            </div>
          </div>
        </div>
      </section>

    </div>
  </main>
"""

# Replace the modal in master_footer with the modern top saffron line modal
modern_modal = """
  <!-- Live Donation Modal (80G Tax Exemption & Razorpay Integration) -->
  <div class="modal fade" id="liveDonationModal" tabindex="-1" aria-labelledby="liveDonationModalLabel" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered modal-lg">
      <div class="modal-content border-0 shadow-lg position-relative" style="border-radius: 18px; overflow: hidden; border-top: 6px solid #f5861f !important;">
        
        <!-- Top Saffron Header -->
        <div class="modal-header bg-white border-bottom px-4 pt-3 pb-3">
          <div class="d-flex align-items-center gap-3">
            <div style="width: 44px; height: 44px; border-radius: 12px; background: #fff3e0; display: flex; align-items: center; justify-content: center; color: #f5861f; font-size: 20px;">
              <i class="fas fa-hand-holding-heart"></i>
            </div>
            <div>
              <h5 class="modal-title fw-bold text-dark mb-0" id="liveDonationModalLabel" style="font-size: 19px;">Online Devotional Offering</h5>
              <span class="badge bg-success-subtle text-success border border-success-subtle mt-1" style="font-size: 11.5px; font-weight: 600;">
                <i class="fas fa-shield-alt me-1"></i> 100% Tax Exempted Under Section 80G
              </span>
            </div>
          </div>
          <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
        </div>

        <div class="modal-body p-4 bg-light bg-opacity-50">
          <form id="hkmDonationModalForm" onsubmit="return handleOverlayDonationSubmit(event);">
            
            <div class="row g-3 mb-3">
              <!-- Seva Selection -->
              <div class="col-md-7">
                <label for="hkmModalSeva" class="form-label fw-bold text-dark small mb-1">
                  Select Seva / Devotional Offering <span class="text-danger">*</span>
                </label>
                <select class="form-select form-control" id="hkmModalSeva" onchange="handleModalSevaChange(this.value);" style="border-radius: 8px; font-weight: 500;">
                  <optgroup label="Nitya Seva (Daily Deity Worship)">
                    <option value="Mangal Aarti" data-amt="1100">Mangal Aarti — ₹1,100</option>
                    <option value="Shringar Aarti" data-amt="2100">Shringar Aarti — ₹2,100</option>
                    <option value="Bhog Aarti" data-amt="5100">Bhog Aarti — ₹5,100</option>
                    <option value="Sandhya Aarti" data-amt="11000">Sandhya Aarti — ₹11,000</option>
                  </optgroup>
                  <optgroup label="Special Seva">
                    <option value="Narasimha Havan Seva" data-amt="5100">Narasimha Havan Seva — ₹5,100</option>
                    <option value="Ekadashi Bhog Seva" data-amt="2100">Ekadashi Bhog Seva — ₹2,100</option>
                    <option value="Festival Seva" data-amt="5100">Festival Seva — ₹5,100</option>
                  </optgroup>
                  <optgroup label="Charitable Seva">
                    <option value="Annadanam Seva" data-amt="800">Annadanam Seva (10 Plates) — ₹800</option>
                    <option value="Pure for Cure Hospital Annadanam" data-amt="800">Pure for Cure Hospital Annadanam (10 Plates) — ₹800</option>
                    <option value="Gokul School (Support Education)" data-amt="11000">Gokul School (Support Education) — ₹11,000</option>
                    <option value="Brick Donation (Gokul School)" data-amt="11000">Brick Donation (Gokul School) — ₹11,000</option>
                  </optgroup>
                  <optgroup label="General">
                    <option value="General Devotional Offering" data-amt="501">General Devotional Offering</option>
                  </optgroup>
                </select>
              </div>

              <!-- Amount Selection -->
              <div class="col-md-5">
                <label for="hkmModalAmountSelect" class="form-label fw-bold text-dark small mb-1">
                  Offering Amount (₹) <span class="text-danger">*</span>
                </label>
                <select class="form-select form-control" id="hkmModalAmountSelect" onchange="toggleCustomAmountInput(this.value, 'hkmModalCustomAmountWrap')" style="border-radius: 8px; font-weight: 600; color: #b75500;">
                  <option value="800">₹ 800 (10 Plates Annadanam)</option>
                  <option value="1100">₹ 1,100 (Mangal Aarti)</option>
                  <option value="2100">₹ 2,100 (Shringar / Ekadashi Bhog)</option>
                  <option value="5100">₹ 5,100 (Bhog / Havan / Festival)</option>
                  <option value="11000">₹ 11,000 (Sandhya / Gokul / Brick)</option>
                  <option value="501">₹ 501</option>
                  <option value="custom">Custom Amount</option>
                </select>
                <div id="hkmModalCustomAmountWrap" class="mt-2" style="display: none;">
                  <div class="input-group">
                    <span class="input-group-text bg-white fw-bold">₹</span>
                    <input type="number" class="form-control" id="hkmModalCustomAmount" placeholder="Enter Amount" min="10" step="1">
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
"""

# Replace old modal in master_footer
import re
master_footer = re.sub(r'<!-- Live Donation Modal.*?-->\s*<div class="modal fade" id="liveDonationModal"[\s\S]*?</div>\s*</div>\s*</div>\s*</div>', modern_modal.strip(), master_footer)

full_donate_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Donate Online - All Sevas (80G Tax Exempt) | HARE KRISHNA MANDIR GUWAHATI</title>
  <meta name="description" content="Offer devotional sevas at Hare Krishna Mandir Guwahati: Nitya Sevas, Narasimha Havan, Annadanam, Pure for Cure Hospital Feeding, and Gokul School. 100% 80G Tax Exempt.">
  <link rel="icon" type="image/png" href="images/logo-color.jpg">

  <!-- Core CSS -->
  <link rel="stylesheet" href="css/bootstrap.min.css">
  <link rel="stylesheet" href="css/all.css">
  <link rel="stylesheet" href="css/animate.css">
  <link rel="stylesheet" href="css/swiper-bundle.min.css">
  <link rel="stylesheet" href="css/style.css">
  <style>
    .hkm-seva-card {{
      transition: transform 0.25s ease, box-shadow 0.25s ease;
      border-radius: 14px !important;
    }}
    .hkm-seva-card:hover {{
      transform: translateY(-5px);
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.1) !important;
    }}
    .hkm-donate-card-btn {{
      transition: all 0.25s ease;
    }}
    .hkm-donate-card-btn:hover {{
      background: linear-gradient(135deg, #f5861f, #d35400) !important;
      color: #ffffff !important;
      border-color: transparent !important;
      box-shadow: 0 4px 14px rgba(245, 134, 31, 0.4);
    }}
  </style>
</head>
<body>
{master_header}
{donate_body}
{master_footer}
</body>
</html>
"""

with open('donate.html', 'w', encoding='utf-8') as f:
    f.write(full_donate_html)

print("Generated donate.html successfully! Length:", len(full_donate_html))
