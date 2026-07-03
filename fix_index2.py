import re

with open('index2.html', 'r', encoding='utf-8') as f:
    content = f.read()

# We need to find the part right after $0.48</div>
target_str = '''              .48</div>
        <div class="premium-card"'''

replacement_str = '''              .48</div>
            <p style="font-size: 0.85rem; color: var(--text-muted); font-weight: 500;">Cost Per Thousand Impressions</p>
          </div>
          <div
            style="text-align: center; padding: 2.5rem 1.5rem; background: var(--bg-main); border: 1px solid var(--border-color); border-radius: var(--radius-md);">
            <div style="font-size: 2.75rem; font-weight: 680; margin-bottom: 0.5rem;">
              7 Yrs</div>
            <p style="font-size: 0.85rem; color: var(--text-muted); font-weight: 500;">Average Wrap Lifespan</p>
          </div>
          <div
            style="text-align: center; padding: 2.5rem 1.5rem; background: var(--premium-gradient); border-radius: var(--radius-md); color: #fff;">
            <div style="font-size: 2.75rem; font-weight: 680; margin-bottom: 0.5rem;">97%</div>
            <p style="font-size: 0.85rem; opacity: 0.9; font-weight: 500;">Brand Recall Rate</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <!-- SECTION 5: MATERIAL PARTNERS -->
  <section class="section">
    <div class="container">
      <div class="section-header">
        <span class="badge">Certified Partners</span>
        <h2 class="section-title">Premium Materials We Trust</h2>
        <p class="section-subtitle">Every wrap leaves our facility built with materials from the world's most trusted
          vinyl and ink manufacturers, backed by manufacturer warranties.</p>
      </div>
      <div class="stack-on-mobile"
        style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 2.5rem; margin-bottom: 4rem;">
        <div class="premium-card" style="padding: 2.5rem; text-align: center;">
          <div
            style="width: 80px; height: 80px; background: rgba(29,140,235,0.08); border: 2px solid rgba(29,140,235,0.2); border-radius: var(--radius-md); display: flex; align-items: center; justify-content: center; margin: 0 auto 1.5rem auto;">
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--accent)" stroke-width="1.5">
              <rect x="4" y="4" width="16" height="16" rx="2" ry="2"></rect>
              <rect x="9" y="9" width="6" height="6"></rect>
              <line x1="9" y1="1" x2="9" y2="4"></line>
              <line x1="15" y1="1" x2="15" y2="4"></line>
              <line x1="9" y1="20" x2="9" y2="23"></line>
              <line x1="15" y1="20" x2="15" y2="23"></line>
              <line x1="20" y1="9" x2="23" y2="9"></line>
              <line x1="20" y1="14" x2="23" y2="14"></line>
              <line x1="1" y1="9" x2="4" y2="9"></line>
              <line x1="1" y1="14" x2="4" y2="14"></line>
            </svg>
          </div>
          <h3 style="font-size: 1.2rem; font-weight: 560; margin-bottom: 0.75rem; color: var(--accent);">3M Controltac™
            IJ180</h3>
          <p style="font-size: 0.9rem; color: var(--text-muted); line-height: 1.7;">Pressure-activated repositionable
            adhesive. Bubble-free application on complex cab contours. 7-year outdoor rated cast film, OEM approved.</p>
        </div>
        <div class="premium-card" style="padding: 2.5rem; text-align: center;">
          <div
            style="width: 80px; height: 80px; background: rgba(29,140,235,0.08); border: 2px solid rgba(29,140,235,0.2); border-radius: var(--radius-md); display: flex; align-items: center; justify-content: center; margin: 0 auto 1.5rem auto;">
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--accent)" stroke-width="1.5">
              <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"></path>
            </svg>
          </div>
          <h3 style="font-size: 1.2rem; font-weight: 560; margin-bottom: 0.75rem; color: var(--accent);">Avery Dennison
            MPI 1105</h3>
          <p style="font-size: 0.9rem; color: var(--text-muted); line-height: 1.7;">EZ Apply RS repositionable adhesive
            with Superior Conformability for deep rivet channels on trailer side panels and heavy truck beds.</p>
        </div>
        <div class="premium-card" style="padding: 2.5rem; text-align: center;">
          <div
            style="width: 80px; height: 80px; background: rgba(29,140,235,0.08); border: 2px solid rgba(29,140,235,0.2); border-radius: var(--radius-md); display: flex; align-items: center; justify-content: center; margin: 0 auto 1.5rem auto;">
            <svg width="36" height="36" viewBox="0 0 24 24" fill="none" stroke="var(--accent)" stroke-width="1.5">
              <path d="M6 9V2h12v7"/>
              <path d="M6 18H4a2 2 0 0 1-2-2v-5a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-2"/>
              <rect x="6" y="14" width="12" height="8"/>
            </svg>
          </div>
          <h3 style="font-size: 1.2rem; font-weight: 560; margin-bottom: 0.75rem; color: var(--accent);">HP Latex Print
          </h3>
          <p style="font-size: 0.9rem; color: var(--text-muted); line-height: 1.7;">Wide-format production printing
            achieving Delta-E &lt;2 color accuracy. Pantone-certified outputs ensure precise fleet color consistency
            across every batch.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- SECTION 6: FLEET CLIENT TESTIMONIALS -->
  <section class="section" style="background: var(--primary); position: relative; overflow: hidden;">
    <div
      style="position: absolute; top: 0; left: 0; width: 100%; height: 100%; background: var(--premium-gradient); opacity: 0.04;">
    </div>
    <div class="container" style="position: relative; z-index: 2;">
      <div class="section-header">
        <span class="badge"
          style="background: rgba(255,255,255,0.1); color: #FFFFFF; border-color: rgba(255,255,255,0.2);">Client
          Voices</span>
        <h2 class="section-title" style="color: #FFFFFF;">What Our Fleet Clients Say</h2>
        <p class="section-subtitle" style="color: rgba(255,255,255,0.75);">Trusted by logistics companies, construction
          firms, food service operators, and independent owner-operators nationwide.</p>
      </div>
      <div class="stack-on-mobile" style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 2rem;">
        <div class="premium-card"'''

new_content = content.replace(target_str, replacement_str)

if new_content != content:
    with open('index2.html', 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Successfully replaced.")
else:
    print("Target string not found.")
