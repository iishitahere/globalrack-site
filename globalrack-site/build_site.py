"""
build_site.py

Generates every HTML page of the site from site_data.py into public/.
Re-run this any time you edit site_data.py:

    python3 build_site.py

This does NOT touch your images — it only writes .html files.
"""

import os
from site_data import COMPANY, CATEGORIES, HEIGHT_OPTIONS_FT, MATERIAL

OUT = "public"


def nav_dropdown_links(current_slug=None):
    items = []
    for c in CATEGORIES:
        active = ' class="active"' if c["slug"] == current_slug else ""
        items.append(f'<a href="/{c["slug"]}.html"{active}>{c["icon"]} {c["name"]}</a>')
    return "\n".join(items)


def base_layout(title, description, body_html, current_page="", og_image="/images/hero-banner.jpg"):
    active = lambda p: ' class="active"' if p == current_page else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | {COMPANY['name']}</title>
<meta name="description" content="{description}">
<meta property="og:title" content="{title} | {COMPANY['name']}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{og_image}">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/css/style.css">
</head>
<body>

<header class="site-header">
  <div class="container nav">
    <a href="/index.html" class="logo">🔩<span class="mark">|</span> {COMPANY['name']}</a>
    <button class="nav-toggle" aria-label="Toggle menu">☰</button>
    <ul class="nav-links">
      <li><a href="/index.html"{active('home')}>Home</a></li>
      <li class="has-dropdown">
        <a href="/gallery.html"{active('products')}>All Racks ▾</a>
        <div class="dropdown">
          {nav_dropdown_links(current_page if current_page not in ('home','about','gallery','contact') else None)}
        </div>
      </li>
      <li><a href="/gallery.html"{active('gallery')}>Gallery</a></li>
      <li><a href="/about.html"{active('about')}>About</a></li>
      <li><a href="/contact.html" class="nav-cta">Get a Quote</a></li>
    </ul>
  </div>
</header>

{body_html}

<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <h4 style="font-family:var(--font-display);text-transform:uppercase;">{COMPANY['name']}</h4>
        <p style="color:var(--steel-light);font-size:0.9rem;max-width:38ch;">
          Manufacturers and suppliers of MS display, storage &amp; industrial racks across India.
          Trusted by {COMPANY['clients_served']} businesses for quality, durability and on-time delivery.
        </p>
      </div>
      <div>
        <h4>Popular Racks</h4>
        <ul>
          {"".join(f'<li><a href="/{c["slug"]}.html">{c["name"]}</a></li>' for c in CATEGORIES[:6])}
        </ul>
      </div>
      <div>
        <h4>Company</h4>
        <ul>
          <li><a href="/index.html">Home</a></li>
          <li><a href="/gallery.html">All Racks</a></li>
          <li><a href="/about.html">About Us</a></li>
          <li><a href="/contact.html">Contact</a></li>
        </ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li>📞 <a href="tel:+{COMPANY['phone_raw']}">{COMPANY['phone_display']}</a></li>
          <li>✉️ <a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></li>
          <li>📍 {COMPANY['address']}</li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; 2026 {COMPANY['name']} — All Rights Reserved.</span>
      <span>Manufactured &amp; delivered PAN India.</span>
    </div>
  </div>
</footer>

<a href="https://wa.me/{COMPANY['phone_raw']}" class="wa-float" target="_blank" rel="noopener" aria-label="Chat on WhatsApp">💬</a>

<div class="lightbox" id="lightbox">
  <button class="lightbox-close" aria-label="Close">&times;</button>
  <img src="" alt="">
</div>

<script src="/js/main.js"></script>
</body>
</html>
"""


def enquiry_form(prefill_product=""):
    product_options = "".join(
        f'<option value="{c["name"]}"{" selected" if c["name"] == prefill_product else ""}>{c["name"]}</option>'
        for c in CATEGORIES
    )
    return f"""
