import re

# 1. Update css/style.css
css_addition = """
/* ==========================================================================
   HKM Initiatives Carousel (8s Rolling, 3-Card Display)
   ========================================================================== */
.hkm-initiatives-section {
  background: #fdfaf6;
  position: relative;
  overflow: hidden;
}

.hkm-initiatives-slider {
  padding: 10px 4px 20px 4px !important;
  overflow: hidden;
}

.hkm-initiatives-slider .swiper-wrapper {
  align-items: stretch;
}

.hkm-initiatives-slider .swiper-slide {
  height: auto;
  display: flex;
}

.hk-init-card {
  background: #ffffff;
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 8px 25px rgba(0, 0, 0, 0.06);
  border: 1px solid #f0e6d6;
  transition: transform 0.35s ease, box-shadow 0.35s ease, border-color 0.35s ease;
  display: flex;
  flex-direction: column;
  width: 100%;
}

.hk-init-card:hover {
  transform: translateY(-7px);
  box-shadow: 0 16px 36px rgba(245, 146, 30, 0.16);
  border-color: #f5921e;
}

.hk-init-card-img {
  position: relative;
  height: 220px;
  overflow: hidden;
  background: #f0f0f0;
}

.hk-init-card-img img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.5s ease;
}

.hk-init-card:hover .hk-init-card-img img {
  transform: scale(1.08);
}

.hk-init-tag {
  position: absolute;
  bottom: 12px;
  left: 12px;
  background: #f5921e;
  color: #ffffff;
  font-size: 11px;
  font-weight: 700;
  padding: 5px 12px;
  border-radius: 4px;
  text-transform: uppercase;
  letter-spacing: 0.8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.18);
  z-index: 2;
}

.hk-init-card-body {
  padding: 22px 24px 24px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  flex-grow: 1;
}

.hk-init-card-body h4 {
  font-family: 'Urbanist', 'Manrope', sans-serif;
  font-size: 1.25rem;
  font-weight: 700;
  color: #1e73be;
  margin-bottom: 16px;
  line-height: 1.35;
}

.hk-init-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #f5921e;
  font-weight: 700;
  font-size: 14px;
  text-decoration: none;
  transition: gap 0.25s ease, color 0.25s ease;
  margin-top: auto;
}

.hk-init-btn:hover {
  color: #d87c11;
  gap: 13px;
}

.hkm-init-controls {
  user-select: none;
}

.hkm-init-nav-btn {
  width: 42px;
  height: 42px;
  background: #ffffff;
  border: 1px solid #e2d8cb;
  border-radius: 50%;
  color: #1e73be;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 15px;
  transition: all 0.25s ease;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.05);
}

.hkm-init-nav-btn:hover {
  background: #f5921e;
  border-color: #f5921e;
  color: #ffffff;
  transform: scale(1.08);
}

.hkm-init-pagination .swiper-pagination-bullet {
  width: 10px;
  height: 10px;
  background: #cbd5e1;
  opacity: 1;
  margin: 0 4px !important;
  transition: all 0.3s ease;
}

.hkm-init-pagination .swiper-pagination-bullet-active {
  background: #f5921e !important;
  width: 24px !important;
  border-radius: 6px !important;
}
"""

with open('css/style.css', 'r', encoding='utf-8') as f:
    css_content = f.read()

if '.hkm-initiatives-slider' not in css_content:
    with open('css/style.css', 'a', encoding='utf-8') as f:
        f.write(css_addition)
    print("Appended initiatives slider CSS to css/style.css")
else:
    print("Initiatives slider CSS already present in css/style.css")


# 2. Update js/custom.js
js_addition = """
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
"""

