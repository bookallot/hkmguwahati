import json

def generate_slideshow_component(photos, page_title):
    # photos is a list of {'src': ..., 'alt': ...}
    photos_json = json.dumps(photos)
    
    html = f'''
    <!-- Slideshow Theater Frame (Exact Reference 3 Design) -->
    <div class="hkm-gallery-theater-wrap mb-5">
      <div class="hkm-theater-stage position-relative text-center" id="galleryTheater">
        <!-- Main Image Display Frame -->
        <div class="hkm-theater-screen">
          <img id="theaterMainImg" src="{photos[0]['src'] if photos else ''}" alt="{page_title}" class="img-fluid">
        </div>

        <!-- Top Control Overlay: Play/Pause, Counter, Fullscreen -->
        <div class="hkm-theater-top-controls">
          <div class="d-flex align-items-center gap-3">
            <button class="hkm-theater-btn" id="theaterPlayPauseBtn" title="Play/Pause Slideshow (5s Interval)">
              <i class="fas fa-pause" id="playPauseIcon"></i>
            </button>
            <span class="hkm-theater-counter">
              <span id="currentSlideNum">1</span> / <span id="totalSlideNum">{len(photos)}</span>
            </span>
            <div class="hkm-autoplay-badge">
              <span class="badge bg-warning text-dark"><i class="far fa-clock me-1"></i>5s Slideshow</span>
            </div>
          </div>
          <div>
            <button class="hkm-theater-btn" id="theaterFullscreenBtn" title="Toggle Fullscreen">
              <i class="fas fa-expand"></i>
            </button>
          </div>
        </div>

        <!-- Prev / Next Navigation Arrows -->
        <button class="hkm-theater-nav-btn prev" id="theaterPrevBtn" aria-label="Previous Photo">
          <i class="fas fa-chevron-left"></i>
        </button>
        <button class="hkm-theater-nav-btn next" id="theaterNextBtn" aria-label="Next Photo">
          <i class="fas fa-chevron-right"></i>
        </button>

        <!-- 5-Second Interval Progress Bar -->
        <div class="hkm-theater-progress">
          <div class="hkm-theater-progress-bar" id="theaterProgressBar"></div>
        </div>
      </div>

      <!-- Bottom Thumbnails Strip -->
      <div class="hkm-theater-thumbs-container mt-3">
        <div class="hkm-theater-thumbs-track" id="theaterThumbsTrack">
'''
    for i, p in enumerate(photos):
        active_class = "active" if i == 0 else ""
        html += f'''          <div class="hkm-theater-thumb {active_class}" data-index="{i}" onclick="jumpToSlide({i})">
            <img src="{p['src']}" alt="Thumbnail {i+1}" loading="lazy">
          </div>\n'''

    html += f'''        </div>
      </div>
    </div>

    <!-- Slideshow Engine Script -->
    <script>
      (function() {{
        var photos = {photos_json};
        if (!photos || photos.length === 0) return;

        var currentIndex = 0;
        var isPlaying = true;
        var slideInterval = 5000; // 5 Seconds Interval
        var timer = null;
        var progressTimer = null;
        var progressStartTime = null;

        var mainImg = document.getElementById('theaterMainImg');
        var currentNum = document.getElementById('currentSlideNum');
        var playPauseIcon = document.getElementById('playPauseIcon');
        var playPauseBtn = document.getElementById('theaterPlayPauseBtn');
        var prevBtn = document.getElementById('theaterPrevBtn');
        var nextBtn = document.getElementById('theaterNextBtn');
        var fullscreenBtn = document.getElementById('theaterFullscreenBtn');
        var theater = document.getElementById('galleryTheater');
        var progressBar = document.getElementById('theaterProgressBar');
        var thumbs = document.querySelectorAll('.hkm-theater-thumb');
        var thumbsTrack = document.getElementById('theaterThumbsTrack');

        function updateSlide(index) {{
          if (index < 0) index = photos.length - 1;
          if (index >= photos.length) index = 0;
          currentIndex = index;

          // Fade effect
          mainImg.style.opacity = '0.3';
          mainImg.src = photos[currentIndex].src;
          mainImg.onload = function() {{
            mainImg.style.opacity = '1';
          }};

          if (currentNum) currentNum.textContent = (currentIndex + 1);

          // Update thumbs
          thumbs.forEach(function(t, idx) {{
            if (idx === currentIndex) {{
              t.classList.add('active');
              // Smooth scroll thumbnail into view
              t.scrollIntoView({{ behavior: 'smooth', block: 'nearest', inline: 'center' }});
            }} else {{
              t.classList.remove('active');
            }}
          }});

          resetTimer();
        }}

        function resetTimer() {{
          clearInterval(timer);
          if (isPlaying) {{
            startProgressBar();
            timer = setInterval(function() {{
              updateSlide(currentIndex + 1);
            }}, slideInterval);
          }} else {{
            if (progressBar) progressBar.style.width = '0%';
          }}
        }}

        function startProgressBar() {{
          if (!progressBar) return;
          progressBar.style.transition = 'none';
          progressBar.style.width = '0%';
          setTimeout(function() {{
            progressBar.style.transition = 'width ' + slideInterval + 'ms linear';
            progressBar.style.width = '100%';
          }}, 50);
        }}

        window.jumpToSlide = function(index) {{
          updateSlide(index);
        }};

        if (prevBtn) {{
          prevBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            updateSlide(currentIndex - 1);
          }});
        }}

        if (nextBtn) {{
          nextBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            updateSlide(currentIndex + 1);
          }});
        }}

        if (playPauseBtn) {{
          playPauseBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            isPlaying = !isPlaying;
            if (isPlaying) {{
              playPauseIcon.className = 'fas fa-pause';
              resetTimer();
            }} else {{
              playPauseIcon.className = 'fas fa-play';
              clearInterval(timer);
              if (progressBar) progressBar.style.width = '0%';
            }}
          }});
        }}

        if (fullscreenBtn) {{
          fullscreenBtn.addEventListener('click', function(e) {{
            e.preventDefault();
            if (!document.fullscreenElement) {{
              if (theater.requestFullscreen) theater.requestFullscreen();
            }} else {{
              if (document.exitFullscreen) document.exitFullscreen();
            }}
          }});
        }}

        // Keyboard arrow navigation
        document.addEventListener('keydown', function(e) {{
          if (e.key === 'ArrowLeft') updateSlide(currentIndex - 1);
          if (e.key === 'ArrowRight') updateSlide(currentIndex + 1);
        }});

        // Start initial timer
        resetTimer();
      }})();
    </script>
'''
    return html

print("Slideshow generator logic ready!")