<div class="contact-card">
  <h3>Request a Quote</h3>
  <p class="form-note">Share your details — our team replies within 24 hours with pricing &amp; delivery timelines.</p>
  <form id="enquiryForm">
    <div class="form-row">
      <label for="name">Full Name *</label>
      <input type="text" id="name" name="name" required>
    </div>
    <div class="form-row">
      <label for="phone">Mobile *</label>
      <input type="tel" id="phone" name="phone" required>
    </div>
    <div class="form-row">
      <label for="email">Email</label>
      <input type="email" id="email" name="email">
    </div>
    <div class="form-row">
      <label for="city">City / Location *</label>
      <input type="text" id="city" name="city" required>
    </div>
    <div class="form-row">
      <label for="product">Rack Required</label>
      <select id="product" name="product">
        <option value="">-- Select a rack type --</option>
        {product_options}
        <option value="Not sure / Other">Not sure / Other</option>
      </select>
    </div>
    <div class="form-row">
      <label for="message">Your Requirement</label>
      <textarea id="message" name="message" placeholder="Quantity, size, timeline..."></textarea>
    </div>
    <button type="submit" class="btn btn-primary">Send Enquiry →</button>
    <div id="formStatus"></div>
  </form>
</div>
"""


# ---------------------------------------------------------------
# HOME PAGE
# ---------------------------------------------------------------
def build_home():
    featured = next((c for c in CATEGORIES if c.get("featured")), CATEGORIES[0])
    others = [c for c in CATEGORIES if c["slug"] != featured["slug"]]

    cat_cards = ""
    for c in CATEGORIES:
        badge = '<span class="badge-featured">Featured</span>' if c.get("featured") else ""
        cat_cards += f"""
        <div class="cat-card">
          {badge}
          <div class="icon">{c['icon']}</div>
          <h3>{c['name']}</h3>
          <p>{c['tagline']}</p>
          <a class="go" href="/{c['slug']}.html">View details →</a>
        </div>"""

    body = f"""
<section class="hero">
  <div class="container hero-grid">
    <div>
      <span class="eyebrow">MS RACK MANUFACTURERS · DELHI · PAN INDIA</span>
      <h1>Every Rack Your Store, Kitchen &amp; Warehouse Needs — Built in MS.</h1>
      <p class="lead">
        From supermarket display racks to heavy duty warehouse storage, kitchen racks,
        trolley baskets, cash counters and more — custom-built in {MATERIAL.split(' with')[0]}
        and delivered PAN India.
      </p>
      <div class="hero-actions">
        <a href="/gallery.html" class="btn btn-primary">Browse All Racks ✦</a>
        <a href="/contact.html" class="btn btn-outline">Request a Quote →</a>
      </div>
    </div>
    <div class="hero-image">
      <img src="/images/hero-banner.jpg" alt="Supermarket display rack — featured product">
    </div>
  </div>
  <div class="hero-stats container" style="max-width:100%;">
    <div><div class="stat-num">{COMPANY['clients_served']}</div><div class="stat-label">Clients Served</div></div>
    <div><div class="stat-num">{COMPANY['years_experience']}</div><div class="stat-label">Years Experience</div></div>
    <div><div class="stat-num">{COMPANY['varieties']}</div><div class="stat-label">Rack Varieties</div></div>
    <div><div class="stat-num">PAN India</div><div class="stat-label">Delivery</div></div>
  </div>
</section>

