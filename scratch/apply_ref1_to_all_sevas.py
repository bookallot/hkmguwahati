import re

page_configs = {
    'support-education.html': {
        'breadcrumb': 'SUPPORT EDUCATION',
        'subtitle': 'GOKUL SCHOOL',
        'title': 'Support Education'
    },
    'annadanam-seva.html': {
        'breadcrumb': 'SUPPORT ANNADANAM',
        'subtitle': 'SEVA FOR ALL',
        'title': 'Support Annadanam'
    },
    'brick-seva.html': {
        'breadcrumb': 'BRICK SEVA',
        'subtitle': 'MANDIR NIRMAN',
        'title': 'Brick Seva'
    },
    'ekadashi-seva.html': {
        'breadcrumb': 'EKADASHI SEVA',
        'subtitle': 'OPPORTUNITY FOR DEVOTIONAL SERVICE',
        'title': 'Ekadashi Seva'
    },
    'hospital-feeding-seva.html': {
        'breadcrumb': 'SUPPORT HOSPITAL FEEDING',
        'subtitle': 'PURE FOR CURE',
        'title': 'Support Hospital Feeding'
    },
    'narasimha-havan-seva.html': {
        'breadcrumb': 'NARASIMHA HAVAN SEVA',
        'subtitle': 'SRI SRI LAKSHMI NARASIMHA DEV',
        'title': 'Narasimha Havan Seva'
    },
    'nitya-sevas.html': {
        'breadcrumb': 'NITYA SEVAS',
        'subtitle': 'SERVE SRI SRI RADHA SHYAMSUNDAR',
        'title': 'Nitya Sevas'
    },
    'support-construction.html': {
        'breadcrumb': 'SUPPORT CONSTRUCTION',
        'subtitle': 'MANDIR NIRMAN',
        'title': 'Support Construction'
    }
}

for fname, cfg in page_configs.items():
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()

    # 1. Replace the breadcrumbs & duplicate title header before <main
    idx_main = c.find('<main')
    idx_bread = c.find('class="page-breadcrumb-banner"')
    if idx_bread == -1:
        idx_bread = c.find('<!-- Breadcrumb Banner')
    
    if idx_bread != -1 and idx_main != -1 and idx_bread < idx_main:
        # Find start of the breadcrumb block
        start_block = c.rfind('<!--', 0, idx_bread)
        if start_block == -1 or start_block < idx_bread - 50:
            start_block = c.rfind('<div', 0, idx_bread)
            
        new_banner = f"""  <!-- Breadcrumb Banner (Golden Style matching Reference 1) -->
  <div class="page-breadcrumb-banner sevas-breadcrumb-banner">
    <div class="container custom__container text-center">
      <span class="sevas-breadcrumb-text"><a href="index.html">HOME</a> &raquo; {cfg['breadcrumb']}</span>
    </div>
  </div>

  """
        c = c[:start_block] + new_banner + c[idx_main:]

    # 2. Update the inner team__area-title inside main
    # Find the first team__area-title inside main
    idx_main_new = c.find('<main')
    m_team = re.search(r'(<div[^>]*class="[^"]*team__area-title[^"]*"[^>]*>)[\s\S]*?(</div>)', c[idx_main_new:])
    if m_team:
        inner_start = idx_main_new + m_team.start()
        inner_end = idx_main_new + m_team.end()
        new_inner_title = f"""<div class="team__area-title t-center mb-4">
<span class="subtitle-two">{cfg['subtitle']}</span>
<h2 class="section-title">{cfg['title']}</h2>
</div>"""
        c = c[:inner_start] + new_inner_title + c[inner_end:]

    with open(fname, 'w', encoding='utf-8') as f:
        f.write(c)
    print(f"Updated {fname} to exact Reference 1 style!")

