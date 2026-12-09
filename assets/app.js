/* Shared card + modal component (Silver Fox Production ATL, Inc.)
   Every element with [data-card] opens in the same modal. Cards sharing
   data-group can be browsed with swipe, mouse drag, arrows and ← → keys. */
(() => {
  const doc = document, body = doc.body;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- header / sp menu ---------- */
  const hd = doc.querySelector('.hd');
  const setHH = () => doc.documentElement.style.setProperty('--hh', hd.offsetHeight + 'px');
  setHH(); addEventListener('resize', setHH);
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
  if ('IntersectionObserver' in window && !reduce) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rv.forEach(el => io.observe(el));
  } else rv.forEach(el => el.classList.add('on'));

  /* ---------- modal ---------- */
  const modal = doc.getElementById('modal');
  const sheet = modal.querySelector('.sheet');
  const prevB = modal.querySelector('.m-prev'), nextB = modal.querySelector('.m-next');
  const count = modal.querySelector('.m-count');
  const ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  let list = [], idx = 0, opener = null, scrollY = 0, open = false;

  const cards = [...doc.querySelectorAll('[data-card]')];
  cards.forEach(c => {
    c.setAttribute('role', 'button'); c.tabIndex = 0;
    c.setAttribute('aria-haspopup', 'dialog');
    c.querySelectorAll('img').forEach(i => i.draggable = false);
    c.addEventListener('click', e => { if (c._moved) return; openAt(c); });
    c.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); openAt(c); } });
  });

  function render() {
    const c = list[idx];
    const g = c.closest('[data-size]') || c.parentElement;
    sheet.style.setProperty('--mw', g.dataset.mw || '720px');
    sheet.style.setProperty('--mh', g.dataset.mh || 'min(640px,100%)');
    sheet.style.setProperty('--ma', g.dataset.ma || '16/9');
    modal.style.setProperty('--mw', g.dataset.mw || '720px');
    sheet.classList.toggle('rose', c.classList.contains('rose'));
    sheet.classList.toggle('side', g.dataset.layout === 'side');
    const det = c.querySelector('.detail');
    const img = c.dataset.img;
    let head = '';
    if (img) head = `<div class="m-media"><img src="${img}" alt="${c.dataset.alt || ''}" draggable="false"><button class="m-close" type="button" aria-label="閉じる">${ICON_X}</button></div>`;
    else head = `<div class="m-head"><button class="m-close" type="button" aria-label="閉じる">${ICON_X}</button><div class="en" style="font-size:11px;letter-spacing:.16em;color:var(--gold-d)">${c.dataset.en || ''}</div><h3 style="font-size:20px">${c.dataset.title || ''}</h3></div>`;
    const hint = list.length > 1 ? `<p class="m-hint">左右にスワイプ（ドラッグ）で次のカードへ／下にスワイプで閉じる</p>` : '';
    sheet.innerHTML = head + `<div class="m-body" tabindex="-1">${det ? det.innerHTML : ''}${hint}</div>`;
    sheet.querySelector('.m-close').addEventListener('click', close);
    sheet.querySelectorAll('[data-jump]').forEach(a => a.addEventListener('click', ev => {
      ev.preventDefault(); const tgt = doc.getElementById('c-' + a.dataset.jump);
      if (!tgt) return; const grp = tgt.dataset.group; list = cards.filter(x => x.dataset.group === grp); idx = list.indexOf(tgt); render();
    }));
    sheet.querySelectorAll('img').forEach(i => i.draggable = false);
    sheet.setAttribute('aria-label', c.dataset.title || c.querySelector('.ttl')?.textContent || '詳細');
    const many = list.length > 1;
    prevB.hidden = nextB.hidden = !many;
    count.textContent = many ? `${idx + 1} / ${list.length}` : '';
  }

  function openAt(c) {
    const grp = c.dataset.group;
    list = grp ? cards.filter(x => x.dataset.group === grp) : [c];
    idx = list.indexOf(c); opener = c;
    scrollY = window.scrollY;
    body.style.top = `-${scrollY}px`; body.classList.add('lock');
    modal.classList.add('show'); modal.setAttribute('aria-hidden', 'false');
    render(); open = true;
    requestAnimationFrame(() => requestAnimationFrame(() => modal.classList.add('in')));
    setTimeout(() => sheet.querySelector('.m-close')?.focus({ preventScroll: true }), 60);
  }

  function close() {
    if (!open) return; open = false;
    modal.classList.remove('in');
    sheet.style.transform = '';
    setTimeout(() => {
      modal.classList.remove('show'); modal.setAttribute('aria-hidden', 'true');
      body.classList.remove('lock'); body.style.top = '';
      window.scrollTo({ top: scrollY, behavior: 'instant' });
      opener && opener.focus({ preventScroll: true });
    }, reduce ? 0 : 280);
  }

  function go(dir) {
    if (list.length < 2) return;
    const out = dir > 0 ? -1 : 1;
    const swap = () => {
      idx = (idx + dir + list.length) % list.length; render();
      sheet.style.transition = 'none';
      sheet.style.transform = `translateX(${-out * 40}px)`; sheet.style.opacity = '0';
      requestAnimationFrame(() => requestAnimationFrame(() => {
        sheet.style.transition = ''; sheet.style.transform = ''; sheet.style.opacity = '';
      }));
      sheet.querySelector('.m-close')?.focus({ preventScroll: true });
    };
    if (reduce) { idx = (idx + dir + list.length) % list.length; render(); return; }
    sheet.style.transform = `translateX(${out * 60}px)`; sheet.style.opacity = '0';
    setTimeout(swap, 160);
  }
  prevB.addEventListener('click', () => go(-1));
  nextB.addEventListener('click', () => go(1));
  modal.querySelector('.scrim').addEventListener('click', close);
  modal.querySelector('.stage').addEventListener('click', e => { if (e.target === e.currentTarget) close(); });

  doc.addEventListener('keydown', e => {
    if (!open) return;
    if (e.key === 'Escape') { e.preventDefault(); close(); }
    else if (e.key === 'ArrowRight' && !/INPUT|TEXTAREA/.test(e.target.tagName)) { e.preventDefault(); go(1); }
    else if (e.key === 'ArrowLeft' && !/INPUT|TEXTAREA/.test(e.target.tagName)) { e.preventDefault(); go(-1); }
    else if (e.key === 'Tab') {
      const f = [...modal.querySelectorAll('button:not([hidden]),a[href],[tabindex="0"]')].filter(x => x.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && doc.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && doc.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* swipe / mouse drag: horizontal = next/prev, down = close */
  let sx = 0, sy = 0, dx = 0, dy = 0, axis = null, down = false, pid = null, startScroll = 0;
  sheet.addEventListener('pointerdown', e => {
    if (e.button !== 0) return;
    if (e.target.closest('a,button,input,select,textarea,summary')) return;
    down = true; axis = null; sx = e.clientX; sy = e.clientY; dx = dy = 0; pid = e.pointerId;
    const b = sheet.querySelector('.m-body'); startScroll = b ? b.scrollTop : 0;
  });
  addEventListener('pointermove', e => {
    if (!down || e.pointerId !== pid) return;
    dx = e.clientX - sx; dy = e.clientY - sy;
    if (!axis && Math.hypot(dx, dy) > 8) {
      axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
      if (axis === 'y' && (dy < 0 || startScroll > 0 || e.target.closest?.('.m-body') && sheet.querySelector('.m-body').scrollTop > 0)) { down = false; return; }
      if (axis === 'x' && list.length < 2) { down = false; return; }
      sheet.classList.add('dragging');
      try { sheet.setPointerCapture(pid); } catch (_) {}
      window.getSelection()?.removeAllRanges();
    }
    if (axis === 'x') { e.preventDefault(); sheet.style.transform = `translateX(${dx}px) rotate(${dx / 60}deg)`; }
    if (axis === 'y') { e.preventDefault(); sheet.style.transform = `translateY(${Math.max(0, dy)}px)`; sheet.style.opacity = String(1 - Math.min(.5, dy / 600)); }
  }, { passive: false });
  const end = e => {
    if (!down || (e && e.pointerId !== pid)) return;
    down = false; sheet.classList.remove('dragging');
    const w = sheet.offsetWidth;
    if (axis === 'x' && Math.abs(dx) > Math.min(110, w * .22)) { go(dx < 0 ? 1 : -1); }
    else if (axis === 'y' && dy > 110) { sheet.style.opacity = ''; close(); }
    else { sheet.style.transform = ''; sheet.style.opacity = ''; }
    axis = null;
  };
  addEventListener('pointerup', end); addEventListener('pointercancel', end);
  sheet.addEventListener('dragstart', e => e.preventDefault());

  /* touch: stop the page/browser from treating a horizontal swipe as back-navigation */
  let tsx = 0, tsy = 0, tScroll = 0;
  sheet.addEventListener('touchstart', e => {
    const p = e.touches[0]; tsx = p.clientX; tsy = p.clientY;
    const b = sheet.querySelector('.m-body'); tScroll = b ? b.scrollTop : 0;
  }, { passive: true });
  sheet.addEventListener('touchmove', e => {
    const p = e.touches[0], ddx = p.clientX - tsx, ddy = p.clientY - tsy;
    if (axis === 'x' || (Math.abs(ddx) > Math.abs(ddy) && list.length > 1)) { e.preventDefault(); return; }
    /* pull down from the top of the card = close gesture, not page scroll */
    if (ddy > 0 && tScroll <= 0 && Math.abs(ddy) > Math.abs(ddx)) e.preventDefault();
  }, { passive: false });

  /* open card from URL hash (#doctor-abe etc.) */
  const fromHash = () => { const el = location.hash && doc.getElementById('c-' + location.hash.slice(1)); if (el && el.matches('[data-card]')) openAt(el); };
  fromHash();
})();
