for f in ['about.html', 'contact.html', 'darshan.html']:
    with open(f, 'r', encoding='utf-8') as fp:
        print(f"=== {f} ===")
        print(fp.read()[:200])
