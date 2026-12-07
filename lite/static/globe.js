/* WorldScope globe: an orthographic globe on a canvas (d3-geo). The AI map's links are drawn as
   raised great-circle arcs with a light travelling from the first country to the second, a numbered
   marker at the top of each arc, a soft atmosphere and a pulse on the countries in play. No WebGL,
   no tile service. Words follow <html lang> (uz, ru, en).

   const g = WSGlobe(canvas, {topo, geo, coords, names, links, colors, onLink, onCountry, compact});
   g.focusLink(i) · g.focusCountry(iso) · g.setLayer(null | {ISO3: [value, color, label]}) · g.setSigns(bool)
*/
(function () {
  "use strict";
  const TAU = Math.PI * 2;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const LANG = ["ru", "en"].includes(document.documentElement.lang) ? document.documentElement.lang : "uz";
  // what each kind of link is called, in plain words
  const WORDS_ALL = {
    uz: {conflict: "Urush", trade: "Savdo", diplomacy: "Muzokara", cooperation: "Hamkorlik", aid: "Yordam",
         pressure: "Bosim", rivalry: "Raqobat", dependence: "Qaramlik", news: "Yangilikda"},
    ru: {conflict: "Конфликт", trade: "Торговля", diplomacy: "Переговоры", cooperation: "Сотрудничество", aid: "Помощь",
         pressure: "Давление", rivalry: "Соперничество", dependence: "Зависимость", news: "В новостях"},
    en: {conflict: "Conflict", trade: "Trade", diplomacy: "Diplomacy", cooperation: "Cooperation", aid: "Aid",
         pressure: "Pressure", rivalry: "Rivalry", dependence: "Dependence", news: "In the news"},
  };
  const ICONS = {conflict: "⚔️", trade: "🚢", diplomacy: "🤝", cooperation: "🏗️", aid: "📦", pressure: "✋",
                 rivalry: "♟️", dependence: "⛓️", news: "📰"};
  const WORDS = Object.fromEntries(Object.entries(ICONS).map(([k, i]) => [k, [i, WORDS_ALL[LANG][k]]]));
  const EXPLAIN_ALL = {
    uz: {
      news: "Bu ikki davlat haqida gazetalar birga yozmoqda. Nima haqida ekanini ro'yxatdan o'qing.",
      conflict: "Bu ikki tomon o'rtasida urush yoki qattiq janjal bor.",
      trade: "Bu davlatlar bir-biriga mol sotadi va sotib oladi.",
      diplomacy: "Bu davlatlar rahbarlari uchrashib, gaplashib kelishmoqda.",
      cooperation: "Bu davlatlar birga nimadir qurmoqda yoki birga ishlamoqda.",
      aid: "Bir davlat ikkinchisiga pul, oziq-ovqat yoki dori bilan yordam bermoqda.",
      pressure: "Bir davlat ikkinchisini biror narsaga majburlamoqchi: jazo, tahdid yoki talab.",
      rivalry: "Bu davlatlar kim kuchliroq ekanida bellashmoqda.",
      dependence: "Bir davlat ikkinchisiga juda bog'liq: usiz qiynaladi.",
    },
    ru: {
      news: "Об этих двух странах пишут вместе. О чём именно — в списке.",
      conflict: "Между сторонами война или острый конфликт.",
      trade: "Эти страны продают друг другу товары и покупают их.",
      diplomacy: "Руководители этих стран встречаются и договариваются.",
      cooperation: "Эти страны что-то строят или работают вместе.",
      aid: "Одна страна помогает другой деньгами, продовольствием или лекарствами.",
      pressure: "Одна страна пытается чего-то добиться от другой: санкции, угрозы или требования.",
      rivalry: "Эти страны соперничают за влияние.",
      dependence: "Одна страна сильно зависит от другой.",
    },
    en: {
      news: "The press is writing about these two countries together. See the list for what.",
      conflict: "There is a war or a sharp confrontation between the two sides.",
      trade: "These countries sell goods to each other and buy from each other.",
      diplomacy: "The leaders of these countries are meeting and negotiating.",
      cooperation: "These countries are building something or working together.",
      aid: "One country is helping the other with money, food or medicine.",
      pressure: "One country is trying to force the other's hand: penalties, threats or demands.",
      rivalry: "These countries are competing for power and influence.",
      dependence: "One country depends heavily on the other.",
    },
  };
  const EXPLAIN = EXPLAIN_ALL[LANG];
  const UI = {
    uz: {solo: "Bosing — faqat shularni ko'rsatadi.", close: "Yopish", more: "Batafsil →",
         hintLinks: "Aylantiring, raqamni yoki davlatni bosing", hint: "Globusni aylantiring"},
    ru: {solo: "Нажмите — покажем только эти.", close: "Закрыть", more: "Подробнее →",
         hintLinks: "Вращайте, нажмите на номер или страну", hint: "Вращайте глобус"},
    en: {solo: "Click to show only these.", close: "Close", more: "Details →",
         hintLinks: "Drag to turn, tap a number or a country", hint: "Drag to turn the globe"},
  }[LANG];

  function theme() {
    const light = document.documentElement.dataset.theme === "light";
    return light
      ? {sea1: "#eef3f7", sea2: "#c9d6e1", land: "#fbf7ee", land2: "#efe6d1", hot: "#dde8f5", border: "rgba(90,80,60,.45)",
         grat: "rgba(60,80,110,.08)", rim: "rgba(80,110,150,.35)", glow: "rgba(120,160,210,.35)", text: "#1d2430",
         halo: "rgba(255,255,255,.92)", shade: "rgba(30,45,70,.16)", pill: "#ffffff", pillText: "#1d2430"}
      : {sea1: "#10243f", sea2: "#050b17", land: "#22344f", land2: "#182740", hot: "#2f4a72", border: "rgba(140,170,210,.30)",
         grat: "rgba(140,170,220,.06)", rim: "rgba(120,170,255,.45)", glow: "rgba(70,130,255,.28)", text: "#e8eef8",
         halo: "rgba(5,11,23,.85)", shade: "rgba(0,0,0,.35)", pill: "#0b1730", pillText: "#e8eef8"};
  }

  // ---------------------------------------------------------------- the globe
  window.WSGlobe = function (canvas, opt) {
    const ctx = canvas.getContext("2d");
    const geo = topojson.feature(opt.topo, opt.topo.objects.countries).features;
    const isoOf = f => opt.geo[f.properties.name];
    const byIso = {};
    for (const f of geo) { const iso = isoOf(f); if (iso) byIso[iso] = f; }
    const proj = d3.geoOrthographic().clipAngle(90).precision(0.4);
    const path = d3.geoPath(proj, ctx);
    const grat = d3.geoGraticule10();
    let W = 0, H = 0, R = 0, zoom = 1, rot = [-60, -25, 0], dragging = null, lastTouch = 0, anim = null, hover = null;
    let layer = null, signs = true, focused = -1, focusIso = null, hitSigns = [], solo = null, overSign = false;
    const involved = new Set();
    let links = [];
    function build(list) {
      involved.clear();
      links = (list || []).map((l, i) => {
        const a = opt.coords[l.from], b = opt.coords[l.to];
        if (!a || !b) return null;
        involved.add(l.from); involved.add(l.to);
        const A = [a[1], a[0]], B = [b[1], b[0]], interp = d3.geoInterpolate(A, B), dist = d3.geoDistance(A, B);
        const n = Math.max(16, Math.round(dist * 40));
        const lift = Math.min(.32, .06 + dist * .1);           // longer arcs rise higher
        const pts = d3.range(n + 1).map(k => [interp(k / n), lift * Math.sin(Math.PI * k / n)]);
        return {i, l, interp, pts, lift, mid: interp(.5), end: B, start: A};
      }).filter(Boolean);
    }
    build(opt.links);
    const co = (opt.co || []).map(c => {
      const a = opt.coords[c.from], b = opt.coords[c.to];
      return a && b ? {type: "LineString", coordinates: [[a[1], a[0]], [b[1], b[0]]]} : null;
    }).filter(Boolean);

    if (links.length) {                                       // start looking at the first link
      const m = links[0].mid; rot = [-m[0], -m[1] * .6, 0];
    } else if (opt.start) rot = [-opt.start[1], -opt.start[0] * .6, 0];

    // leave room for a side panel that covers the left of the canvas
    const cx = () => W / 2 + (opt.panel && W > 900 ? Math.min(190, opt.panel / 2) : 0);
    function size() {
      const r = canvas.getBoundingClientRect(), dpr = Math.min(2, devicePixelRatio || 1);
      W = r.width; H = r.height;
      canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      R = Math.min(W, H) * .46;
    }

    const visible = p => d3.geoDistance(p, [-rot[0], -rot[1]]) < Math.PI / 2 * .93;
    const rotate = () => d3.geoRotation(rot);
    // a point above the surface: [x, y, shown]; shown is false where the globe hides it
    function lifted(r, ll, h) {
      const q = r(ll), lam = q[0] * Math.PI / 180, phi = q[1] * Math.PI / 180;
      const x = Math.cos(phi) * Math.sin(lam), y = Math.sin(phi), z = Math.cos(phi) * Math.cos(lam), s = R * zoom * (1 + h);
      return [cx() + s * x, H / 2 - s * y, z > 0 || Math.hypot(x, y) * (1 + h) > 1.002];
    }
    const colorOf = l => l.color || (opt.colors || {})[l.type] || "#7aa7ff";
    let hoverLink = -1;

    function draw(now) {
      const t = now / 1000, th = theme(), Rz = R * zoom, X = cx(), Y = H / 2, r = rotate();
      proj.translate([X, Y]).scale(Rz).rotate(rot);
      ctx.clearRect(0, 0, W, H);
      // atmosphere: a soft glow just outside the rim
      const atm = ctx.createRadialGradient(X, Y, Rz * .96, X, Y, Rz * 1.16);
      atm.addColorStop(0, th.glow); atm.addColorStop(1, "rgba(0,0,0,0)");
      ctx.fillStyle = atm; ctx.beginPath(); ctx.arc(X, Y, Rz * 1.16, 0, TAU); ctx.fill();
      // sea, lit from the upper left
      const g = ctx.createRadialGradient(X - Rz * .35, Y - Rz * .4, Rz * .05, X, Y, Rz);
      g.addColorStop(0, th.sea1); g.addColorStop(1, th.sea2);
      ctx.beginPath(); path({type: "Sphere"}); ctx.fillStyle = g; ctx.fill();
      ctx.beginPath(); path(grat); ctx.strokeStyle = th.grat; ctx.lineWidth = .6; ctx.stroke();
      // countries
      for (const f of geo) {
        const iso = isoOf(f);
        let fill = th.land;
        if (layer) { const v = iso && layer[iso]; fill = v && v[1] ? v[1] : th.land2; }
        else if (iso && involved.has(iso)) fill = th.hot;
        if (iso && iso === focusIso) fill = th.hot;
        ctx.beginPath(); path(f);
        ctx.globalAlpha = layer && layer[iso] ? .92 : 1;
        ctx.fillStyle = fill; ctx.fill(); ctx.globalAlpha = 1;
        const on = iso && (iso === hover || iso === focusIso);
        ctx.strokeStyle = on ? "#f5c84c" : th.border; ctx.lineWidth = on ? 1.6 : .45; ctx.stroke();
      }
      // shade towards the rim so the ball reads as a ball
      const sh = ctx.createRadialGradient(X - Rz * .3, Y - Rz * .35, Rz * .2, X, Y, Rz);
      sh.addColorStop(0, "rgba(255,255,255,.06)"); sh.addColorStop(.7, "rgba(0,0,0,0)"); sh.addColorStop(1, th.shade);
      ctx.beginPath(); path({type: "Sphere"}); ctx.fillStyle = sh; ctx.fill();
      ctx.strokeStyle = th.rim; ctx.lineWidth = 1.2; ctx.stroke();
      // co-mentions: thin dashed lines on the surface
      if (!links.length && co.length) {
        ctx.setLineDash([3, 5]); ctx.strokeStyle = "rgba(150,170,200,.65)"; ctx.lineWidth = 1;
        for (const c of co) { ctx.beginPath(); path(c); ctx.stroke(); }
        ctx.setLineDash([]);
      }
      // arcs: raised above the surface, a wide faint stroke under a thin bright one
      const shown = links.filter(k => !solo || k.l.type === solo);
      ctx.lineCap = "round"; ctx.lineJoin = "round";
      for (const k of shown) {
        const color = colorOf(k.l), dim = focused >= 0 && focused !== k.i, hot = focused === k.i || hoverLink === k.i;
        const width = (k.l.width || 1.8) * (hot ? 1.5 : 1);
        k.screen = k.pts.map(([ll, h]) => lifted(r, ll, h));
        ctx.setLineDash(k.l.confidence === "low" ? [4, 6] : []);
        for (const [w, a] of [[width + 5, dim ? .04 : hot ? .28 : .14], [width, dim ? .18 : .95]]) {
          ctx.globalAlpha = a; ctx.strokeStyle = color; ctx.lineWidth = w; ctx.beginPath();
          let pen = false;
          for (const q of k.screen) {
            if (!q[2]) { pen = false; continue; }
            if (pen) ctx.lineTo(q[0], q[1]); else { ctx.moveTo(q[0], q[1]); pen = true; }
          }
          ctx.stroke();
        }
        ctx.setLineDash([]);
        if (!reduced && !dim) {                                // a comet from the first country to the second
          const f = (t * .22 + k.i * .37) % 1, n = k.screen.length - 1;
          for (let j = 0; j < 7; j++) {
            const q = k.screen[Math.max(0, Math.round((f - j * .012) * n))];
            if (!q || !q[2]) continue;
            ctx.globalAlpha = (1 - j / 7) * .9; ctx.fillStyle = j ? color : "#fff";
            ctx.beginPath(); ctx.arc(q[0], q[1], Math.max(.8, 2.6 - j * .3), 0, TAU); ctx.fill();
          }
        }
        // the two ends: a dot where it starts, a pulsing ring where it lands
        const s0 = k.screen[0], s1 = k.screen[k.screen.length - 1];
        ctx.globalAlpha = dim ? .25 : 1; ctx.fillStyle = color;
        if (s0[2]) { ctx.beginPath(); ctx.arc(s0[0], s0[1], 2.4, 0, TAU); ctx.fill(); }
        if (s1[2]) {
          ctx.beginPath(); ctx.arc(s1[0], s1[1], 3, 0, TAU); ctx.fill();
          if (!reduced && !dim) {
            const ph = (t * .8 + k.i * .21) % 1;
            ctx.globalAlpha = (1 - ph) * .7; ctx.strokeStyle = color; ctx.lineWidth = 1.2;
            ctx.beginPath(); ctx.arc(s1[0], s1[1], 3 + ph * 10, 0, TAU); ctx.stroke();
          }
        }
        ctx.globalAlpha = 1;
      }
      // a numbered marker at the top of each arc; a word next to it only where it helps
      hitSigns = [];
      const captions = [], placed = [];
      const front = shown.filter(k => k.screen && k.screen[k.screen.length >> 1][2])
        .sort((a, b) => d3.geoDistance(a.mid, [-rot[0], -rot[1]]) - d3.geoDistance(b.mid, [-rot[0], -rot[1]]));
      let labels = 0;
      for (const k of front) {
        const q = k.screen[k.screen.length >> 1], color = colorOf(k.l), dim = focused >= 0 && focused !== k.i;
        const hot = focused === k.i || hoverLink === k.i, rr = hot ? 10 : 8.5;
        ctx.globalAlpha = dim ? .35 : 1;
        ctx.fillStyle = th.pill; ctx.strokeStyle = color; ctx.lineWidth = hot ? 2.4 : 1.8;
        ctx.beginPath(); ctx.arc(q[0], q[1], rr, 0, TAU); ctx.fill(); ctx.stroke();
        ctx.fillStyle = th.pillText; ctx.font = `700 ${hot ? 10.5 : 9.5}px Inter, sans-serif`; ctx.textAlign = "center"; ctx.textBaseline = "middle";
        ctx.fillText(String(k.i + 1), q[0], q[1] + .5); ctx.textBaseline = "alphabetic";
        hitSigns.push({i: k.i, x: q[0], y: q[1], r: 14});
        const crowded = placed.some(p => Math.abs(p[0] - q[0]) < 110 && Math.abs(p[1] - q[1]) < 26);
        const wantWord = signs && WORDS[k.l.type] && !k.l.title?.includes("$") &&
          (hot || (focused < 0 && !crowded && labels < (opt.compact ? 3 : 5)));
        if (wantWord) {
          const label = `${WORDS[k.l.type][0]} ${WORDS[k.l.type][1]}`;
          ctx.font = "600 11px Inter, sans-serif"; ctx.textAlign = "left";
          const tw = ctx.measureText(label).width + 14, lx = q[0] + rr + 4, ly = q[1] - 9;
          ctx.fillStyle = th.pill; ctx.globalAlpha = dim ? .35 : .92;
          ctx.beginPath(); ctx.roundRect(lx, ly, tw, 18, 9); ctx.fill();
          ctx.strokeStyle = color; ctx.lineWidth = 1; ctx.stroke();
          ctx.fillStyle = th.pillText; ctx.fillText(label, lx + 7, ly + 12.5);
          captions.push([lx + tw / 2, q[1], tw]); placed.push([q[0] + tw / 2, q[1]]);
          labels++;
        } else placed.push(q);
        ctx.globalAlpha = 1;
      }
      // names of the countries in play
      ctx.font = "600 11px Inter, sans-serif"; ctx.textAlign = "center";
      const named = new Set([...(opt.compact && !focusIso ? [] : involved), ...(hover ? [hover] : []), ...(focusIso ? [focusIso] : [])]);
      for (const iso of named) {
        const c = opt.coords[iso]; if (!c) continue;
        const ll = [c[1], c[0]]; if (!visible(ll)) continue;
        const p = proj(ll), label = (opt.names || {})[iso] || iso;
        if (iso !== hover && captions.some(q => Math.abs(q[0] - p[0]) < q[2] / 2 + 30 && Math.abs(q[1] - p[1] - 14) < 16)) continue;
        ctx.lineWidth = 3; ctx.strokeStyle = th.halo; ctx.strokeText(label, p[0], p[1] + 15);
        ctx.fillStyle = th.text; ctx.fillText(label, p[0], p[1] + 15);
      }
      if (hover && layer && layer[hover]) {                     // the layer's value next to the pointer
        const v = layer[hover]; tip(`${(opt.names || {})[hover] || hover}: ${v[2] ?? v[0]}`);
      } else if (hoverLink >= 0) {
        const k = links.find(x => x.i === hoverLink), nm = c => (opt.names || {})[c] || c;
        tip(k ? `${hoverLink + 1}. ${nm(k.l.from)} → ${nm(k.l.to)}` : "");
      } else if (hover) tip((opt.names || {})[hover] || hover); else tip("");
    }

    // tooltip
    const tipEl = document.createElement("div"); tipEl.className = "globe-tip"; canvas.parentNode.appendChild(tipEl);
    let tipXY = [0, 0];
    function tip(text) {
      tipEl.textContent = text; tipEl.hidden = !text;
      tipEl.style.left = tipXY[0] + 14 + "px"; tipEl.style.top = tipXY[1] + 10 + "px";
    }

    // motion
    let last = performance.now(), idleSince = performance.now();
    function frame(now) {
      const dt = Math.min(.05, (now - last) / 1000); last = now;
      if (anim) {
        const k = Math.min(1, (now - anim.t0) / anim.ms), e = k < .5 ? 2 * k * k : 1 - (-2 * k + 2) ** 2 / 2;
        rot = [anim.from[0] + (anim.to[0] - anim.from[0]) * e, anim.from[1] + (anim.to[1] - anim.from[1]) * e, 0];
        zoom = anim.z0 + (anim.z1 - anim.z0) * e;
        if (k >= 1) anim = null;
      } else if (!dragging && !reduced && focused < 0 && !focusIso && now - idleSince > 3500) {
        if (!hover && !overSign) rot = [rot[0] + dt * 3.5, rot[1], 0];  // a slow turn while nobody is touching it
      }
      draw(now);
      if (!document.hidden) requestAnimationFrame(frame); else paused = true;
    }
    let paused = false;
    document.addEventListener("visibilitychange", () => { if (!document.hidden && paused) { paused = false; last = performance.now(); requestAnimationFrame(frame); } });

    function turnTo(lonlat, z = zoom) {
      let to0 = -lonlat[0];
      while (to0 - rot[0] > 180) to0 -= 360;
      while (rot[0] - to0 > 180) to0 += 360;
      anim = {from: rot.slice(), to: [to0, Math.max(-60, Math.min(60, -lonlat[1])), 0], t0: performance.now(), ms: reduced ? 1 : 900, z0: zoom, z1: z};
    }

    // input
    const pt = e => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
    if (opt.compact) canvas.style.touchAction = "pan-y";  // a finger moving up or down scrolls the page
    canvas.addEventListener("pointerdown", e => {
      dragging = {p: pt(e), rot: rot.slice(), moved: false, touch: e.pointerType === "touch"};
      canvas.setPointerCapture(e.pointerId); anim = null;
    });
    canvas.addEventListener("pointercancel", () => { dragging = null; });
    canvas.addEventListener("pointermove", e => {
      const p = pt(e); tipXY = p;
      if (dragging) {
        const dx = p[0] - dragging.p[0], dy = p[1] - dragging.p[1];
        if (Math.abs(dx) + Math.abs(dy) > 3) dragging.moved = true;
        const k = 70 / (R * zoom);
        const tilt = dragging.touch && opt.compact ? 0 : dy;
        rot = [dragging.rot[0] + dx * k * 1.6, Math.max(-75, Math.min(75, dragging.rot[1] - tilt * k * 1.6)), 0];
        idleSince = performance.now();
        return;
      }
      const ll = proj.invert(p), f = ll && d3.geoDistance(ll, [-rot[0], -rot[1]]) < Math.PI / 2 ? geo.find(f => d3.geoContains(f, ll)) : null;
      hover = f ? isoOf(f) || null : null;
      const hs = hitSigns.find(h => Math.hypot(h.x - p[0], h.y - p[1]) < h.r);
      overSign = !!hs; hoverLink = hs ? hs.i : -1;
      canvas.style.cursor = overSign || hover ? "pointer" : "grab";
    });
    canvas.addEventListener("pointerleave", () => { hover = null; overSign = false; hoverLink = -1; });
    canvas.addEventListener("pointerup", e => {
      const d = dragging; dragging = null; idleSince = performance.now();
      if (!d || d.moved) return;
      const p = pt(e), sign = hitSigns.find(h => Math.hypot(h.x - p[0], h.y - p[1]) < h.r);
      hideHint();
      if (sign) {
        const useCard = typeof opt.card === "function" ? opt.card() : opt.card;
        if (useCard) showCard(sign.i);
        if (opt.onLink && (!useCard || typeof opt.card === "function")) opt.onLink(sign.i);
        return;
      }
      if (hover && opt.onCountry) opt.onCountry(hover);
    });
    canvas.addEventListener("wheel", e => {
      e.preventDefault(); anim = null;
      zoom = Math.max(.8, Math.min(5, zoom * Math.exp(-e.deltaY * .0015)));
    }, {passive: false});
    let pinch = null;
    canvas.addEventListener("touchstart", e => { if (e.touches.length === 2) pinch = {d: Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY), z: zoom}; }, {passive: true});
    canvas.addEventListener("touchmove", e => {
      if (pinch && e.touches.length === 2) {
        const d = Math.hypot(e.touches[0].clientX - e.touches[1].clientX, e.touches[0].clientY - e.touches[1].clientY);
        zoom = Math.max(.8, Math.min(5, pinch.z * d / pinch.d)); dragging = null;
      }
    }, {passive: true});
    canvas.addEventListener("touchend", () => { pinch = null; lastTouch = performance.now(); }, {passive: true});

    // the legend: only the kinds on the globe right now; a click shows just that kind
    const box = canvas.parentNode;
    const legend = document.createElement("div"); legend.className = "globe-legend"; box.appendChild(legend);
    function paintLegend() {
      const counts = {};
      for (const k of links) if (WORDS[k.l.type] && !k.l.title?.includes("$")) counts[k.l.type] = (counts[k.l.type] || 0) + 1;
      legend.innerHTML = "";
      legend.hidden = !Object.keys(counts).length;
      for (const [type, n] of Object.entries(counts).sort((a, b) => b[1] - a[1])) {
        const b = document.createElement("button");
        b.type = "button";
        b.className = solo === type ? "solo" : solo ? "off" : "";
        b.title = EXPLAIN[type] + " " + UI.solo;
        b.innerHTML = `<i style="background:${(opt.colors || {})[type] || "#7aa7ff"}"></i>${WORDS[type][0]} ${WORDS[type][1]} · ${n}`;
        b.onclick = () => { solo = solo === type ? null : type; paintLegend(); hideHint(); };
        legend.appendChild(b);
      }
    }
    // a hint for first-time visitors, gone after six seconds or the first touch
    const hint = document.createElement("div"); hint.className = "globe-hint";
    hint.textContent = "👆 " + (links.length ? UI.hintLinks : UI.hint);
    box.appendChild(hint);
    function hideHint() { hint.classList.add("gone"); }
    setTimeout(hideHint, 6000);
    canvas.addEventListener("pointerdown", hideHint, {once: true});
    // a card that says in one breath what a sign means
    const card = document.createElement("div"); card.className = "globe-card"; card.hidden = true; box.appendChild(card);
    const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
    function showCard(i) {
      const k = links.find(x => x.i === i); if (!k) return;
      const l = k.l, w = WORDS[l.type] || ["🌍", l.type], nm = c => (opt.names || {})[c] || c;
      focused = i;
      card.innerHTML = `<button type="button" aria-label="${UI.close}">×</button>
        <span class="kind" style="background:${(opt.colors || {})[l.type] || "#d4af37"}">${w[0]} ${w[1]}</span>
        <div class="ttl">${esc(nm(l.from))} → ${esc(nm(l.to))}</div>
        <div>${esc(l.bubble || l.title || "")}</div>
        <div style="opacity:.8;margin-top:6px">💡 ${esc(EXPLAIN[l.type] || "")}</div>
        ${opt.more && opt.more(i) ? `<div style="margin-top:8px"><a href="${esc(opt.more(i))}"${/^https?:/.test(opt.more(i)) ? ' target="_blank" rel="noopener"' : ""}>${UI.more}</a></div>` : ""}`;
      card.hidden = false;
      card.querySelector("button").onclick = () => { card.hidden = true; focused = -1; idleSince = performance.now(); };
    }
    paintLegend();

    addEventListener("resize", size);
    size();
    requestAnimationFrame(frame);

    return {
      focusLink(i) { const k = links.find(x => x.i === i); focused = i; if (k) turnTo(k.mid, Math.max(zoom, 1.4)); },
      clearFocus() { focused = -1; focusIso = null; idleSince = performance.now(); },
      focusCountry(iso, z = 1.5) { focusIso = iso; const f = byIso[iso]; if (f) turnTo(d3.geoCentroid(f), z); },
      setLayer(v) { layer = v; },
      setLinks(list) { build(list); focused = -1; solo = null; card.hidden = true; paintLegend(); },
      setSigns(v) { signs = v; },
    };
  };
})();
