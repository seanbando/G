// Sheroski 05 drawing kit: picture track (media/pic-NN.mp4 from tools/cuts.py), real screenshots with red pen marks, two type voices.
// One clock: VO seconds (audio/vo-fixed.wav, the cue sheet's times) -> film seconds with F(v). film.js holds the beats.
window.KIT = (function () {
  'use strict';
  const W = 1920, H = 1080, cv = document.getElementById('c'), g = cv.getContext('2d'), PIC = window.PICTURE, SH = window.SHOTS, PL = window.PLAN, DUR = PL.DUR;
  const BONE = '#F1EDE3', RED = '#E0352B', ROCK = '#CE1141', ANTON = '"Anton", Impact, sans-serif', SERIF = '"Gelasio", Georgia, serif';
  const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), eo = x => 1 - Math.pow(1 - cl(x), 3), eio = x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; }, lerp = (a, b, p) => a + (b - a) * p;
  const hash = n => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
  // VO second -> film second (after any insert that sits exactly there); start of the insert at VO a
  const F = v => v + PL.VOINS.reduce((s, [a, d]) => s + (a <= v ? d : 0), 0), INS = a => a + PL.VOINS.reduce((s, [b, d]) => s + (b < a ? d : 0), 0);

  // ---------- fonts and images
  const fonts = Promise.all([['Anton', 'Anton-Regular.ttf', {}], ['Gelasio', 'Gelasio-Variable.ttf', {}], ['Gelasio', 'Gelasio-Italic-Variable.ttf', { style: 'italic' }]]
    .map(([n, f, o]) => new FontFace(n, `url(media/fonts/${f})`, o).load().then(x => document.fonts.add(x)).catch(() => { })));
  const IM = {}; const img = (n, f) => new Promise(r => { const i = new Image(); i.onload = () => { IM[n] = i; r(); }; i.onerror = r; i.src = 'media/' + f; });

  // ---------- picture track (whole files: the hub has no Range support)
  const V = PIC.map(() => null), loading = {}; let exact = false;
  function loadPic(i) {
    if (!PIC[i] || V[i]) return Promise.resolve(); if (loading[i]) return loading[i];
    return loading[i] = (async () => {
      let u = 'media/' + PIC[i].f; if (/^https?:/.test(location.protocol)) u = URL.createObjectURL(await (await fetch(u)).blob());
      await new Promise((r, j) => { const v = document.createElement('video'); v.muted = true; v.playsInline = true; v.preload = 'auto'; v.onloadeddata = () => { V[i] = v; r(); }; v.onerror = () => j(new Error(PIC[i].f)); v.src = u; });
    })().catch(() => { delete loading[i]; });
  }
  const at = t => { const i = PIC.findIndex(p => t >= p.a && t < p.b); return i < 0 ? PIC.length - 1 : i; };
  window.prepareFrame = async t => {
    exact = true; const i = at(t); await loadPic(i); const v = V[i]; if (!v) throw new Error('picture ' + i + ' missing');
    const want = Math.floor((t - PIC[i].a) * 30 + .01) / 30 + .016; v.pause(); if (Math.abs(v.currentTime - want) < .004 && v.readyState >= 2) return;
    await new Promise(r => { const to = setTimeout(r, 5000); v.addEventListener('seeked', () => { clearTimeout(to); r(); }, { once: true }); v.currentTime = want; });
  };
  const shot = t => { let lo = 0, hi = SH.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (SH[m].t0 <= t + .002) lo = m; else hi = m - 1; } return SH[lo]; };
  let lastT = -1, lastW = -1e9;
  function picture(t) {
    const i = at(t), v = V[i];
    if (!exact) {
      const now = performance.now(); if (Math.abs(t - lastT) > 1e-4) lastW = now; lastT = t; const playing = now - lastW < 250;
      for (let j = 0; j < V.length; j++) if (V[j] && j !== i && !V[j].paused) V[j].pause();
      if (!v) loadPic(i); else {
        const want = t - PIC[i].a + .008; if (!v.seeking && Math.abs(v.currentTime - want) > (v.paused || !playing ? .03 : .16)) v.currentTime = Math.min(want, v.duration - .02);
        if (playing && v.paused) v.play().catch(() => { }); else if (!playing && !v.paused) v.pause();
      }
      const nx = V[i + 1]; if (PIC[i + 1] && PIC[i].b - t < 25) { if (!nx) loadPic(i + 1); else if (nx.currentTime > .02 && !nx.seeking) nx.currentTime = 0; }
    }
    g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
    const s = shot(t);
    if (v && v.readyState >= 2) {
      const o = s.o || {}, still = o.frame || o.img || o.ph || o.hold || s.k === 'black' || s.d < .8, u = eio(cl((t - s.t0) / s.d)), z = still ? 1 : o.freeze ? lerp(1, 1.08, u) : lerp(1, 1.05, u);
      const w = W * z, h = H * z; if (o.snap && !o.pop) g.filter = 'grayscale(1) contrast(1.12)'; g.drawImage(v, (W - w) / 2, (H - h) / 2, w, h); g.filter = 'none';   // a snap: the frame turns into a black-and-white photo
    } else if (!v) { g.fillStyle = '#777'; g.font = `32px ${SERIF}`; g.textAlign = 'center'; g.fillText('Loading this part of the film…', W / 2, H / 2); g.textAlign = 'left'; }
    return s;
  }

  // ---------- real screenshots: a page in a dark room, the camera moves between regions, red pen under the exact words
  // keys: [[vo second, [x0,y0,x1,y1] region in image pixels], ...]
  function view(keys, t) {
    let r = keys[0][1];
    for (let i = 1; i < keys.length; i++) { const b = F(keys[i][0]); if (t >= b) r = keys[i - 1][1].map((x, j) => lerp(x, keys[i][1][j], eio((t - b) / .9))); }
    const [x0, y0, x1, y1] = r, s = Math.min(1700 / (x1 - x0), 940 / (y1 - y0)); return { s, ox: W / 2 - (x0 + x1) / 2 * s, oy: H / 2 - (y0 + y1) / 2 * s };
  }
  function page(name, t, t0, d, keys, o = {}) {
    const m = IM[name]; if (!m) return; const u = eio(cl((t - t0) / d)), V0 = view(keys, t), z = 1 + .03 * u, s = V0.s * z, ox = W / 2 + (V0.ox - W / 2) * z, oy = H / 2 + (V0.oy - H / 2) * z;
    const rg = g.createRadialGradient(W / 2, H / 2, 100, W / 2, H / 2, 1100); rg.addColorStop(0, '#1b1a1d'); rg.addColorStop(1, '#060607'); g.fillStyle = rg; g.fillRect(0, 0, W, H);
    g.save(); if (o.blur) g.filter = 'blur(9px) brightness(.5)'; g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 60; g.shadowOffsetY = 18;
    const c = o.crop || [0, 0, m.naturalWidth, m.naturalHeight]; g.drawImage(m, c[0], c[1], c[2] - c[0], c[3] - c[1], ox + c[0] * s, oy + c[1] * s, (c[2] - c[0]) * s, (c[3] - c[1]) * s); g.restore();   // crop: part of the page left out (a date that contradicts the narration)
    { const vg = g.createRadialGradient(W / 2, H / 2, H * .42, W / 2, H / 2, H * 1.02); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(0,0,0,.62)'); g.fillStyle = vg; g.fillRect(0, 0, W, H); }   // soft vignette: the eye stays on the words
    for (const [mt, x0, x1, y, h] of o.marks || []) pen(t, mt < 0 ? t0 - mt : F(mt), ox + x0 * s, ox + x1 * s, oy + (y - 4) * s, (h || 32) * s);
    for (const [mt, x0, y0, x1, y1] of o.circles || []) circ(t, F(mt), ox + (x0 + x1) / 2 * s, oy + (y0 + y1) / 2 * s, (x1 - x0) / 2 * s, (y1 - y0) / 2 * s);
    return { s, ox, oy };
  }
  function circ(t, a, cx, cy, rx, ry) { // a red marker ring drawn by hand: one loop and a bit, slightly off-round, the pen pressing harder at the start
    const p = eio(cl((t - a) / .42)); if (p <= 0) return; const seed = Math.round(cx * 3 + cy), turns = 1.12, N = 90, end = Math.max(2, Math.round(N * p));
    g.save(); g.strokeStyle = '#E3262E'; g.lineCap = 'round'; g.lineJoin = 'round'; g.shadowColor = 'rgba(0,0,0,.25)'; g.shadowBlur = 2;
    for (let i = 1; i <= end; i++) {
      const pt = k => { const u = k / N, th = -2.2 + u * turns * 6.2832, wob = 1 + (hash(seed + Math.floor(u * 7)) - .5) * .06 + u * .05; return [cx + Math.cos(th) * (rx + 26) * wob, cy + Math.sin(th) * (ry + 15) * wob - u * 4]; };
      const [x0, y0] = pt(i - 1), [x1, y1] = pt(i); g.lineWidth = 7.5 - 3 * (i / N); g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke(); }
    g.restore();
  }
  function pen(t, a, x0, x1, y, h) { // a highlighter pass over the exact words: swept left to right, soft uneven edges, ink multiplied into the page
    const p = eo((t - a) / (.22 + (x1 - x0) / 2600)); if (p <= 0) return; const seed = Math.round(x0 + y), pad = h * .18, xa = x0 - pad, xb = xa + (x1 - x0 + pad * 2) * p, top = y - h, bot = y + h * .12, n = Math.max(8, Math.round((xb - xa) / 28));
    g.save(); g.globalCompositeOperation = 'multiply'; g.globalAlpha = .82; g.fillStyle = '#FFE14D'; g.beginPath();
    for (let i = 0; i <= n; i++) { const x = xa + (xb - xa) * i / n; g.lineTo(x, top + (hash(seed + i) - .5) * h * .12 + (i / n) * h * .05); }
    g.lineTo(xb + h * .12, (top + bot) / 2);
    for (let i = n; i >= 0; i--) { const x = xa + (xb - xa) * i / n; g.lineTo(x, bot + (hash(seed + 50 + i) - .5) * h * .12 + (i / n) * h * .05); }
    g.lineTo(xa - h * .1, (top + bot) / 2); g.closePath(); g.fill();
    g.globalAlpha = .35; g.fillStyle = '#FFD21F'; g.fillRect(xa, bot - h * .22, xb - xa, h * .18);   // the denser stripe where a marker presses harder
    g.restore();
  }


  // ---------- type: Anton says it, Gelasio quotes it. No boxes: the room darkens on one side instead.
  function shade(t, a, b, side, amt = .55) { // the room falls back 4 frames before the word
    const p = Math.min(eo((t - a + .13) / .13), t > b ? 0 : 1); if (p <= 0) return; let gr;
    if (side === 'l') gr = g.createLinearGradient(0, 0, W * .62, 0); else if (side === 'r') gr = g.createLinearGradient(W, 0, W * .38, 0); else if (side === 'b') gr = g.createLinearGradient(0, H, 0, H * .35); else if (side === 't') gr = g.createLinearGradient(0, 0, 0, H * .65);
    if (gr) { gr.addColorStop(0, `rgba(4,4,6,${amt})`); gr.addColorStop(1, 'rgba(4,4,6,0)'); g.fillStyle = gr; g.globalAlpha = p; g.fillRect(0, 0, W, H); g.globalAlpha = 1; }
    else { g.fillStyle = `rgba(4,4,6,${amt * p})`; g.fillRect(0, 0, W, H); }
  }
  function land(t, a, b, s, x, y, size, o = {}) { // lands from 1.4x in 6 frames with motion blur, holds, leaves on the cut
    if (t < a || t >= b) return; const p = cl((t - a) / .2), z = lerp(o.from ?? 1.4, 1, eo(p));
    g.save(); g.translate(x, y); g.scale(z * (o.sx ?? 1), z * (o.sy ?? 1)); if (o.rot) g.rotate(o.rot);
    if (p < 1) g.filter = `blur(${((1 - p) * 10).toFixed(1)}px)`; g.globalAlpha = (o.a ?? 1) * cl(p * 3);
    g.font = `${size}px ${ANTON}`; g.textAlign = o.align || 'left'; g.textBaseline = 'alphabetic'; g.letterSpacing = (o.ls || 0) + 'px';
    g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 24; g.fillStyle = o.col || BONE; g.fillText(s, 0, 0); g.restore();
  }
  function serif(t, a, b, s, x, y, size, o = {}) {
    if (t < a || t >= b) return; const p = eo((t - a) / .3);
    g.save(); g.globalAlpha = p * (o.a ?? 1); g.font = `${o.it === false ? '' : 'italic '}${o.w || 500} ${size}px ${SERIF}`; g.textAlign = o.align || 'left'; g.letterSpacing = (o.ls || 0) + 'px';
    g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 20; g.fillStyle = o.col || BONE; g.fillText(s, x, y + (1 - p) * 10); g.restore();
  }
  function words(t, list, b, x, y, size, maxW, o = {}) { // a quote arriving word by word with the voice (VO times)
    if (t < F(list[0][1]) - .05 || t >= b) return; g.save(); g.font = `italic 500 ${size}px ${SERIF}`; let cx = x, cy = y;
    for (const [w, vo] of list) { const ww = g.measureText(w + ' ').width; if (cx + ww - x > maxW) { cx = x; cy += size * 1.25; } const p = eo((t - F(vo) + .05) / .18);
      if (p > 0) { g.globalAlpha = p; g.shadowColor = 'rgba(0,0,0,.7)'; g.shadowBlur = 20; g.fillStyle = o.col || BONE; g.fillText(w, cx, cy + (1 - p) * 8); } cx += ww; }
    g.restore(); return cy;
  }

  // a designed pull quote (sb 2026-12-31: "make the quote texts look way better"): a big hanging quote mark in his red, the soft italic body with the
  // key words set upright and heavier, each phrase wiped on left to right with its own voice time, and a small credit line under a red rule.
  // L = [{at, parts: [[text, key, scale]]}], o = {x, y, size, align: 'l'|'c'|'r', who, whoAt, gap}
  function pull(t, a, b, L, o) {
    if (t < a - .12 || t >= b) return; const size = o.size, al = o.align || 'l';
    const fontOf = (k, sc) => k ? `700 ${size * (sc || 1.06)}px ${SERIF}` : `italic 400 ${size * (sc || 1)}px ${SERIF}`;
    g.save(); g.textBaseline = 'alphabetic'; let y = o.y, first = null, last = null;
    L.forEach((ln, i) => {
      const hs = ln.parts.map(([s, k, sc]) => (sc || 1) * (k ? 1.06 : 1)), lh = Math.max(...hs) * size;
      if (i) y += lh * (o.gap || 1.12);
      const ws = ln.parts.map(([s, k, sc]) => { g.font = fontOf(k, sc); return g.measureText(s).width; }), lw = ws.reduce((m, v) => m + v, 0);
      const x0 = al === 'c' ? o.x - lw / 2 : al === 'r' ? o.x - lw : o.x; if (!first) first = { x0, y, lh }; last = { x0, y, lw, lh };
      const p = eo(cl((t - ln.at) / .34)); if (p <= 0) return;
      g.save(); g.beginPath(); g.rect(x0 - 40, y - lh * 1.2, (lw + 80) * p, lh * 1.6); g.clip(); g.translate(0, (1 - p) * 10);
      let cx = x0; ln.parts.forEach(([s, k, sc], j) => { g.font = fontOf(k, sc); g.shadowColor = 'rgba(0,0,0,.8)'; g.shadowBlur = 26; g.fillStyle = k ? BONE : '#E6DFD1'; g.fillText(s, cx, y); cx += ws[j]; });
      g.restore();
    });
    if (o.mark !== false) { const p = eo(cl((t - L[0].at + .12) / .22)), ms = size * 3.1; g.save(); g.globalAlpha = .95 * p; g.font = `700 ${ms}px ${SERIF}`; g.fillStyle = ROCK; g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 18;
      if (al === 'c') { g.textAlign = 'center'; g.translate(o.x, first.y - first.lh * .95); } else { g.textAlign = 'right'; g.translate(first.x0 - size * .12, first.y + ms * .42); }
      g.scale(lerp(1.35, 1, p), lerp(1.35, 1, p)); g.fillText('“', 0, al === 'c' ? ms * .3 : 0); g.restore(); }
    if (o.who) { const wa = o.whoAt ?? (L[L.length - 1].at + .35), p = eo(cl((t - wa) / .3)); if (p > 0) {
      const wy = last.y + size * .95, rw = 64 * p, wx = al === 'c' ? o.x : al === 'r' ? o.x : last.x0; g.save(); g.fillStyle = ROCK;
      const rx = al === 'c' ? wx - rw / 2 : al === 'r' ? wx - rw : wx; g.fillRect(rx, wy - size * .34, rw, 3);
      g.globalAlpha = p; g.font = `600 ${Math.round(size * .34)}px ${SERIF}`; g.letterSpacing = '5px'; g.fillStyle = BONE; g.shadowColor = 'rgba(0,0,0,.8)'; g.shadowBlur = 14;
      g.textAlign = al === 'c' ? 'center' : al === 'r' ? 'right' : 'left'; g.fillText(o.who.toUpperCase(), wx, wy + size * .14); g.restore(); } }
    g.restore();
  }
  function flash(t, a, d = .12) { if (t < a || t > a + d) return; g.save(); g.globalCompositeOperation = 'screen'; g.globalAlpha = .8 * (1 - (t - a) / d); g.fillStyle = '#fff8ec'; g.fillRect(0, 0, W, H); g.restore(); }
  function missing(id, what) { // work-in-progress marker for footage we don't have yet
    g.fillStyle = '#0a0a0b'; g.fillRect(0, 0, W, H); g.textAlign = 'center'; g.fillStyle = '#8a857b'; g.font = `500 34px ${SERIF}`; g.letterSpacing = '6px'; g.fillText('MISSING FOOTAGE · ' + id, W / 2, H / 2 - 20);
    g.letterSpacing = '0px'; g.font = `italic 400 30px ${SERIF}`; g.fillStyle = '#5f5b54'; g.fillText(what, W / 2, H / 2 + 34); g.textAlign = 'left';
  }
  return { W, H, DUR, g, F, INS, cl, eo, eio, lerp, hash, BONE, RED, ROCK, ANTON, SERIF, IM, img, fonts, loadPic, PIC, picture, page, pen, circ, shade, land, serif, words, pull, flash, missing };
})();
