for p in ["krishna", "yugadharma", "bhagavad-gita", "chaitanya-mahaprabhu", "krishna-consciousness"]:
    with open(f"scratch/{p}_extracted.txt", "r", encoding="utf-8") as f:
        txt = f.read()
    print("*"*50, p.upper(), "*"*50)
    print(txt[:1000])
    print("...")
