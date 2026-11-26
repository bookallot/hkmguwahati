with open('css/style.css', 'r', encoding='utf-8') as f:
    css = f.read()

theater_css = '''
/* ---------------- HKM Gallery Slideshow Theater (Exact Reference 3) ---------------- */
.hkm-gallery-theater-wrap {
  width: 100%;
  max-width: 1100px;
  margin: 0 auto 50px;
}

.hkm-theater-stage {
  position: relative;
  background-color: #0b0b0e;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 15px 45px rgba(0, 0, 0, 0.4);
  height: 600px;
  display: flex;
  align-items: center;
  justify-content: center;
}

@media (max-width: 991px) {
  .hkm-theater-stage {
    height: 440px;
  }
}

@media (max-width: 575px) {
  .hkm-theater-stage {
    height: 300px;
  }
}

.hkm-theater-screen {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 10px;
}

.hkm-theater-screen img {
  max-width: 100%;
  max-height: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  transition: opacity 0.3s ease;
  user-select: none;
}

/* Top control bar */
.hkm-theater-top-controls {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  padding: 12px 20px;
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.75) 0%, rgba(0, 0, 0, 0) 100%);
  display: flex;
  justify-content: space-between;
  align-items: center;
  z-index: 10;
  color: #ffffff;
}

.hkm-theater-btn {
  background: rgba(255, 255, 255, 0.15);
  border: 1px solid rgba(255, 255, 255, 0.25);
  color: #ffffff;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  cursor: pointer;
  transition: all 0.2s ease;
  backdrop-filter: blur(4px);
}

.hkm-theater-btn:hover {
  background: #f6921e;
  border-color: #f6921e;
  color: #ffffff;
  transform: scale(1.08);
}

.hkm-theater-counter {
  font-size: 14px;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: 1px;
}

/* Nav arrows */
.hkm-theater-nav-btn {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 48px;
  height: 48px;
  background: rgba(0, 0, 0, 0.45);
  border: 1px solid rgba(255, 255, 255, 0.2);
  color: #ffffff;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  cursor: pointer;
  z-index: 10;
  transition: all 0.25s ease;
  backdrop-filter: blur(4px);
}

.hkm-theater-nav-btn:hover {
  background: #f6921e;
  border-color: #f6921e;
  color: #ffffff;
  transform: translateY(-50%) scale(1.1);
}

.hkm-theater-nav-btn.prev {
  left: 18px;
}

.hkm-theater-nav-btn.next {
  right: 18px;
}

/* 5s progress bar */
.hkm-theater-progress {
  position: absolute;
  bottom: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: rgba(255, 255, 255, 0.15);
  z-index: 10;
}

.hkm-theater-progress-bar {
  height: 100%;
  width: 0%;
  background: #f6921e;
}

/* Thumbnail Track */
.hkm-theater-thumbs-container {
  width: 100%;
  overflow-x: auto;
  overflow-y: hidden;
  padding: 8px 0 12px;
  scrollbar-width: thin;
  scrollbar-color: #f6921e rgba(0, 0, 0, 0.1);
}

.hkm-theater-thumbs-container::-webkit-scrollbar {
  height: 6px;
}

.hkm-theater-thumbs-container::-webkit-scrollbar-thumb {
  background: #f6921e;
  border-radius: 3px;
}

.hkm-theater-thumbs-track {
  display: flex;
  gap: 10px;
  align-items: center;
}

.hkm-theater-thumb {
  flex: 0 0 88px;
  height: 62px;
  border-radius: 6px;
  overflow: hidden;
  cursor: pointer;
  opacity: 0.55;
  border: 2px solid transparent;
  transition: all 0.2s ease;
  background: #111;
}

.hkm-theater-thumb:hover {
  opacity: 0.88;
  transform: translateY(-2px);
}

.hkm-theater-thumb.active {
  opacity: 1;
  border-color: #f6921e;
  box-shadow: 0 0 10px rgba(246, 146, 30, 0.5);
  transform: scale(1.04);
}

.hkm-theater-thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
'''

if 'HKM Gallery Slideshow Theater' not in css:
    with open('css/style.css', 'a', encoding='utf-8') as f:
        f.write('\n' + theater_css)
    print("Added theater CSS to css/style.css")
else:
    print("Theater CSS already in css/style.css")
