import os
import re
import sys
from bs4 import BeautifulSoup
from page_components import PAGES_CONFIG, MASTER_HEADER, MASTER_FOOTER

# Add lightbox modal and script to footer
LIGHTBOX_MODAL_AND_SCRIPT = '''
  <!-- Image Lightbox Modal for Galleries -->
  <div class="modal fade" id="imageLightboxModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered modal-lg">
      <div class="modal-content bg-transparent border-0">
        <div class="modal-header border-0 pb-0 justify-content-end">
          <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" aria-label="Close" style="filter: invert(1); opacity: 0.9; font-size: 1.2rem;"></button>
        </div>
        <div class="modal-body text-center p-2">
          <img id="lightboxImg" src="" alt="Enlarged View" class="img-fluid rounded shadow-lg" style="max-height: 85vh; object-fit: contain;">
        </div>
      </div>
    </div>
  </div>

  <script>
    document.addEventListener('DOMContentLoaded', function () {
      // Lightbox click handler for gallery images
      var galleryImgs = document.querySelectorAll('.elementor-image-gallery img, .gallery-item img, .elementor-widget-image img');
      var lightboxModal = new bootstrap.Modal(document.getElementById('imageLightboxModal'));
      var lightboxImg = document.getElementById('lightboxImg');

      galleryImgs.forEach(function (img) {
        img.style.cursor = 'zoom-in';
        img.addEventListener('click', function (e) {
          e.preventDefault();
          var parentLink = img.closest('a');
          var fullSrc = parentLink ? parentLink.getAttribute('href') : img.getAttribute('src');
          if (!fullSrc || fullSrc.startsWith('#') || fullSrc.endsWith('.html')) {
            fullSrc = img.getAttribute('src');
          }
          lightboxImg.src = fullSrc;
          lightboxModal.show();
        });
      });
    });
  </script>
</body>
</html>
'''

