from PIL import Image

im = Image.open(r'C:\Users\user\.gemini\antigravity\brain\497e8b85-d5f7-427f-b10a-8e7958883151\.user_uploaded\media_1795605703672_3d65852d.png')

# Let's inspect line y=34 and line y=38 from x=200 to x=350
for y in [32, 34, 37, 40, 42]:
    row_chars = []
    for x in range(215, 340):
        r, g, b, a = im.getpixel((x, y))
        if r > 200 and 100 < g < 180 and b < 60:
            row_chars.append('#')
        else:
            row_chars.append(' ')
    print(f"Y={y}: {''.join(row_chars)}")
