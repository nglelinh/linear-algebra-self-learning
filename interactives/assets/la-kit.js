/* Shared helpers for the "Minh hoạ" pages (Linear Algebra course). Plain JS, no dependencies. */
(function (G) {
  'use strict';
  const LA = {};
  LA.C = { u: '#e4572e', v: '#2e86de', w: '#17a673', k: '#7b5ccf', grid: '#e9ecf2', grid2: '#f3f5f8', axis: '#8a94a6', ink: '#1f2430', muted: '#5f6b7a', warp: 'rgba(46,111,216,.55)' };

  /* number formatting */
  LA.f = function (x, d) {
    if (d === undefined) d = 2;
    if (!isFinite(x)) return x > 0 ? '∞' : (x < 0 ? '−∞' : '—');
    let s = (Math.abs(x) < 1e-12 ? 0 : x).toFixed(d);
    if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
    if (s === '-0') s = '0';
    return s.replace('-', '−');
  };
  LA.vec = (a, d) => '(' + a.map(x => LA.f(x, d)).join('; ') + ')';
  LA.param = function (name, def) { const m = new URLSearchParams(location.search).get(name); return m === null ? def : m; };
  LA.clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  LA.$ = (s, r) => (r || document).querySelector(s);

  /* exact fractions */
  function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) { [a, b] = [b, a % b]; } return a || 1; }
  class Frac {
    constructor(n, d) { if (d === undefined) d = 1; if (d < 0) { n = -n; d = -d; } const g = gcd(n, d); this.n = n / g; this.d = d / g; }
    static of(x) {
      if (x instanceof Frac) return x;
      if (typeof x === 'string') {
        x = x.trim().replace('−', '-');
        if (x.indexOf('/') >= 0) { const [a, b] = x.split('/'); return new Frac(parseInt(a, 10) || 0, parseInt(b, 10) || 1); }
        x = parseFloat(x) || 0;
      }
      if (Number.isInteger(x)) return new Frac(x, 1);
      let d = 1; while (!Number.isInteger(Math.round(x * d * 1e9) / 1e9) && d < 1e6) d *= 10;
      return new Frac(Math.round(x * d), d);
    }
    add(o) { o = Frac.of(o); return new Frac(this.n * o.d + o.n * this.d, this.d * o.d); }
    sub(o) { o = Frac.of(o); return new Frac(this.n * o.d - o.n * this.d, this.d * o.d); }
    mul(o) { o = Frac.of(o); return new Frac(this.n * o.n, this.d * o.d); }
    div(o) { o = Frac.of(o); return new Frac(this.n * o.d, this.d * o.n); }
    neg() { return new Frac(-this.n, this.d); }
    isZero() { return this.n === 0; }
    val() { return this.n / this.d; }
    toString() { const s = this.d === 1 ? String(this.n) : this.n + '/' + this.d; return s.replace('-', '−'); }
  }
  LA.Frac = Frac;

  /* 2D plane with world coordinates, grid, arrows and draggable handles */
  class Plane {
    constructor(canvas, opt) {
      opt = opt || {};
      this.cv = canvas; this.ctx = canvas.getContext('2d');
      this.range = opt.range || 5; this.aspect = opt.aspect || 0.78; this.snap = opt.snap === undefined ? 0.5 : opt.snap;
      this.cx = opt.cx || 0; this.cy = opt.cy || 0;
      this.handles = []; this.onDraw = opt.onDraw || function () {}; this.drag = null;
      const ro = new ResizeObserver(() => this.resize()); ro.observe(canvas.parentElement);
      canvas.addEventListener('pointerdown', e => this.down(e));
      canvas.addEventListener('pointermove', e => this.move(e));
      canvas.addEventListener('pointerup', e => this.up(e));
      canvas.addEventListener('pointercancel', e => this.up(e));
      /* first resize comes from the ResizeObserver, after the page script has finished */
    }
    resize() {
      const w = this.cv.parentElement.clientWidth - 12, asp = w < 520 ? Math.max(this.aspect, 1) : this.aspect, h = Math.max(260, Math.min(w * asp, window.innerHeight * 0.86));
      const dpr = window.devicePixelRatio || 1;
      this.cv.width = w * dpr; this.cv.height = h * dpr; this.cv.style.height = h + 'px';
      this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      this.w = w; this.h = h; this.s = Math.min(w, h) / (2 * this.range);
      this.draw();
    }
    X(x) { return this.w / 2 + (x - this.cx) * this.s; }
    Y(y) { return this.h / 2 - (y - this.cy) * this.s; }
    P(p) { return [this.X(p[0]), this.Y(p[1])]; }
    inv(px, py) { return [(px - this.w / 2) / this.s + this.cx, -(py - this.h / 2) / this.s + this.cy]; }
    xmin() { return this.inv(0, 0)[0]; } xmax() { return this.inv(this.w, 0)[0]; }
    ymin() { return this.inv(0, this.h)[1]; } ymax() { return this.inv(0, 0)[1]; }
    clear() { const c = this.ctx; c.clearRect(0, 0, this.w, this.h); c.fillStyle = '#fff'; c.fillRect(0, 0, this.w, this.h); }
    grid(step) {
      step = step || 1; const c = this.ctx;
      c.lineWidth = 1; c.strokeStyle = LA.C.grid;
      for (let x = Math.ceil(this.xmin() / step) * step; x <= this.xmax(); x += step) { c.beginPath(); c.moveTo(this.X(x), 0); c.lineTo(this.X(x), this.h); c.stroke(); }
      for (let y = Math.ceil(this.ymin() / step) * step; y <= this.ymax(); y += step) { c.beginPath(); c.moveTo(0, this.Y(y)); c.lineTo(this.w, this.Y(y)); c.stroke(); }
      c.strokeStyle = LA.C.axis; c.lineWidth = 1.3;
      c.beginPath(); c.moveTo(0, this.Y(0)); c.lineTo(this.w, this.Y(0)); c.moveTo(this.X(0), 0); c.lineTo(this.X(0), this.h); c.stroke();
      c.fillStyle = LA.C.muted; c.font = '11px system-ui,sans-serif'; c.textAlign = 'center'; c.textBaseline = 'top';
      const lab = this.range > 8 ? 2 : 1;
      for (let x = Math.ceil(this.xmin()); x <= this.xmax(); x++) if (x && x % lab === 0) c.fillText(String(x).replace('-', '−'), this.X(x), this.Y(0) + 3);
      c.textAlign = 'right'; c.textBaseline = 'middle';
      for (let y = Math.ceil(this.ymin()); y <= this.ymax(); y++) if (y && y % lab === 0) c.fillText(String(y).replace('-', '−'), this.X(0) - 4, this.Y(y));
    }
    /* grid image of the standard grid under the 2x2 matrix M = [[a,b],[c,d]] */
    warpGrid(M, color, n) {
      n = n || Math.ceil(this.range * 2.5); const c = this.ctx; c.strokeStyle = color || LA.C.warp; c.lineWidth = 1;
      const T = (x, y) => [M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y];
      for (let i = -n; i <= n; i++) {
        let a = T(i, -n), b = T(i, n); this.seg(a, b, color, i === 0 ? 2 : 1);
        a = T(-n, i); b = T(n, i); this.seg(a, b, color, i === 0 ? 2 : 1);
      }
    }
    seg(a, b, color, width, dash) {
      const c = this.ctx; c.save(); c.strokeStyle = color || LA.C.ink; c.lineWidth = width || 1.5; if (dash) c.setLineDash(dash);
      c.beginPath(); c.moveTo(this.X(a[0]), this.Y(a[1])); c.lineTo(this.X(b[0]), this.Y(b[1])); c.stroke(); c.restore();
    }
    /* infinite line through p with direction d */
    line(p, d, color, width, dash) {
      const L = 4 * this.range + Math.abs(this.cx) + Math.abs(this.cy); const n = Math.hypot(d[0], d[1]) || 1;
      this.seg([p[0] - d[0] / n * L, p[1] - d[1] / n * L], [p[0] + d[0] / n * L, p[1] + d[1] / n * L], color, width, dash);
    }
    arrow(from, to, color, label, width) {
      const c = this.ctx, [x0, y0] = this.P(from), [x1, y1] = this.P(to);
      const len = Math.hypot(x1 - x0, y1 - y0); c.save(); c.strokeStyle = c.fillStyle = color; c.lineWidth = width || 2.6; c.lineCap = 'round';
      if (len > 1) {
        const ux = (x1 - x0) / len, uy = (y1 - y0) / len, hl = Math.min(13, len * 0.45);
        c.beginPath(); c.moveTo(x0, y0); c.lineTo(x1 - ux * hl * 0.7, y1 - uy * hl * 0.7); c.stroke();
        c.beginPath(); c.moveTo(x1, y1); c.lineTo(x1 - ux * hl - uy * hl * 0.45, y1 - uy * hl + ux * hl * 0.45); c.lineTo(x1 - ux * hl + uy * hl * 0.45, y1 - uy * hl - ux * hl * 0.45); c.closePath(); c.fill();
      }
      if (label) { c.font = '600 14px system-ui,sans-serif'; c.textAlign = 'left'; c.textBaseline = 'bottom'; c.fillText(label, x1 + 6, y1 - 3); }
      c.restore();
    }
    poly(pts, fill, stroke, width) {
      const c = this.ctx; c.save(); c.beginPath(); pts.forEach((p, i) => { const [x, y] = this.P(p); i ? c.lineTo(x, y) : c.moveTo(x, y); }); c.closePath();
      if (fill) { c.fillStyle = fill; c.fill(); } if (stroke) { c.strokeStyle = stroke; c.lineWidth = width || 1.5; c.stroke(); } c.restore();
    }
    dot(p, color, r) { const c = this.ctx; c.save(); c.fillStyle = color; c.beginPath(); c.arc(this.X(p[0]), this.Y(p[1]), r || 4, 0, 7); c.fill(); c.restore(); }
    text(p, s, color, align, font) {
      const c = this.ctx; c.save(); c.fillStyle = color || LA.C.ink; c.font = font || '600 13px system-ui,sans-serif'; c.textAlign = align || 'left'; c.textBaseline = 'middle';
      c.fillText(s, this.X(p[0]), this.Y(p[1])); c.restore();
    }
    /* draggable point: get() -> [x,y], set([x,y]) */
    handle(get, set, color, on) { this.handles.push({ get, set, color, on: on || (() => true) }); }
    live() { return this.handles.filter(h => h.on()); }
    drawHandles() { const c = this.ctx; this.live().forEach(h => { const [x, y] = this.P(h.get()); c.save(); c.fillStyle = '#fff'; c.strokeStyle = h.color; c.lineWidth = 2.5; c.beginPath(); c.arc(x, y, 6.5, 0, 7); c.fill(); c.stroke(); c.restore(); }); }
    loc(e) { const r = this.cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; }
    down(e) {
      const [px, py] = this.loc(e); let best = null, bd = 22;
      this.live().forEach(h => { const [x, y] = this.P(h.get()); const d = Math.hypot(x - px, y - py); if (d < bd) { bd = d; best = h; } });
      if (best) { this.drag = best; this.cv.setPointerCapture(e.pointerId); e.preventDefault(); }
    }
    move(e) {
      const [px, py] = this.loc(e);
      if (!this.drag) { let near = false; this.live().forEach(h => { const [x, y] = this.P(h.get()); if (Math.hypot(x - px, y - py) < 22) near = true; }); this.cv.style.cursor = near ? 'grab' : 'default'; return; }
      let [x, y] = this.inv(px, py); const s = this.snap;
      if (s) { x = Math.round(x / s) * s; y = Math.round(y / s) * s; }
      x = LA.clamp(x, this.xmin(), this.xmax()); y = LA.clamp(y, this.ymin(), this.ymax());
      this.drag.set([x, y]); this.draw();
    }
    up() { this.drag = null; }
    draw() { if (!this.w) return; this.clear(); this.onDraw(this); this.drawHandles(); }
  }
  LA.Plane = Plane;

  /* simple orbit 3D view (orthographic or perspective) */
  class View3D {
    constructor(canvas, opt) {
      opt = opt || {};
      this.cv = canvas; this.ctx = canvas.getContext('2d'); this.yaw = opt.yaw === undefined ? -0.7 : opt.yaw; this.pitch = opt.pitch === undefined ? 0.45 : opt.pitch;
      this.range = opt.range || 4; this.aspect = opt.aspect || 0.8; this.onDraw = opt.onDraw || function () {}; this.persp = opt.persp || 0;
      const ro = new ResizeObserver(() => this.resize()); ro.observe(canvas.parentElement);
      let last = null;
      canvas.addEventListener('pointerdown', e => { last = [e.clientX, e.clientY]; canvas.setPointerCapture(e.pointerId); });
      canvas.addEventListener('pointermove', e => { if (!last) return; this.yaw += (e.clientX - last[0]) * 0.01; this.pitch = LA.clamp(this.pitch + (e.clientY - last[1]) * 0.01, -1.5, 1.5); last = [e.clientX, e.clientY]; this.draw(); });
      canvas.addEventListener('pointerup', () => { last = null; });
      canvas.style.cursor = 'grab';
      /* first resize comes from the ResizeObserver, after the page script has finished */
    }
    resize() {
      const w = this.cv.parentElement.clientWidth - 12, asp = w < 520 ? Math.max(this.aspect, 1) : this.aspect, h = Math.max(260, Math.min(w * asp, window.innerHeight * 0.86)); const dpr = window.devicePixelRatio || 1;
      this.cv.width = w * dpr; this.cv.height = h * dpr; this.cv.style.height = h + 'px'; this.ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      this.w = w; this.h = h; this.s = Math.min(w, h) / (2.3 * this.range); this.draw();
    }
    /* world (x,y,z), z up -> screen [x, y, depth] */
    pr(p) {
      const cy = Math.cos(this.yaw), sy = Math.sin(this.yaw), cp = Math.cos(this.pitch), sp = Math.sin(this.pitch);
      const x1 = p[0] * cy - p[1] * sy, y1 = p[0] * sy + p[1] * cy;   // rotate about z
      const yv = p[2] * cp + y1 * sp;
      const d = y1 * cp - p[2] * sp;
      let k = 1; if (this.persp) k = this.persp / (this.persp + d);
      return [this.w / 2 + x1 * this.s * k, this.h / 2 - yv * this.s * k, d];
    }
    clear() { const c = this.ctx; c.clearRect(0, 0, this.w, this.h); c.fillStyle = '#fff'; c.fillRect(0, 0, this.w, this.h); }
    seg(a, b, color, width, dash) { const c = this.ctx, p = this.pr(a), q = this.pr(b); c.save(); c.strokeStyle = color; c.lineWidth = width || 1.5; if (dash) c.setLineDash(dash); c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(q[0], q[1]); c.stroke(); c.restore(); }
    poly(pts, fill, stroke) { const c = this.ctx; c.save(); c.beginPath(); pts.forEach((p, i) => { const q = this.pr(p); i ? c.lineTo(q[0], q[1]) : c.moveTo(q[0], q[1]); }); c.closePath(); if (fill) { c.fillStyle = fill; c.fill(); } if (stroke) { c.strokeStyle = stroke; c.lineWidth = 1; c.stroke(); } c.restore(); }
    arrow(a, b, color, label, width) {
      const c = this.ctx, p = this.pr(a), q = this.pr(b), len = Math.hypot(q[0] - p[0], q[1] - p[1]);
      c.save(); c.strokeStyle = c.fillStyle = color; c.lineWidth = width || 2.6; c.lineCap = 'round';
      if (len > 1) { const ux = (q[0] - p[0]) / len, uy = (q[1] - p[1]) / len, hl = Math.min(12, len * 0.45);
        c.beginPath(); c.moveTo(p[0], p[1]); c.lineTo(q[0] - ux * hl * 0.7, q[1] - uy * hl * 0.7); c.stroke();
        c.beginPath(); c.moveTo(q[0], q[1]); c.lineTo(q[0] - ux * hl - uy * hl * 0.45, q[1] - uy * hl + ux * hl * 0.45); c.lineTo(q[0] - ux * hl + uy * hl * 0.45, q[1] - uy * hl - ux * hl * 0.45); c.closePath(); c.fill(); }
      if (label) { c.font = '600 14px system-ui,sans-serif'; c.fillText(label, q[0] + 6, q[1] - 4); } c.restore();
    }
    dot(p, color, r) { const c = this.ctx, q = this.pr(p); c.save(); c.fillStyle = color; c.beginPath(); c.arc(q[0], q[1], r || 4, 0, 7); c.fill(); c.restore(); }
    text(p, s, color) { const c = this.ctx, q = this.pr(p); c.save(); c.fillStyle = color || LA.C.ink; c.font = '600 13px system-ui,sans-serif'; c.fillText(s, q[0] + 4, q[1] - 4); c.restore(); }
    axes(L) {
      L = L || this.range; const g = '#d5dae3';
      for (let i = -Math.floor(L); i <= L; i++) { this.seg([i, -L, 0], [i, L, 0], g, 0.8); this.seg([-L, i, 0], [L, i, 0], g, 0.8); }
      this.arrow([0, 0, 0], [L + 0.4, 0, 0], LA.C.axis, 'x', 1.4); this.arrow([0, 0, 0], [0, L + 0.4, 0], LA.C.axis, 'y', 1.4); this.arrow([0, 0, 0], [0, 0, L + 0.4], LA.C.axis, 'z', 1.4);
    }
    draw() { if (!this.w) return; this.clear(); this.onDraw(this); }
  }
  LA.View3D = View3D;

  /* small linear algebra */
  LA.cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
  LA.dot = (a, b) => a.reduce((s, x, i) => s + x * b[i], 0);
  LA.norm = a => Math.sqrt(LA.dot(a, a));
  LA.add = (a, b) => a.map((x, i) => x + b[i]);
  LA.sub = (a, b) => a.map((x, i) => x - b[i]);
  LA.scale = (k, a) => a.map(x => k * x);
  LA.matVec = (M, v) => M.map(r => LA.dot(r, v));
  LA.matMul = (A, B) => A.map(r => B[0].map((_, j) => r.reduce((s, x, k) => s + x * B[k][j], 0)));
  LA.det2 = M => M[0][0] * M[1][1] - M[0][1] * M[1][0];

  /* matrix of number inputs; onChange(values) */
  LA.matInput = function (el, rows, cols, vals, onChange, opt) {
    opt = opt || {}; el.innerHTML = ''; el.classList.add('la-mat'); el.style.gridTemplateColumns = 'repeat(' + cols + ', auto)';
    const ins = [];
    for (let i = 0; i < rows; i++) { ins.push([]); for (let j = 0; j < cols; j++) {
      const t = document.createElement('input'); t.type = opt.text ? 'text' : 'number'; if (!opt.text) t.step = opt.step || 'any'; t.value = vals[i][j];
      if (opt.sep !== undefined && j === opt.sep) t.style.marginLeft = '8px';
      t.addEventListener('input', () => onChange(read())); el.appendChild(t); ins[i].push(t); } }
    function read() { return ins.map(r => r.map(t => opt.text ? t.value : (parseFloat(t.value) || 0))); }
    return { read, set(v) { v.forEach((r, i) => r.forEach((x, j) => { ins[i][j].value = x; })); }, inputs: ins };
  };

  /* slider bound to an <output> sibling */
  LA.slider = function (id, onInput, fmt) {
    const s = document.getElementById(id), o = document.getElementById(id + '-o');
    const upd = () => { if (o) o.textContent = fmt ? fmt(+s.value) : LA.f(+s.value); onInput(+s.value); };
    s.addEventListener('input', upd); if (o) o.textContent = fmt ? fmt(+s.value) : LA.f(+s.value); return s;
  };

  /* tab buttons: el contains <button data-mode="x"> */
  LA.tabs = function (el, initial, onMode) {
    const bs = [...el.querySelectorAll('button')];
    function set(m) { bs.forEach(b => b.classList.toggle('on', b.dataset.mode === m)); onMode(m); }
    bs.forEach(b => b.addEventListener('click', () => set(b.dataset.mode)));
    set(bs.some(b => b.dataset.mode === initial) ? initial : bs[0].dataset.mode);
    return set;
  };

  G.LA = LA;
})(window);
