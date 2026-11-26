import re

with open('scratch/live_about_us.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Let's inspect each section in live_about_us.html
sections = re.findall(r'<section\b[^>]*>(.*?)</section>', html, re.DOTALL | re.IGNORECASE)

with open('scratch/sections_detail.txt', 'w', encoding='utf-8') as out:
    for idx, sec in enumerate(sections):
        out.write(f"\n============================== SECTION {idx+1} ==============================\n")
        # Extract headings
        heads = re.findall(r'<(h[1-6]|span|div)\b[^>]*class=[\'"][^\'"]*(?:title|sub|heading)[^\'"]*[\'"][^>]*>(.*?)</\1>', sec, re.DOTALL | re.IGNORECASE)
        out.write("HEADINGS/SUBTITLES:\n")
        for h in heads:
            clean_h = re.sub(r'<[^>]+>', ' ', h[1]).strip()
            if clean_h:
                out.write(f"  [{h[0]}]: {clean_h}\n")
        
        # Extract images
        imgs = re.findall(r'<img\b[^>]*\bsrc=[\'"]([^\'"]+)[\'"]', sec, re.IGNORECASE)
        out.write("IMAGES:\n")
        for img in imgs:
            out.write(f"  {img}\n")
            
        # Extract text content
        out.write("RAW TEXT:\n")
        # remove scripts and styles
        sec_clean = re.sub(r'<style\b[^>]*>.*?</style>', '', sec, flags=re.DOTALL | re.IGNORECASE)
        sec_clean = re.sub(r'<script\b[^>]*>.*?</script>', '', sec_clean, flags=re.DOTALL | re.IGNORECASE)
        text_lines = [line.strip() for line in re.sub(r'<[^>]+>', '\n', sec_clean).split('\n') if line.strip()]
        out.write('\n'.join(text_lines) + '\n')

print("Saved scratch/sections_detail.txt")
