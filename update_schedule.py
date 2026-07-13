import re

filepath = "artifacts/lets-moveon-yoga/schedule.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

schedule_html = """
        <table class="schedule-table">
          <thead>
            <tr>
              <th>Batch</th>
              <th>Timings</th>
              <th>Format</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td><strong>Morning Batch</strong></td>
              <td>6:30 – 7:30 AM<br>7:30 – 8:30 AM<br>8:30 – 9:30 AM<br>9:30 – 10:30 AM</td>
              <td>Group Sessions</td>
            </tr>
            <tr>
              <td><strong>Evening Batch</strong></td>
              <td>5:00 – 6:00 PM<br>6:00 – 7:00 PM</td>
              <td>Group Sessions</td>
            </tr>
          </tbody>
        </table>
"""
content = re.sub(r'<table class="schedule-table">.*?</table>', schedule_html, content, flags=re.DOTALL)

pricing_html = """
      <div class="grid-3">
        <!-- Plan 1 -->
        <div class="card" style="text-align: center;">
          <div class="card-content">
            <div style="background-color: var(--color-primary); color: white; padding: 0.3rem; border-radius: 20px; font-size: 0.8rem; font-weight: bold; width: max-content; margin: 0 auto 1rem;">TRY FOR FREE</div>
            <h3 class="card-title">3 Days Free Trial</h3>
            <p style="font-size: 2.5rem; color: var(--color-primary); font-family: var(--font-heading); margin: 1rem 0;">₹0</p>
            <p class="card-text">Experience our studio and teaching style completely free for three days.</p>
            <a href="contact.html" class="btn btn-secondary">Claim Free Trial</a>
          </div>
        </div>

        <!-- Plan 2 -->
        <div class="card" style="text-align: center; border: 2px solid var(--color-secondary);">
          <div class="card-content">
            <div style="background-color: var(--color-secondary); color: white; padding: 0.3rem; border-radius: 20px; font-size: 0.8rem; font-weight: bold; width: max-content; margin: 0 auto 1rem;">POPULAR</div>
            <h3 class="card-title">Monthly Membership</h3>
            <p style="font-size: 2.5rem; color: var(--color-primary); font-family: var(--font-heading); margin: 1rem 0;">₹1500<span style="font-size: 1rem; color: var(--color-text-muted);">/mo</span></p>
            <p class="card-text">Regular access for Male & Female adults. Kids membership available at ₹1200/month.</p>
            <a href="contact.html" class="btn">Join Now</a>
          </div>
        </div>

        <!-- Plan 3 -->
        <div class="card" style="text-align: center;">
          <div class="card-content">
            <h3 class="card-title">Private / Corporate</h3>
            <p style="font-size: 1.8rem; color: var(--color-primary); font-family: var(--font-heading); margin: 1rem 0;">₹12000<span style="font-size: 1rem; color: var(--color-text-muted);">/mo</span></p>
            <p class="card-text">1-on-1 personal yoga. Corporate/School packages range from ₹8000–₹15000 based on group size.</p>
            <a href="contact.html" class="btn btn-secondary">Inquire Now</a>
          </div>
        </div>
      </div>
"""
content = re.sub(r'<div class="grid-3">\s*<!-- Plan 1 -->.*?</div>\s*</div>\s*</section>', pricing_html + '\n    </div>\n  </section>', content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
