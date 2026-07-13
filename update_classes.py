import re
import os

filepath = "artifacts/lets-moveon-yoga/classes.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

classes_html = """
      <div class="grid-3 reveal">
        <div class="card">
          <img src="/images/gallery/studio-photo-1.jpg" alt="Beginner Yoga" class="card-img" width="600" height="400" loading="lazy">
          <div class="card-content">
            <h3 class="card-title">Beginner & Advanced Yoga</h3>
            <p class="card-text">From foundational postures to challenging asanas, our classes meet you where you are. Build strength, flexibility, and confidence on the mat.</p>
            <p style="font-weight: 500; font-size: 0.9rem; margin-bottom: 1rem;">Level: All Levels</p>
          </div>
        </div>

        <div class="card">
          <img src="/images/gallery/studio-photo-2.jpg" alt="Therapeutic Yoga" class="card-img" width="600" height="400" loading="lazy">
          <div class="card-content">
            <h3 class="card-title">Therapeutic & Pain Management</h3>
            <p class="card-text">Specialized sessions designed to alleviate chronic pain, recover from injury, and restore structural balance to the body.</p>
            <p style="font-weight: 500; font-size: 0.9rem; margin-bottom: 1rem;">Level: Restorative</p>
          </div>
        </div>

        <div class="card">
          <img src="/images/gallery/studio-photo-3.jpg" alt="Women's Health Yoga" class="card-img" width="600" height="400" loading="lazy">
          <div class="card-content">
            <h3 class="card-title">Prenatal & Postnatal Yoga</h3>
            <p class="card-text">Safe, supportive practices to nurture women through pregnancy and aid in postpartum recovery and strength building.</p>
            <p style="font-weight: 500; font-size: 0.9rem; margin-bottom: 1rem;">Level: Specialized</p>
          </div>
        </div>

        <div class="card">
          <img src="/images/gallery/hero-pose.jpg" alt="Meditation" class="card-img" width="600" height="400" loading="lazy">
          <div class="card-content">
            <h3 class="card-title">Meditation & Mindfulness</h3>
            <p class="card-text">Guided practices to quiet the mind, reduce stress, and cultivate a deep sense of inner peace and emotional balance.</p>
            <p style="font-weight: 500; font-size: 0.9rem; margin-bottom: 1rem;">Level: All Levels</p>
          </div>
        </div>

        <div class="card">
          <img src="/images/gallery/namrata-portrait-2.jpg" alt="Private Yoga" class="card-img" width="600" height="400" loading="lazy">
          <div class="card-content">
            <h3 class="card-title">Private (1-on-1) & Corporate</h3>
            <p class="card-text">Personalized attention for individual goals, or tailored wellness programs designed for schools, colleges, and corporate teams.</p>
            <p style="font-weight: 500; font-size: 0.9rem; margin-bottom: 1rem;">Format: Offline & Online</p>
          </div>
        </div>
        
        <div class="card">
          <img src="https://images.unsplash.com/photo-1518611012118-696072aa579a?q=80&w=600&auto=format&fit=crop" alt="Zumba" class="card-img" width="600" height="400" loading="lazy">
          <div class="card-content">
            <h3 class="card-title">Zumba & Kids Yoga</h3>
            <p class="card-text">High-energy Zumba sessions for cardiovascular health, alongside playful, engaging yoga classes designed specifically for children.</p>
            <p style="font-weight: 500; font-size: 0.9rem; margin-bottom: 1rem;">Level: Energetic / Kids</p>
          </div>
        </div>
      </div>
"""

content = re.sub(r'<div class="grid-3 reveal">.*?</div>\s*</div>\s*</section>', classes_html + '\n    </div>\n  </section>', content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
