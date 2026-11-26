def generate_initiatives_sidebar(active_slug):
    items = [
        ('pure-for-cure.html', 'Pure For Cure', 'pure-for-cure'),
        ('krishna-aashraya.html', 'Krishna Aashraya', 'krishna-aashraya'),
        ('gokul-school.html', 'Gokul School', 'gokul-school'),
        ('icvk.html', 'ICVK', 'icvk'),
        ('spiritual-tours.html', 'Spiritual Tours', 'spiritual-tours'),
        ('youth-empowerment-club.html', 'Youth Empowerment Club', 'youth-empowerment-club'),
    ]
    
    # SVG X-Square icon matching reference image ☒ exactly
    x_square_svg = '''<svg width="15" height="15" viewBox="0 0 16 16" fill="currentColor" class="me-2" style="display: inline-block; vertical-align: middle;">
      <path d="M14 1a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H2a1 1 0 0 1-1-1V2a1 1 0 0 1 1-1h12zM2 0a2 2 0 0 0-2 2v12a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V2a2 2 0 0 0-2-2H2z"/>
      <path d="M4.646 4.646a.5.5 0 0 1 .708 0L8 7.293l2.646-2.647a.5.5 0 0 1 .708.708L8.707 8l2.647 2.646a.5.5 0 0 1-.708.708L8 8.707l-2.646 2.647a.5.5 0 0 1-.708-.708L7.293 8 4.646 5.354a.5.5 0 0 1 0-.708z"/>
    </svg>'''

    items_html = ""
    for url, label, slug in items:
        is_active = (slug == active_slug)
        active_cls = "current-menu-item" if is_active else ""
        icon_html = x_square_svg if is_active else ""
        
        items_html += f'''          <li class="menu-item {active_cls}">
            <a href="{url}">{icon_html}<span>{label}</span></a>
          </li>\n'''
          
    sidebar_html = f'''
        <div class="all__sidebar">
          <div class="all__sidebar-item widget csf-menu-list-widget">
            <h2 class="all__sidebar-title">Our Initiatives</h2>
            <div class="all__sidebar-item-solution">
              <ul class="menu" id="menu-our-solution">
{items_html}              </ul>
            </div>
          </div>
        </div>
'''
    return sidebar_html

print(generate_initiatives_sidebar('pure-for-cure'))
