with open('scratch/page_components.py', 'r', encoding='utf-8') as f:
    text = f.read()

pos = text.find('MASTER_FOOTER = """')
if pos != -1:
    footer_text = text[pos:]
    print("End of MASTER_FOOTER:\n", footer_text[-600:])
