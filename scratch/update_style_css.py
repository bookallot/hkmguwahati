with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace topbar and nav menu styles in css/style.css
new_topbar_css = '''/* ---------------- Topbar (Exact Reference 2 from hkmguwahati.org) ---------------- */
.top__bar, .topbar-two-tone {
  background-color: #0d80cc !important;
  padding: 6px 0;
  position: relative;
  z-index: 999;
  overflow: hidden;
  height: 38px;
  line-height: 26px;
}

.top__bar::before, .topbar-two-tone::before {
  content: "";
  position: absolute;
  background: #f6921e; /* Vibrant HKM Orange */
  top: 0;
  left: 0;
  bottom: 0;
  width: 32%;
  clip-path: polygon(0 0, 100% 0%, 94% 100%, 0 100%);
  -webkit-clip-path: polygon(0 0, 100% 0%, 94% 100%, 0 100%);
  z-index: 1;
}

.top__bar::after, .topbar-two-tone::after {
  content: "";
  position: absolute;
  background: #ffffff;
  top: -6px;
  left: calc(32% - 2px);
  bottom: -6px;
  width: 3.5px;
  z-index: 2;
  transform: rotate(20deg);
}

@media (max-width: 991px) {
  .top__bar::before, .topbar-two-tone::before {
    width: 44%;
  }
  .top__bar::after, .topbar-two-tone::after {
    left: calc(44% - 2px);
  }
}

@media (max-width: 575px) {
  .top__bar::before, .topbar-two-tone::before,
  .top__bar::after, .topbar-two-tone::after {
    display: none;
  }
}

.top__bar .custom__container, .topbar-two-tone .custom__container {
  position: relative;
  z-index: 3;
}

.top__bar-left, .topbar-left-orange {
  display: flex;
  align-items: center;
  position: relative;
  z-index: 3;
}

.top__bar-left a, .topbar-left-orange a {
  color: #ffffff !important;
  font-weight: 700;
  font-size: 14px;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: opacity 0.2s ease;
}

.top__bar-left a:hover, .topbar-left-orange a:hover {
  opacity: 0.9;
}

.top__bar-left a i, .topbar-left-orange a i {
  color: #ffffff;
  font-size: 15px;
}

.top__bar-right, .topbar-right-blue {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 20px;
  position: relative;
  z-index: 3;
}

.top__bar-right > a, .topbar-contact-btn {
  color: #ffffff !important;
  font-weight: 600;
  font-size: 14px;
  text-decoration: none;
  text-transform: lowercase;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  transition: opacity 0.2s ease;
}

.top__bar-right > a:hover, .topbar-contact-btn:hover {
  opacity: 0.85;
}

.top__bar-right > a i, .topbar-contact-btn i {
  color: #ffa800; /* Yellow accent icon */
  font-size: 15px;
}

.top__bar-right-social, .topbar-social-group {
  border-left: 1px solid rgba(255, 255, 255, 0.4);
  padding-left: 20px;
  margin-left: 5px;
  display: inline-flex;
  align-items: center;
}

.top__bar-right-social ul {
  display: flex;
  align-items: center;
  gap: 15px;
  list-style: none;
  margin: 0;
  padding: 0;
}

.top__bar-right-social ul li a, .topbar-social-group a {
  color: #ffffff !important;
  font-size: 14px;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  transition: transform 0.2s ease, color 0.2s ease;
}

.top__bar-right-social ul li a:hover, .topbar-social-group a:hover {
  color: #ffa800 !important;
  transform: translateY(-1px);
}
'''

new_nav_css = '''/* ---------------- Navigation Menu & Dropdown Behavior ---------------- */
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
}

/* Primary Dropdown Menus */
.hkm-nav-menu .dropdown-menu {
  position: absolute;
  top: 100%;
  left: 0;
  border-radius: 6px;
  border: 1px solid #eeeeee;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.12);
  padding: 0;
  min-width: 250px;
  background: #ffffff;
  display: none;
  z-index: 1050;
  margin-top: 0;
}

/* Open on hover on desktop */
.hkm-nav-menu > li.dropdown:hover > .dropdown-menu {
  display: block !important;
  opacity: 1 !important;
  visibility: visible !important;
  pointer-events: auto !important;
}

.hkm-nav-menu .dropdown-menu > li:not(:last-child) > .dropdown-item,
.hkm-nav-menu .sub-menu > li:not(:last-child) > .dropdown-item {
  border-bottom: 1px solid #f0f0f0;
}

.hkm-nav-menu .dropdown-item {
  font-size: 13.5px;
  font-weight: 700;
  padding: 12px 18px;
  color: #111111 !important;
  line-height: 1.4;
  white-space: normal;
  transition: all 0.2s ease;
  cursor: pointer;
  display: block;
  text-decoration: none;
}

.hkm-nav-menu .dropdown-item:hover {
  background: #fbfbfb !important;
  color: #f6921e !important;
  padding-left: 22px;
}

/* Secondary Sub-menu (Flyout) */
.hkm-nav-menu .dropdown-submenu {
  position: relative;
}

.hkm-nav-menu .dropdown-submenu .sub-menu {
  position: absolute;
  top: 0;
  left: 100%;
  margin-top: -1px;
  display: none;
  min-width: 330px;
  max-width: 400px;
  border-radius: 6px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.15);
  border: 1px solid #eeeeee;
  padding: 0;
  background: #ffffff;
  z-index: 1060;
}

.hkm-nav-menu .dropdown-submenu:hover > .sub-menu {
  display: block !important;
  opacity: 1 !important;
  visibility: visible !important;
  pointer-events: auto !important;
}

.hkm-nav-menu .dropdown-submenu:hover > .dropdown-item {
  background: #fbfbfb;
  color: #f6921e !important;
}

.hkm-nav-menu .dropdown-plus {
  font-size: 16px;
  font-weight: 700;
  color: #111111;
  margin-left: 12px;
  display: inline-block;
  line-height: 1;
  transition: color 0.2s ease;
}

.hkm-nav-menu .dropdown-submenu:hover > .dropdown-item .dropdown-plus {
  color: #f6921e !important;
}
'''

# Replace in style.css
# Find topbar section
tb_start = css.find('/* ---------------- Topbar')
hdr_start = css.find('/* ---------------- Main Header', tb_start)
css = css[:tb_start] + new_topbar_css + '\n\n' + css[hdr_start:]

# Find navigation menu section
nav_start = css.find('/* Navigation Menu */')
if nav_start == -1:
    nav_start = css.find('.hkm-nav-menu {')
nav_end = css.find('.hkm-search-box {', nav_start)
css = css[:nav_start] + new_nav_css + '\n\n' + css[nav_end:]

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated css/style.css successfully!")
