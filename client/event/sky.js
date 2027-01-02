// Fireworks on a canvas behind the letter and the closing page, where the
// game's own sky (js/newyear/fireworks.js) is not up. Written into each page by
// server/event.js, as nothing else is served once the event is over.
(function () {
  function sky(cv) {
    var c = cv.getContext('2d'), k = Math.min(1.5, window.devicePixelRatio || 1), w = 0, h = 0, last = 0, next = 0, wipe = 0, up = [], lit = [];
    var cols = [['#ffce5c', '#fff3cf'], ['#ff6a58', '#ffd98a'], ['#7fa8ff', '#eef3ff'], ['#ffdf9a', '#ffb347'], ['#d98cff', '#ffd1e4'], ['#74f0c0', '#fff3cf']];
    function fit() { w = cv.clientWidth; h = cv.clientHeight; cv.width = w * k; cv.height = h * k; c.setTransform(k, 0, 0, k, 0, 0); }
    function burst(x, y) {
      var size = Math.min(w, h) * (0.16 + Math.random() * 0.14), pair = cols[(Math.random() * cols.length) | 0], slow = Math.random() < 0.3, n = w < 700 ? 44 : 64;
      for (var i = 0; i < n; i++) {
        var z = 1 - 2 * (i + 0.5) / n, r = Math.sqrt(1 - z * z), a = i * 2.39996;
        lit.push({ x: x, y: y, px: x, py: y, vx: Math.cos(a) * r * size * 2, vy: Math.sin(a) * r * size * 2, t: 0, life: (slow ? 2.4 : 1.5) * (0.8 + Math.random() * 0.3), g: slow ? 46 : 30, col: pair[i % 3 ? 0 : 1] });
      }
    }
    function step(now) {
      if (!cv.isConnected) return;
      requestAnimationFrame(step);
      if (document.hidden || !w) { if (!w) fit(); last = now; return; }
      var dt = Math.min(0.05, (now - last) / 1000); last = now; next -= dt;
      if (next <= 0 && lit.length < 420) {
        // To either side of the page in the middle, where there is room.
        var side = Math.random() < 0.5 ? 0.03 + Math.random() * 0.24 : 0.73 + Math.random() * 0.24;
        up.push({ x: w * (w < 700 ? 0.08 + Math.random() * 0.84 : side), y: h, to: h * (0.08 + Math.random() * 0.32) });
        next = 0.5 + Math.random() * 0.9;
      }
      // The tails, wiped a good part at a time: a little every frame never quite gets to nothing.
      wipe += dt;
      if (wipe > 0.05) { c.globalCompositeOperation = 'destination-out'; c.fillStyle = 'rgba(0,0,0,' + Math.max(0.2, 1 - Math.pow(0.02, wipe)).toFixed(3) + ')'; c.fillRect(0, 0, w, h); wipe = 0; }
      if (!up.length && !lit.length) c.clearRect(0, 0, w, h);
      c.globalCompositeOperation = 'lighter'; c.lineCap = 'round';
      up = up.filter(function (s) {
        var y = s.y; s.y -= (h * 0.12 + (s.y - s.to) * 1.9) * dt;
        c.strokeStyle = 'rgba(255,205,130,0.8)'; c.lineWidth = 1.6; c.beginPath(); c.moveTo(s.x, y); c.lineTo(s.x, s.y); c.stroke();
        if (s.y > s.to) return true;
        burst(s.x, s.y); return false;
      });
      lit = lit.filter(function (s) {
        s.t += dt; if (s.t > s.life) return false;
        var drag = Math.pow(0.13, dt); s.vx *= drag; s.vy = s.vy * drag + s.g * dt;
        s.px = s.x; s.py = s.y; s.x += s.vx * dt; s.y += s.vy * dt;
        c.globalAlpha = Math.pow(1 - s.t / s.life, 0.8) * (s.t > s.life * 0.6 && Math.random() < 0.4 ? 0.3 : 1);
        c.strokeStyle = s.t < 0.09 ? '#fff' : s.col; c.lineWidth = 1.9; c.beginPath(); c.moveTo(s.px, s.py); c.lineTo(s.x, s.y + 0.1); c.stroke();
        return true;
      });
      c.globalAlpha = 1;
    }
    addEventListener('resize', fit); fit();
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    requestAnimationFrame(function (t) { last = t; step(t); });
  }
  Array.prototype.forEach.call(document.querySelectorAll('.event-sky'), sky);
})();
