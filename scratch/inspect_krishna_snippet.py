import re

with open("scratch/krishna.html", "r", encoding="utf-8") as f:
    html = f.read()

# Find the section containing "Who is Krishna"
start = html.find("Who is Krishna")
if start != -1:
    snippet = html[max(0, start-400):start+1800]
    print("=== SNIPPET FROM KRISHNA.HTML ===")
    print(snippet[:1500])
