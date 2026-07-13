import re

filepath = "artifacts/lets-moveon-yoga/gallery.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

gallery_html = """
      <div class="gallery-masonry reveal">
        <div class="gallery-item">
          <img src="/images/gallery/hero-pose.jpg" alt="Yoga practice stretching pose" loading="lazy">
          <div class="gallery-overlay"></div>
        </div>
        <div class="gallery-item">
          <img src="/images/gallery/studio-photo-1.jpg" alt="Candid yoga lunge pose" loading="lazy">
          <div class="gallery-overlay"></div>
        </div>
        <div class="gallery-item">
          <img src="/images/gallery/studio-photo-2.jpg" alt="Locust pose on a yoga mat" loading="lazy">
          <div class="gallery-overlay"></div>
        </div>
        <div class="gallery-item">
          <img src="/images/gallery/namrata-portrait-1.jpg" alt="Namrata Jain portrait" loading="lazy">
          <div class="gallery-overlay"></div>
        </div>
        <div class="gallery-item">
          <img src="/images/gallery/studio-photo-3.jpg" alt="Yoga pose against a blue wall" loading="lazy">
          <div class="gallery-overlay"></div>
        </div>
        <div class="gallery-item">
          <img src="/images/gallery/namrata-portrait-2.jpg" alt="Namrata Jain personal portrait" loading="lazy">
          <div class="gallery-overlay"></div>
        </div>
      </div>
"""

content = re.sub(r'<div class="gallery-grid reveal">.*?</div>', gallery_html, content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
