import re

with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Replace the topbar block
old_topbar_pattern = re.compile(
    r'\.top__bar,\s*\.topbar-two-tone\s*\{[\s\S]*?\.top__bar-left,\s*\.topbar-left-orange\s*\{',
    re.DOTALL
)

new_topbar_block = """/* ==========================================================================
   Uniform Topbar Background (Exact Match to topbar-bg.png)
   ========================================================================== */
.top__bar, .topbar-two-tone {
  background: #0d80cc url('../images/topbar-bg.png') no-repeat center center / 100% 100% !important;
  padding: 6px 0 !important;
  position: relative !important;
  z-index: 999 !important;
  overflow: hidden !important;
  height: 38px !important;
  line-height: 26px !important;
}

.top__bar::before, .topbar-two-tone::before,
.top__bar::after, .topbar-two-tone::after {
  display: none !important;
  content: none !important;
}

.top__bar .custom__container, .topbar-two-tone .custom__container {
  position: relative;
  z-index: 3;
}

.top__bar-left, .topbar-left-orange {"""

if old_topbar_pattern.search(css):
    css = old_topbar_pattern.sub(new_topbar_block, css)
    print("Replaced old topbar CSS block in css/style.css")
else:
    print("WARNING: Old topbar CSS pattern not found!")

# Add uniform site-wide typography rules
typography_rules = """
/* ==========================================================================
   Uniform Typography Site-Wide (Exact Match to Home Page index.html)
   ========================================================================== */
body {
  font-family: 'Manrope', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
  color: #343434 !important;
  line-height: 1.8 !important;
  background-color: #ffffff !important;
}

h1, h2, h3, h4, h5, h6, .section-title, .title {
  font-family: 'Urbanist', 'Poppins', sans-serif !important;
  font-weight: 700 !important;
  color: #1e73be;
}

p {
  font-family: 'Manrope', sans-serif !important;
  font-size: 1.05rem;
  line-height: 1.8;
  color: #4a4a4a;
}

/* Two-bar Subtitle Style matching Index Page */
.subtitle-two {
  display: inline-flex !important;
  align-items: center !important;
  gap: 10px !important;
  color: #fca028 !important;
  font-size: 15px !important;
  font-weight: 700 !important;
  text-transform: uppercase !important;
  letter-spacing: 1.5px !important;
  margin-bottom: 10px !important;
}

.subtitle-two::before,
.subtitle-two::after {
  content: "" !important;
  display: inline-block !important;
  width: 28px !important;
  height: 2px !important;
  background: #fca028 !important;
}

.section-title {
  font-family: 'Urbanist', sans-serif !important;
  font-size: 2.35rem !important;
  font-weight: 800 !important;
  color: #1e73be !important;
  line-height: 1.3 !important;
  margin-bottom: 25px !important;
}
"""

if 'Uniform Typography Site-Wide' not in css:
    css += "\n" + typography_rules
    print("Appended Uniform Typography Site-Wide to css/style.css")
else:
    print("Uniform typography already present in css/style.css")

with open('css/style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("Updated css/style.css successfully!")