<section class="spotlight">
  <div class="container spotlight-grid">
    <div>
      <span class="eyebrow">FEATURED CATEGORY</span>
      <h2 style="color:#fff;">{featured['name']}</h2>
      <p style="color:var(--steel-light);">{featured['description']}</p>
      <ul>
        {"".join(f"<li>{f}</li>" for f in featured['features'])}
      </ul>
      <a href="/{featured['slug']}.html" class="btn btn-primary">Explore {featured['name']} →</a>
    </div>
    <div class="spotlight-image">
      <img src="/images/products/{featured['slug']}-1.jpg" alt="{featured['name']}">
    </div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">OUR PRODUCTS</span>
      <h2>Every Rack You Need, Under One Roof</h2>
      <p>From industrial-strength warehouse racks to elegant boutique displays — explore our complete catalog.</p>
    </div>
    <div class="cat-grid">
      {cat_cards}
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">WHY CHOOSE US</span>
      <h2>Built for Every Space and Scale</h2>
      <p>Trusted by businesses across India — from neighbourhood stores to large-format hypermarkets and industrial facilities.</p>
    </div>
    <div class="why-grid">
      <div class="why-card"><span class="icon">🏗️</span><h3>Built for any scale</h3><p>From single kirana shelves to warehouse pallet racks — one supplier for everything.</p></div>
      <div class="why-card"><span class="icon">🔩</span><h3>Premium MS materials</h3><p>Mild steel construction with anti-corrosive powder coating that lasts.</p></div>
      <div class="why-card"><span class="icon">🛡️</span><h3>Custom-engineered</h3><p>Size, colour, load capacity, finish — every rack tailored to your space.</p></div>
      <div class="why-card"><span class="icon">🚚</span><h3>PAN India delivery</h3><p>From Delhi to Mumbai, Chennai, Hyderabad and beyond. Fast dispatch.</p></div>
      <div class="why-card"><span class="icon">🧼</span><h3>Hygienic finishes</h3><p>Food-grade coating for kitchens and produce. Easy to clean, easy to maintain.</p></div>
      <div class="why-card"><span class="icon">🤝</span><h3>End-to-end service</h3><p>Design, manufacturing, delivery and installation — handled by our team.</p></div>
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="container">
    <h2>Talk to Our Rack Specialists Today</h2>
    <p style="max-width:60ch;margin:0 auto 24px;">Share your requirement and our team will reply within 24 hours with pricing, customisation and delivery timelines.</p>
    <a href="/contact.html" class="btn btn-dark">Request a Quote →</a>
  </div>
</section>
"""
    return base_layout(
        title="MS Rack Manufacturers in Delhi | Heavy Duty, Display & Kitchen Racks",
        description=f"Premium manufacturers of heavy duty racks, supermarket displays, kitchen racks, trolley baskets, cash counters and more. {COMPANY['name']} — PAN India delivery.",
        body_html=body,
        current_page="home",
    )


# ---------------------------------------------------------------
# CATEGORY / PRODUCT PAGE
# ---------------------------------------------------------------
def build_category_page(cat):
    gallery_imgs = "".join(
        f'<img src="/images/products/{cat["slug"]}-{i}.jpg" alt="{cat["name"]} photo {i}" data-lightbox loading="lazy">'
        for i in range(1, cat["images"] + 1)
    )
    size_chips = "".join(f'<span class="size-chip">{h} ft</span>' for h in HEIGHT_OPTIONS_FT)
    related = [c for c in CATEGORIES if c["slug"] != cat["slug"]][:3]

    body = f"""
