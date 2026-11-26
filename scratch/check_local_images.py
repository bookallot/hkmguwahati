import os

images_to_check = [
    'images/mandir-darshan-hall.jpg',
    'images/card-nitya-sringar.webp',
    'images/fest-deepotsava.png',
    'images/card-narasimha-homa.png',
    'images/festival-janmashtami.png',
    'images/card-annadanam.jpg',
    'images/pfc-satvik-kiosk.jpg',
    'images/720x480-GS-Education-front_.png',
    'images/card-brick-seva.png'
]

print("Checking local images:")
for img in images_to_check:
    exists = os.path.exists(img)
    size = os.path.getsize(img) if exists else 0
    print(f"  {img}: exists={exists}, size={size}")