def generate_all_pages():
    raw_dir = os.path.join('scratch', 'raw_pages')
    success_count = 0

    for filename, config in PAGES_CONFIG.items():
        raw_path = os.path.join(raw_dir, filename)
        if not os.path.exists(raw_path):
            print(f"[ERROR] Raw file not found: {raw_path}")
            continue

        with open(raw_path, 'r', encoding='utf-8') as f:
            raw_soup = BeautifulSoup(f.read(), 'html.parser')

        # Find elementor content
        elem = raw_soup.find('div', class_=lambda c: c and 'elementor' in c and ('elementor-type-wp-page' in c or 'elementor-type-page' in c or 'elementor-page' in c) if isinstance(c, str) else False)
        if not elem:
            elem = raw_soup.find('div', class_='elementor')

        post_id = config.get('post_id')
        if not post_id and elem:
            for cls in elem.get('class', []):
                if cls.startswith('elementor-') and cls[10:].isdigit():
                    post_id = cls[10:]
                    break

        # Check local post css
        post_css_link = ""
        if post_id:
            local_post_css = f"elementor/css/post-{post_id}.css"
            if os.path.exists(local_post_css):
                post_css_link = f'  <link rel="stylesheet" href="elementor/css/post-{post_id}.css">\n'

        # Remove header, footer, topbar inside elem if any got captured
        if elem:
            for tag in elem.find_all(['header', 'footer']):
                tag.decompose()
            elem_html = str(elem)
        else:
            # Fallback to article or main
            main_tag = raw_soup.find('main') or raw_soup.find('article') or raw_soup.body
            for tag in main_tag.find_all(['header', 'footer', 'nav', 'script', 'style']):
                tag.decompose()
            elem_html = f'<div class="container py-4">{str(main_tag)}</div>'

        # Replace remote internal links with local .html links
        # Pattern 1: https://hkmguwahati.org/<slug>/ -> <slug>.html
        elem_html = re.sub(r'https?://hkmguwahati\.org/([a-zA-Z0-9\-_]+)/?', r'\1.html', elem_html)
        elem_html = elem_html.replace('https://hkmguwahati.org/', 'index.html')
        elem_html = elem_html.replace('http://hkmguwahati.org/', 'index.html')
        # Correct any double .html.html
        elem_html = elem_html.replace('.html.html', '.html')

        # Page metadata
        page_title = config['title']
        category_name = config['category']
        category_url = config['category_url']
        sub_category = config['sub_category']
        subtitle = config['subtitle']

        # Compose full HTML document
        page_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>{page_title} - HARE KRISHNA MANDIR GUWAHATI</title>
  <meta name="description" content="{page_title} - Official Hare Krishna Mandir Guwahati North-East India.">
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

  <!-- Elementor Extracted Stylesheets -->
  <link rel="stylesheet" href="elementor/css/custom-frontend.min.css">
  <link rel="stylesheet" href="elementor/css/post-8.css">
{post_css_link}  <link rel="stylesheet" href="elementor/css/custom-widget-image-gallery.min.css">
  <link rel="stylesheet" href="elementor/css/custom-widget-icon-box.min.css">
  <link rel="stylesheet" href="elementor/css/custom-widget-image-box.min.css">

  <style>
    /* Breadcrumb Banner Styling matching Site Standard */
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

    /* Subtitle with Two Orange Bars matching Index Page */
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

    /* Section Main Title matching Index Page */
    .section-title {{
      font-family: 'Urbanist', sans-serif;
      font-size: 2.35rem;
      font-weight: 800;
      color: #1e73be;
      line-height: 1.3;
      margin-bottom: 25px;
    }}

    /* Elementor Section Harmonization */
    .elementor {{
      font-family: 'Urbanist', 'Manrope', sans-serif;
      color: #333;
    }}
    .elementor h1, .elementor h2, .elementor h3, .elementor h4 {{
      font-family: 'Urbanist', sans-serif;
      color: #1e73be;
      font-weight: 700;
    }}
    .elementor p {{
      font-size: 1.05rem;
      line-height: 1.8;
      color: #4a4a4a;
    }}
    .elementor-image-gallery .gallery-item {{
      margin-bottom: 20px;
    }}
    .elementor-image-gallery img, .gallery-item img {{
      border-radius: 8px;
      box-shadow: 0 4px 12px rgba(0,0,0,0.08);
      transition: transform 0.3s ease, box-shadow 0.3s ease;
      width: 100%;
      height: 250px;
      object-fit: cover;
    }}
    .elementor-image-gallery img:hover, .gallery-item img:hover {{
      transform: translateY(-4px);
      box-shadow: 0 8px 24px rgba(0,0,0,0.15);
    }}

    /* Initiatives Grid in Footer */
    .hk-initiative-grid {{
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 30px;
      margin-top: 40px;
    }}
    @media (max-width: 991px) {{
      .hk-initiative-grid {{
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }}
    }}
    @media (max-width: 575px) {{
      .hk-initiative-grid {{
        grid-template-columns: 1fr;
      }}
    }}
    .hk-init-card {{
      background: #ffffff;
      border-radius: 12px;
      overflow: hidden;
      box-shadow: 0 10px 30px rgba(0,0,0,0.06);
      transition: transform 0.3s ease, box-shadow 0.3s ease;
      display: flex;
      flex-direction: column;
    }}
    .hk-init-card:hover {{
      transform: translateY(-6px);
      box-shadow: 0 15px 35px rgba(252, 160, 40, 0.15);
    }}
    .hk-init-card-img {{
      position: relative;
      height: 200px;
      overflow: hidden;
    }}
    .hk-init-card-img img {{
      width: 100%;
      height: 100%;
      object-fit: cover;
      transition: transform 0.4s ease;
    }}
    .hk-init-card:hover .hk-init-card-img img {{
      transform: scale(1.06);
    }}
    .hk-init-tag {{
      position: absolute;
      bottom: 12px;
      left: 12px;
      background: #fca028;
      color: #fff;
      font-size: 12px;
      font-weight: 700;
      padding: 4px 10px;
      border-radius: 4px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}
    .hk-init-card-body {{
      padding: 24px;
      display: flex;
      flex-direction: column;
      flex-grow: 1;
    }}
    .hk-init-card-body h4 {{
      font-family: 'Urbanist', sans-serif;
      font-size: 1.25rem;
      font-weight: 700;
      color: #1e73be;
      margin-bottom: 12px;
    }}
    .hk-init-card-body p {{
      font-size: 0.95rem;
      line-height: 1.6;
      color: #666;
      flex-grow: 1;
      margin-bottom: 20px;
    }}
    .hk-init-btn {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      color: #fca028;
      font-weight: 700;
      font-size: 14px;
      text-decoration: none;
      transition: gap 0.2s ease, color 0.2s ease;
    }}
    .hk-init-btn:hover {{
      color: #e08b1a;
      gap: 12px;
    }}
  </style>
</head>
<body class="wp-singular page-template-default">

  {MASTER_HEADER}

  <!-- Breadcrumbs Banner matching Reference Standard -->
  <div class="page-breadcrumb-banner">
    <div class="container custom__container">
      <div class="row">
        <div class="col-12">
          <ul style="display: flex; gap: 8px; list-style: none; margin: 0; padding: 0; align-items: center; font-size: 14px; font-weight: 600;">
            <li><a href="index.html">HOME</a></li>
            <li style="color: #bbb;">»</li>
            <li><a href="{category_url}">{category_name}</a></li>
            <li style="color: #bbb;">»</li>
            <li style="color: #fca028;">{page_title.upper()}</li>
          </ul>
        </div>
      </div>
    </div>
  </div>

  <!-- Page Header Title Section (Index Style) -->
  <div class="container custom__container pt-4 pb-2 text-center">
    <span class="subtitle-two">{subtitle}</span>
    <h1 class="section-title">{page_title}</h1>
  </div>

  <!-- Main Content Area with Extracted Elementor Layout -->
  <main class="site-main py-4" id="primary">
    <div class="container custom__container">
      {elem_html}
    </div>
  </main>

  {MASTER_FOOTER}
  {LIGHTBOX_MODAL_AND_SCRIPT}
'''
        # Write file to workspace root
        output_path = filename
        with open(output_path, 'w', encoding='utf-8') as out:
            out.write(page_content)

        print(f"Generated [{success_count+1}/32]: {filename} ({len(page_content)} bytes)")
        success_count += 1

    print(f"\nSuccessfully generated {success_count} pages!")

if __name__ == '__main__':
    # Ensure current directory is in python path
    sys.path.insert(0, os.path.abspath('scratch'))
    generate_all_pages()
