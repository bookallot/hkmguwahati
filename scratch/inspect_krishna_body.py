import re

with open("scratch/krishna.html", "r", encoding="utf-8") as f:
    html = f.read()

body_idx = html.find("<body")
start = html.find("Who is Krishna", body_idx)
if start != -1:
    snippet = html[max(0, start-400):start+2500]
    print("=== BODY SNIPPET FROM KRISHNA.HTML ===")
    print(snippet[:2000])
