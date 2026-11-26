with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

banner_css = """
/* ==========================================================================
   Sevas Golden Breadcrumb Banner (Exact Match to Reference 1)
   ========================================================================== */
.page-breadcrumb-banner.sevas-breadcrumb-banner {
  background: linear-gradient(90deg, #ffd36f 0%, #ffe6ab 50%, #fff3d7 100%) !important;
  border-bottom: 1px solid #f2c75a !important;
  padding: 12px 0 !important;
  margin-bottom: 25px !important;
  box-shadow: 0 1px 4px rgba(254, 216, 111, 0.25) !important;
  text-align: center !important;
}

.sevas-breadcrumb-text {
  font-family: 'Manrope', sans-serif !important;
  font-size: 13.5px !important;
  font-weight: 700 !important;
  color: #6d4c3d !important;
  letter-spacing: 0.8px !important;
  text-transform: uppercase !important;
  display: inline-block !important;
}

.sevas-breadcrumb-text a {
  color: #6d4c3d !important;
  text-decoration: none !important;
  transition: color 0.2s ease !important;
}

.sevas-breadcrumb-text a:hover {
  color: #d35400 !important;
}
"""

if 'Sevas Golden Breadcrumb Banner' not in css:
    css += "\n" + banner_css
    with open('css/style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("Appended Sevas Golden Breadcrumb Banner to css/style.css")
else:
    print("Banner CSS already in css/style.css")
