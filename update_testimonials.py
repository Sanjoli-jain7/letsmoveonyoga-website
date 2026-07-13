import re

filepath = "artifacts/lets-moveon-yoga/testimonials.html"
with open(filepath, "r", encoding="utf-8") as f:
    content = f.read()

testimonials_html = """
      <div class="testimonial-slider-container reveal">
        <div class="testimonial-track" id="testimonialTrack">
          <!-- Slide 1 -->
          <div class="testimonial-slide">
            <div class="testimonial-card-glass">
              <div class="stars">★★★★★</div>
              <p class="testimonial-quote">"I had an amazing experience learning yoga with Namrata Di. She is highly knowledgeable, patient, and always motivates everyone to give their best. Every session is well-planned, easy to follow, and leaves me feeling refreshed and energized. Her guidance has helped improve my flexibility, posture, and overall fitness."</p>
              <p class="testimonial-author">— Neha Jain</p>
            </div>
          </div>
          <!-- Slide 2 -->
          <div class="testimonial-slide">
            <div class="testimonial-card-glass">
              <div class="stars">★★★★★</div>
              <p class="testimonial-quote">"I had a wonderful experience in the yoga class conducted by Namrata Ma'am. Her teaching style is calm, clear, and encouraging, making every session enjoyable and easy to follow. She pays attention to each participant's posture and motivates everyone to practice with confidence."</p>
              <p class="testimonial-author">— Shilpa Sharma</p>
            </div>
          </div>
          <!-- Slide 3 -->
          <div class="testimonial-slide">
            <div class="testimonial-card-glass">
              <div class="stars">★★★★★</div>
              <p class="testimonial-quote">"I've been taking yoga classes for the past 2.5 months, and I'm really impressed with the progress I've made, especially improvement in my health. Amazing place, incredible energy, wonderful people, great positivity, well planned sessions, flexible timing, and a well trained guide."</p>
              <p class="testimonial-author">— Jyoti Jain</p>
            </div>
          </div>
          <!-- Slide 4 -->
          <div class="testimonial-slide">
            <div class="testimonial-card-glass">
              <div class="stars">★★★★★</div>
              <p class="testimonial-quote">"Namrta ma'am is an amazing yoga instructor. Her calm teaching style, expertise, and personal attention make every session enjoyable and effective. I highly recommend her classes to anyone looking to improve their health and fitness."</p>
              <p class="testimonial-author">— Anushree Jain</p>
            </div>
          </div>
          <!-- Slide 5 -->
          <div class="testimonial-slide">
            <div class="testimonial-card-glass">
              <div class="stars">★★★★★</div>
              <p class="testimonial-quote">"The yoga class is very nice and relaxing. Ma'am is very supportive, friendly, and teaches with patience. I feel fresh and positive after every session."</p>
              <p class="testimonial-author">— Vasundhara Banthia</p>
            </div>
          </div>
          <!-- Slide 6 -->
          <div class="testimonial-slide">
            <div class="testimonial-card-glass">
              <div class="stars">★★★★★</div>
              <p class="testimonial-quote">"Fantastic first Zumba session with Namrita! I absolutely loved it — high-energy standing routines and great mat work on the floor. Namrita's energy, instructions, and music choices made it easy to follow and so much fun."</p>
              <p class="testimonial-author">— Malvika Sanghi</p>
            </div>
          </div>
        </div>
        
        <div class="slider-controls">
          <button class="slider-btn" id="prevTestimonial" aria-label="Previous Testimonial">
            <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 18l-6-6 6-6"/></svg>
          </button>
          <button class="slider-btn" id="nextTestimonial" aria-label="Next Testimonial">
            <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18l6-6-6-6"/></svg>
          </button>
        </div>
      </div>
"""

content = re.sub(r'<div class="grid-3 reveal">.*?</div>\s*</div>', testimonials_html + '\n    </div>', content, flags=re.DOTALL)

with open(filepath, "w", encoding="utf-8") as f:
    f.write(content)
