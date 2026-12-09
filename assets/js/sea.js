// The night sea on the home page: sky, stars, a moon and its broken path of light on the water, and a small boat
// crossing the horizon. Plain canvas, no libraries. It pauses when it can't be seen, and draws one still frame for
// people who prefer less motion.
(function () {
  var canvas = document.getElementById("sea");
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext("2d");
  var still = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var W = 0, H = 0, dpr = 1, stars = [], glints = [], running = true, t0 = performance.now();

  // a tiny seeded random, so the stars and the glints sit in the same places every visit
  var seed = 7;
  function rand() { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; }

  function layout() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = canvas.clientWidth; H = canvas.clientHeight;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    seed = 7; stars = []; glints = [];
    var horizon = H * 0.6;
    var n = Math.round(W * horizon / 5200);
    for (var i = 0; i < n; i++) stars.push({ x: rand() * W, y: Math.pow(rand(), 1.4) * horizon * 0.95, r: rand() * 1.1 + 0.25, p: rand() * 6.28, s: 0.4 + rand() * 1.4 });
    // the moon's path: short strokes on each band of water, denser and wider towards the viewer
    for (var row = 0; row < 90; row++) {
      var d = row / 89;                                   // 0 at the horizon, 1 at the bottom
      var y = horizon + Math.pow(d, 1.7) * (H - horizon);
      var per = 3 + Math.round(d * 6);
      for (var k = 0; k < per; k++) glints.push({ row: d, y: y, off: (rand() - 0.5) * 2, len: 6 + d * 46 * rand() + 4, p: rand() * 6.28, s: 0.6 + rand() * 1.6 });
    }
  }

  function moon() { return { x: W * (W < 700 ? 0.72 : 0.74), y: H * 0.26, r: Math.max(26, Math.min(W, H) * 0.065) }; }

  function draw(now) {
    var t = (now - t0) / 1000;
    var horizon = H * 0.6, m = moon();

    // sky: deep indigo above, a lavender haze resting on the horizon
    var sky = ctx.createLinearGradient(0, 0, 0, horizon);
    sky.addColorStop(0, "#070a24"); sky.addColorStop(0.55, "#121641"); sky.addColorStop(1, "#2a2a6a");
    ctx.fillStyle = sky; ctx.fillRect(0, 0, W, horizon + 1);
    var haze = ctx.createRadialGradient(m.x, horizon, 0, m.x, horizon, W * 0.7);
    haze.addColorStop(0, "rgba(196,178,236,0.28)"); haze.addColorStop(1, "rgba(196,178,236,0)");
    ctx.fillStyle = haze; ctx.fillRect(0, 0, W, horizon);

    // stars, twinkling slowly
    for (var i = 0; i < stars.length; i++) {
      var s = stars[i], a = 0.35 + 0.65 * (0.5 + 0.5 * Math.sin(t * s.s + s.p));
      ctx.globalAlpha = a * (1 - s.y / horizon * 0.6);
      ctx.fillStyle = "#ecebfa";
      ctx.beginPath(); ctx.arc(s.x, s.y, s.r, 0, 6.283); ctx.fill();
    }
    ctx.globalAlpha = 1;

    // the moon and its halo
    var glow = ctx.createRadialGradient(m.x, m.y, m.r * 0.8, m.x, m.y, m.r * 6);
    glow.addColorStop(0, "rgba(255,233,168,0.35)"); glow.addColorStop(0.3, "rgba(255,233,168,0.08)"); glow.addColorStop(1, "rgba(255,233,168,0)");
    ctx.fillStyle = glow; ctx.fillRect(m.x - m.r * 6, m.y - m.r * 6, m.r * 12, m.r * 12);
    var disc = ctx.createRadialGradient(m.x - m.r * 0.3, m.y - m.r * 0.3, m.r * 0.1, m.x, m.y, m.r);
    disc.addColorStop(0, "#fffaf0"); disc.addColorStop(1, "#ffe9a8");
    ctx.fillStyle = disc; ctx.beginPath(); ctx.arc(m.x, m.y, m.r, 0, 6.283); ctx.fill();
    // a few soft maria, so it reads as a moon and not a lamp
    ctx.fillStyle = "rgba(220,200,150,0.16)";
    [[-0.25, -0.1, 0.28], [0.2, 0.15, 0.2], [0.05, -0.35, 0.14]].forEach(function (c) {
      ctx.beginPath(); ctx.arc(m.x + c[0] * m.r, m.y + c[1] * m.r, c[2] * m.r, 0, 6.283); ctx.fill();
    });

    // the sea
    var sea = ctx.createLinearGradient(0, horizon, 0, H);
    sea.addColorStop(0, "#1f2560"); sea.addColorStop(0.35, "#141a4a"); sea.addColorStop(1, "#0d1030");
    ctx.fillStyle = sea; ctx.fillRect(0, horizon, W, H - horizon);

    // long swells across the whole sea, lavender and faint
    ctx.lineWidth = 1;
    for (var r = 0; r < 26; r++) {
      var d = r / 25, y = horizon + Math.pow(d, 1.8) * (H - horizon);
      ctx.strokeStyle = "rgba(196,178,236," + (0.05 + d * 0.07) + ")";
      ctx.beginPath();
      for (var x = 0; x <= W; x += 24) {
        var yy = y + Math.sin(x * (0.004 + d * 0.002) + t * (0.35 + d * 0.5) + r) * (1 + d * 5);
        if (x === 0) ctx.moveTo(x, yy); else ctx.lineTo(x, yy);
      }
      ctx.stroke();
    }

    // the moon's path on the water: broken glints that shimmer
    ctx.lineCap = "round";
    for (var g = 0; g < glints.length; g++) {
      var q = glints[g];
      var spread = 18 + q.row * W * 0.16;
      var x0 = m.x + q.off * spread + Math.sin(t * 0.8 + q.p) * (2 + q.row * 8);
      var fall = Math.exp(-Math.pow(q.off * 1.6, 2));
      var flick = 0.5 + 0.5 * Math.sin(t * q.s * 2 + q.p);
      ctx.strokeStyle = "rgba(255,240,200," + (fall * flick * (0.85 - q.row * 0.35)) + ")";
      ctx.lineWidth = 1 + q.row * 2.2;
      ctx.beginPath(); ctx.moveTo(x0 - q.len / 2, q.y); ctx.lineTo(x0 + q.len / 2, q.y); ctx.stroke();
    }

    // a small boat, crossing the horizon once every two minutes
    var bx = ((t / 120) % 1) * (W + 160) - 80, by = horizon - 1, sc = Math.max(0.8, W / 1400);
    ctx.save(); ctx.translate(bx, by + Math.sin(t * 1.3) * 0.8); ctx.scale(sc, sc);
    ctx.fillStyle = "rgba(9,11,34,0.95)";
    ctx.beginPath(); ctx.moveTo(-16, 0); ctx.lineTo(16, 0); ctx.lineTo(11, 5); ctx.lineTo(-12, 5); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(0, -1); ctx.lineTo(0, -30); ctx.lineTo(13, -3); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(-1.5, -4); ctx.lineTo(-1.5, -24); ctx.lineTo(-12, -4); ctx.closePath(); ctx.fill();
    ctx.restore();
    ctx.globalAlpha = 1;
  }

  function frame(now) {
    if (!running) return;
    draw(now);
    requestAnimationFrame(frame);
  }

  layout();
  if (still) { draw(t0 + 30000); }
  else { requestAnimationFrame(frame); }

  var resizeTimer;
  window.addEventListener("resize", function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function () { layout(); if (still) draw(t0 + 30000); }, 120);
  });
  if (!still && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      var seen = entries[0].isIntersecting;
      if (seen && !running) { running = true; requestAnimationFrame(frame); }
      if (!seen) running = false;
    }).observe(canvas);
  }
  document.addEventListener("visibilitychange", function () {
    if (still) return;
    if (document.hidden) running = false;
    else if (!running) { running = true; requestAnimationFrame(frame); }
  });
})();