<section class="product-hero">
  <div class="container">
    <div class="breadcrumb"><a href="/index.html">Home</a> / <a href="/gallery.html">All Racks</a> / {cat['name']}</div>
    <span class="eyebrow">{cat['icon']} PRODUCT CATEGORY</span>
    <h1>{cat['name']}</h1>
    <p style="color:var(--steel-light);max-width:60ch;">{cat['tagline']}</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="product-gallery">
      {gallery_imgs}
    </div>

    <div class="two-col">
      <div>
        <h2>Overview</h2>
        <p>{cat['description']}</p>
        <h3>Key Features</h3>
        <ul class="feature-list">
          {"".join(f"<li>{f}</li>" for f in cat['features'])}
        </ul>
      </div>
      <div>
        <h3>Specifications</h3>
        <table class="spec-table">
          <tr><th>Material</th><td>{MATERIAL}</td></tr>
          <tr><th>Height Options</th><td><div class="size-chips">{size_chips}</div></td></tr>
          <tr><th>Finish</th><td>Anti-corrosive powder coating (custom colours available)</td></tr>
          <tr><th>Customisation</th><td>Width, depth, load capacity &amp; shelf count built to your space</td></tr>
          <tr><th>Delivery</th><td>PAN India, with installation support</td></tr>
        </table>
        <div style="margin-top:24px;">
          {enquiry_form(prefill_product=cat['name'])}
        </div>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head">
      <span class="eyebrow">YOU MAY ALSO NEED</span>
      <h2>Related Racks</h2>
    </div>
    <div class="cat-grid">
      {"".join(f'''
      <div class="cat-card">
        <div class="icon">{r['icon']}</div>
        <h3>{r['name']}</h3>
        <p>{r['tagline']}</p>
        <a class="go" href="/{r['slug']}.html">View details →</a>
      </div>''' for r in related)}
    </div>
  </div>
</section>
"""
    return base_layout(
        title=cat["name"],
        description=f"{cat['tagline']} — {MATERIAL}. Custom heights: {', '.join(str(h)+'ft' for h in HEIGHT_OPTIONS_FT)}. PAN India delivery.",
        body_html=body,
        current_page=cat["slug"],
        og_image=f"/images/products/{cat['slug']}-1.jpg",
    )


# ---------------------------------------------------------------
# GALLERY PAGE
# ---------------------------------------------------------------
def build_gallery():
    filters = '<button class="filter-btn active" data-filter="all">All</button>' + "".join(
        f'<button class="filter-btn" data-filter="{c["slug"]}">{c["icon"]} {c["name"]}</button>'
        for c in CATEGORIES
    )
    figures = ""
    for c in CATEGORIES:
        for i in range(1, c["images"] + 1):
            figures += f"""
            <figure data-cat="{c['slug']}">
              <img src="/images/products/{c['slug']}-{i}.jpg" alt="{c['name']} photo {i}" data-lightbox loading="lazy">
              <figcaption>{c['name']}</figcaption>
            </figure>"""

    body = f"""
<section class="product-hero">
  <div class="container">
    <span class="eyebrow">📸 GALLERY</span>
    <h1>Full Rack Gallery — HD Photos</h1>
    <p style="color:var(--steel-light);max-width:60ch;">Browse every rack we manufacture. Filter by category, click any photo to zoom.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="gallery-filters">{filters}</div>
    <div class="gallery-grid">
      {figures}
    </div>
  </div>
</section>

<section class="cta-band">
  <div class="container">
    <h2>Don't See What You Need?</h2>
    <p>Tell us your requirement — we manufacture custom racks to your exact size &amp; layout.</p>
    <a href="/contact.html" class="btn btn-dark">Request a Custom Quote →</a>
  </div>
</section>
"""
    return base_layout(
        title="Rack Gallery — HD Photos",
        description="Browse HD photos of every rack we manufacture: heavy duty, display, kitchen, trolley, wooden and more.",
        body_html=body,
        current_page="gallery",
    )


# ---------------------------------------------------------------
# ABOUT PAGE
# ---------------------------------------------------------------
def build_about():
    body = f"""
<section class="product-hero">
  <div class="container">
    <span class="eyebrow">WHO WE ARE</span>
    <h1>India's Trusted MS Rack &amp; Storage Manufacturers</h1>
    <p style="color:var(--steel-light);max-width:60ch;">
      We are a Delhi-based manufacturer of every kind of rack — from heavy-duty industrial
      storage to supermarket displays, kitchen racks, and specialty retail fixtures like
      dumpbins, chips racks and alligator bins.
    </p>
  </div>
</section>

