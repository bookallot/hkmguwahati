with open('css/style.css', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace .hkm-nav-menu > li > a and .hkm-donate-orange-btn
old_nav_block = '''/* ---------------- Navigation Menu & Dropdown Behavior ---------------- */
.hkm-nav-menu {
  display: flex;
  align-items: center;
  gap: 28px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.hkm-nav-menu > li {
  position: relative;
}

.hkm-nav-menu > li > a {
  color: #111111;
  font-weight: 700;
  font-size: 14px;
  letter-spacing: 0.5px;
  text-decoration: none;
  text-transform: uppercase;
  padding: 16px 0;
  display: flex;
  align-items: center;
  gap: 4px;
  transition: color 0.2s ease;
  cursor: pointer;
}

.hkm-nav-menu > li:hover > a,
.hkm-nav-menu > li.active > a {
  color: #f6921e;
}'''

new_nav_block = '''/* ---------------- Navigation Menu & Dropdown Behavior ---------------- */
.hkm-nav-menu {
  display: flex;
  align-items: center;
  gap: 26px;
  margin: 0;
  padding: 0;
  list-style: none;
}

.hkm-nav-menu > li {
  position: relative;
}

.hkm-nav-menu > li > a {
  color: #1a1a1a;
  font-family: 'Urbanist', 'Manrope', 'Poppins', sans-serif;
  font-weight: 750;
  font-size: 16px;
  letter-spacing: 0.5px;
  text-decoration: none;
  text-transform: uppercase;
  padding: 16px 0;
  display: flex;
  align-items: center;
  gap: 5px;
  transition: color 0.2s ease;
  cursor: pointer;
}

.hkm-nav-menu > li:hover > a,
.hkm-nav-menu > li.active > a {
  color: #ea580c;
}'''

text = text.replace(old_nav_block, new_nav_block)

# Fix the orphan bracket in .hkm-donate-orange-btn
old_donate_block = '''.hkm-donate-orange-btn {
  background: #fca028;
  color: #ffffff !important;
  font-weight: 700;
  font-size: 12.5px;
  line-height: 1.25;
  text-align: center;
  padding: 8px 16px;
  border-radius: 6px;
  text-transform: uppercase;
  letter-spacing: 0.3px;
  text-decoration: none !important;
  box-shadow: 0 4px 12px rgba(252, 160, 40, 0.28);
  transition: background 0.2s ease, transform 0.2s ease, box-shadow 0.2s ease;
  white-space: nowrap;
  display: inline-block;
}

.hkm-donate-orange-btn:hover {
  background: #e08b1a;
  color: #ffffff !important;
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(252, 160, 40, 0.35);
}
  background: #e07f10;
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(246, 146, 30, 0.35);
}'''

new_donate_block = '''.hkm-donate-orange-btn {
  background: #ea580c;
  color: #ffffff !important;
  font-family: 'Urbanist', 'Manrope', sans-serif;
  font-weight: 800;
  font-size: 13.5px;
  line-height: 1.2;
  text-align: center;
  padding: 9px 18px;
  border-radius: 6px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  text-decoration: none !important;
  box-shadow: 0 4px 14px rgba(234, 88, 12, 0.32);
  transition: all 0.25s ease;
  white-space: nowrap;
  display: inline-block;
}

.hkm-donate-orange-btn:hover {
  background: #c2410c;
  color: #ffffff !important;
  transform: translateY(-1px);
  box-shadow: 0 6px 18px rgba(234, 88, 12, 0.45);
}'''

text = text.replace(old_donate_block, new_donate_block)

# Add media queries for responsive typography and overlap prevention at the bottom
overlap_css = '''
/* ==========================================================================
   Header Typography & Overlap Prevention Guarantee
   ========================================================================== */
@media (max-width: 1360px) {
  .hkm-nav-menu { gap: 18px; }
  .hkm-nav-menu > li > a { font-size: 15px; }
  .hkm-mandir-graphic img { height: 56px; }
}

@media (max-width: 1200px) {
  .hkm-nav-menu { gap: 12px; }
  .hkm-nav-menu > li > a { font-size: 14px; }
  .hkm-mandir-graphic { display: none; }
}

/* Guard against Elementor negative margin overlap on breadcrumbs/headers */
.page-breadcrumb-banner,
.page-breadcrumb-banner.sevas-breadcrumb-banner {
  position: relative !important;
  z-index: 10 !important;
  clear: both !important;
}

.site-main {
  position: relative !important;
  z-index: 5 !important;
  clear: both !important;
}

.elementor-section-wrap > .elementor-top-section:first-child,
.elementor > .elementor-top-section:first-child,
.elementor-top-section.elementor-element-2b5ae54,
.elementor-top-section.elementor-element-c502ea5,
.elementor-top-section.elementor-element-f38b484 {
  margin-top: 0 !important;
}
'''

if 'Header Typography & Overlap Prevention Guarantee' not in text:
    text += overlap_css

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(text)

print("css/style.css updated successfully!")
