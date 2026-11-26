with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

initiatives_css = '''
/* ==========================================================================
   INITIATIVES SIDEBAR & MASONRY GALLERY (Reference 1 & Reference 2)
   ========================================================================== */

/* Reference 1: Our Initiatives Sidebar Card */
.hkm-initiatives-sidebar-card {
  background: #fbfbfb;
  border: 1px solid #e9ecef;
  border-radius: 8px;
  padding: 28px 22px;
  margin-bottom: 30px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03);
}

.hkm-initiatives-sidebar-title {
  color: #2b70c9;
  font-family: 'Urbanist', 'Manrope', sans-serif;
  font-size: 1.55rem;
  font-weight: 700;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid #e2e5e8;
  letter-spacing: -0.2px;
}

.hkm-initiatives-sidebar-list {
  list-style: none;
  padding: 0;
  margin: 0;
}

.hkm-initiatives-sidebar-item {
  border-bottom: 1px solid #eeeeee;
}

.hkm-initiatives-sidebar-item:last-child {
  border-bottom: none;
}

.hkm-initiatives-sidebar-item a {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 13px 14px;
  font-size: 15.5px;
  font-weight: 700;
  color: #111111;
  text-decoration: none;
  border-radius: 4px;
  transition: all 0.22s ease;
}

.hkm-initiatives-sidebar-item:not(.active) a:hover {
  background: #f1f4f8;
  color: #fca028;
  padding-left: 18px;
}

/* Active State (Reference 1) - Solid orange background, white bold text, icon */
.hkm-initiatives-sidebar-item.active a {
  background: #fca028;
  color: #ffffff !important;
  font-weight: 700;
  box-shadow: 0 3px 8px rgba(252, 160, 40, 0.35);
}

.hkm-initiatives-sidebar-item .item-icon {
  display: none;
}

.hkm-initiatives-sidebar-item.active .item-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  color: #ffffff;
}

/* Additional Sidebar Contact Widget */
.hkm-sidebar-contact-card {
  background: linear-gradient(135deg, #1e73be 0%, #0d4a82 100%);
  color: #ffffff;
  border-radius: 8px;
  padding: 25px 22px;
  margin-bottom: 30px;
  box-shadow: 0 6px 20px rgba(30, 115, 190, 0.25);
}
.hkm-sidebar-contact-card h4 {
  color: #ffffff;
  font-size: 1.25rem;
  font-weight: 700;
  margin-bottom: 12px;
}
.hkm-sidebar-contact-card p {
  color: rgba(255, 255, 255, 0.85);
  font-size: 14px;
  line-height: 1.6;
  margin-bottom: 18px;
}
.hkm-sidebar-contact-card a.contact-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: #fca028;
  color: #ffffff;
  font-weight: 700;
  font-size: 13.5px;
  padding: 10px 18px;
  border-radius: 4px;
  text-decoration: none;
  transition: all 0.2s ease;
}
.hkm-sidebar-contact-card a.contact-btn:hover {
  background: #e68d18;
  transform: translateY(-2px);
}

/* Reference 2: 3-Column Masonry Photo Gallery */
.hkm-initiatives-masonry {
  column-count: 3;
  column-gap: 14px;
  margin-top: 25px;
}

@media (max-width: 991px) {
  .hkm-initiatives-masonry {
    column-count: 2;
    column-gap: 12px;
  }
}

@media (max-width: 575px) {
  .hkm-initiatives-masonry {
    column-count: 1;
    column-gap: 0;
  }
}

.hkm-initiatives-masonry-item {
  break-inside: avoid;
  margin-bottom: 14px;
  position: relative;
  border-radius: 6px;
  overflow: hidden;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.08);
  transition: transform 0.25s ease, box-shadow 0.25s ease;
  cursor: pointer;
  background: #f4f4f4;
}

.hkm-initiatives-masonry-item:hover {
  transform: translateY(-3px) scale(1.015);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.18);
}

.hkm-initiatives-masonry-item img {
  width: 100%;
  height: auto;
  display: block;
  transition: filter 0.25s ease;
}

.hkm-initiatives-masonry-item:hover img {
  filter: brightness(1.04);
}

/* Photo Overlay Lightbox (Opens as Overlay, NOT Fullscreen) */
.hkm-overlay-lightbox {
  position: fixed;
  inset: 0;
  z-index: 99999;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  visibility: hidden;
  transition: opacity 0.25s ease, visibility 0.25s ease;
}

.hkm-overlay-lightbox.active {
  opacity: 1;
  visibility: visible;
}

.hkm-overlay-backdrop {
  position: absolute;
  inset: 0;
  background: rgba(10, 10, 12, 0.88);
  backdrop-filter: blur(5px);
  cursor: pointer;
}

.hkm-overlay-container {
  position: relative;
  z-index: 2;
  width: 95vw;
  max-width: 1080px;
  max-height: 94vh;
  display: flex;
  flex-direction: column;
}

.hkm-overlay-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  color: #ffffff;
}

.hkm-overlay-counter {
  font-size: 14px;
  font-weight: 600;
  background: rgba(255, 255, 255, 0.15);
  padding: 4px 14px;
  border-radius: 20px;
  letter-spacing: 0.5px;
}

.hkm-overlay-close-btn {
  background: none;
  border: none;
  color: #ffffff;
  font-size: 34px;
  line-height: 1;
  cursor: pointer;
  padding: 0 6px;
  transition: color 0.2s ease, transform 0.2s ease;
}

.hkm-overlay-close-btn:hover {
  color: #fca028;
  transform: scale(1.15);
}

.hkm-overlay-body {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  height: 80vh;
}

.hkm-overlay-image-wrapper {
  max-width: 100%;
  max-height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.hkm-overlay-image-wrapper img {
  max-width: 88vw;
  max-height: 78vh;
  object-fit: contain;
  border-radius: 6px;
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.75);
  transition: opacity 0.2s ease;
}

.hkm-overlay-nav-btn {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  background: rgba(0, 0, 0, 0.55);
  border: 1px solid rgba(255, 255, 255, 0.35);
  color: #ffffff;
  width: 46px;
  height: 46px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  font-size: 18px;
  transition: all 0.2s ease;
  z-index: 5;
}

.hkm-overlay-nav-btn:hover {
  background: #fca028;
  border-color: #fca028;
  color: #ffffff;
  transform: translateY(-50%) scale(1.08);
}

.hkm-overlay-nav-btn.prev {
  left: 10px;
}

.hkm-overlay-nav-btn.next {
  right: 10px;
}
'''

if '.hkm-initiatives-sidebar-card' not in css:
    with open('css/style.css', 'a', encoding='utf-8') as f:
        f.write('\n' + initiatives_css + '\n')
    print("Appended Initiatives & Masonry CSS to css/style.css")
else:
    print("CSS already present in css/style.css")