<section class="section">
  <div class="container two-col">
    <div>
      <h2>Whatever You Run, We Have The Right Rack</h2>
      <p>Whether you run a kirana store, a large-format hypermarket, a cloud kitchen or a
      warehouse — our team designs and manufactures racks to fit your exact workflow, in MS
      construction with anti-corrosive powder coating built to last.</p>
      <ul class="feature-list">
        <li>{COMPANY['years_experience']} years of manufacturing experience</li>
        <li>Full customisation in MS &amp; wood</li>
        <li>Anti-corrosive powder coating</li>
        <li>PAN India delivery &amp; installation</li>
        <li>Trusted by {COMPANY['clients_served']} retail &amp; industrial clients</li>
      </ul>
      <a href="/contact.html" class="btn btn-primary">Talk to Our Team →</a>
    </div>
    <div class="hero-image">
      <img src="/images/about-banner.jpg" alt="{COMPANY['name']}">
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head center">
      <span class="eyebrow">OUR PROMISE</span>
      <h2>Built for Every Space and Scale</h2>
    </div>
    <div class="why-grid">
      <div class="why-card"><span class="icon">🏗️</span><h3>Built for any scale</h3><p>From single kirana shelves to warehouse pallet racks.</p></div>
      <div class="why-card"><span class="icon">🔩</span><h3>Premium MS materials</h3><p>Mild steel with anti-corrosive powder coating.</p></div>
      <div class="why-card"><span class="icon">🛡️</span><h3>Custom-engineered</h3><p>Size, colour, load capacity and finish tailored to you.</p></div>
      <div class="why-card"><span class="icon">🚚</span><h3>PAN India delivery</h3><p>Delhi to Mumbai, Chennai, Hyderabad and beyond.</p></div>
    </div>
  </div>
</section>
"""
    return base_layout(
        title="About Us",
        description=f"About {COMPANY['name']} — MS rack manufacturers based in Delhi, delivering PAN India.",
        body_html=body,
        current_page="about",
    )


# ---------------------------------------------------------------
# CONTACT PAGE
# ---------------------------------------------------------------
def build_contact():
    body = f"""
<section class="product-hero">
  <div class="container">
    <span class="eyebrow">GET IN TOUCH</span>
    <h1>Talk to Our Rack Specialists</h1>
    <p style="color:var(--steel-light);max-width:60ch;">Pick the right rack for your store, warehouse or kitchen. We reply within 24 hours.</p>
  </div>
</section>

<section class="section">
  <div class="container contact-grid">
    <div>
      <h2>Contact Details</h2>
      <div class="contact-info-item"><span class="icon">📞</span><div><strong>Call / WhatsApp</strong><br><a href="tel:+{COMPANY['phone_raw']}">{COMPANY['phone_display']}</a></div></div>
      <div class="contact-info-item"><span class="icon">✉️</span><div><strong>Email</strong><br><a href="mailto:{COMPANY['email']}">{COMPANY['email']}</a></div></div>
      <div class="contact-info-item"><span class="icon">📍</span><div><strong>Location</strong><br>{COMPANY['address']}</div></div>
      <p class="form-note">We respond within 24 hours. Your details stay private and are only used to send you a quote.</p>
    </div>
    {enquiry_form()}
  </div>
</section>
"""
    return base_layout(
        title="Contact Us",
        description=f"Contact {COMPANY['name']} for a custom rack quote — call, WhatsApp or fill our enquiry form.",
        body_html=body,
        current_page="contact",
    )


def write(filename, html):
    path = os.path.join(OUT, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  wrote {path}")


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Building site...")
    write("index.html", build_home())
    write("gallery.html", build_gallery())
    write("about.html", build_about())
    write("contact.html", build_contact())
    for cat in CATEGORIES:
        write(f"{cat['slug']}.html", build_category_page(cat))
    total_pages = 4 + len(CATEGORIES)
    print(f"\nDone. {total_pages} HTML pages written to /{OUT}")


if __name__ == "__main__":
    main()
