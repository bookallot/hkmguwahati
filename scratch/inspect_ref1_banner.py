from PIL import Image

im = Image.open(r'C:\Users\user\.gemini\antigravity\brain\497e8b85-d5f7-427f-b10a-8e7958883151\.user_uploaded\media_1795605249306_c2e6b488.png')
print("Image size:", im.size)
# Sample pixels at the top banner
print("Banner pixel at (100, 10):", im.getpixel((100, 10)))
print("Banner pixel at (500, 10):", im.getpixel((500, 10)))
print("Banner pixel at (800, 10):", im.getpixel((800, 10)))
print("Banner pixel at (500, 20):", im.getpixel((500, 20)))
print("Banner pixel at (500, 30):", im.getpixel((500, 30)))
