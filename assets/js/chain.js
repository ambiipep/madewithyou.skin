/* Live graphic: amino-acid chain that links up as you scroll, then sends signals to skin cells. */
(function () {
  var cv = document.getElementById('chain'); if (!cv || !cv.getContext) return;
  var x = cv.getContext('2d');
  var R = matchMedia('(prefers-reduced-motion: reduce)').matches, W = 0, H = 0, vis = false, raf = 0, t0 = performance.now();
  var A = [9, 7, 10, 8, 11, 7, 9, 8, 10, 7, 9], cells = [[0.86, 0.32], [0.93, 0.64], [0.79, 0.76]], pulses = [], lit = [0, 0, 0];

  function size() {
    var b = cv.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2);
    W = b.width; H = b.height; cv.width = W * dpr; cv.height = H * dpr; x.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (R) draw(1, 0);
  }
  function prog() { var b = cv.getBoundingClientRect(), vh = innerHeight; return Math.max(0, Math.min(1, (vh * 0.95 - b.top) / (vh * 0.5))); }
  function pt(i, t) { var u = i / (A.length - 1); return [W * 0.07 + u * W * 0.6, H * 0.52 + Math.sin(u * Math.PI * 2.2 + t * 1.2) * H * 0.17]; }

  function draw(p, t) {
    x.clearRect(0, 0, W, H);
    var n = A.length, k = p * n, P = [], i;
    for (i = 0; i < n; i++) { var a = Math.max(0, Math.min(1, k - i)), q = pt(i, t), e = 1 - Math.pow(1 - a, 3); P.push([q[0], q[1] - (1 - e) * 40, a]); }
    x.lineWidth = 3; x.lineCap = 'round';
    for (i = 0; i < n - 1; i++) {
      var l = Math.min(P[i][2], P[i + 1][2]); if (l <= 0) continue;
      x.strokeStyle = 'rgba(228,243,140,' + (0.5 * l) + ')'; x.beginPath(); x.moveTo(P[i][0], P[i][1]);
      x.lineTo(P[i][0] + (P[i + 1][0] - P[i][0]) * l, P[i][1] + (P[i + 1][1] - P[i][1]) * l); x.stroke();
    }
    for (i = 0; i < n; i++) {
      if (P[i][2] <= 0) continue;
      var r = A[i] * (0.6 + 0.4 * P[i][2]), cx = P[i][0], cy = P[i][1];
      var hg = x.createRadialGradient(cx, cy, 0, cx, cy, r * 2.8); hg.addColorStop(0, 'rgba(255,170,90,.3)'); hg.addColorStop(1, 'rgba(255,170,90,0)');
      x.globalAlpha = P[i][2]; x.fillStyle = hg; x.beginPath(); x.arc(cx, cy, r * 2.8, 0, 7); x.fill();
      var g = x.createRadialGradient(cx - r * 0.35, cy - r * 0.4, 1, cx, cy, r);
      g.addColorStop(0, '#fff1d6'); g.addColorStop(0.45, '#f0b56a'); g.addColorStop(1, '#8a4c1e');
      x.fillStyle = g; x.beginPath(); x.arc(cx, cy, r, 0, 7); x.fill(); x.globalAlpha = 1;
    }
    var cr = Math.min(W, H) * 0.11;
    cells.forEach(function (c, j) {
      var cx = c[0] * W, cy = c[1] * H, L = lit[j] * p;
      x.globalAlpha = p; x.strokeStyle = 'rgba(249,242,232,' + (0.25 + 0.5 * L) + ')'; x.lineWidth = 1.5;
      x.beginPath(); x.arc(cx, cy, cr * (1 + 0.04 * Math.sin(t * 2 + j)), 0, 7); x.stroke();
      x.fillStyle = 'rgba(228,243,140,' + (0.05 + 0.3 * L) + ')'; x.fill();
      x.fillStyle = 'rgba(249,242,232,' + (0.3 + 0.55 * L) + ')'; x.beginPath(); x.arc(cx, cy, cr * 0.28, 0, 7); x.fill(); x.globalAlpha = 1;
    });
    if (p >= 1) pulses.forEach(function (s) {
      var px, py;
      if (s.u < 1) { var f = s.u * (n - 1), i0 = Math.floor(f), i1 = Math.min(n - 1, i0 + 1), w = f - i0; px = P[i0][0] + (P[i1][0] - P[i0][0]) * w; py = P[i0][1] + (P[i1][1] - P[i0][1]) * w; }
      else { var c = cells[s.c], e = P[n - 1], v = Math.min(1, s.v); px = e[0] + (c[0] * W - e[0]) * v; py = e[1] + (c[1] * H - e[1]) * v; }
      var gg = x.createRadialGradient(px, py, 0, px, py, 14); gg.addColorStop(0, 'rgba(228,243,140,.95)'); gg.addColorStop(1, 'rgba(228,243,140,0)');
      x.fillStyle = gg; x.beginPath(); x.arc(px, py, 14, 0, 7); x.fill();
    });
    x.font = '600 11px Inter,sans-serif'; x.fillStyle = 'rgba(191,174,152,' + (0.9 * p) + ')';
    x.textAlign = 'left'; x.fillText('AMINO ACIDS, LINKED', W * 0.07, H * 0.1);
    x.textAlign = 'right'; x.fillText('SKIN CELLS', W * 0.96, H * 0.1); x.textAlign = 'left';
  }

  var last = performance.now(), acc = 0.8;
  function frame(now) {
    raf = 0; if (!vis) return;
    var t = (now - t0) / 1000, dt = Math.min(0.05, (now - last) / 1000); last = now; var p = prog();
    if (p >= 1) {
      acc += dt; if (acc > 1.1) { acc = 0; pulses.push({ u: 0, v: 0, c: (Math.random() * 3) | 0 }); }
      pulses.forEach(function (s) { if (s.u < 1) s.u = Math.min(1, s.u + dt * 0.55); else { s.v += dt * 1.4; if (s.v >= 1 && !s.d) { s.d = 1; lit[s.c] = 1; } } });
      pulses = pulses.filter(function (s) { return s.v < 1.05; });
    }
    for (var j = 0; j < 3; j++) lit[j] = Math.max(0, lit[j] - dt * 0.9);
    draw(p, t); raf = requestAnimationFrame(frame);
  }
  addEventListener('resize', size); size();
  if (R) { lit = [0.6, 0.6, 0.6]; draw(1, 0); return; }
  new IntersectionObserver(function (es) { vis = es[0].isIntersecting; if (vis && !raf) { last = performance.now(); raf = requestAnimationFrame(frame); } }).observe(cv);
})();
