import re

with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    c = f.read()

idx = c.find('id="breadcrumbs"')
sec_start = c.rfind('<section', 0, idx)
sec_end = c.find('</section>', idx) + len('</section>')

# Check if unlimited-elements-background-overlay follows
overlay_idx = c.find('class="unlimited-elements-background-overlay"', sec_end)
if overlay_idx != -1 and overlay_idx < sec_end + 100:
    template_end = c.find('</template>', overlay_idx)
    div_end = c.find('</div>', template_end) + len('</div>')
    removal_end = div_end
else:
    removal_end = sec_end

removed_content = c[sec_start:removal_end]
print("Removing length:", len(removed_content))
print("Removed snippet:\n", removed_content[:200])

updated = c[:sec_start] + c[removal_end:]
with open('ekadashi-seva.html', 'w', encoding='utf-8') as f:
    f.write(updated)

print("Updated ekadashi-seva.html successfully!")
