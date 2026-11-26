import os
from PIL import Image

path = r'C:/Users/user/.gemini/antigravity/brain/497e8b85-d5f7-427f-b10a-8e7958883151/.user_uploaded/media_1795612315812_248018eb.png'
im = Image.open(path)
print("Size:", im.size)
