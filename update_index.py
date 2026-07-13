import re
import os

filepath = "artifacts/lets-moveon-yoga/index.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

# Tagline update (optional secondary tagline)
# But original request says "Transform Your Mind, Body & Soul" can be used as secondary supporting line
content = content.replace("<p>Join Namrata Jain in Jaipur for a grounded, personal yoga practice designed to bring balance to your everyday life.</p>", 
                          "<p>Transform Your Mind, Body & Soul. Join Namrata Jain in Jaipur for a grounded, personal yoga practice designed to bring balance to your everyday life.</p>")

# Buttons in hero
buttons_html = """
      <div class="hero-buttons">
        <a href="contact.html" class="btn">Book Free Trial</a>
        <a href="classes.html" class="btn btn-secondary" style="background: rgba(255,255,255,0.8); border:none;">Explore Classes</a>
      </div>
"""
content = re.sub(r'<div class="hero-buttons">.*?</div>', buttons_html, content, flags=re.DOTALL)

# Hero image
content = content.replace("https://images.unsplash.com/photo-1544367567-0f2fcb009e0b?q=80&w=2000&auto=format&fit=crop", "/images/gallery/hero-pose.jpg")

# Intro image
content = content.replace('src="https://images.unsplash.com/photo-1599901860904-17e6ed7083a0?q=80&w=800&auto=format&fit=crop"', 'src="/images/gallery/studio-photo-1.jpg"')

# Add stats strip before offerings
stats_strip = """
  <!-- STATS STRIP -->
  <section class="stats-strip section">
    <div class="container stats-grid reveal">
      <div>
        <div class="stat-number">1000+</div>
        <div class="stat-label">Happy Students</div>
      </div>
      <div>
        <div class="stat-number">5+</div>
        <div class="stat-label">Years Experience</div>
      </div>
      <div>
        <div class="stat-number">50+</div>
        <div class="stat-label">Positive Reviews</div>
      </div>
      <div>
        <div class="stat-number">3 Days</div>
        <div class="stat-label">Free Trial</div>
      </div>
    </div>
  </section>
"""

# Insert stats after intro section
content = re.sub(r'(</section>\s*<!-- OFFERINGS SUMMARY -->)', r'</section>\n' + stats_strip + r'\n  <!-- OFFERINGS SUMMARY -->', content)

# Add Why Choose Us before CTA
why_choose_us = """
  <!-- WHY CHOOSE US -->
  <section class="section">
    <div class="container">
      <div class="section-header reveal">
        <h2>Why Choose Us</h2>
        <p>A practice designed entirely around your well-being.</p>
      </div>
      <div class="grid-3 reveal" style="gap: 2rem;">
        <div class="feature-card card">
          <div class="feature-icon">
            <svg viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z" fill="none" stroke="currentColor" stroke-width="2"/></svg>
          </div>
          <h3 class="card-title">Certified Instructor</h3>
          <p class="card-text text-sm">Expert guidance from an MA in Yoga & DNYS certified professional.</p>
        </div>
        <div class="feature-card card">
          <div class="feature-icon">
            <svg viewBox="0 0 24 24"><path d="M12 21a9 9 0 100-18 9 9 0 000 18zm0 0v-9m0 0l-5-5m5 5l5-5" fill="none" stroke="currentColor" stroke-width="2"/></svg>
          </div>
          <h3 class="card-title">Flexible Timings</h3>
          <p class="card-text text-sm">Morning and evening batches to suit your busy schedule.</p>
        </div>
        <div class="feature-card card">
          <div class="feature-icon">
            <svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 22v-2a4 4 0 014-4h8a4 4 0 014 4v2" fill="none" stroke="currentColor" stroke-width="2"/></svg>
          </div>
          <h3 class="card-title">Personal Attention</h3>
          <p class="card-text text-sm">Small batch sizes ensuring focus on individual progress and alignment.</p>
        </div>
        <div class="feature-card card">
          <div class="feature-icon">
            <svg viewBox="0 0 24 24"><rect x="3" y="11" width="18" height="10" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="5" r="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 7v4" stroke="currentColor" stroke-width="2"/></svg>
          </div>
          <h3 class="card-title">Peaceful Environment</h3>
          <p class="card-text text-sm">A calm, unhurried studio sanctuary designed for deep focus.</p>
        </div>
        <div class="feature-card card">
          <div class="feature-icon">
            <svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 6v6l4 2" fill="none" stroke="currentColor" stroke-width="2"/></svg>
          </div>
          <h3 class="card-title">Affordable Pricing</h3>
          <p class="card-text text-sm">Premium wellness experiences kept accessible for everyone.</p>
        </div>
        <div class="feature-card card">
          <div class="feature-icon">
            <svg viewBox="0 0 24 24"><path d="M21 12H3m15-9H6c-1.65 0-3 1.35-3 3v12c0 1.65 1.35 3 3 3h12c1.65 0 3-1.35 3-3V6c0-1.65-1.35-3-3-3z" fill="none" stroke="currentColor" stroke-width="2"/></svg>
          </div>
          <h3 class="card-title">Online & Offline</h3>
          <p class="card-text text-sm">Practice in our studio or from the comfort of your home.</p>
        </div>
      </div>
    </div>
  </section>
"""

content = re.sub(r'(<!-- CALL TO ACTION -->)', why_choose_us + r'\n  \1', content)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)

