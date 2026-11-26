from PIL import Image

im = Image.open(r'C:\Users\user\.gemini\antigravity\brain\497e8b85-d5f7-427f-b10a-8e7958883151\.user_uploaded\media_1795605703672_3d65852d.png')
print("Image 1 size:", im.size)

# Scan where the orange pixels are (bars and text)
orange_pixels = []
for x in range(im.size[0]):
    for y in range(im.size[1]):
        r, g, b, a = im.getpixel((x, y))
        # Orange is high red, medium green, low blue
        if r > 200 and 100 < g < 180 and b < 60:
            orange_pixels.append((x, y))

print("Total orange pixels:", len(orange_pixels))
if orange_pixels:
    min_x = min(p[0] for p in orange_pixels)
    max_x = max(p[0] for p in orange_pixels)
    min_y = min(p[1] for p in orange_pixels)
    max_y = max(p[1] for p in orange_pixels)
    print(f"Orange bounding box: X=[{min_x}, {max_x}], Y=[{min_y}, {max_y}]")
    center_orange_x = (min_x + max_x) / 2
    print(f"Center of orange: {center_orange_x} (Image width: {im.size[0]})")
