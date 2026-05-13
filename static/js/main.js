// Pipeline filter
function filterPipeline(area, btn) {
  document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  document.querySelectorAll('.pipe-row').forEach(row => {
    if (area === 'all' || row.dataset.area === area) {
      row.style.display = '';
    } else {
      row.style.display = 'none';
    }
  });
}

// Mobile menu toggle
function toggleMenu() {
  const links = document.querySelector('.nav-links');
  if (links.style.display === 'flex') {
    links.style.display = 'none';
  } else {
    links.style.cssText = 'display:flex;flex-direction:column;position:absolute;top:68px;left:0;right:0;background:white;padding:1.5rem 2rem;gap:1rem;border-bottom:1px solid rgba(0,0,0,0.08);z-index:99;';
  }
}

// Contact form
function handleForm(e) {
  e.preventDefault();
  const success = document.getElementById('form-success');
  success.style.display = 'block';
  e.target.querySelectorAll('input, textarea, select').forEach(el => el.value = '');
  setTimeout(() => { success.style.display = 'none'; }, 5000);
}

// Navbar scroll shadow
window.addEventListener('scroll', () => {
  const nav = document.querySelector('.nav');
  nav.style.boxShadow = window.scrollY > 10 ? '0 2px 20px rgba(0,0,0,0.08)' : 'none';
});

// Smooth scroll for nav links
document.querySelectorAll('.nav-links a, .btn-nav').forEach(link => {
  link.addEventListener('click', () => {
    if (window.innerWidth <= 900) {
      document.querySelector('.nav-links').style.display = 'none';
    }
  });
});

// Animate pipeline bars on scroll
const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.querySelectorAll('.drug-bar').forEach(bar => {
        const w = bar.style.width;
        bar.style.width = '0';
        setTimeout(() => { bar.style.width = w; }, 100);
      });
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.2 });

const pipelineSection = document.querySelector('.pipeline-table');
if (pipelineSection) observer.observe(pipelineSection);
