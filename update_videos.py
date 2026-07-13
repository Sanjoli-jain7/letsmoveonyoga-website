import re

filepath = "artifacts/lets-moveon-yoga/videos.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

videos_html = """
      <div class="grid-3 reveal">
        <div>
          <div class="video-card">
            <video src="/videos/class-video-1.mp4" preload="metadata"></video>
            <div class="video-poster-overlay">
              <div class="play-btn">
                <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
              </div>
            </div>
          </div>
          <h3 class="mt-sm">Morning Flow Session</h3>
        </div>
        <div>
          <div class="video-card">
            <video src="/videos/class-video-2.mp4" preload="metadata"></video>
            <div class="video-poster-overlay">
              <div class="play-btn">
                <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
              </div>
            </div>
          </div>
          <h3 class="mt-sm">Strength & Balance</h3>
        </div>
        <div>
          <div class="video-card">
            <video src="/videos/class-video-3.mp4" preload="metadata"></video>
            <div class="video-poster-overlay">
              <div class="play-btn">
                <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
              </div>
            </div>
          </div>
          <h3 class="mt-sm">Guided Stretch</h3>
        </div>
        <div>
          <div class="video-card">
            <video src="/videos/class-video-4.mp4" preload="metadata"></video>
            <div class="video-poster-overlay">
              <div class="play-btn">
                <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
              </div>
            </div>
          </div>
          <h3 class="mt-sm">Evening Wind Down</h3>
        </div>
        <div>
          <div class="video-card">
            <video src="/videos/class-video-5.mp4" preload="metadata"></video>
            <div class="video-poster-overlay">
              <div class="play-btn">
                <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
              </div>
            </div>
          </div>
          <h3 class="mt-sm">Core Focus</h3>
        </div>
        <div>
          <div class="video-card">
            <video src="/videos/class-video-6.mp4" preload="metadata"></video>
            <div class="video-poster-overlay">
              <div class="play-btn">
                <svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>
              </div>
            </div>
          </div>
          <h3 class="mt-sm">Mindful Practice</h3>
        </div>
      </div>
"""

content = re.sub(r'<div class="grid-2 reveal">.*?</div>\s*</div>', videos_html + '\n    </div>', content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
