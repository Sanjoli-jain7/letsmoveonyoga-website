import re
import os

filepath = "artifacts/lets-moveon-yoga/about.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

# Update image
content = content.replace("https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?q=80&w=800&auto=format&fit=crop", "/images/gallery/namrata-portrait-1.jpg")

# Update bio text
bio_html = """
        <p class="mb-sm">Hello, I'm Namrata Jain. I am a dedicated wellness coach with over 5 years of experience in the health and fitness industry. My journey into yoga quickly transformed into a lifelong dedication to complete body and mind wellness.</p>
        <p class="mb-sm">At Let's MoveOn Yoga, I aim to create a space that feels personal, welcoming, and grounded. This isn't just about physical postures; it's about connecting with yourself, finding stillness in a busy world, and nurturing your overall well-being. My approach always carries a strong focus on mental, physical, emotional, and spiritual balance.</p>
        <p class="mb-md">Over the years, I have personally guided over 400 clients toward healthier, happier lifestyles through personalized in-person and virtual sessions. Whether you are stepping onto the mat for the first time or seeking to deepen a long-standing practice, I am here to guide you with my calm teaching style, patience, and genuine personal attention to every student.</p>
        
        <h3 style="color: var(--color-secondary); margin-bottom: 1rem;">Certifications & Expertise</h3>
        <ul style="list-style-position: inside; color: var(--color-text-muted); line-height: 1.8; margin-bottom: 2rem;">
          <li>MA in Yoga</li>
          <li>DNYS Certification</li>
          <li>Certified Zumba Aerobics Trainer</li>
          <li>5+ Years of Industry Experience</li>
          <li>Expertise: Therapeutic Yoga, Strength Training, Pain Management, Women's Health, Meditation</li>
        </ul>
"""

content = re.sub(r'<p class="mb-sm">Hello, I\'m Namrata Jain\..*?</ul>', bio_html, content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
