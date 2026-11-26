with open('js/custom.js', 'r', encoding='utf-8') as f:
    c = f.read()

old_edu_amounts = '''    "amounts": [
      { val: 5001, label: "₹ 5,001 (Study Material / Uniform)" },
      { val: 11000, label: "₹ 11,000 (Complete Education / Meals for 1 Year)" },
      { val: 21000, label: "₹ 21,000 (Gokul School General Support)" }
    ]'''

new_edu_amounts = '''    "amounts": [
      { val: 1500, label: "₹ 1,500 (Sponsor Uniform)" },
      { val: 2000, label: "₹ 2,000 (Sponsor Study Material)" },
      { val: 5001, label: "₹ 5,001 (Study Material & Uniform)" },
      { val: 11000, label: "₹ 11,000 (Complete Education / Meals for 1 Year)" },
      { val: 21000, label: "₹ 21,000 (Gokul School General Support)" }
    ]'''

c = c.replace(old_edu_amounts, new_edu_amounts)

with open('js/custom.js', 'w', encoding='utf-8') as f:
    f.write(c)

print("Updated education amounts in js/custom.js!")
