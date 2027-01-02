/* BATTLE_CHECK: only ever in the simulator's copy of the app (ios.yml). It
   leaves the ads out, starts a small battle once the title is up, and writes
   how it goes along the top of the screen for the pictures. */
(function () {
  var errs = [], frames = 0, fps = 0, t0 = Date.now(), sent = 0, began = 0;
  addEventListener('error', function (e) { errs.push(String(e.message)); });
  addEventListener('unhandledrejection', function (e) { errs.push('promise: ' + String((e.reason && e.reason.message) || e.reason)); });
  var cap = window.Capacitor;
  if (cap && cap.isPluginAvailable) { var was = cap.isPluginAvailable.bind(cap); cap.isPluginAvailable = function (n) { return n !== 'AdMob' && was(n); }; }
  (function tick() { frames++; requestAnimationFrame(tick); })();
  setInterval(function () {
    fps = frames; frames = 0;
    var now = Math.round((Date.now() - t0) / 1000);
    if (window.__title && window.__net && !sent && now > 50) {
      sent = now;
      try {
        window.__net.send({ t: 'custom', classId: 'fletcher', allies: 2, enemies: 3, allyClasses: ['fletcher', 'cleveland'], enemyClasses: ['fubuki', 'mogami', 'kongo'], mapId: 'open_ocean', name: 'Captain' });
      } catch (e) { errs.push('send: ' + e.message); }
    }
    if (window.__battle && !began) began = now;
    var el = document.getElementById('battle-check');
    if (!el && document.body) {
      el = document.createElement('div'); el.id = 'battle-check';
      el.style.cssText = 'position:fixed;left:30%;top:0;z-index:99999;background:#000;color:#0f0;font:11px monospace;padding:2px 6px;pointer-events:none;max-width:60%';
      document.body.appendChild(el);
    }
    if (el) el.textContent = now + 's ' + innerWidth + 'x' + innerHeight + ' title:' + !!window.__title + ' asked:' + sent + ' battle:' + began + ' fps:' + fps + ' errors:' + errs.length + ' ' + errs.slice(0, 3).join(' | ').slice(0, 220);
  }, 1000);
})();