with open('js/custom.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

if 'initHkmInitiativesSlider' not in js_content:
    with open('js/custom.js', 'a', encoding='utf-8') as f:
        f.write(js_addition)
    print("Appended initiatives slider JS to js/custom.js")
else:
    print("Initiatives slider JS already present in js/custom.js")


# 3. Update scratch/page_components.py
with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    pc_content = f.read()

# Update header donate button text
old_btn = r'DONATE NOW SAVE<br>TAX 80\(G\)'
new_btn = 'DONATE NOW<br>SAVE TAX (80G)'
pc_content = re.sub(old_btn, new_btn, pc_content)

# Update initiatives section in MASTER_FOOTER
old_section_pattern = r'<!-- Initiatives Section \(Exact Match to Index Page\) -->.*?<!-- SUBSCRIBE / NEWSLETTER AREA -->'
new_section = """<!-- Initiatives Section (8s Auto-Rolling Carousel, 3 Cards Visible) -->
  <section class="section-padding bg-light hkm-initiatives-section" style="padding: 70px 0;">
    <div class="container custom__container position-relative">
      <div class="text-center mb-5">
        <span class="subtitle-two">JOIN OUR NOBLE CAUSE</span>
        <h2 class="section-title">Explore Our Social & Spiritual Initiatives</h2>
      </div>

      <!-- Swiper Slider Container -->
      <div class="swiper hkm-initiatives-slider">
        <div class="swiper-wrapper">
          <!-- 1. ICVK -->
          <div class="swiper-slide">
            <div class="hk-init-card">
              <div class="hk-init-card-img">
                <img src="https://hkmguwahati.org/wp-content/uploads/2021/05/12.jpg" alt="ICVK Cultural Program" loading="lazy">
                <span class="hk-init-tag">Cultural Heritage</span>
              </div>
              <div class="hk-init-card-body">
                <h4>ICVK Cultural Program</h4>
                <a href="icvk.html" class="hk-init-btn">Learn More <i class="fas fa-arrow-right"></i></a>
              </div>
            </div>
          </div>

          <!-- 2. Pure For Cure -->
          <div class="swiper-slide">
            <div class="hk-init-card">
              <div class="hk-init-card-img">
                <img src="https://hkmguwahati.org/wp-content/uploads/2022/05/WhatsApp-Image-2022-05-26-at-2.00.34-PM.jpeg" alt="Pure For Cure (PFC)" loading="lazy">
                <span class="hk-init-tag">Healthcare & Seva</span>
              </div>
              <div class="hk-init-card-body">
                <h4>Pure For Cure (PFC)</h4>
                <a href="pure-for-cure.html" class="hk-init-btn">Learn More <i class="fas fa-arrow-right"></i></a>
              </div>
            </div>
          </div>

          <!-- 3. Spiritual Tours -->
          <div class="swiper-slide">
            <div class="hk-init-card">
              <div class="hk-init-card-img">
                <img src="https://hkmguwahati.org/wp-content/uploads/2023/04/GDSFGFH.jpg" alt="Spiritual Tours & Yatra" loading="lazy">
                <span class="hk-init-tag">Pilgrimage</span>
              </div>
              <div class="hk-init-card-body">
                <h4>Spiritual Tours & Yatra</h4>
                <a href="spiritual-tours.html" class="hk-init-btn">Learn More <i class="fas fa-arrow-right"></i></a>
              </div>
            </div>
          </div>

          <!-- 4. Krishna Aashraya -->
          <div class="swiper-slide">
            <div class="hk-init-card">
              <div class="hk-init-card-img">
                <img src="https://hkmguwahati.org/wp-content/uploads/2022/05/4.jpeg" alt="Krishna Aashraya" loading="lazy">
                <span class="hk-init-tag">Community</span>
              </div>
              <div class="hk-init-card-body">
                <h4>Krishna Aashraya</h4>
                <a href="krishna-aashraya.html" class="hk-init-btn">Learn More <i class="fas fa-arrow-right"></i></a>
              </div>
            </div>
          </div>

          <!-- 5. Gokul School -->
          <div class="swiper-slide">
            <div class="hk-init-card">
              <div class="hk-init-card-img">
                <img src="https://hkmguwahati.org/wp-content/uploads/2023/04/HRTHH.jpg" alt="Gokul School" loading="lazy">
                <span class="hk-init-tag">Child Education</span>
              </div>
              <div class="hk-init-card-body">
                <h4>Gokul School</h4>
                <a href="gokul-school.html" class="hk-init-btn">Learn More <i class="fas fa-arrow-right"></i></a>
              </div>
            </div>
          </div>

          <!-- 6. Youth Empowerment Club -->
          <div class="swiper-slide">
            <div class="hk-init-card">
              <div class="hk-init-card-img">
                <img src="https://hkmguwahati.org/wp-content/uploads/2023/04/GSRDRTHTRHS.jpg" alt="Youth Empowerment Club" loading="lazy">
                <span class="hk-init-tag">Youth Mentorship</span>
              </div>
              <div class="hk-init-card-body">
                <h4>Youth Empowerment Club</h4>
                <a href="youth-empowerment-club.html" class="hk-init-btn">Learn More <i class="fas fa-arrow-right"></i></a>
              </div>
            </div>
          </div>
        </div>

        <!-- Slider Pagination & Navigation -->
        <div class="hkm-init-controls mt-4 d-flex justify-content-center align-items-center gap-3">
          <div class="hkm-init-nav-btn hkm-init-prev" aria-label="Previous Slide"><i class="fas fa-chevron-left"></i></div>
          <div class="swiper-pagination hkm-init-pagination position-static w-auto"></div>
          <div class="hkm-init-nav-btn hkm-init-next" aria-label="Next Slide"><i class="fas fa-chevron-right"></i></div>
        </div>
      </div>
    </div>
  </section>

  <!-- SUBSCRIBE / NEWSLETTER AREA -->"""

pc_content = re.sub(old_section_pattern, new_section, pc_content, flags=re.DOTALL)

with open('scratch/page_components.py', 'w', encoding='utf-8') as f:
    f.write(pc_content)

print("Updated scratch/page_components.py successfully!")
