with open('ekadashi-seva.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.rfind('</form>')
print('From last </form> to end of file:')
print(text[idx:idx+1500])
