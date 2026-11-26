import shutil
import os

src = r'C:/Users/user/.gemini/antigravity/brain/497e8b85-d5f7-427f-b10a-8e7958883151/.user_uploaded/media_1795670159992_6705f6a8.jpg'
dest = 'images/pfc-satvik-kiosk.jpg'

if os.path.exists(src):
    shutil.copy2(src, dest)
    print("Copied uploaded PFC kiosk image to images/pfc-satvik-kiosk.jpg successfully.")
else:
    print("Source image not found:", src)
