with open('donate.html', 'r', encoding='utf-8') as f:
    donate_content = f.read()

# For sevas.html, change title and breadcrumb slightly to reflect Sevas & Contributions
sevas_content = donate_content.replace(
    '<title>Donate Online - All Sevas (80G Tax Exempt) | HARE KRISHNA MANDIR GUWAHATI</title>',
    '<title>Sacred Sevas &amp; Contributions | HARE KRISHNA MANDIR GUWAHATI</title>'
).replace(
    '<span class="text-warning fw-bold" style="font-size: 14px;">DONATE ONLINE</span>',
    '<span class="text-warning fw-bold" style="font-size: 14px;">SEVAS &amp; CONTRIBUTIONS</span>'
)

with open('sevas.html', 'w', encoding='utf-8') as f:
    f.write(sevas_content)

print("Updated sevas.html to match donate.html structure.")
