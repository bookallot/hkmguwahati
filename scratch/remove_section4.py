with open("about-us.html", "r", encoding="utf-8") as f:
    content = f.read()

start_marker = "<!-- SECTION 4: The Philosophy of Gaudiya Vaishnavism -->"
end_marker = "<!-- ========================================================"

start_pos = content.find(start_marker)
end_pos = content.find(end_marker, start_pos)

if start_pos != -1 and end_pos != -1:
    new_content = content[:start_pos] + content[end_pos:]
    with open("about-us.html", "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Successfully removed Section 4 from about-us.html!")
else:
    print(f"Could not find markers: start={start_pos}, end={end_pos}")
