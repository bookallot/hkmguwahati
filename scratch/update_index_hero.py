with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Replace Indicators block (10 to 9)
old_indicators = """      <!-- 10 Indicators -->
      <div class="carousel-indicators">
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="0" class="active" aria-label="Slide 1"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="1" aria-label="Slide 2"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="2" aria-label="Slide 3"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="3" aria-label="Slide 4"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="4" aria-label="Slide 5"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="5" aria-label="Slide 6"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="6" aria-label="Slide 7"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="7" aria-label="Slide 8"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="8" aria-label="Slide 9"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="9" aria-label="Slide 10"></button>
      </div>"""

new_indicators = """      <!-- 9 Indicators -->
      <div class="carousel-indicators">
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="0" class="active" aria-label="Slide 1"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="1" aria-label="Slide 2"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="2" aria-label="Slide 3"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="3" aria-label="Slide 4"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="4" aria-label="Slide 5"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="5" aria-label="Slide 6"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="6" aria-label="Slide 7"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="7" aria-label="Slide 8"></button>
        <button type="button" data-bs-target="#hkmLiveCarousel" data-bs-slide-to="8" aria-label="Slide 9"></button>
      </div>"""

# Replace Slides block: Remove Slide 1 Deepotsava, make Books active, link Annadanam to annadanam-seva.html
old_slides = """      <div class="carousel-inner">
        <!-- Slide 1: Deepotsava -->
        <div class="carousel-item active">
          <a href="deepotsava.html">
            <img src="images/slide-deepotsava.png" class="d-block w-100" alt="Deepotsava Mahotsav">
          </a>
        </div>

        <!-- Slide 2: Srila Prabhupada Matchless Books -->
        <div class="carousel-item">
          <a href="books.html">
            <img src="images/slide-prabhupada-books.png" class="d-block w-100" alt="Srila Prabhupada Matchless Books">
          </a>
        </div>

        <!-- Slide 3: Annadanam Hospital Feeding -->
        <div class="carousel-item">
          <a href="pure-for-cure.html">
            <img src="images/slide-annadanam.png" class="d-block w-100" alt="Pure for Cure Annadanam">
          </a>
        </div>"""

new_slides = """      <div class="carousel-inner">
        <!-- Slide 1: Srila Prabhupada Matchless Books -->
        <div class="carousel-item active">
          <a href="books.html">
            <img src="images/slide-prabhupada-books.png" class="d-block w-100" alt="Srila Prabhupada Matchless Books">
          </a>
        </div>

        <!-- Slide 2: Annadanam Seva -->
        <div class="carousel-item">
          <a href="annadanam-seva.html">
            <img src="images/slide-annadanam.png" class="d-block w-100" alt="Support Annadanam Seva">
          </a>
        </div>"""

if old_indicators in text and old_slides in text:
    text = text.replace(old_indicators, new_indicators)
    text = text.replace(old_slides, new_slides)
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(text)
    print("Successfully updated index.html Hero carousel and Annadanam link!")
else:
    print("Match failed. Inspecting differences...")
    if old_indicators not in text: print("old_indicators not found")
    if old_slides not in text: print("old_slides not found")
