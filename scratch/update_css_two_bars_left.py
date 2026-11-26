with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace any existing subtitle-two definitions at the bottom
new_subtitle_and_alignment = """
/* ==========================================================================
   Two Parallel Bars Subtitle (Left-Stacked) & Left-Aligned Section Titles
   ========================================================================== */
.subtitle-two,
.subtitle-one,
.section-subtitle {
  position: relative !important;
  text-transform: uppercase !important;
  font-family: 'Urbanist', 'Poppins', sans-serif !important;
  color: #fca028 !important;
  font-weight: 700 !important;
  font-size: 15px !important;
  line-height: 26px !important;
  padding-left: 50px !important;
  display: inline-block !important;
  margin-bottom: 12px !important;
  letter-spacing: 1.2px !important;
  text-align: left !important;
}

.subtitle-two::before,
.subtitle-one::before,
.section-subtitle::before {
  position: absolute !important;
  content: "" !important;
  top: 5px !important;
  left: 0 !important;
  width: 38px !important;
  height: 2.5px !important;
  background: #fca028 !important;
  display: block !important;
}

.subtitle-two::after,
.subtitle-one::after,
.section-subtitle::after {
  position: absolute !important;
  content: "" !important;
  bottom: 5px !important;
  left: 0 !important;
  width: 38px !important;
  height: 2.5px !important;
  background: #fca028 !important;
  display: block !important;
}

/* Align all section headers and titles to the left */
.section-header,
.section-title,
.team__area-title,
.consulting__area-right-title {
  text-align: left !important;
}

.section-header h2,
.section-title,
.team__area-title h2,
.consulting__area-right-title h2 {
  text-align: left !important;
  font-family: 'Urbanist', 'Poppins', sans-serif !important;
  color: #1e73be !important;
  font-weight: 800 !important;
}

/* Uniform Paragraph Typography matching Home Page */
p, .section-lead, .lead {
  font-family: 'Manrope', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  font-size: 1.05rem !important;
  line-height: 1.8 !important;
  color: #4a4a4a !important;
  text-align: left !important;
}
"""

# Append to style.css to guarantee precedence over any bootstrap/conbix defaults
css += "\n" + new_subtitle_and_alignment

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated css/style.css with two parallel bars on left & left-aligned titles!")
