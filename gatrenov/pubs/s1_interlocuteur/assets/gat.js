/* GhattRenov — moteur d'habillage (HyperFrames + GSAP, rendu image par image) au style de la vidéo de référence
   (analyse/style_reference.md). Tout le minutage vient de window.SPEC (kit_gat/compose.py, d'après les mots de la voix) ; ce fichier
   ne fait que dessiner et animer. Règles (pièges des autres moteurs) : jamais tl.call() ni minuterie, aucun Math.random ; tout
   fromTo après t = 0 porte immediateRender:false ; la PREMIÈRE animation d'un élément pose son état de départ dès la construction
   (un élément qui arrive plus tard est invisible avant) ; on n'anime que transformations, opacité, flou et attributs SVG. */
(function () {
  var W = 1080, H = 1920, NS = "http://www.w3.org/2000/svg", tl, C = {}, TH = {}, OV, UID = 0;
  var PENT = [[150, 6], [294, 110], [294, 324], [6, 324], [6, 110]];          // emblème « maison » (viewBox 0 0 300 330)

  function el(tag, cls, parent, style, html) {
    var e = document.createElement(tag); if (cls) e.className = cls;
    if (style) for (var k in style) e.style[k] = style[k];
    if (html !== undefined) e.innerHTML = html;
    if (parent) parent.appendChild(e); return e;
  }
  function sv(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e); return e;
  }
  function F(target, from, to, t, noinit) {
    to.immediateRender = false;
    if (!noinit) {
      var els = (target && target.length !== undefined && !target.nodeType) ? Array.prototype.slice.call(target) : [target];
      if (els.length && els.every(function (e) { return e && !e.__fi; })) { gsap.set(target, from); els.forEach(function (e) { e.__fi = 1; }); }
    }
    return tl.fromTo(target, from, to, t);
  }
  function span(node, t0, t1) {                       // visible de t0 à t1 seulement
    gsap.set(node, { autoAlpha: 0 }); tl.set(node, { autoAlpha: 1 }, Math.max(0, t0)); if (t1 !== undefined) tl.set(node, { autoAlpha: 0 }, t1);
  }
  function inn(node, t, o) {                           // arrivée douce : léger glissement + flou qui se dissipe
    o = o || {};
    F(node, { opacity: 0, y: o.y0 === undefined ? 18 : o.y0, x: o.x0 || 0, scale: o.s0 || 1, filter: "blur(" + (o.b0 === undefined ? 8 : o.b0) + "px)" },
      { opacity: 1, y: 0, x: 0, scale: 1, filter: "blur(0px)", duration: o.d || 0.42, ease: o.ease || "power3.out" }, t);
  }
  function out(node, t, o) {
    o = o || {};
    F(node, { opacity: 1, filter: "blur(0px)" }, { opacity: 0, y: o.y || 0, filter: "blur(" + (o.b || 8) + "px)", duration: o.d || 0.28, ease: "power2.in" }, t);
  }
  function roll(node, v0, v1, t, d, fmt) {
    var o = { v: v0 }; node.textContent = fmt(v0);
    tl.fromTo(o, { v: v0 }, { v: v1, duration: d || 0.6, ease: "power2.out", immediateRender: false, onUpdate: function () { node.textContent = fmt(o.v); } }, t);
  }
  function eur(v) { return String(Math.round(v / 100) * 100).replace(/\B(?=(\d{3})+(?!\d))/g, " "); }
  function pentPath(x, y, w) {
    var k = w / 300; return "M" + PENT.map(function (p) { return (x + p[0] * k).toFixed(1) + " " + (y + p[1] * k).toFixed(1); }).join(" L") + " Z";
  }

  /* ---------- icônes (viewBox 64, au trait) ---------- */
  var IC = {
    maison: "M10 30 32 12l22 18M16 26v26h32V26M27 52V38h10v14",
    banque: "M8 24 32 10l24 14zM14 28v18M26 28v18M38 28v18M50 28v18M8 52h48",
    sablier: "M18 8h28M18 56h28M22 8c0 14 20 16 20 24S22 42 22 56M42 8c0 14-20 16-20 24s20 10 20 24",
    user: "M32 30a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM14 54c2-10 9-16 18-16s16 6 18 16",
    doc: "M16 6h22l10 10v42H16zM38 6v10h10M23 30h18M23 38h18M23 46h11",
    cal: "M10 14h44v40H10zM10 26h44M21 8v12M43 8v12M20 36h6M30 36h6M40 36h6M20 45h6",
    cle: "M24 40a12 12 0 1 1 8.5-3.5L56 13M46 23l6 6M40 29l5 5",
    eclair: "M37 6 15 36h15l-4 22 23-31H35z",
    goutte: "M32 8C24 20 16 30 16 40a16 16 0 0 0 32 0C48 30 40 20 32 8z",
    mur: "M8 14h48v36H8zM8 26h48M8 38h48M24 14v12M40 14v12M16 26v12M32 26v12M48 26v12M24 38v12M40 38v12",
    loupe: "M28 44a16 16 0 1 0 0-32 16 16 0 0 0 0 32zM40 40l14 14",
    check: "M14 33l11 11 25-25",
    bouclier: "M32 6 52 14v16c0 13-9 22-20 28C21 52 12 43 12 30V14zM23 31l7 7 12-13",
    tel: "M22 6h20a4 4 0 0 1 4 4v44a4 4 0 0 1-4 4H22a4 4 0 0 1-4-4V10a4 4 0 0 1 4-4zM28 50h8",
    euro: "M46 16a18 18 0 1 0 0 32M12 28h26M12 36h26"
  };
  function icon(name, size, color, sw) {
    return '<svg viewBox="0 0 64 64" width="' + size + '" height="' + size + '" fill="none" stroke="' + color + '" stroke-width="' + (sw || 5) +
      '" stroke-linecap="round" stroke-linejoin="round"><path d="' + IC[name] + '"/></svg>';
  }

  /* ---------- emblème (provisoire : aucun logo fourni) ---------- */
  function emblem(parent, x, y, w, fill, ink) {
    var s = sv("svg", { viewBox: "0 0 300 330", width: w, height: w * 1.1, "class": "emb", style: "left:" + x + "px;top:" + y + "px" }, parent);
    var g = sv("g", {}, s);
    sv("path", { d: pentPath(0, 0, 300), fill: fill }, g);
    [["l1", 205], ["l2", 281]].forEach(function (l) {
      var t = sv("text", { x: 150, y: l[1], "text-anchor": "middle", fill: ink, "font-family": "Mont", "font-weight": 800, "font-size": 68, "letter-spacing": 2 }, g);
      t.textContent = (TH.logo || {})[l[0]] || "";
    });
    return { svg: s, g: g };
  }

  /* ---------- logo-fenêtre (ouverture et pivot « GhattRenov prend en charge… ») ----------
     o : t0, t1, temb (arrivée de l'emblème ; absent = déjà là), twipe (les bandes balaient l'emblème : la vidéo apparaît dans sa
     forme), tmask (la forme grandit), tfull (plein cadre), w (largeur de l'emblème), cy (centre vertical) */
  function logo(o) {
    var lay = el("div", "lay", OV); span(lay, o.t0, o.tfull);
    var w = o.w || 460, h = w * 1.1, x = (W - w) / 2, y = (o.cy || 900) - h / 2, id = "lg" + (UID++);
    var cov = sv("svg", { "class": "cover", viewBox: "0 0 " + W + " " + H, width: W, height: H }, lay);
    var g = sv("g", {}, cov);
    sv("path", { d: "M-30000 -30000 H31080 V31920 H-30000 Z " + pentPath(x, y, w), fill: C.nuit, "fill-rule": "evenodd" }, g);
    gsap.set(g, { svgOrigin: "540 " + (y + h * 0.62).toFixed(0) });
    F(g, { scale: 1 }, { scale: 16, duration: o.tfull - o.tmask, ease: "power3.in" }, o.tmask);
    // emblème posé sur le trou, effacé de haut en bas par une bande blanche puis une bande claire (comme la référence)
    var e = emblem(lay, x, y, w, C.accent, C.nuit);
    var defs = sv("defs", {}, e.svg);
    var cp = sv("clipPath", { id: id + "c" }, defs); var cr = sv("rect", { x: -10, y: 0, width: 320, height: 400 }, cp);
    var pp = sv("clipPath", { id: id + "p" }, defs); sv("path", { d: pentPath(0, 0, 300) }, pp);
    e.g.setAttribute("clip-path", "url(#" + id + "c)");
    var bands = sv("g", { "clip-path": "url(#" + id + "p)" }, e.svg);
    var b1 = sv("rect", { x: -10, y: -46, width: 320, height: 46, fill: "#ffffff" }, bands);     // la bande blanche suit le bord de l'effacement,
    var b2 = sv("rect", { x: -10, y: -82, width: 320, height: 36, fill: "#eef6c2" }, bands);     // la claire juste au-dessus (comme la référence)
    var dw = o.tmask - o.twipe;
    F(cr, { attr: { y: 0 } }, { attr: { y: 340 }, duration: dw, ease: "power1.inOut" }, o.twipe);
    F(b1, { attr: { y: -46 } }, { attr: { y: 340 }, duration: dw, ease: "power1.inOut" }, o.twipe);
    F(b2, { attr: { y: -82 } }, { attr: { y: 304 }, duration: dw, ease: "power1.inOut" }, o.twipe);
    tl.set(e.svg, { autoAlpha: 0 }, o.tmask);                                    // plus rien de l'emblème : la forme est une fenêtre
    if (o.temb !== undefined) {
      F(e.svg, { opacity: 0, scale: 0.82, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "power3.out" }, o.temb);
    } else {
      F(e.svg, { scale: 0.94 }, { scale: 1, duration: Math.max(0.2, o.twipe - o.t0), ease: "power2.out" }, o.t0, true);
    }
  }

  /* ---------- capitales fines espacées ----------
     o : t0, t1, lines [{tx, t, size, w}], y (centre du bloc), size (px), w (graisse), voile (fond sombre doux pour un mur blanc) */
  function label(o) {
    var lay = el("div", "lay", OV); span(lay, o.t0, o.t1);
    var size = o.size || 52, n = o.lines.length, hh = n * size * 1.32, y = (o.y || 1150) - hh / 2;
    if (o.voile !== false) {
      var va = o.voile || 0.66;                         // voile assez dense pour un mur blanc ou un rendu 3D clair
      var v = el("div", "voile", lay, { top: (y - 300) + "px", height: (hh + 600) + "px",
        background: "radial-gradient(ellipse 900px " + (hh / 2 + 260) + "px at 50% 50%, rgba(8,14,24," + va + ") 0%, rgba(8,14,24," + (va * 0.7) + ") 40%, rgba(8,14,24,0) 100%)" });
      F(v, { opacity: 0 }, { opacity: 1, duration: 0.35, ease: "power1.out" }, o.lines[0].t - 0.1);
      F(v, { opacity: 1 }, { opacity: 0, duration: 0.3, ease: "power1.in" }, o.t1 - 0.3);
    }
    var box = el("div", "lab ombre", lay, { top: y + "px", fontSize: size + "px", fontWeight: o.w || 400, color: o.color || "#fff" });
    o.lines.forEach(function (l) {
      var s = el("span", "ln", box, { fontSize: (l.size || size) + "px", fontWeight: l.w || o.w || 400, letterSpacing: l.ls || "" }, l.tx);
      inn(s, l.t, { y0: 14, b0: 10, d: 0.5 });
    });
    out(box, o.t1 - 0.3, { d: 0.3, b: 10 });
  }

  /* ---------- pastille (notification d'un corps de métier en attente) ---------- */
  function chip(o) {
    var lay = el("div", "lay", OV); span(lay, o.t0, o.t1);
    var c = el("div", "chip", lay, { top: (o.y || 1180) + "px" },
      '<div class="ic">' + icon(o.icon || "sablier", 52, C.orange, 5) + '</div><div class="tx"><b>' + o.title + '</b><span>' + o.sub + '</span></div>');
    F(c, { opacity: 0, y: 50, scale: 0.94, filter: "blur(6px)" }, { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.42, ease: "back.out(1.4)" }, o.t0 + 0.05);
    out(c, o.t1 - 0.22, { d: 0.2, y: -20 });
  }

  /* ---------- étiquettes AVANT / APRÈS (le rideau est dans la bande image : kit_gat/bake.py « reveal ») ---------- */
  function tags(o) {
    var lay = el("div", "lay", OV); span(lay, o.t0, o.t1);
    var av = el("div", "tag", lay, { right: "80px" }, "AVANT"), ap = el("div", "tag", lay, { left: "80px" }, "APRÈS");
    inn(av, o.t0 + 0.1, { y0: -10 }); out(av, o.trev + o.drev * 0.72, { d: 0.18 });
    inn(ap, o.trev + o.drev * 0.25, { y0: -10 }); out(ap, o.t1 - 0.25, { d: 0.22 });
  }

  /* ---------- téléphone ---------- */
  var SCREENS = {}, SW = 568;
  var STATUS = '<span>9:41</span><span><i style="width:30px;height:14px"></i><i style="width:20px;height:14px;border-radius:7px"></i><i style="width:40px;height:18px;border-radius:5px"></i></span>';
  function phone(o) {
    var lay = el("div", "lay", OV); span(lay, o.t0, o.t1);
    var hand, wob, scr, sc, tilt;
    if (o.hand) {
      /* vraie main (plan Mixkit 42636 détouré, gatrenov/outils/main_tel.py) : l'écran dessiné est posé en perspective (matrix3d)
         SOUS le calque de la main ; le cadre noir du téléphone le borde et l'encoche reste visible (comme la référence) */
      var hd = o.hand; SW = hd.sw; sc = o.scale || 1; tilt = o.tilt || 0;
      hand = el("div", "lay", lay, { transformOrigin: hd.pivot[0] + "px " + hd.pivot[1] + "px" });
      wob = el("div", "lay", hand, { transformOrigin: hd.pivot[0] + "px " + hd.pivot[1] + "px" });
      scr = el("div", "ph-scr", wob, { position: "absolute", left: 0, top: 0, width: hd.sw + "px", height: hd.sh + "px", borderRadius: 0,
        transformOrigin: "0 0", transform: "matrix3d(" + hd.m3d.join(",") + ")" });
      el("div", "ph-st", scr, { padding: "4px 48px 0 58px" }, STATUS);
      el("img", null, wob, { position: "absolute", left: 0, top: 0, width: W + "px", height: H + "px" }).src = hd.src;
    } else {
      var pw = o.w || 640, ph = Math.round(pw * 2.06), px = (W - pw) / 2, py = o.y || 330; SW = pw - 32; sc = o.scale || 1.1; tilt = o.tilt || -2;
      hand = el("div", "ph", lay, { left: px + "px", top: py + "px", width: pw + "px", height: ph + "px" });
      wob = el("div", "lay", hand);
      el("div", "ph-sh", wob);
      var body = el("div", "ph-body", wob);
      scr = el("div", "ph-scr", body);
      el("div", "ph-st", scr, null, STATUS);
      el("div", "ph-isl", scr); el("div", "ph-glare", scr);
    }
    // arrivée / sortie
    var en = o.enter || "up", ex = o.exit || "up";
    if (en === "up") F(hand, { y: 1350, scale: sc, rotation: tilt + 9, filter: "blur(10px)" }, { y: 0, rotation: tilt, filter: "blur(0px)", duration: 0.6, ease: "power3.out" }, o.t0);
    else if (en === "zoom") F(hand, { scale: sc * 1.55, opacity: 0, rotation: tilt, filter: "blur(18px)" }, { scale: sc, opacity: 1, filter: "blur(0px)", duration: 0.5, ease: "power3.out" }, o.t0);
    else gsap.set(hand, { rotation: tilt, scale: sc });
    if (ex === "up") F(hand, { y: 0, filter: "blur(0px)" }, { y: -1500, filter: "blur(12px)", duration: 0.32, ease: "power2.in" }, o.t1 - 0.32);
    else if (ex === "down") F(hand, { y: 0, filter: "blur(0px)" }, { y: 1500, filter: "blur(12px)", duration: 0.32, ease: "power2.in" }, o.t1 - 0.32);
    else if (ex === "zoom") F(hand, { scale: sc, opacity: 1, filter: "blur(0px)" }, { scale: sc * 1.8, opacity: 0, filter: "blur(16px)", duration: 0.32, ease: "power2.in" }, o.t1 - 0.32);
    // tenu à la main : léger balancement déterministe
    var k = 0;
    for (var t = o.t0 + 0.3; t < o.t1 - 0.3; t += 0.9, k++) {
      tl.to(wob, { x: 5 * Math.sin(k * 1.7), y: 8 * Math.sin(k * 2.3 + 1), rotation: 0.55 * Math.sin(k * 1.1 + 2), duration: 0.9, ease: "sine.inOut" }, t);
    }
    // écrans : chacun glisse depuis la droite (navigation d'app), le précédent recule
    var prev = null;
    o.screens.forEach(function (s, i) {
      var d = el("div", "scr", scr); scr.insertBefore(d, scr.querySelector(".ph-st"));
      span(d, s.t0, s.t1 + 0.4);
      if (i > 0) {
        F(d, { xPercent: 100 }, { xPercent: 0, duration: 0.38, ease: "power3.inOut" }, s.t0);
        if (prev) F(prev, { xPercent: 0, opacity: 1 }, { xPercent: -28, opacity: 0.4, duration: 0.38, ease: "power3.inOut" }, s.t0);
      }
      SCREENS[s.kind](d, s); prev = d;
    });
  }

  function hdr(d, title, sub) { el("h1", null, d, null, title); if (sub) el("div", "sub", d, null, sub); }
  function row(d, ic, name, small, right, style) {
    return el("div", "row", d, style || null, '<div class="ic">' + icon(ic, 40, C.bleu, 5) + '</div><div class="nm">' + name +
      (small ? "<small>" + small + "</small>" : "") + "</div>" + (right || ""));
  }

  /* hook : ce que coûte le retard (loyer + crédit chaque mois, 4 mois, 6 000 – 10 000 €, dans aucun devis)
     s.simple (script 3) : loyer + crédit prélevés chaque mois de travaux en trop, les deux en même temps (tMois, tEnsemble) — aucun chiffre */
  SCREENS.banque = function (d, s) {
    hdr(d, "Mon budget", "Prélèvements du mois");
    el("h2", null, d, null, "Chaque mois");
    var r1 = row(d, "maison", "Loyer", "Prélèvement", '<span class="pill ko">−</span>');
    var r2 = row(d, "banque", "Crédit immobilier", "Prélèvement", '<span class="pill ko">−</span>');
    inn(r1, s.tLoyer, { x0: 60, y0: 0 }); inn(r2, s.tCredit, { x0: 60, y0: 0 });
    if (s.simple) {
      var cs = el("div", "card", null, { marginTop: "26px" }); d.insertBefore(cs, d.querySelector("h2"));   // les mois en haut : ils arrivent avant le loyer
      el("div", null, cs, { fontSize: "30px", fontWeight: 800 }, "Travaux en retard");
      var mr = el("div", null, cs, { display: "flex", gap: "14px", margin: "20px 0 4px" }), mp = [];
      for (var q = 1; q <= 5; q++) mp.push(el("div", null, mr, { width: "80px", height: "62px", borderRadius: "16px", background: "#eef1f5", color: C.gris,
        fontSize: "25px", fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center" }, "M" + q));
      inn(cs, s.tMois - 0.25, { y0: 40 });
      mp.forEach(function (p, j) {
        F(p, { backgroundColor: "#eef1f5", color: C.gris }, { backgroundColor: C.rouge, color: "#ffffff", duration: 0.18, ease: "power2.out" }, s.tMois + j * 0.16);
      });
      [r1, r2].forEach(function (r) {
        F(r, { boxShadow: "0 2px 10px rgba(16,32,44,0.06)" }, { boxShadow: "0 0 0 4px " + C.rouge + ", 0 10px 26px rgba(216,70,63,0.25)", duration: 0.2 }, s.tEnsemble);
        F(r.querySelector(".pill"), { scale: 1 }, { scale: 1.35, duration: 0.16, yoyo: true, repeat: 3, ease: "sine.inOut" }, s.tEnsemble);
      });
      var tg = el("div", null, d, { position: "absolute", left: "60px", right: "60px", top: "860px", padding: "20px 10px", border: "6px solid " + C.rouge, borderRadius: "22px",
        color: C.rouge, fontSize: "36px", fontWeight: 900, textAlign: "center", textTransform: "uppercase", letterSpacing: "0.06em", transform: "rotate(-4deg)" }, "Les deux en même temps");
      F(tg, { opacity: 0, scale: 1.7, rotation: -4 }, { opacity: 1, scale: 1, rotation: -4, duration: 0.24, ease: "power4.in" }, s.tEnsemble + 0.1);
      return;
    }
    var card = el("div", "card", d, { marginTop: "26px" });
    el("div", null, card, { fontSize: "30px", fontWeight: 800 }, "Retard de chantier");
    var ms = el("div", null, card, { display: "flex", gap: "14px", alignItems: "center", margin: "20px 0 8px" });
    var pills = [];
    for (var i = 1; i <= 4; i++) pills.push(el("div", null, ms, { width: "80px", height: "62px", borderRadius: "16px", background: "#eef1f5", color: C.gris,
      fontSize: "25px", fontWeight: 800, display: "flex", alignItems: "center", justifyContent: "center" }, "M" + i));
    var nb = el("div", null, ms, { marginLeft: "8px", fontSize: "30px", fontWeight: 800, color: C.rouge, whiteSpace: "nowrap" }, "4 mois");
    inn(card, s.tRetard, { y0: 40 });
    pills.forEach(function (p, j) {
      F(p, { backgroundColor: "#eef1f5", color: C.gris, scale: 1 }, { backgroundColor: C.rouge, color: "#ffffff", scale: 1, duration: 0.18, ease: "power2.out" }, s.tMois + j * 0.11);
    });
    inn(nb, s.tMois + 0.42, { x0: -10, y0: 0, d: 0.3 });
    el("div", null, card, { fontSize: "24px", fontWeight: 700, color: C.gris, marginTop: "26px", textTransform: "uppercase", letterSpacing: "0.12em" }, "Surcoût");
    var big = el("div", null, card, { fontSize: "60px", fontWeight: 900, color: C.rouge, letterSpacing: "-0.02em", whiteSpace: "nowrap", marginTop: "4px" });
    var a = el("span", null, big), m = el("span", null, big, null, " – "), b = el("span", null, big), e = el("span", null, big, null, " €");
    roll(a, 0, 6000, s.t6, 0.45, eur); roll(b, 6000, 10000, s.t10, 0.5, eur);
    inn(a, s.t6 - 0.02, { y0: 10, d: 0.25 }); inn(m, s.t10 - 0.05, { y0: 0, d: 0.2 }); inn(b, s.t10 - 0.02, { y0: 10, d: 0.25 }); inn(e, s.t6 - 0.02, { y0: 10, d: 0.25 });
    var st = el("div", null, d, { position: "absolute", left: "60px", right: "60px", top: "1000px", padding: "20px 10px", border: "6px solid " + C.rouge, borderRadius: "22px",
      color: C.rouge, fontSize: "38px", fontWeight: 900, textAlign: "center", textTransform: "uppercase", letterSpacing: "0.06em", transform: "rotate(-4deg)" }, "Dans aucun devis");
    F(st, { opacity: 0, scale: 1.7, rotation: -4 }, { opacity: 1, scale: 1, rotation: -4, duration: 0.24, ease: "power4.in" }, s.tDevis);
  };

  /* problème : le devis où un poste manque */
  SCREENS.devis = function (d, s) {
    hdr(d, "Devis travaux", "Rénovation");
    el("h2", null, d, null, "Postes");
    var names = s.rows || ["Démolition", "Plomberie", "Électricité", "Placo", "Carrelage", "Peinture"], wid = [62, 78, 70, 54, 84, 46];
    var after = s.after === undefined ? 2 : s.after, RH = 104, rows = [];
    var top0 = 330;
    names.forEach(function (n, i) {
      var r = el("div", "row", d, { position: "absolute", left: "34px", right: "34px", top: (top0 + i * RH) + "px", height: "90px", margin: 0 },
        '<div class="nm" style="font-size:29px">' + n + '</div><div class="bar" style="width:' + wid[i % wid.length] * 2 + 'px"></div>');
      inn(r, s.tin + i * 0.07, { x0: 40, y0: 0, d: 0.32 });
      rows.push(r);
      if (i > after) F(r, { y: 0 }, { y: RH, duration: 0.35, ease: "power3.inOut" }, s.tOubli - 0.05);
    });
    var miss = el("div", "row", d, { position: "absolute", left: "34px", right: "34px", top: (top0 + (after + 1) * RH) + "px", height: "90px", margin: 0,
      background: "#fff6f5", boxShadow: "none", border: "4px dashed " + C.rouge },
      '<div class="nm" style="font-size:29px;color:' + C.rouge + '">Poste oublié</div><div style="font-size:46px;font-weight:900;color:' + C.rouge + '">?</div>');
    F(miss, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, s.tOubli + 0.18);
    F(miss, { scale: 1 }, { scale: 1.05, duration: 0.25, ease: "sine.inOut", yoyo: true, repeat: 3 }, s.tOubli + 0.55);
  };

  /* solution : l'app GhattRenov — un seul interlocuteur, un seul devis, un seul planning (s.items = [[icône, texte, instant]…] : autre liste ;
     s.ph = hauteur de la photo) */
  function appHead(d, sub) {
    var hd = el("div", null, d, { display: "flex", alignItems: "center", gap: "18px" });
    var es = sv("svg", { viewBox: "0 0 300 330", width: 64, height: 70 }, hd); sv("path", { d: pentPath(0, 0, 300), fill: C.nuit }, es);
    sv("path", { d: "M70 300 V180 H230 V300", fill: "none", stroke: C.accent, "stroke-width": 30 }, es);
    el("div", null, hd, null, '<div style="font-size:40px;font-weight:800">GhattRenov</div><div class="sub" style="margin:0">' + sub + "</div>");
  }
  SCREENS.app = function (d, s) {
    appHead(d, "Votre rénovation");
    var ph = el("div", "card", d, { marginTop: "26px", padding: 0, height: (s.ph || 330) + "px", overflow: "hidden" });
    el("img", null, ph, { width: "100%", height: "100%", objectFit: "cover", display: "block" }).src = s.photo;
    el("div", "pill bl", ph, { position: "absolute", left: "20px", top: "20px", background: "rgba(255,255,255,0.92)" }, "Votre chantier");
    var items = s.items || [["user", "Un seul interlocuteur", s.tA], ["doc", "Un seul devis", s.tB], ["cal", "Un seul planning", s.tC]];
    items.forEach(function (it, i) {
      var r = row(d, it[0], it[1], null, '<div class="ok" style="width:52px;height:52px;border-radius:26px;background:' + C.vert +
        ';display:flex;align-items:center;justify-content:center">' + icon("check", 34, "#fff", 8) + "</div>", { marginTop: i ? "0" : "26px" });
      inn(r, it[2] - 0.05, { x0: 70, y0: 0, d: 0.36 });
      var ok = r.querySelector(".ok");
      F(ok, { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.5)" }, it[2] + 0.22);
      F(r, { boxShadow: "0 2px 10px rgba(16,32,44,0.06)" }, { boxShadow: "0 0 0 4px " + C.bleu + ", 0 10px 26px rgba(31,91,215,0.25)", duration: 0.25 }, it[2] + 0.05);
      if (i < items.length - 1) F(r, { boxShadow: "0 0 0 4px " + C.bleu + ", 0 10px 26px rgba(31,91,215,0.25)" }, { boxShadow: "0 2px 10px rgba(16,32,44,0.06)", duration: 0.25 }, items[i + 1][2] + 0.05);
    });
  };

  /* un seul interlocuteur : la fiche du chef de projet (tIn), puis « du premier rendez-vous à la fin » (tSeul : pastille « Unique ») */
  SCREENS.contact = function (d, s) {
    appHead(d, "Votre interlocuteur");
    var card = el("div", "card", d, { marginTop: "30px", textAlign: "center", padding: "40px 26px 34px" });
    var av = el("div", null, card, { width: "190px", height: "190px", borderRadius: "95px", margin: "0 auto", background: "#e6edfc",
      display: "flex", alignItems: "center", justifyContent: "center" }, icon("user", 120, C.bleu, 4));
    el("div", null, card, { fontSize: "38px", fontWeight: 800, marginTop: "24px" }, "Votre chef de projet");
    el("div", null, card, { fontSize: "27px", color: C.gris, fontWeight: 500, marginTop: "6px" }, "Du premier rendez-vous à la fin");
    var un = el("div", "pill ok", card, { marginTop: "22px", fontSize: "26px", padding: "10px 22px" }, "Un seul interlocuteur");
    var bt = el("div", null, d, { display: "flex", gap: "16px", marginTop: "8px" });
    el("div", "btn", bt, { flex: 1 }, "Appeler"); el("div", "btn", bt, { flex: 1, background: "#e6edfc", color: C.bleu }, "Message");
    inn(av, (s.tIn || s.t0) + 0.05, { y0: 0, s0: 0.7, d: 0.4, ease: "back.out(1.8)" });
    F(un, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.5)" }, s.tSeul);
  };

  /* estimation gratuite sous 48 h (après le clic sur « En savoir plus ») : tGrat, t48, tSans (facultatif) */
  SCREENS.estim = function (d, s) {
    appHead(d, "Votre estimation");
    var card = el("div", "card", d, { marginTop: "30px", padding: "36px 30px" });
    el("div", null, card, { fontSize: "24px", fontWeight: 700, color: C.gris, textTransform: "uppercase", letterSpacing: "0.12em" }, "Estimation");
    var gr = el("div", null, card, { fontSize: "62px", fontWeight: 900, color: C.vert, marginTop: "6px" }, "Gratuite");
    var tm = el("div", null, card, { display: "flex", alignItems: "center", gap: "20px", marginTop: "30px" });
    var ring = sv("svg", { viewBox: "0 0 100 100", width: 120, height: 120 }, tm);
    sv("circle", { cx: 50, cy: 50, r: 42, fill: "none", stroke: "#e3e8ef", "stroke-width": 10 }, ring);
    var arc = sv("circle", { cx: 50, cy: 50, r: 42, fill: "none", stroke: C.bleu, "stroke-width": 10, "stroke-linecap": "round",
      "stroke-dasharray": 264, "stroke-dashoffset": 264, transform: "rotate(-90 50 50)" }, ring);
    var h = el("div", null, tm, null, '<div style="font-size:24px;font-weight:700;color:' + C.gris + ';text-transform:uppercase;letter-spacing:.12em">Réponse</div>' +
      '<div style="font-size:64px;font-weight:900;color:' + C.encre + '">sous 48 h</div>');
    inn(gr, s.tGrat, { y0: 20, s0: 0.9, d: 0.35, ease: "back.out(1.8)" });
    inn(h, s.t48 - 0.05, { x0: 30, y0: 0, d: 0.32 });
    F(arc, { attr: { "stroke-dashoffset": 264 } }, { attr: { "stroke-dashoffset": 0 }, duration: 0.7, ease: "power2.out" }, s.t48);
    if (s.tSans !== undefined) {
      var sa = el("div", "row", d, { marginTop: "6px" }, '<div class="ic" style="background:#e2f4ea">' + icon("check", 40, C.vert, 6) +
        '</div><div class="nm">Sans engagement</div>');
      inn(sa, s.tSans, { x0: 60, y0: 0, d: 0.32 });
    }
  };

  /* un budget qui explose : prévu (bleu) puis réel (rouge) qui déborde — aucun chiffre (tPrevu, tExplose) */
  SCREENS.budget = function (d, s) {
    hdr(d, "Budget travaux", "Rénovation");
    var card = el("div", "card", d, { marginTop: "30px", padding: "32px 28px" });
    function bar(lbl, col) {
      el("div", null, card, { fontSize: "26px", fontWeight: 700, color: C.gris, marginTop: "18px", textTransform: "uppercase", letterSpacing: "0.1em" }, lbl);
      var b = el("div", null, card, { height: "46px", borderRadius: "14px", background: "#eef1f5", marginTop: "12px", position: "relative", overflow: "visible" });
      return el("div", null, b, { position: "absolute", left: 0, top: 0, bottom: 0, width: "100%", borderRadius: "14px", background: col, transformOrigin: "0 50%" });
    }
    var p = bar("Prévu", C.bleu), r = bar("En cours de chantier", C.rouge);
    gsap.set(p, { width: "62%" });
    F(p, { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power2.out" }, s.tPrevu);
    F(r, { scaleX: 0 }, { scaleX: 0.62, duration: 0.4, ease: "power2.out" }, s.tPrevu + 0.3);
    F(r, { scaleX: 0.62 }, { scaleX: 1.16, duration: 0.55, ease: "power3.in" }, s.tExplose);
    var dp = el("div", "pill ko", card, { marginTop: "26px", fontSize: "30px", padding: "12px 22px" }, "Dépassement");
    F(dp, { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }, s.tExplose + 0.5);
    F(card, { x: 0 }, { x: 8, duration: 0.05, yoyo: true, repeat: 5, ease: "none" }, s.tExplose + 0.5);
  };

  /* solution : suivi de la première visite à la remise des clés (le décor change derrière le téléphone, comme la référence) */
  SCREENS.suivi = function (d, s) {
    hdr(d, "Suivi de chantier", "GhattRenov");
    var card = el("div", "card", d, { marginTop: "26px", display: "flex", gap: "22px", alignItems: "center" });
    var th = el("div", null, card, { width: "170px", height: "170px", borderRadius: "22px", overflow: "hidden", position: "relative", flex: "none" });
    var info = el("div", null, card, { flex: 1 });
    el("div", null, info, { fontSize: "31px", fontWeight: 800 }, s.piece || "Salle de bain");
    var phw = el("div", null, info, { position: "relative", height: "40px", marginTop: "8px" });
    var bars = el("div", null, info, { display: "flex", gap: "8px", marginTop: "18px" });
    var steps = s.steps || ["Première visite", "Devis", "Travaux", "Remise des clés"], segs = [], phs = [];
    steps.forEach(function (st, i) {
      var im = el("img", null, th, { position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover" }); im.src = s.photos[Math.min(i, s.photos.length - 1)];
      var p = el("div", null, phw, { position: "absolute", left: 0, top: 0, fontSize: "25px", fontWeight: 600, color: C.gris, whiteSpace: "nowrap" },
        'Étape : <b style="color:' + C.bleu + '">' + st + "</b>");
      var sg = el("div", null, bars, { flex: 1, height: "12px", borderRadius: "6px", background: "#e3e8ef", overflow: "hidden" });
      var fill = el("div", null, sg, { width: "100%", height: "100%", background: C.bleu, transformOrigin: "0 50%" });
      segs.push(fill); phs.push([im, p]);
      var t = s.times[i];
      if (i > 0) { F(im, { opacity: 0 }, { opacity: 1, duration: 0.12 }, t); F(p, { opacity: 0, y: 16 }, { opacity: 1, y: 0, duration: 0.2 }, t); F(phs[i - 1][1], { opacity: 1, y: 0 }, { opacity: 0, y: -16, duration: 0.18 }, t); }
      F(fill, { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power2.out" }, t);
    });
    el("h2", null, d, null, "Étapes");
    steps.forEach(function (st, i) {
      var r = el("div", "row", d, null, '<div class="dot" style="width:54px;height:54px;border-radius:27px;border:4px solid #d5dbe4;position:relative;flex:none">' +
        '<div class="ck" style="position:absolute;inset:-4px;border-radius:27px;background:' + C.vert + ';display:flex;align-items:center;justify-content:center">' +
        icon("check", 34, "#fff", 8) + '</div></div><div class="nm" style="font-size:30px">' + st + "</div>");
      F(r.querySelector(".ck"), { scale: 0, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2.5)" }, s.times[i] + 0.08);
      F(r, { backgroundColor: "#ffffff" }, { backgroundColor: "#eef3fd", duration: 0.2 }, s.times[i]);
      if (i < steps.length - 1) F(r, { backgroundColor: "#eef3fd" }, { backgroundColor: "#ffffff", duration: 0.2 }, s.times[i + 1]);
    });
  };

  /* solution : devis détaillé poste par poste, où va chaque euro */
  SCREENS.detail = function (d, s) {
    hdr(d, "Devis détaillé", "Poste par poste");
    var names = s.rows || ["Démolition", "Plomberie", "Électricité", "Placo", "Carrelage", "Peinture"];
    var cols = ["#1f5bd7", "#4f86f0", "#7ea7f5", "#15283d", "#5d6b80", "#a9bce0"], part = [12, 22, 18, 14, 22, 12];
    var card = el("div", "card", d, { marginTop: "26px" });
    el("div", null, card, { fontSize: "24px", fontWeight: 700, color: C.gris, textTransform: "uppercase", letterSpacing: "0.12em" }, "Où va chaque euro");
    var sb = el("div", null, card, { display: "flex", height: "40px", borderRadius: "12px", overflow: "hidden", marginTop: "16px", background: "#eef1f5" });
    names.forEach(function (n, i) {
      var seg = el("div", null, sb, { width: part[i] + "%", height: "100%", background: cols[i], transformOrigin: "0 50%" });
      F(seg, { scaleX: 0 }, { scaleX: 1, duration: 0.22, ease: "power2.out" }, s.tEuro + i * 0.09);
      var r = el("div", "row", d, { marginTop: i ? "0" : "22px", padding: "16px 22px" }, '<div style="width:26px;height:26px;border-radius:8px;background:' + cols[i] +
        ';flex:none"></div><div class="nm" style="font-size:29px">' + n + '</div><div class="bar" style="width:' + part[i] * 9 + 'px;background:' + cols[i] + ';opacity:.85"></div>');
      inn(r, s.tPoste + i * (s.dPoste || 0.16), { x0: 50, y0: 0, d: 0.3 });
    });
  };

  /* preuve : les postes qui font déraper un budget, chiffrés dès le départ */
  /* s.tOubli (script 2, « y compris ce que les autres oublient ») : une 4e ligne « Souvent oubliés » arrive en pointillé rouge puis passe au vert */
  SCREENS.chiffrage = function (d, s) {
    hdr(d, "Devis", s.sub || "Dès la première visite");
    el("h2", null, d, null, "Chiffrés dès le départ");
    [["goutte", "Humidité cachée"], ["eclair", "Électricité aux normes"], ["mur", "Murs porteurs"]].forEach(function (it, i) {
      var r = row(d, it[0], it[1], null, '<span class="pill ok">Chiffré</span>');
      inn(r, s.t0 + 0.12 + i * 0.1, { x0: 50, y0: 0, d: 0.3 });
      F(r.querySelector(".pill"), { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }, s.tOk + i * 0.14);
    });
    if (s.tOubli !== undefined) {
      var ro = row(d, "loupe", "Postes souvent oubliés", null, '<span class="pill ok">Chiffré</span>',
        { border: "4px dashed " + C.rouge, background: "#fff6f5", boxShadow: "none" });
      inn(ro, s.tOubli, { x0: 50, y0: 0, d: 0.3 });
      F(ro, { borderColor: C.rouge, backgroundColor: "#fff6f5" }, { borderColor: C.vert, backgroundColor: "#eefaf3", duration: 0.3 }, s.tOubli + 0.55, true);
      F(ro.querySelector(".pill"), { opacity: 0, scale: 0.5 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.5)" }, s.tOubli + 0.6);
    }
    if (s.tDep === undefined) return;
    var bn = el("div", "card", d, { marginTop: "20px", background: C.vert, color: "#fff", display: "flex", alignItems: "center", gap: "18px", fontSize: "31px", fontWeight: 800 },
      icon("check", 44, "#fff", 8) + "<span>Prévu dès le départ</span>");
    inn(bn, s.tDep, { y0: 30, d: 0.35 });
  };

  /* appel à l'action : la pub, le bouton « En savoir plus », puis les 5 questions */
  SCREENS.cta = function (d, s) {
    d.style.padding = "104px 0 0";
    var hd = el("div", null, d, { display: "flex", alignItems: "center", gap: "16px", padding: "0 30px 18px" });
    var es = sv("svg", { viewBox: "0 0 300 330", width: 58, height: 64 }, hd); sv("path", { d: pentPath(0, 0, 300), fill: C.nuit }, es);
    sv("path", { d: "M70 300 V180 H230 V300", fill: "none", stroke: C.accent, "stroke-width": 30 }, es);
    el("div", null, hd, null, '<div style="font-size:30px;font-weight:800">GhattRenov</div><div style="font-size:22px;color:' + C.gris + '">Sponsorisé</div>');
    var im = el("img", null, d, { width: "100%", height: "640px", objectFit: "cover", display: "block" }); im.src = s.photo;
    var bar = el("div", null, d, { display: "flex", alignItems: "center", justifyContent: "space-between", padding: "22px 30px", background: "#fff" });
    el("div", null, bar, { fontSize: "26px", fontWeight: 700 }, "Estimation gratuite");
    var bt = el("div", "btn", bar, { width: "250px", height: "76px", fontSize: "27px" }, TH.bouton || "En savoir plus");
    var tap = el("div", "tap", d, { left: (SW - 30 - 125) + "px", top: (104 + 82 + 640 + 60) + "px", background: "rgba(31,91,215,0.25)", boxShadow: "0 0 0 4px rgba(31,91,215,0.6)" });
    F(tap, { scale: 0.3, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.18, ease: "power2.out" }, s.tTap);
    F(tap, { opacity: 1 }, { opacity: 0, scale: 1.5, duration: 0.3, ease: "power1.out" }, s.tTap + 0.2);
    F(bt, { scale: 1 }, { scale: 0.93, duration: 0.1, yoyo: true, repeat: 1 }, s.tTap + 0.04);
  };
  /* s.times = instant de chaque question (5 au plus) ; s.nb = false : « Question 2 » sans total (le script dit « quelques questions ») */
  SCREENS.form = function (d, s) {
    hdr(d, "Votre bien", "Estimation gratuite sous 48 h");
    var nq = s.nb === false ? s.times.length : 5;
    var pr = el("div", null, d, { display: "flex", gap: "10px", marginTop: "26px" }), segs = [];
    for (var i = 0; i < nq; i++) { var sg = el("div", null, pr, { flex: 1, height: "12px", borderRadius: "6px", background: "#e3e8ef", overflow: "hidden" });
      segs.push(el("div", null, sg, { width: "100%", height: "100%", background: C.bleu, transformOrigin: "0 50%" })); }
    var qn = el("div", null, d, { position: "relative", height: "46px", marginTop: "24px" }), nums = [];
    for (i = 0; i < nq; i++) nums.push(el("div", null, qn, { position: "absolute", left: 0, top: 0, fontSize: "30px", fontWeight: 800, color: C.bleu },
      "Question " + (i + 1) + (s.nb === false ? "" : " sur 5")));
    var opts = [];
    for (i = 0; i < 4; i++) opts.push(el("div", "row", d, { marginTop: i ? 0 : "22px", height: "92px" },
      '<div style="width:40px;height:40px;border-radius:20px;border:4px solid #c9d1dc;flex:none;position:relative"><div class="rd" style="position:absolute;inset:6px;border-radius:12px;background:' + C.bleu + '"></div></div>' +
      '<div class="bar" style="width:' + [250, 190, 280, 220][i] + 'px;height:20px"></div>'));
    gsap.set(opts.map(function (o) { return o.querySelector(".rd"); }), { scale: 0 });   // aucun choix coché avant la 1re question
    s.times.forEach(function (t, k) {
      F(segs[k], { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out" }, t + 0.15);
      if (k > 0) { F(nums[k], { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.18 }, t); F(nums[k - 1], { opacity: 1, y: 0 }, { opacity: 0, y: -20, duration: 0.16 }, t); }
      var o = opts[[1, 0, 2, 3, 1][k]], rd = o.querySelector(".rd");
      F(rd, { scale: 0 }, { scale: 1, duration: 0.15, ease: "back.out(2)" }, t + 0.12, true);
      F(o, { boxShadow: "0 2px 10px rgba(16,32,44,0.06)" }, { boxShadow: "0 0 0 4px " + C.bleu, duration: 0.12 }, t + 0.12, k > 0);
      if (k < s.times.length - 1) { F(rd, { scale: 1 }, { scale: 0, duration: 0.1 }, s.times[k + 1] - 0.02, true); F(o, { boxShadow: "0 0 0 4px " + C.bleu }, { boxShadow: "0 2px 10px rgba(16,32,44,0.06)", duration: 0.1 }, s.times[k + 1] - 0.02, true); }
    });
  };

  /* ---------- carton final (bleu pâle) : les lignes une à une, puis elles se dissolvent dans le logo ---------- */
  function end(o) {
    var lay = el("div", "lay", OV); span(lay, o.t0);
    var bg = el("div", "endbg", lay); F(bg, { opacity: 0 }, { opacity: 1, duration: 0.25, ease: "power1.out" }, o.t0);
    var n = o.lines.length, LH = Math.round((o.size || 58) * 1.6), y0 = 930 - n * LH / 2, ls = [];
    o.lines.forEach(function (l, i) {
      var d = el("div", "endl", lay, { top: (y0 + i * LH) + "px", fontSize: (o.size || 58) + "px" }, l.tx); ls.push(d);
      inn(d, l.t, { y0: 0, b0: 12, d: 0.55, ease: "power2.out" });
      F(d, { opacity: 1, filter: "blur(0px)" }, { opacity: 0, filter: "blur(18px)", scale: 0.96, duration: 0.5, ease: "power2.in" }, o.tlogo - 0.1);
    });
    var e = emblem(lay, (W - 330) / 2, 720, 330, C.nuit, C.pale);
    F(e.svg, { opacity: 0, scale: 0.9, filter: "blur(16px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.6, ease: "power3.out" }, o.tlogo + 0.15);
    var sg = el("div", "sig", lay, { top: (720 + 363 + 54) + "px" }, o.sig);
    F(sg, { opacity: 0, letterSpacing: "0.7em" }, { opacity: 1, letterSpacing: "0.36em", duration: 0.7, ease: "power3.out" }, o.tlogo + 0.45);
  }

  window.GAT = {
    build: function (SPEC) {
      TH = SPEC.theme || {}; C = TH.couleurs || {};
      OV = document.getElementById("ov");
      tl = gsap.timeline({ paused: true });
      SPEC.ov.forEach(function (o) {
        if (o.kind === "logo") logo(o); else if (o.kind === "phone") phone(o); else if (o.kind === "label") label(o);
        else if (o.kind === "chip") chip(o); else if (o.kind === "tags") tags(o); else if (o.kind === "end") end(o);
      });
      tl.to({}, { duration: SPEC.dur }, 0);
      return tl;
    }
  };
})();
