import re

filepath = "artifacts/lets-moveon-yoga/contact.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

contact_info_html = """
        <div>
          <h2 style="color: var(--color-primary); margin-bottom: 1.5rem;">Get in Touch</h2>
          <p class="mb-lg" style="color: var(--color-text-muted);">Whether you have questions about our schedule, want to book a private session, or just want to say hello, feel free to reach out.</p>
          
          <div class="contact-actions">
            <a href="tel:+919001911199" class="contact-btn">
              <svg viewBox="0 0 24 24"><path d="M6.62 10.79c1.44 2.83 3.76 5.14 6.59 6.59l2.2-2.2c.27-.27.67-.36 1.02-.24 1.12.37 2.33.57 3.57.57.55 0 1 .45 1 1V20c0 .55-.45 1-1 1-9.39 0-17-7.61-17-17 0-.55.45-1 1-1h3.5c.55 0 1 .45 1 1 0 1.25.2 2.45.57 3.57.11.35.03.74-.25 1.02l-2.2 2.2z"/></svg>
              Call Us
            </a>
            <a href="https://wa.me/message/NDRDUDFY6DM6O1" target="_blank" rel="noopener noreferrer" class="contact-btn">
              <svg viewBox="0 0 24 24"><path d="M12.012 2C6.488 2 2 6.488 2 12.012c0 1.76.452 3.447 1.259 4.96L2 22l5.201-1.213c1.464.767 3.093 1.189 4.811 1.189 5.523 0 10.012-4.488 10.012-10.012S17.535 2 12.012 2zm0 18.283c-1.448 0-2.87-.367-4.148-1.066l-.297-.163-3.111.727.74-3.003-.178-.309c-.774-1.34-1.18-2.883-1.18-4.482 0-4.593 3.738-8.33 8.331-8.33 2.227 0 4.31.867 5.882 2.441 1.571 1.572 2.438 3.662 2.438 5.889 0 4.592-3.738 8.33-8.331 8.33zm4.567-6.233c-.251-.125-1.484-.732-1.713-.815-.228-.083-.396-.125-.562.125-.168.251-.645.815-.79 9.83-.146.166-.293.187-.543.062-1.011-.502-2.316-.851-3.238-1.761-.715-.705-1.196-1.578-1.336-1.829-.14-.251-.015-.386.11-.511.112-.112.25-.292.375-.438.125-.146.166-.25.25-.417.083-.166.041-.312-.021-.437-.062-.125-.562-1.354-.77-1.854-.202-.486-.407-.42-.562-.428-.146-.008-.313-.01-.48-.01-.167 0-.438.063-.667.313-.229.25-.875.854-.875 2.083s.896 2.417 1.021 2.583c.125.167 1.762 2.69 4.269 3.773 1.782.77 2.457.842 3.328.718.966-.137 2.946-1.203 3.363-2.366.417-1.163.417-2.158.292-2.366-.125-.208-.458-.333-.708-.458z"/></svg>
              WhatsApp
            </a>
            <a href="mailto:namrtajainapex@gmail.com" class="contact-btn">
              <svg viewBox="0 0 24 24"><path d="M20 4H4c-1.1 0-1.99.9-1.99 2L2 18c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/></svg>
              Email Us
            </a>
            <a href="https://www.instagram.com/lets_moveon_yoga" target="_blank" rel="noopener noreferrer" class="contact-btn">
              <svg viewBox="0 0 24 24"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zM12 0C8.741 0 8.333.014 7.053.072 2.695.272.273 2.69.073 7.052.014 8.333 0 8.741 0 12c0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98C8.333 23.986 8.741 24 12 24c3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98C15.668.014 15.259 0 12 0zm0 5.838a6.162 6.162 0 100 12.324 6.162 6.162 0 000-12.324zM12 16a4 4 0 110-8 4 4 0 010 8zm6.406-11.845a1.44 1.44 0 100 2.881 1.44 1.44 0 000-2.881z"/></svg>
              Instagram
            </a>
          </div>

          <div style="margin-bottom: 2rem;">
            <h3 style="font-size: 1.1rem; margin-bottom: 0.5rem; color: var(--color-text);">Studio Address</h3>
            <p style="color: var(--color-text-muted); line-height: 1.8;">
              Maharani Farm, House no. 6,<br>
              Shiv Mandir Marg, near Virasat Enorme,<br>
              behind Mankameshwar, Mahavir Nagar,<br>
              Maharani Farm, Gayatri Nagar A,<br>
              Durgapura, Jaipur, Rajasthan 302018
            </p>
          </div>
          
          <div style="margin-bottom: 2rem;">
            <h3 style="font-size: 1.1rem; margin-bottom: 0.5rem; color: var(--color-text);">Business Hours</h3>
            <div style="color: var(--color-text-muted); line-height: 1.8;">
              <p><strong>Morning Batch:</strong> 6:30 AM – 10:30 AM</p>
              <p><strong>Evening Batch:</strong> 5:00 PM – 7:00 PM</p>
            </div>
          </div>
        </div>
"""

content = re.sub(r'<div>\s*<h2 style="color: var\(--color-primary\); margin-bottom: 1\.5rem;">Get in Touch</h2>.*?</div>\s*<!-- Form -->', contact_info_html + '\n\n        <!-- Form -->', content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
