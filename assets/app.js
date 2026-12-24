/* Shared card + modal component (Silver Fox Production ATL, Inc.)
   Every element with [data-card] opens in the same modal. Cards sharing
   data-group can be browsed with swipe, mouse drag, arrows and ← → keys. */
(() => {
  const doc = document, body = doc.body;

  /* ---------- opening cover (about 2.4s, once per visit, tap or any key skips) ---------- */
  const cover = doc.getElementById('cover'), root = doc.documentElement;
  if (cover && root.classList.contains('covering')) {
    let done = false;
    const lift = () => {
      if (done) return; done = true;
      try { sessionStorage.setItem('kaedeCover', '1'); } catch (_) {}
      cover.classList.add('out');
      setTimeout(() => root.classList.remove('covering'), 450);
      setTimeout(() => { cover.remove(); }, 1100);
    };
    const timer = setTimeout(lift, 2500);
    const skip = () => { clearTimeout(timer); lift(); };
    cover.addEventListener('click', skip);
    cover.addEventListener('touchstart', skip, { passive: true });
    addEventListener('keydown', skip, { once: true });
    addEventListener('wheel', skip, { once: true, passive: true });
  } else if (cover) cover.remove();
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- header / sp menu ---------- */
  const hd = doc.querySelector('.hd');
  /* header height -> --hh, only when it really changes (iOS fires resize while the address bar moves) */
  let lastHH = 0;
  const setHH = () => { const h = Math.round(hd.getBoundingClientRect().height); if (h && h !== lastHH) { lastHH = h; doc.documentElement.style.setProperty('--hh', h + 'px'); } };
  setHH();
  if ('ResizeObserver' in window) new ResizeObserver(setHH).observe(hd); else addEventListener('orientationchange', setHH);
  const mb = doc.querySelector('.menu-btn');
  mb && mb.addEventListener('click', () => {
    const open = body.classList.toggle('menu-open');
    mb.setAttribute('aria-expanded', open);
  });
  doc.querySelectorAll('.spnav a').forEach(a => a.addEventListener('click', () => {
    body.classList.remove('menu-open'); mb.setAttribute('aria-expanded', 'false');
  }));

  /* ---------- today's hours (祝日は判定しない旨を表示) ---------- */
  const t = doc.getElementById('today');
  if (t) {
    const d = new Date(new Date().toLocaleString('en-US', { timeZone: 'Asia/Tokyo' }));
    const w = d.getDay();
    const dental = { 0: null, 1: '9:30–19:00', 2: '10:00–20:30', 3: '10:00–20:30', 4: '9:30–19:00', 5: '9:30–19:00', 6: '9:30–19:00' }[w];
    const plastic = (w === 4 || w === 6) ? '9:30–19:00' : null;
    const wd = '日月火水木金土'[w];
    t.innerHTML = `<span class="dot${dental ? '' : ' off'}"></span><span>本日（${wd}）</span>` +
      `<span>歯科 <b>${dental || '休診'}</b></span><span>形成外科 <b>${plastic || '休診'}</b></span>` +
      `<span style="color:var(--ink-3)">※昼休み13:30–15:00・祝日休診</span>`;
  }

  const fb = doc.querySelector('.faq-btn');
  fb && fb.addEventListener('click', () => {
    if (!fb.dataset.label) fb.dataset.label = fb.textContent;
    const more = doc.querySelector('.faq-more'); const show = more.hidden;
    more.hidden = !show; fb.setAttribute('aria-expanded', show);
    fb.textContent = show ? '閉じる' : fb.dataset.label;
  });

  const sl = [...doc.querySelectorAll('.kv-slides img')], dots = [...doc.querySelectorAll('.kv-dots i')];
  if (sl.length > 1 && !reduce) {
    let k = 0;
    setInterval(() => {
      sl[k].classList.remove('on'); dots[k]?.classList.remove('on');
      k = (k + 1) % sl.length; sl[k].loading = 'eager';
      sl[k].classList.add('on'); dots[k]?.classList.add('on');
    }, 6000);
  }

  /* ---------- reveal ---------- */
  const rv = doc.querySelectorAll('.rv');
  const small = matchMedia('(max-width:640px)').matches;
  if ('IntersectionObserver' in window && !reduce && !small) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('on'));

  /* ---------- modal: slide carousel ----------
     The open card and its neighbours sit side by side on a track.
     Finger / mouse drag moves the track 1:1, release snaps to the next or
     previous card, pulling the card down closes it. Every [data-card] uses it. */
  const modal = doc.getElementById('modal');
  const stage = modal.querySelector('.stage');
  const track = modal.querySelector('.track');
  const prevB = modal.querySelector('.m-prev'), nextB = modal.querySelector('.m-next');
  const count = modal.querySelector('.m-count');
  const ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  const GAP = 24;
  let list = [], idx = 0, opener = null, scrollY = 0, open = false, busy = false;

  const cards = [...doc.querySelectorAll('[data-card]')];
  cards.forEach(c => {
    c.setAttribute('role', 'button'); c.tabIndex = 0;
    c.setAttribute('aria-haspopup', 'dialog');
    c.querySelectorAll('img').forEach(i => i.draggable = false);
    c.addEventListener('click', () => openAt(c));
    c.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openAt(c); } });
  });

  const wrapI = i => (i + list.length) % list.length;

  function panelHTML(c) {
    const det = c.querySelector('.detail');
    const img = c.dataset.img;
    const head = img
      ? `<div class="m-media"><img src="${img}" alt="${c.dataset.alt || ''}" draggable="false"><button class="m-close" type="button" aria-label="閉じる">${ICON_X}</button></div>`
      : `<div class="m-head"><button class="m-close" type="button" aria-label="閉じる">${ICON_X}</button><div class="en">${c.dataset.en || ''}</div><h3>${c.dataset.title || ''}</h3></div>`;
    let inner = det ? det.innerHTML : '';
    if (!img && det) {
      /* the header already shows the title: drop the repeated heading in the text */
      const t = doc.createElement('div'); t.innerHTML = inner;
      const h = t.firstElementChild; if (h && h.tagName === 'H3') { h.remove(); const en = t.firstElementChild; if (en && en.classList.contains('en')) en.remove(); }
      inner = t.innerHTML;
    }
    return head + `<div class="m-body">${inner}</div>`;
  }

  function makePanel(c, role) {
    const g = c.closest('[data-size]') || c.parentElement;
    const p = doc.createElement('div');
    p.className = 'sheet ' + role + (c.classList.contains('rose') ? ' rose' : '') + (g.dataset.layout === 'side' ? ' side' : '');
    if (role === 'cur') { p.setAttribute('role', 'dialog'); p.setAttribute('aria-modal', 'true'); p.setAttribute('aria-label', c.dataset.title || '詳細'); }
    else { p.setAttribute('aria-hidden', 'true'); p.inert = true; }
    p.innerHTML = panelHTML(c);
    p.querySelectorAll('img').forEach(i => i.draggable = false);
    p.querySelector('.m-close').addEventListener('click', close);
    p.querySelectorAll('[data-jump]').forEach(a => a.addEventListener('click', ev => {
      ev.preventDefault(); const t = doc.getElementById('c-' + a.dataset.jump); if (t) { close(); setTimeout(() => openAt(t), 320); }
    }));
    return p;
  }

  function sizeFor(c) {
    const g = c.closest('[data-size]') || c.parentElement;
    modal.style.setProperty('--mw', g.dataset.mw || '720px');
    modal.style.setProperty('--mh', g.dataset.mh || 'min(640px,100%)');
    modal.style.setProperty('--ma', g.dataset.ma || '16/9');
  }

  function step() {
    const cur = track.querySelector('.cur'), nx = track.querySelector('.next');
    if (cur && nx) return nx.offsetLeft - cur.offsetLeft;
    return (cur ? cur.offsetWidth : 0) + GAP;
  }
  function setX(x, anim) {
    track.style.transition = anim ? 'transform .38s cubic-bezier(.2,.7,.2,1)' : 'none';
    track.style.transform = `translate3d(${x}px,0,0)`;
  }
  function render() {
    const c = list[idx];
    sizeFor(c);
    track.innerHTML = '';
    if (list.length > 1) track.appendChild(makePanel(list[wrapI(idx - 1)], 'prev'));
    track.appendChild(makePanel(c, 'cur'));
    if (list.length > 1) track.appendChild(makePanel(list[wrapI(idx + 1)], 'next'));
    setX(list.length > 1 ? -step() : 0, false);
    const many = list.length > 1;
    prevB.hidden = nextB.hidden = !many;
    count.textContent = many ? `${idx + 1} / ${list.length}` : '';
  }

  function openAt(c) {
    if (open) return;
    const grp = c.dataset.group;
    list = grp ? cards.filter(x => x.dataset.group === grp) : [c];
    idx = list.indexOf(c); opener = c;
    scrollY = window.scrollY;
    body.style.top = `-${scrollY}px`; body.classList.add('lock');
    modal.classList.add('show'); modal.setAttribute('aria-hidden', 'false');
    render(); open = true;
    requestAnimationFrame(() => { render(); requestAnimationFrame(() => modal.classList.add('in')); });
    setTimeout(() => track.querySelector('.cur .m-close')?.focus({ preventScroll: true }), 80);
  }

  function close() {
    if (!open) return; open = false;
    modal.classList.remove('in');
    setTimeout(() => {
      modal.classList.remove('show'); modal.setAttribute('aria-hidden', 'true');
      track.innerHTML = '';
      body.classList.remove('lock'); body.style.top = '';
      window.scrollTo({ top: scrollY, behavior: 'instant' });
      opener && opener.focus({ preventScroll: true });
    }, reduce ? 0 : 300);
  }

  function go(dir) {
    if (list.length < 2 || busy) return;
    busy = true;
    track.classList.add('moving');
    setX(-step() - dir * step(), !reduce);
    setTimeout(() => {
      idx = wrapI(idx + dir); render();
      track.classList.remove('moving'); busy = false;
      track.querySelector('.cur .m-close')?.focus({ preventScroll: true });
    }, reduce ? 0 : 380);
  }
  prevB.addEventListener('click', () => go(-1));
  nextB.addEventListener('click', () => go(1));
  modal.querySelector('.scrim').addEventListener('click', close);
  stage.addEventListener('click', e => {
    if (dragMoved) return;
    if (!e.target.closest('.sheet.cur')) {
      const s = e.target.closest('.sheet');
      if (s && s.classList.contains('next')) return go(1);
      if (s && s.classList.contains('prev')) return go(-1);
      close();
    }
  });

  doc.addEventListener('keydown', e => {
    if (!open) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); go(-1); }
    else if (e.key === 'Tab') {
      const f = [...modal.querySelectorAll('.sheet.cur a[href], .sheet.cur button, .m-nav:not([hidden])')].filter(x => x.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && doc.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* ---------- drag: touch, pen and mouse ---------- */
  let down = false, pid = null, sx = 0, sy = 0, dx = 0, dy = 0, axis = null, t0 = 0, startScroll = 0, dragMoved = false, base = 0;
  const curSheet = () => track.querySelector('.sheet.cur');

  stage.addEventListener('pointerdown', e => {
    if (!open || busy || (e.pointerType === 'mouse' && e.button !== 0)) return;
    if (e.target.closest('a,button,input,select,textarea,summary,label')) return;
    down = true; pid = e.pointerId; axis = null; dragMoved = false;
    sx = e.clientX; sy = e.clientY; dx = dy = 0; t0 = performance.now();
    const b = curSheet()?.querySelector('.m-body'); startScroll = b ? b.scrollTop : 0;
    base = list.length > 1 ? -step() : 0;
  });
  addEventListener('pointermove', e => {
    if (!down || e.pointerId !== pid) return;
    dx = e.clientX - sx; dy = e.clientY - sy;
    if (!axis) {
      if (Math.hypot(dx, dy) < 10) return;
      axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      const inBody = e.target.closest && e.target.closest('.m-body');
      if (axis === 'x' && list.length < 2) { down = false; axis = null; return; }
      /* scrolling up, or down while the card text is scrolled: leave it to the page */
      if (axis === 'y' && (dy < 0 || (inBody && startScroll > 0))) { down = false; axis = null; return; }
      if (axis === 'y' && e.pointerType === 'mouse' && inBody && curSheet().querySelector('.m-body').scrollHeight > curSheet().querySelector('.m-body').clientHeight && startScroll > 0) { down = false; axis = null; return; }
      dragMoved = true;
      modal.classList.add('dragging');
      try { stage.setPointerCapture(pid); } catch (_) {}
      window.getSelection()?.removeAllRanges();
    }
    e.preventDefault();
    if (axis === 'x') setX(base + dx, false);
    else {
      const y = Math.max(0, dy);
      const s = curSheet(); s.style.transition = 'none';
      s.style.transform = `translateY(${y}px) scale(${1 - Math.min(.06, y / 2000)})`;
      modal.querySelector('.scrim').style.opacity = String(1 - Math.min(.7, y / 500));
    }
  }, { passive: false });
  const end = e => {
    if (!down || (e && e.pointerId !== pid)) return;
    down = false; modal.classList.remove('dragging');
    const dt = Math.max(1, performance.now() - t0), w = step();
    const s = curSheet();
    if (axis === 'x') {
      const fast = Math.abs(dx) / dt > .45 && Math.abs(dx) > 30;
      if (Math.abs(dx) > w * .18 || fast) {
        const dir = dx < 0 ? 1 : -1; busy = true;
        setX(base - dir * w, !reduce);
        setTimeout(() => { idx = wrapI(idx + dir); render(); busy = false; track.querySelector('.cur .m-close')?.focus({ preventScroll: true }); }, reduce ? 0 : 380);
      } else setX(base, true);
    } else if (axis === 'y' && s) {
      const fast = dy / dt > .5 && dy > 40;
      modal.querySelector('.scrim').style.opacity = '';
      if (dy > 110 || fast) {
        s.style.transition = 'transform .3s ease, opacity .3s ease';
        s.style.transform = `translateY(${window.innerHeight * .6}px)`; s.style.opacity = '0';
        close();
      } else { s.style.transition = 'transform .3s cubic-bezier(.2,.7,.2,1)'; s.style.transform = ''; }
    }
    axis = null;
    setTimeout(() => { dragMoved = false; }, 0);
  };
  addEventListener('pointerup', end); addEventListener('pointercancel', end);
  stage.addEventListener('dragstart', e => e.preventDefault());
  /* mouse: no text selection while a drag decides its direction */
  stage.addEventListener('selectstart', e => { if (down && !e.target.closest('input,textarea')) e.preventDefault(); });

  /* touch: own horizontal swipes and the pull-down; keep normal scrolling inside the card */
  let tsx = 0, tsy = 0, tScroll = 0;
  stage.addEventListener('touchstart', e => {
    const p = e.touches[0]; tsx = p.clientX; tsy = p.clientY;
    const b = curSheet()?.querySelector('.m-body'); tScroll = b ? b.scrollTop : 0;
  }, { passive: true });
  stage.addEventListener('touchmove', e => {
    if (e.touches.length > 1) return;
    const p = e.touches[0], ddx = p.clientX - tsx, ddy = p.clientY - tsy;
    if (down && axis === 'x') { e.preventDefault(); return; }
    if (down && axis === 'y') { e.preventDefault(); return; }
    /* decide only after a clear movement, so a normal scroll inside the card is never blocked */
    if (Math.abs(ddx) < 10 && Math.abs(ddy) < 10) return;
    if (list.length > 1 && Math.abs(ddx) > Math.abs(ddy) * 1.3) { e.preventDefault(); return; }
    /* pull down while the text is at its top = close gesture */
    if (ddy > 0 && tScroll <= 0 && Math.abs(ddy) > Math.abs(ddx) * 1.3) e.preventDefault();
  }, { passive: false });

  let lastW = innerWidth;
  addEventListener('resize', () => { if (innerWidth === lastW) return; lastW = innerWidth; if (open && !busy) setX(list.length > 1 ? -step() : 0, false); });

  /* open a card from the URL (#c-doctor-abe) */
  const fromHash = () => {
    const el = location.hash && doc.getElementById(location.hash.slice(1).replace(/^(?!c-)/, 'c-'));
    if (el && el.matches('[data-card]')) setTimeout(() => openAt(el), 50);
  };
  fromHash();
})();
