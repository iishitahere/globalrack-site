// ============================================================
// main.js — shared behaviour for every page
// ============================================================

// ---- Mobile nav toggle ----
document.addEventListener('DOMContentLoaded', () => {
  const toggle = document.querySelector('.nav-toggle');
  const links = document.querySelector('.nav-links');
  if (toggle && links) {
    toggle.addEventListener('click', () => links.classList.toggle('open'));
  }

  // mobile dropdown tap-to-open (Products menu)
  document.querySelectorAll('.has-dropdown > a').forEach((a) => {
    a.addEventListener('click', (e) => {
      if (window.innerWidth <= 900) {
        e.preventDefault();
        a.parentElement.classList.toggle('open');
      }
    });
  });

  // ---- Lightbox for any image with data-lightbox ----
  const lightbox = document.getElementById('lightbox');
  if (lightbox) {
    const lbImg = lightbox.querySelector('img');
    document.querySelectorAll('[data-lightbox]').forEach((img) => {
      img.addEventListener('click', () => {
        lbImg.src = img.getAttribute('src');
        lbImg.alt = img.getAttribute('alt') || '';
        lightbox.classList.add('open');
      });
    });
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox || e.target.classList.contains('lightbox-close')) {
        lightbox.classList.remove('open');
      }
    });
  }

  // ---- Gallery category filter (gallery.html) ----
  const filterBtns = document.querySelectorAll('.filter-btn');
  if (filterBtns.length) {
    filterBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        filterBtns.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        const cat = btn.getAttribute('data-filter');
        document.querySelectorAll('.gallery-grid figure').forEach((fig) => {
          fig.style.display = (cat === 'all' || fig.getAttribute('data-cat') === cat)
            ? '' : 'none';
        });
      });
    });
  }

  // ---- Contact form submission ----
  const form = document.getElementById('enquiryForm');
  if (form) {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const statusEl = document.getElementById('formStatus');
      const btn = form.querySelector('button[type="submit"]');
      const originalLabel = btn.textContent;

      const payload = {
        name: form.name.value.trim(),
        phone: form.phone.value.trim(),
        email: form.email.value.trim(),
        city: form.city.value.trim(),
        product: form.product ? form.product.value : '',
        message: form.message.value.trim(),
        page: window.location.pathname,
      };

      if (!payload.name || !payload.phone) {
        statusEl.textContent = 'Please enter at least your name and mobile number.';
        statusEl.className = 'error';
        return;
      }

      btn.disabled = true;
      btn.textContent = 'Sending...';
      statusEl.textContent = '';
      statusEl.className = '';

      try {
        const res = await fetch('/api/contact', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload),
        });
        const data = await res.json();
        if (res.ok && data.success) {
          statusEl.textContent = "Thank you! We've received your enquiry and will contact you within 24 hours.";
          statusEl.className = 'success';
          form.reset();
        } else {
          throw new Error(data.error || 'Something went wrong');
        }
      } catch (err) {
        statusEl.textContent = 'Could not send your enquiry right now. Please call/WhatsApp us directly — number is at the top of the page.';
        statusEl.className = 'error';
      } finally {
        btn.disabled = false;
        btn.textContent = originalLabel;
      }
    });
  }
});
