/* AART Valley – shared behaviour */
(() => {
  // ---- Set your form service endpoint here (e.g. Formspree: https://formspree.io/f/xxxx). Posts to send-mail.php, which emails info@aartgroup.in ----
  const FORM_ENDPOINT = 'send-mail.php';
  const CONTACT_EMAIL = 'info@aartgroup.in';

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  // ---- Header ----
  const header = $('.site-header');
  const onScroll = () => header && header.classList.toggle('scrolled', window.scrollY > 40);
  onScroll(); window.addEventListener('scroll', onScroll, { passive: true });

  // ---- Mobile menu ----
  const toggle = $('.nav-toggle'), menu = $('#menu');
  const setMenu = (open) => {
    if (!menu || !toggle) return;
    menu.classList.toggle('open', open);
    toggle.setAttribute('aria-expanded', open);
    toggle.innerHTML = open ? "<svg class=\"i \" viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M6 6l12 12M18 6L6 18\"/></svg>" : "<svg class=\"i \" viewBox=\"0 0 24 24\" aria-hidden=\"true\" focusable=\"false\"><path d=\"M4 7h16M4 12h16M4 17h16\"/></svg>";
  };
  if (toggle) toggle.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
  if (menu) $$('a', menu).forEach(a => a.addEventListener('click', () => setMenu(false)));

  // ---- Scroll-spy (home only) ----
  const spyLinks = $$('a[data-nav]');
  if (spyLinks.length) {
    const ids = [...new Set(spyLinks.map(a => a.dataset.nav))];
    const spy = new IntersectionObserver((entries) => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        const id = e.target.id === 'top-hero' ? 'top' : e.target.id;
        spyLinks.forEach(l => l.classList.toggle('active', l.dataset.nav === id));
      });
    }, { rootMargin: '-45% 0px -50% 0px' });
    ids.forEach(id => { const el = id === 'top' ? $('#top-hero') : document.getElementById(id); if (el) spy.observe(el); });
  }

  // ---- Reveal on scroll ----
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  $$('.reveal').forEach(el => io.observe(el));

  // ---- Image skeleton ----
  $$('img').forEach(img => { const done = () => img.classList.add('loaded'); img.complete ? done() : img.addEventListener('load', done); });

  // ---- Hero slider ----
  const slides = $$('.slide');
  if (slides.length > 1) {
    const dots = $$('.dots button');
    let i = 0, timer;
    const show = (n) => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => s.classList.toggle('on', k === i));
      dots.forEach((d, k) => d.setAttribute('aria-selected', k === i));
    };
    const play = () => { clearInterval(timer); timer = setInterval(() => show(i + 1), 6000); };
    dots.forEach((d, k) => d.addEventListener('click', () => { show(k); play(); }));
    show(0); play();
    const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce) clearInterval(timer);
  }

  // ---- Counter ----
  const counters = $$('[data-count]');
  const countIO = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target, end = parseFloat(el.dataset.count), suffix = el.dataset.suffix || '';
      const t0 = performance.now(), dur = 1600;
      const step = (t) => {
        const p = Math.min((t - t0) / dur, 1), eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(end * eased).toLocaleString('en-IN') + suffix;
        if (p < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
      countIO.unobserve(el);
    });
  }, { threshold: 0.6 });
  counters.forEach(c => countIO.observe(c));

  // ---- Gallery filter ----
  const filters = $$('.filter');
  const figs = $$('#galleryGrid figure');
  { const init = filters.find(b => b.getAttribute('aria-pressed') === 'true'); if (init) figs.forEach(fig => fig.classList.toggle('hidden', fig.dataset.cat !== init.dataset.filter)); }
  filters.forEach(btn => btn.addEventListener('click', () => {
    const was = btn.getAttribute('aria-pressed') === 'true';
    const f = was ? 'all' : btn.dataset.filter;
    filters.forEach(b => b.setAttribute('aria-pressed', String(!was && b === btn)));
    figs.forEach(fig => fig.classList.toggle('hidden', f !== 'all' && fig.dataset.cat !== f));
  }));

  // ---- Lightbox (gallery + amenity/plot pages) ----
  const lb = $('#lightbox');
  if (lb) {
    const lbImg = $('img', lb), lbCap = $('#lbCap'), lbZoom = $('#lbZoom');
    let list = [], idx = 0;
    const visible = (group) => group.filter(f => !f.classList.contains('hidden'));
    const render = () => {
      const fig = list[idx]; if (!fig) return;
      const img = $('img', fig);
      lbImg.src = img.currentSrc || img.src; lbImg.alt = img.alt;
      lbCap.textContent = fig.dataset.label || '';
      lb.classList.remove('zoomed');
    };
    const openAt = (group, fig) => { list = visible(group); idx = Math.max(0, list.indexOf(fig)); render(); lb.classList.add('open'); $('#lbClose').focus(); };
    const close = () => { lb.classList.remove('open', 'zoomed'); };
    const move = (d) => { idx = (idx + d + list.length) % list.length; render(); };
    $$('[data-lb]').forEach(fig => {
      const group = $$('[data-lb]', fig.parentElement);
      fig.setAttribute('tabindex', '0');
      fig.addEventListener('click', () => openAt(group, fig));
      fig.addEventListener('keydown', e => { if (e.key === 'Enter') openAt(group, fig); });
    });
    $('#lbClose').addEventListener('click', close);
    $('#lbPrev').addEventListener('click', () => move(-1));
    $('#lbNext').addEventListener('click', () => move(1));
    lbZoom.addEventListener('click', () => lb.classList.toggle('zoomed'));
    lb.addEventListener('click', e => { if (e.target === lb) close(); });
    document.addEventListener('keydown', e => {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowLeft') move(-1);
      if (e.key === 'ArrowRight') move(1);
    });
  }

  // ---- Video modal ----
  const vm = $('#videoModal');
  if (vm) {
    const vid = $('video', vm);
    const openV = () => { vm.classList.add('open'); vid.play().catch(() => {}); };
    const closeV = () => { vid.pause(); vid.currentTime = 0; vm.classList.remove('open'); };
    $$('[data-open-video]').forEach(b => b.addEventListener('click', openV));
    $('[data-close-video]', vm).addEventListener('click', closeV);
    vm.addEventListener('click', e => { if (e.target === vm) closeV(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') closeV(); });
  }

  // ---- Generic modal (Talk to us) ----
  $$('[data-modal]').forEach(btn => {
    const m = document.getElementById(btn.dataset.modal);
    if (!m) return;
    const open = () => { m.classList.add('open'); const f = $('input', m); f && f.focus(); };
    const close = () => m.classList.remove('open');
    btn.addEventListener('click', open);
    $('[data-close]', m).addEventListener('click', close);
    m.addEventListener('click', e => { if (e.target === m) close(); });
    document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  });

  // ---- Forms ----
  const rules = {
    name: v => v.trim().length >= 2 || 'Please enter your name.',
    phone: v => /^(\+[0-9]{10,15}|[0-9]{10})$/.test(v.trim()) || 'Enter a valid 10-digit mobile number.',
    email: v => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) || 'Enter a valid email address.',
    message: v => v.length <= 1000 || 'Keep your message under 1000 characters.'
  };
  $$('form[data-form]').forEach(form => {
    const status = $('.form-status', form);
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      status.textContent = ''; status.className = 'form-status';
      if (form.elements.website && form.elements.website.value) return; // honeypot
      let ok = true;
      for (const [name, rule] of Object.entries(rules)) {
        const input = form.elements[name]; if (!input) continue;
        const wrap = input.closest('.field');
        const res = rule(input.value);
        wrap.classList.toggle('invalid', res !== true);
        $('.err', wrap).textContent = res === true ? '' : res;
        if (res !== true) ok = false;
      }
      const cw = $('.check', form), ce = $('.consent-err', form);
      const consent = form.elements.consent.checked;
      ce.textContent = consent ? '' : 'Please accept the privacy notice to continue.';
      if (!consent) ok = false;
      if (!ok) { status.textContent = 'Please fix the highlighted fields.'; status.classList.add('bad'); return; }

      const d = new FormData(form); d.set('page', location.pathname.split('/').pop() || 'index.html');
      const btn = $('button[type="submit"]', form), label = btn.textContent;
      if (FORM_ENDPOINT) {
        btn.disabled = true; btn.textContent = 'Sending…';
        const res = await window.aartSubmit(FORM_ENDPOINT, d);
        if (res.ok) { form.reset(); status.textContent = 'Thank you. Your enquiry has been sent.'; status.classList.add('ok'); }
        else { status.textContent = res.message; status.classList.add('bad'); }
        window.aartNotify(res.ok, res.ok ? 'Thank you, ' + (d.get('name') || '').split(' ')[0] + '!' : 'Enquiry not sent', res.message, res.detail, d.get('name'));
        btn.disabled = false; btn.textContent = label;
      } else {
        const body = [`Name: ${d.get('name')}`, `Phone: ${d.get('phone')}`, `Email: ${d.get('email')}`, `Topic: ${d.get('topic') || ''}`, `Page: ${location.pathname}`, '', d.get('message') || ''].join('\n');
        const subject = `AART Valley enquiry: ${d.get('topic') || form.dataset.topic || 'General'}`;
        window.location.href = `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        status.textContent = 'Your email app should open with the enquiry. If it does not, write to info@aartgroup.in.'; status.classList.add('ok');
      }
    });
  });

  const y = document.getElementById('year'); if (y) y.textContent = new Date().getFullYear();
})();

/* ---- Carousel (4 cards per view on desktop; no jQuery) ---- */
(() => {
  document.querySelectorAll('[data-carousel]').forEach(car => {
    const track = car.querySelector('.car-track');
    const cards = [...track.children];
    const dots = car.querySelector('[data-dots]');
    let idx = 0, per = 4;
    const perView = () => (innerWidth <= 560 ? 1 : innerWidth <= 1024 ? 2 : 4);
    const maxIdx = () => Math.max(0, cards.length - per);
    const cardW = () => cards[0].getBoundingClientRect().width + 20;
    const draw = () => {
      track.style.transform = `translateX(${-idx * cardW()}px)`;
      [...dots.children].forEach((d, k) => d.setAttribute('aria-selected', k === idx));
    };
    const build = () => {
      per = perView(); idx = Math.min(idx, maxIdx());
      cards.forEach(c => c.style.flex = `0 0 calc((100% - ${(per - 1) * 20}px) / ${per})`);
      dots.innerHTML = '';
      for (let k = 0; k <= maxIdx(); k++) {
        const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', 'Go to slide ' + (k + 1));
        b.addEventListener('click', () => { idx = k; draw(); });
        dots.appendChild(b);
      }
      car.querySelector('[data-prev]').disabled = idx === 0;
      car.querySelector('[data-next]').disabled = idx >= maxIdx();
      draw();
    };
    car.querySelector('[data-prev]').addEventListener('click', () => { idx = Math.max(0, idx - 1); build(); });
    car.querySelector('[data-next]').addEventListener('click', () => { idx = Math.min(maxIdx(), idx + 1); build(); });
    let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(build, 150); });
    build();
  });
})();

