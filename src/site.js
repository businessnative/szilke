/* Szilke Kerámiaműhely – viselkedés és mozgás. Külső függőség nincs.
   Elvek: transform, opacity és a vonalak megrajzolódása; minden belépő egyszer fut; a mutatót követő hatások csak
   egérrel élnek; a gombok hoverre csak színt váltanak, nem mozdulnak; csökkentett mozgásnál a mozgásréteg el sem indul. JavaScript nélkül az oldal teljes értékű. */
(function () {
  'use strict';
  var doc = document, root = doc.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || doc).querySelectorAll(sel)); }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }

  /* ---------- Fejléc: görgetéskor elválasztó vonal ---------- */
  var header = doc.getElementById('fejlec');
  function onScroll() { if (header) header.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---------- Mobil menü: teljes képernyős, fókuszcsapdával, Esc-re zár ---------- */
  var toggle = doc.querySelector('.nav-toggle'), nav = doc.getElementById('fomenu');
  var mq = window.matchMedia('(max-width: 1079px)');
  function setOpen(open) {
    root.classList.toggle('nav-open', open);
    toggle.setAttribute('aria-expanded', String(open));
    toggle.querySelector('.nav-toggle-label').textContent = open ? 'Bezárás' : 'Menü';
  }
  if (toggle && nav) {
    toggle.addEventListener('click', function () { setOpen(!root.classList.contains('nav-open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    doc.addEventListener('keydown', function (e) {
      if (!root.classList.contains('nav-open')) return;
      if (e.key === 'Escape') { setOpen(false); toggle.focus(); return; }
      if (e.key !== 'Tab') return;
      var f = [toggle].concat($$('a', nav)), first = f[0], last = f[f.length - 1];
      if (e.shiftKey && doc.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    });
    (mq.addEventListener ? mq.addEventListener.bind(mq, 'change') : mq.addListener.bind(mq))(function () {
      if (!mq.matches) setOpen(false);
    });
  }

  /* ---------- Jelentkezési űrlap: ellenőrzés magyar hibaüzenetekkel. Bemutatóoldal: semmit nem küld el. ---------- */
  var form = doc.getElementById('jelentkezes-urlap');
  if (form) {
    var emailRe = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
    var checks = [
      { el: form.elements.nev, err: 'e-nev', ok: function (el) { return el.value.trim().length > 1; } },
      { el: form.elements.email, err: 'e-email', ok: function (el) { return emailRe.test(el.value.trim()); } },
      { el: form.elements.adatkezeles, err: 'e-adat', ok: function (el) { return el.checked; } }
    ];
    var validate = function (c) {
      var good = c.ok(c.el);
      c.el.setAttribute('aria-invalid', String(!good));
      doc.getElementById(c.err).hidden = good;
      return good;
    };
    checks.forEach(function (c) {
      ['blur', 'change'].forEach(function (ev) {
        c.el.addEventListener(ev, function () { if (c.el.hasAttribute('aria-invalid')) validate(c); });
      });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var firstBad = null;
      checks.forEach(function (c) { if (!validate(c) && !firstBad) firstBad = c.el; });
      if (firstBad) { firstBad.focus(); return; }
      var done = doc.getElementById('urlap-kesz');
      form.hidden = true;
      done.hidden = false;
      done.focus();
    });
  }

  /* ---------- GYIK: lágy nyitás és zárás (a <details> natív működése megmarad) ---------- */
  $$('details.qa').forEach(function (d) {
    var sum = d.querySelector('summary'), body = d.querySelector('.qa-body'), anim = null, closing = false;
    if (!sum || !body || reduce || !body.animate) return;
    sum.addEventListener('click', function (e) {
      e.preventDefault();
      var opening = !d.open || closing, h;
      if (anim) anim.cancel();
      closing = !opening;
      if (opening) d.open = true;
      h = body.offsetHeight;
      body.style.overflow = 'hidden';
      anim = body.animate(
        opening ? [{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }]
                : [{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }],
        { duration: opening ? 620 : 420, easing: 'cubic-bezier(.16,1,.3,1)' });
      anim.onfinish = anim.oncancel = function () {
        body.style.overflow = '';
        if (!opening && anim && anim.playState === 'finished') { d.open = false; closing = false; }
        anim = null;
      };
    });
  });

  /* ---------- Kurzusok oldal: az aktuális kurzus jelölése az oldalsó tartalomjegyzékben ---------- */
  var idxLinks = $$('.offer-index a');
  if (idxLinks.length && 'IntersectionObserver' in window) {
    var byId = {};
    idxLinks.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        idxLinks.forEach(function (a) { a.classList.remove('is-active'); });
        if (byId[en.target.id]) byId[en.target.id].classList.add('is-active');
      });
    }, { rootMargin: '-35% 0px -55% 0px' });
    $$('.offer').forEach(function (s) { spy.observe(s); });
  }

  /* ---------- Így készül egy bögre: a szakaszok egymás után rajzolódnak meg, a pont a rajzolódó vonal végén jár ---------- */
  var stories = $$('[data-story]').map(function (el) {
    var segs = [];
    $$('[data-seg]', el).forEach(function (p) {
      var k = +p.getAttribute('data-seg');
      (segs[k] = segs[k] || []).push({ el: p, len: p.getTotalLength() });
    });
    return {
      el: el, segs: segs, steps: $$('.story-step', el), tip: el.querySelector('[data-tip]'),
      num: el.querySelector('[data-story-num]'), title: el.querySelector('[data-story-title]'), active: -1
    };
  });
  /* az 1. szakasz (a gyúrt agyaggombóc) már a kezdőállapotban teljes kép, a többi a haladással rajzolódik */
  function drawStory(s, p) {
    var n = s.segs.length, pos = 1 + p * (n - 1), cur = Math.min(n - 1, Math.floor(pos));
    s.el.style.setProperty('--p', p.toFixed(3));
    s.segs.forEach(function (group, k) {
      var t = clamp(pos - k, 0, 1);
      group.forEach(function (g) { g.el.style.strokeDashoffset = ((1 - t) * 1.02).toFixed(3) + 'px'; });
    });
    var g = s.segs[cur] && s.segs[cur][s.segs[cur].length - 1];
    if (g && s.tip && g.len) {
      var pt = g.el.getPointAtLength(g.len * clamp(pos - cur, 0, 1));
      s.tip.setAttribute('cx', pt.x.toFixed(1));
      s.tip.setAttribute('cy', pt.y.toFixed(1));
    }
  }
  function setStep(s, i) {
    if (i === s.active) return;
    s.active = i;
    s.steps.forEach(function (st, k) { st.classList.toggle('is-active', k === i); });
    if (s.num) s.num.textContent = ('0' + (i + 1)).slice(-2);
    if (s.title) s.title.textContent = s.steps[i].querySelector('.step-title').textContent;
  }

  if (reduce) {
    stories.forEach(function (s) { drawStory(s, 1); setStep(s, s.steps.length - 1); });
    var fitR = doc.querySelector('.fit');
    if (fitR) fitR.classList.add('is-bridged');
    return;                                      // innen lefelé minden mozgás
  }

  /* ---------- „Neked szól, ha…”: a záró mondatnál minden sorban megrajzolódik, mi lesz belőle a műhelyben ---------- */
  var fit = doc.querySelector('.fit'), fitClose = fit && fit.querySelector('.fit-close');
  if (fitClose && 'IntersectionObserver' in window) {
    var fitIo = new IntersectionObserver(function (entries) {
      if (!entries.some(function (en) { return en.isIntersecting; })) return;
      fitIo.disconnect();
      setTimeout(function () { fit.classList.add('is-bridged'); }, 300);
    }, { rootMargin: '0px 0px -22% 0px' });
    fitIo.observe(fitClose);
  } else if (fit) { fit.classList.add('is-bridged'); }

  /* ---------- Belépők: csak a hajtás alatti elemek, egyszer, testvérenként lépcsőzve ---------- */
  var REVEAL = [
    '.section>.wrap>h2', '.sec-head', '.fit h2', '.fit-art', '.fit-list>li', '.fit-close', '.courses>li', '.about-photo', '.label',
    '.statement', '.about .prose', '.more', '.group-photo', '.group-text', '.story-scene', '.story-step', '.pillar', '.quote figcaption', '.quote-photo',
    '.faq-home h2', '.qa', '.cta-box', '.offer', '.material', '.notice', '.studio-text', '.space>li', '.values-head',
    '.values>li', '.fee-group', '.fee-note', '.contact>*', '.faq-aside', '.cards>li', '.article-body>*', '.legal>*',
    '.footer-line', '.footer-in>*'
  ].join(',');
  if ('IntersectionObserver' in window) {
    var vh = window.innerHeight;
    var show = function (el, i) {
      io.unobserve(el);
      if (el.classList.contains('r-in')) return;
      el.style.setProperty('--d', Math.min(i, 6) * 110 + 'ms');
      el.classList.add('r-in', 'seen');           // .seen: érintős eszközön ekkor játszódnak le az apró mozgások
      setTimeout(function () { el.classList.remove('r', 'r-in'); el.style.removeProperty('--d'); }, 2400 + i * 110);
    };
    var io = new IntersectionObserver(function (entries) {
      entries.filter(function (en) { return en.isIntersecting; })
        .sort(function (a, b) { return a.boundingClientRect.top - b.boundingClientRect.top || a.boundingClientRect.left - b.boundingClientRect.left; })
        .forEach(function (en, i) { show(en.target, i); });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    $$(REVEAL).forEach(function (el) {
      if (el.getBoundingClientRect().top < vh * 0.92) { el.classList.add('seen'); return; }
      el.classList.add('r');
      io.observe(el);
    });
    doc.addEventListener('focusin', function (e) {
      var el = e.target.closest && e.target.closest('.r');
      while (el) { show(el, 0); el = el.parentElement && el.parentElement.closest('.r'); }
    });
  }

  /* ---------- Idézet: szavanként sötétedik be görgetésre ---------- */
  var quotes = $$('[data-words] p').map(function (p) {
    var words = p.textContent.split(/\s+/).filter(Boolean);
    p.textContent = '';
    words.forEach(function (w, i) {
      var s = doc.createElement('span');
      s.className = 'w'; s.textContent = w;
      p.appendChild(s);
      if (i < words.length - 1) p.appendChild(doc.createTextNode(' '));
    });
    p.classList.add('is-split');
    return { el: p, words: $$('.w', p), on: 0 };
  });

  /* ---------- Görgetésjelző: egy terrakotta vonal a lap tetején ---------- */
  var line = doc.createElement('div');
  line.className = 'scroll-line'; line.setAttribute('aria-hidden', 'true');
  doc.body.appendChild(line);

  /* ---------- Egyetlen görgetési ciklus (rAF) ---------- */
  var hero = doc.querySelector('.hero');
  var drawn = $$('[data-draw]');
  var ticking = false;
  function frame() {
    ticking = false;
    var y = window.scrollY, h = window.innerHeight;
    if (hero) hero.style.setProperty('--sy', clamp(y / (h * 0.9), 0, 1).toFixed(3));
    drawn.forEach(function (el) {
      var r = el.getBoundingClientRect();
      el.style.setProperty('--draw', clamp((h * 0.95 - r.top) / (h * 0.5), 0, 1).toFixed(3));
    });
    stories.forEach(function (s) {
      var n = s.steps.length, mid = h * 0.52, best = 0;
      var first = s.steps[0].getBoundingClientRect(), last = s.steps[n - 1].getBoundingClientRect();
      var start = first.top + first.height * 0.3, end = last.top + last.height * 0.35;
      drawStory(s, clamp((mid - start) / Math.max(1, end - start), 0, 1));
      s.steps.forEach(function (st, k) { if (st.getBoundingClientRect().top < mid) best = k; });
      setStep(s, best);
    });
    quotes.forEach(function (q) {
      var r = q.el.getBoundingClientRect();
      var on = Math.round(clamp((h * 0.9 - r.top) / (h * 0.45 + r.height * 0.5), 0, 1) * q.words.length);
      if (on === q.on) return;
      q.words.forEach(function (w, i) { w.classList.toggle('on', i < on); });
      q.on = on;
    });
    var max = root.scrollHeight - h;
    line.style.setProperty('--sp', (max > 40 ? clamp(y / max, 0, 1) : 0).toFixed(4));
  }
  function requestFrame() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll', requestFrame, { passive: true });
  window.addEventListener('resize', requestFrame);
  frame();

  if (!fine) return;                             // innen lefelé csak egérrel

  /* ---------- Nyitókép: a színmosások, a korong körei és a keret finoman követik a mutatót ---------- */
  if (hero) {
    var tx = 0, ty = 0, cx = 0, cy = 0, raf = 0;
    var loop = function () {
      cx += (tx - cx) * 0.05; cy += (ty - cy) * 0.05;
      hero.style.setProperty('--mx', cx.toFixed(3));
      hero.style.setProperty('--my', cy.toFixed(3));
      raf = (Math.abs(tx - cx) > 0.002 || Math.abs(ty - cy) > 0.002) ? requestAnimationFrame(loop) : 0;
    };
    hero.addEventListener('pointermove', function (e) {
      var r = hero.getBoundingClientRect();
      tx = (e.clientX - r.left) / r.width * 2 - 1;
      ty = (e.clientY - r.top) / r.height * 2 - 1;
      if (!raf) raf = requestAnimationFrame(loop);
    });
    hero.addEventListener('pointerleave', function () { tx = ty = 0; if (!raf) raf = requestAnimationFrame(loop); });
  }

})();
