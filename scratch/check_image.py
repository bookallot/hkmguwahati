from PIL import Image

path = r'C:/Users/user/.gemini/antigravity/brain/497e8b85-d5f7-427f-b10a-8e7958883151/.user_uploaded/media_1795610454194_58c72cc4.jpg'
im = Image.open(path)
print("Format:", im.format, "Size:", im.size, "Mode:", im.mode)
