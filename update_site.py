import os
import re

files = [
    "index.html", "about.html", "classes.html", "schedule.html",
    "gallery.html", "videos.html", "testimonials.html", "contact.html",
    "location.html", "workshops.html", "blog.html", "blog-post.html", "faq.html"
]

base_dir = "artifacts/lets-moveon-yoga"

# --- GLOBAL REPLACEMENTS ---
# WhatsApp link replacement
old_wa1 = "https://wa.me/919001911199"
new_wa = "https://wa.me/message/NDRDUDFY6DM6O1"

footer_template = """  <footer class="footer">
    <div class="container">
      <div class="footer-grid">
        <div>
          <h3>Let's MoveOn Yoga</h3>
          <p>Complete body and mind wellness with Namrata Jain in Jaipur, Rajasthan.</p>
          <div class="social-icons">
            <a href="https://www.instagram.com/lets_moveon_yoga" target="_blank" rel="noopener noreferrer" aria-label="Instagram">
              <svg viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
            </a>
          </div>
        </div>
        <div>
          <h3>Quick Links</h3>
          <a href="about.html">About Namrata</a>
          <a href="classes.html">Classes</a>
          <a href="schedule.html">Schedule & Pricing</a>
          <a href="testimonials.html">Testimonials</a>
        </div>
        <div>
          <h3>Contact</h3>
          <p>
            <a href="tel:+919001911199">9001911199</a><br>
            <a href="tel:+917976211860">79762 11860</a><br>
            <a href="mailto:namrtajainapex@gmail.com">namrtajainapex@gmail.com</a><br>
            <a href="https://wa.me/message/NDRDUDFY6DM6O1" target="_blank" rel="noopener noreferrer">WhatsApp Us</a>
          </p>
          <a href="location.html">View Location</a>
        </div>
      </div>
      <div class="footer-bottom">
        <p>&copy; 2026 Let's MoveOn Yoga. All rights reserved.</p>
      </div>
    </div>
  </footer>"""

wa_button = """
  <!-- WhatsApp Floating Button -->
  <a href="https://wa.me/message/NDRDUDFY6DM6O1" target="_blank" rel="noopener noreferrer" class="wa-float" aria-label="Chat on WhatsApp">
    <svg viewBox="0 0 24 24"><path d="M12.012 2C6.488 2 2 6.488 2 12.012c0 1.76.452 3.447 1.259 4.96L2 22l5.201-1.213c1.464.767 3.093 1.189 4.811 1.189 5.523 0 10.012-4.488 10.012-10.012S17.535 2 12.012 2zm0 18.283c-1.448 0-2.87-.367-4.148-1.066l-.297-.163-3.111.727.74-3.003-.178-.309c-.774-1.34-1.18-2.883-1.18-4.482 0-4.593 3.738-8.33 8.331-8.33 2.227 0 4.31.867 5.882 2.441 1.571 1.572 2.438 3.662 2.438 5.889 0 4.592-3.738 8.33-8.331 8.33zm4.567-6.233c-.251-.125-1.484-.732-1.713-.815-.228-.083-.396-.125-.562.125-.168.251-.645.815-.79 9.83-.146.166-.293.187-.543.062-1.011-.502-2.316-.851-3.238-1.761-.715-.705-1.196-1.578-1.336-1.829-.14-.251-.015-.386.11-.511.112-.112.25-.292.375-.438.125-.146.166-.25.25-.417.083-.166.041-.312-.021-.437-.062-.125-.562-1.354-.77-1.854-.202-.486-.407-.42-.562-.428-.146-.008-.313-.01-.48-.01-.167 0-.438.063-.667.313-.229.25-.875.854-.875 2.083s.896 2.417 1.021 2.583c.125.167 1.762 2.69 4.269 3.773 1.782.77 2.457.842 3.328.718.966-.137 2.946-1.203 3.363-2.366.417-1.163.417-2.158.292-2.366-.125-.208-.458-.333-.708-.458z"/></svg>
  </a>
"""

schema_json = """
  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "HealthAndBeautyBusiness",
    "name": "Let's MoveOn Yoga",
    "image": "/images/gallery/hero-pose.jpg",
    "url": "https://letsmoveonyoga.com",
    "telephone": "9001911199",
    "email": "namrtajainapex@gmail.com",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "House No. 6, Shiv Mandir Marg, Near Virasat Enorme, Behind Mankameshwar, Mahavir Nagar, Maharani Farm, Gayatri Nagar A, Durgapura",
      "addressLocality": "Jaipur",
      "addressRegion": "Rajasthan",
      "postalCode": "302018",
      "addressCountry": "IN"
    },
    "founder": {
      "@type": "Person",
      "name": "Namrata Jain"
    }
  }
  </script>
"""

seo_template = """
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://letsmoveonyoga.com/{filename}" />
  <meta property="og:image" content="/images/gallery/hero-pose.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="/images/gallery/hero-pose.jpg" />
"""

for file in files:
    path = os.path.join(base_dir, file)
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()

    # Replace footer
    content = re.sub(r'<footer class="footer">.*?</footer\s*>', footer_template, content, flags=re.DOTALL)
    
    # Replace old wa links if any slipped through
    content = content.replace(old_wa1, new_wa)

    # Insert WhatsApp button before closing body
    if '<a href="https://wa.me/message/NDRDUDFY6DM6O1"' not in content:
        content = content.replace('</body>', wa_button + '\n</body>')

    # SEO Injection
    # find title and description
    title_m = re.search(r'<title>(.*?)</title>', content)
    desc_m = re.search(r'<meta\s+name="description"\s+content="(.*?)"\s*/>', content)
    title = title_m.group(1) if title_m else "Let's MoveOn Yoga"
    desc = desc_m.group(1) if desc_m else "Complete body and mind wellness with Namrata Jain in Jaipur."

    seo_tags = seo_template.format(title=title, desc=desc, filename=file)
    
    # insert SEO tags before closing </head>
    if "og:title" not in content:
        content = content.replace('</head>', seo_tags + '</head>')
        
    if file in ["index.html", "location.html"] and "application/ld+json" not in content:
        content = content.replace('</head>', schema_json + '</head>')

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Global updates done.")
