/* Pubs motion design des clients de l'agence de Rayan — moteur d'animation (HyperFrames + GSAP, rendu image par image), repris de
   Diagonales (kit_diag/diag.js) ; couleurs, nom, zone et transition viennent de window.THEME (theme.json du client).
   Tout le minutage vient de window.SPEC, écrit par kit_motion/compose.py à partir des mots de la voix : ce fichier ne fait que
   dessiner et animer. Règles du moteur (pièges déjà rencontrés sur les autres pubs) :
   - jamais tl.call() ni minuterie : tout est fonction du temps ; aucune boucle infinie, aucun Math.random ;
   - tout fromTo après t = 0 porte immediateRender:false (sinon l'état de départ s'affiche avant l'heure) ;
   - seules des transformations (x, y, scale, rotation), l'opacité, le flou et les attributs SVG sont animés. */
(function () {
  var W = 1080, H = 1920, NS = "http://www.w3.org/2000/svg";
  /* le thème est lu au moment de DIAG.build (et pas au chargement du fichier) : le moteur de rendu peut exécuter ce fichier avant le
     petit script qui déclare window.THEME — vu le 2026-10-22, les fonds restaient bleu nuit (Diagonales) chez Les Maisons de Demain */
  var TH = {}, NUIT, OR, ORF, ENCRE2 = "#464b53", ALERTE, FILET = "#c9ccd0";
  function setTheme() {
    TH = window.THEME || {};
    NUIT = TH.nuit || "#1a2340"; OR = TH.or || "#c6a860"; ORF = TH.orf || "#8a6f2f"; ALERTE = TH.alerte || "#d23c1c";
  }
  var tl;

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
  function svgBox(parent, x, y, w, h, vb) {
    return sv("svg", { "class": "trait", viewBox: vb || ("0 0 " + w + " " + h), width: w, height: h,
      style: "left:" + x + "px;top:" + y + "px" }, parent);
  }
  /* fromTo sans rendu immédiat (sinon l'état de départ s'affiche avant l'heure)… MAIS la première animation d'un élément pose son
     état de départ dès la construction : un élément qui arrive plus tard dans une carte est invisible jusqu'à son arrivée
     (sinon il est visible dès l'ouverture de la carte, avant son animation — défaut vu sur la pub 01 v1). */
  function F(target, from, to, t, noinit) {
    to.immediateRender = false;
    if (!noinit) {
      var els = (target && target.length !== undefined && !target.nodeType) ? Array.prototype.slice.call(target) : [target];
      if (els.length && els.every(function (e) { return e && !e.__fi; })) { gsap.set(target, from); els.forEach(function (e) { e.__fi = 1; }); }
    }
    return tl.fromTo(target, from, to, t);
  }
  function S(target, vals, t) { return tl.set(target, vals, t); }
  /* arrivée « trop grand et flou, puis se pose » (méthode du film de lancement), sortie plus rapide */
  function arrive(target, t, o) {
    o = o || {};
    F(target, { opacity: 0, scale: o.s0 || 1.18, x: o.x0 || 0, y: o.y0 || 0, filter: "blur(" + (o.b0 === undefined ? 10 : o.b0) + "px)" },
      { opacity: 1, scale: 1, x: 0, y: 0, filter: "blur(0px)", duration: o.d || 0.32, ease: o.ease || "power3.out" }, t);
  }
  function leave(target, t, o) {
    o = o || {};
    F(target, { opacity: 1 }, { opacity: 0, y: o.y || -30, scale: o.s || 0.96, duration: o.d || 0.16, ease: "power2.in" }, t);
  }
  function draw(path, t, d, ease) {
    path.setAttribute("pathLength", "1"); path.style.strokeDasharray = "1"; path.style.strokeDashoffset = "1";
    F(path, { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: d || 0.5, ease: ease || "power2.inOut" }, t);
  }
  function roll(node, v0, v1, t, d, fmt) {
    var o = { v: v0 }; fmt = fmt || function (v) { return String(Math.round(v)); };
    node.textContent = fmt(v0);
    tl.fromTo(o, { v: v0 }, { v: v1, duration: d || 0.8, ease: "power2.out", immediateRender: false,
      onUpdate: function () { node.textContent = fmt(o.v); } }, t);
  }

  /* ---------- icônes au trait (viewBox 64) ---------- */
  var IC = {
    plomberie: "M41 9a12 12 0 0 0-11.4 15.6L12.3 41.9a4.7 4.7 0 0 0 6.6 6.6l17.3-17.3A12 12 0 0 0 51.8 19.8l-7.2 7.2-6.2-1.2-1.2-6.2 7.2-7.2A12 12 0 0 0 41 9z",
    electricite: "M37 6 15 36h15l-4 22 23-31H35z",
    maconnerie: "M8 16h48v32H8zM8 32h48M24 16v16M40 16v16M16 32v16M32 32v16M48 32v16",
    peinture: "M10 8h34v14H10zM44 15h8v14H29v9M25 38h8v20h-8z",
    carrelage: "M9 9h46v46H9zM9 24.3h46M9 39.7h46M24.3 9v46M39.7 9v46",
    menuiserie: "M8 38h31l15-15v-7H24zM39 38v8h15V23M14 30l4-4M22 30l4-4M30 30l4-4",
    horloge: "M32 8a24 24 0 1 0 0.01 0zM32 18v15l10 7",
    bouclier: "M32 6l21 8v16c0 14-9 23-21 28C20 53 11 44 11 30V14zM22 31l7 7 14-14",
    calendrier: "M10 14h44v40H10zM10 26h44M21 8v12M43 8v12",
    document: "M15 6h25l10 10v42H15zM40 6v10h10M22 28h20M22 36h20M22 44h12",
    tel: "M20 6h24a4 4 0 0 1 4 4v44a4 4 0 0 1-4 4H20a4 4 0 0 1-4-4V10a4 4 0 0 1 4-4zM28 50h8",
    check: "M14 33l11 11 25-25",
    croix: "M17 17l30 30M47 17 17 47",
    epingle: "M32 58S49 41 49 26a17 17 0 0 0-34 0c0 15 17 32 17 32zM32 20a6 6 0 1 0 0.01 0z",
    globe: "M32 8a24 24 0 1 0 0.01 0zM8 32h48M32 8c-8 8-8 40 0 48M32 8c8 8 8 40 0 48",
    marteau: "M10 54 L33 31 M25 23 L38 10 L54 26 L41 39 Z M31 17 L47 33",
    loupe: "M27 9a18 18 0 1 0 0.01 0zM40 40l15 15",
    euro: "M45 17a17 17 0 1 0 0 30M11 28h24M11 36h24",
    personne: "M32 10a10 10 0 1 0 0.01 0zM12 56c2-12 10-18 20-18s18 6 20 18",
    alerte: "M32 8 58 54H6zM32 26v14M32 46v2",
    sablier: "M16 6h32M16 58h32M20 6c0 14 24 18 24 26S20 44 20 58M44 6c0 14-24 18-24 26s24 12 24 26",
    contrat: "M15 6h34v52H15zM22 18h20M22 26h20M22 34h12M24 48c4-4 6 2 10-2s6 0 8-2",
    cle: "M22 30a12 12 0 1 0 0.01 0zM31 38l21 21M45 52l6-6M40 47l5-5",
    poutre: "M8 22h48M8 30h48M8 22v8M56 22v8M32 30v26M24 56h16",
    toit: "M6 44 32 18l26 26M14 36v20h36V36M26 56V44h12v12",
    cuisine: "M8 28h48v28H8zM8 36h48M20 28V16h24v12M28 46h8",
    bain: "M8 34h48v6c0 9-7 16-16 16H24C15 56 8 49 8 40zM14 34V14a6 6 0 0 1 12 0",
    oeil: "M4 32s10-18 28-18 28 18 28 18-10 18-28 18S4 32 4 32zM32 24a8 8 0 1 0 0.01 0z",
    eclair: "M37 6 15 36h15l-4 22 23-31H35z",
    regle: "M6 44 44 6l14 14-38 38zM16 34l5 5M23 27l5 5M30 20l5 5M37 13l5 5",
    facade: "M8 58V18L32 6l24 12v40zM16 26h8v8h-8zM28 26h8v8h-8zM40 26h8v8h-8zM16 40h8v8h-8zM40 40h8v8h-8zM28 58V42h8v16",
    cadenas: "M18 30h28v26H18zM24 30V20a8 8 0 0 1 16 0v10M32 40v7",
    maison: "M8 30 32 10l24 20M14 26v30h36V26M27 56V40h10v16",
    hopital: "M10 56V14h44v42zM26 56V44h12v12M28 22h8v6h6v8h-6v6h-8v-6h-6v-8h6z",
    grue: "M12 58V8h6v50M18 12h38M18 12l10-6M50 12v14M46 26h8v6h-8zM8 58h20",
    equipe: "M22 14a7 7 0 1 0 0.01 0zM42 14a7 7 0 1 0 0.01 0zM8 46c1-9 7-14 14-14s13 5 14 14M28 46c1-9 7-14 14-14s13 5 14 14",
    valeur: "M8 54 24 38l10 8 22-24M42 22h14v14",
    // avocate (SCH, 2026-10-28)
    bulle: "M10 12h44v30H30l-12 11V42h-8z",
    video: "M8 14h48v36H8zM27 23v18l15-9z",
    cabinet: "M8 22 32 8l24 14zM13 26v22M23 26v22M33 26v22M43 26v22M51 26v22M6 54h52M8 49h48",
    visio: "M12 12h40v29H12zM6 47h52l-4 6H10zM32 18a5 5 0 1 0 .01 0zM23 37c1-6 4-9 9-9s8 3 9 9",
    enveloppe: "M8 16h48v34H8zM8 16l24 20 24-20",
    balance: "M32 8v44M20 54h24M14 16h36M14 16 6 34h16zM50 16l-8 18h16zM6 34c0 5 16 5 16 0M42 34c0 5 16 5 16 0",
    dossier: "M6 16h20l5 6h27v32H6z",
    toque: "M20 42h24v12H20zM20 42c-8 0-12-6-10-12s10-8 12-4c0-6 5-10 10-10s10 4 10 10c2-4 10-2 12 4s-2 12-10 12",
    voiture: "M8 40h48v10H8zM14 40l6-14h24l6 14M17 50v5h8v-5M39 50v5h8v-5",
    pause: "M22 14h6v36h-6zM36 14h6v36h-6z",
    alliances: "M24 24a14 14 0 1 0 0.01 0zM42 24a14 14 0 1 0 0.01 0z",
    bebe: "M32 12a10 10 0 1 0 .01 0zM18 54c0-11 6-18 14-18s14 7 14 18M27 20h.01M37 20h.01",
    fleche: "M10 32h40M36 18l14 14-14 14",
    bas: "M32 8v40M18 34l14 14 14-14"   // TGC JF Toiture (06/11) : « le formulaire ci-dessous »
  };
  function icon(parent, name, x, y, size, color, sw) {
    var s = svgBox(parent, x, y, size, size, "0 0 64 64");
    var p = sv("path", { d: IC[name], fill: "none", stroke: color || NUIT, "stroke-width": sw || 3.4, "stroke-linecap": "round", "stroke-linejoin": "round" }, s);
    s._p = p; return s;
  }

  /* ---------- titres mot à mot (dans les cartes) ---------- */
  /* rows : [[{w, t, b (boîte or), a (alerte)}]] ; le mot apparaît à son temps ; la boîte d'or se pose derrière lui */
  function title(parent, spec, cls) {
    if (!spec) return null;
    var box = el("div", "ttl " + (cls || "") + (spec.cls ? " " + spec.cls : ""), parent, { top: spec.top + "px", fontSize: (spec.size || 96) + "px" });
    if (spec.left !== undefined) box.style.left = spec.left + "px";
    if (spec.right !== undefined) box.style.right = spec.right + "px";
    spec.rows.forEach(function (row) {
      var r = el("div", "row", box);
      if (row.size) r.style.fontSize = row.size + "px";
      if (row.cls) r.classList.add(row.cls);
      (row.words || row).forEach(function (w) {
        var s = el("span", "w", r);
        if (w.b) {
          s.classList.add("bx"); var f = el("span", "fond", s); el("span", "tx", s, null, w.w);
          F(f, { scaleX: 0 }, { scaleX: 1, duration: 0.24, ease: "power3.out" }, w.t + 0.02);
        } else s.innerHTML = w.w;
        if (w.a) s.classList.add("alerte");
        F(s, { opacity: 0, y: 34, scale: 1.1, filter: "blur(8px)" }, { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.22, ease: "power3.out" }, w.t);
      });
    });
    return box;
  }
  function label(parent, spec, clair) {
    if (!spec) return null;
    var l = el("div", "lab" + (clair ? " clair" : ""), parent, { top: spec.top + "px" }, "— " + spec.text);
    if (spec.left !== undefined) l.style.left = spec.left + "px";
    F(l, { opacity: 0, x: -24 }, { opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }, spec.t);
    return l;
  }
  function photo(parent, src, x, y, w, h, t, o) {
    o = o || {};
    var p = el("div", "photo", parent, { left: x + "px", top: y + "px", width: w + "px", height: h + "px" });
    var im = el("img", null, p); im.src = src;
    if (o.pos) im.style.objectPosition = o.pos;
    arrive(p, t, { s0: o.s0 || 1.12, y0: o.y0 || 40, d: 0.4 });
    F(im, { scale: o.z0 || 1.12 }, { scale: o.z1 || 1.0, duration: Math.max(0.6, (o.until || t + 3) - t), ease: "power1.out" }, t);
    return p;
  }
  function puce(parent, txt, x, y, t, o) {
    o = o || {};
    var p = el("div", "puce" + (o.cls ? " " + o.cls : ""), parent, { left: x + "px", top: y + "px" });
    if (o.ic) { var ii = icon(p, o.ic, 0, 0, /grand/.test(o.cls || "") ? 62 : 46, o.icColor || (/nuit/.test(o.cls || "") ? OR : NUIT), 4); ii.style.position = "relative"; }
    el("span", null, p, null, txt);
    if (o.check) { var c = icon(p, "check", 0, 0, 44, OR, 6); c.style.position = "relative"; draw(c._p, (o.tcheck || t) + 0.12, 0.22, "power2.out"); }
    arrive(p, t, { s0: 1.14, x0: o.x0 || 0, y0: o.y0 || 26, d: 0.3 });
    return p;
  }

  /* ---------- sous-titres des b-rolls ---------- */
  function captions(root, caps) {
    caps.forEach(function (c, k) {
      var box = el("div", "cap", root, { top: (c.top || 1150) + "px" });
      [["l1", c.small], ["l2", c.big]].forEach(function (pair) {
        if (!pair[1] || !pair[1].length) return;
        var line = el("div", pair[0], box);
        if (pair[0] === "l2" && c.bigSize) line.style.fontSize = c.bigSize + "px";
        if (pair[0] === "l1" && c.smallSize) line.style.fontSize = c.smallSize + "px";
        pair[1].forEach(function (w) {
          var target;
          if (pair[0] === "l2" && w.b) {             // une boîte d'or par mot fort (comme la référence), posée quand il est dit
            var g = el("span", "bx", line); var f = el("span", "fond", g); var tx = el("span", "tx", g);
            F(g, { opacity: 0 }, { opacity: 1, duration: 0.01 }, w.t);
            F(f, { scaleX: 0 }, { scaleX: 1, duration: 0.22, ease: "power3.out" }, w.t);
            target = el("span", "w", tx, null, w.w);
          } else target = el("span", "w", line, null, w.w);
          F(target, { opacity: 0, y: 26, scale: 1.12, filter: "blur(8px)" }, { opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.2, ease: "power3.out" }, w.t);
        });
      });
      S(box, { opacity: 1 }, c.t0);
      if (c.hard) S(box, { opacity: 0 }, c.t1);
      else F(box, { opacity: 1 }, { opacity: 0, duration: 0.08, ease: "power1.in" }, c.t1 - 0.08);
    });
  }

  /* ---------- transitions de marque ----------
     chevron : le « D » de Diagonales traverse l'écran (gauche -> droite) ;
     toit    : le toit jaune du losange des Maisons de Demain monte du bas vers le haut (pente à 45°, comme le logo) ;
     pente   : la pente du toit du logo T&T (le haut du bloc noir, qui monte vers la droite) balaie l'écran du bas vers le haut. */
  function wipes(root, list) {
    var host = el("div", null, root); host.id = "wipes";
    var kind = TH.transition || "chevron";
    list.forEach(function (wp) {
      var s;
      if (kind === "chevron") {
        var depth = 600, gold = 70, navyW = 1080 + depth + 120, total = navyW + gold * 2 + depth;
        s = sv("svg", { "class": "wipe", width: total, height: H, viewBox: "0 0 " + total + " " + H }, host);
        var chev = function (x0, w, fill) {
          var m = H / 2;
          return sv("path", { d: "M" + x0 + " 0 L" + (x0 + w) + " 0 L" + (x0 + w + depth) + " " + m + " L" + (x0 + w) + " " + H + " L" + x0 + " " + H + " L" + (x0 + depth) + " " + m + " Z", fill: fill }, s);
        };
        chev(0, gold, OR); chev(gold, navyW, NUIT); chev(gold + navyW, gold, OR);
        S(s, { opacity: 1 }, wp.t - wp.d / 2);
        F(s, { x: -total }, { x: W + depth, duration: wp.d, ease: "power2.inOut" }, wp.t - wp.d / 2);
      } else {
        // bandes verticales : tête de couleur, corps sombre, queue de couleur ; arête haute en toit (^) ou en pente (/)
        // volet (avocate SCH) : bord droit, filets sable fins — un document qu'on tourne, rien de chantier
        var rise = kind === "toit" ? W / 2 : kind === "volet" ? 0 : Math.round(W * 0.29), head = kind === "volet" ? 16 : 90, body = H + rise + 160, tot = head * 2 + body + rise;
        s = sv("svg", { "class": "wipe", width: W, height: tot, viewBox: "0 0 " + W + " " + tot, style: "top:0;left:0;width:" + W + "px;height:" + tot + "px" }, host);
        var band = function (y0, h, fill) {
          var d = kind === "toit"
            ? "M0 " + (y0 + rise) + " L" + (W / 2) + " " + y0 + " L" + W + " " + (y0 + rise) + " L" + W + " " + (y0 + rise + h) + " L" + (W / 2) + " " + (y0 + h) + " L0 " + (y0 + rise + h) + " Z"
            : "M0 " + (y0 + rise) + " L" + W + " " + y0 + " L" + W + " " + (y0 + h) + " L0 " + (y0 + rise + h) + " Z";
          return sv("path", { d: d, fill: fill }, s);
        };
        band(0, head, OR); band(head, body, NUIT); band(head + body, head, OR);
        S(s, { opacity: 1 }, wp.t - wp.d / 2);
        F(s, { y: H }, { y: -tot, duration: wp.d, ease: "power2.inOut" }, wp.t - wp.d / 2);
      }
      S(s, { opacity: 0 }, wp.t + wp.d / 2 + 0.02);
    });
  }

  /* ---------- le monde des cartes ---------- */
  function cardWorld(root, runs) {
    var bg = el("div", null, root); bg.id = "cardbg";             // (le petit « D » des cartes est remplacé par le logo d'angle, v3)
    runs.forEach(function (r) {
      S(bg, { opacity: 1 }, r.t0); S(bg, { opacity: 0 }, r.t1);
      F(bg, { backgroundPosition: "60px 0px, 0px 40px, 60px 0px, 0px 40px" },
        { backgroundPosition: "60px -90px, 0px -50px, 60px -90px, 0px -50px", duration: r.t1 - r.t0, ease: "none" }, r.t0);
    });
    return bg;
  }

  /* logo d'angle, présent toute la pub : version claire sur les images, bleu nuit sur les cartes (runs = suites de cartes),
     masqué pendant le grand logo (carte bleu nuit) et le carton de fin, qui portent déjà le logo en grand */
  function brand(root, runs, cards) {
    var b = el("div", null, root); b.id = "brand";
    var lt = el("img", "lt", b); lt.src = "assets/logo_h_light.png";
    var nv = el("img", "nv", b); nv.src = "assets/logo_h_navy.png";
    gsap.set(lt, { opacity: 1 }); gsap.set(nv, { opacity: 0 }); gsap.set(b, { opacity: 1 });
    runs.forEach(function (r) { S(lt, { opacity: 0 }, r.t0); S(nv, { opacity: 1 }, r.t0); S(lt, { opacity: 1 }, r.t1); S(nv, { opacity: 0 }, r.t1); });
    cards.forEach(function (c) { if (c.dark || c.kind === "logo" || c.kind === "fin") { S(b, { opacity: 0 }, c.t0); S(b, { opacity: 1 }, c.t1); } });
  }

  function cardShell(root, c) {
    var card = el("div", "card" + (c.dark ? " dark" : ""), root); card.id = c.id;
    var cam = el("div", "cam", card);
    S(card, { visibility: "inherit", opacity: 1 }, c.t0);
    S(card, { visibility: "hidden", opacity: 0 }, c.t1);
    F(cam, { scale: 1 }, { scale: c.zoom || 1.035, duration: c.t1 - c.t0, ease: "none" }, c.t0);
    if (c.exit) F(cam, { opacity: 1, y: 0 }, { opacity: 0, y: -60, duration: 0.16, ease: "power2.in" }, c.t1 - 0.16);
    return cam;
  }

  var CARDS = {};

  /* typographique : étiquette + titre mot à mot (+ icône, + sous-ligne) */
  CARDS.typo = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.pb ? "pb" : "");
    (c.icon ? [c.icon] : []).concat(c.icons || []).forEach(function (q) {
      var ic = icon(cam, q.name, q.x === undefined ? 390 : q.x, q.y || 1060, q.size || 300, q.color || NUIT, q.sw || 2.6);
      if (q.fill) ic._p.setAttribute("fill", q.fill);
      if (q.move) { F(ic, { opacity: 0, x: q.move[0], y: q.move[1], scale: 1.2 }, { opacity: 1, x: 0, y: 0, scale: 1, duration: 0.45, ease: "power3.out" }, q.t); }
      else draw(ic._p, q.t, q.d || 0.7);
      if (q.tout) F(ic, { opacity: 1, x: 0 }, { opacity: 0, x: q.outx || -160, duration: 0.22, ease: "power2.in" }, q.tout);
    });
    if (c.sub) { var s = el("div", "sub", cam, { top: c.sub.top + "px" }, c.sub.text); F(s, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }, c.sub.t); }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* la carte de Paris et de l'Île-de-France (contours officiels du site, scripts/zone.mjs) */
  CARDS.carte = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var host = el("div", null, cam, { position: "absolute", left: (c.mx || 40) + "px", top: (c.my || 820) + "px", width: (c.mw || 1000) + "px", height: (c.mh || 552) + "px" });
    host.innerHTML = c.svg; var s = host.firstElementChild; s.setAttribute("width", c.mw || 1000); s.setAttribute("height", c.mh || 552);
    var ctx = s.querySelectorAll(".ctx path"), zone = s.querySelectorAll(".zone path");
    F(host, { opacity: 0, scale: 1.25, filter: "blur(8px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "power3.out" }, c.tmap);
    zone.forEach(function (p, i) {
      F(p, { fill: "#e7e9e5" }, { fill: c.zoneFill || NUIT, duration: 0.25, ease: "power1.out" }, c.tzone + (i % 24) * 0.018);
    });
    (c.pins || []).forEach(function (p) {
      var pin = el("div", null, host, { position: "absolute", left: (p.x - 22) + "px", top: (p.y - 56) + "px", width: "44px", height: "56px" });
      var ic = icon(pin, "epingle", 0, 0, 56, OR, 5.5); ic.style.left = "-6px"; ic._p.setAttribute("fill", OR); ic._p.setAttribute("stroke", NUIT); ic._p.setAttribute("stroke-width", "3");
      F(pin, { opacity: 0, y: -60, scale: 0.6 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(2)" }, p.t);
      if (p.text) { var tg = el("div", "pin", host, { top: (p.y - 118) + "px" });
        if (p.side === "l") tg.style.right = ((c.mw || 1000) - p.x + 40) + "px"; else tg.style.left = (p.x + 30) + "px";
        el("span", "dot", tg); el("span", null, tg, null, p.text);
        F(tg, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.26, ease: "power3.out" }, p.t + 0.12); }
    });
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* planning de chantier : les barres glissent, le retard s'allonge en rouge hachuré */
  CARDS.planning = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    var pan = el("div", "panneau", cam, { left: "90px", top: (c.py || 820) + "px", width: "900px", height: "560px" });
    arrive(pan, c.tpan, { s0: 1.1, y0: 40, d: 0.36 });
    var rows = c.rows || ["démolition", "plomberie", "électricité", "peinture"];
    var x0 = 230, colW = 140, top = 70;
    for (var k = 0; k < 4; k++) { var cl = el("div", "mono", pan, { position: "absolute", left: (x0 + k * colW) + "px", top: "26px", fontSize: "22px", color: "#9aa0a8" }, "s" + (k + 1)); }
    var gl = el("div", null, pan, { position: "absolute", left: (x0 + 4 * colW) + "px", top: "60px", width: "3px", height: "470px", background: NUIT, transformOrigin: "50% 0" });
    el("div", "mono", pan, { position: "absolute", left: (x0 + 4 * colW - 70) + "px", top: "500px", fontSize: "20px", color: NUIT }, "livraison");
    F(gl, { scaleY: 0 }, { scaleY: 1, duration: 0.3, ease: "power3.out" }, c.tpan + 0.2);
    rows.forEach(function (name, i) {
      var y = top + 40 + i * 104;
      el("div", null, pan, { position: "absolute", left: "34px", top: (y + 6) + "px", fontSize: "30px", fontWeight: "700", fontStretch: "104%", color: ENCRE2 }, name);
      var start = x0 + i * 90, len = 150;
      var bar = el("div", null, pan, { position: "absolute", left: start + "px", top: y + "px", width: len + "px", height: "52px", borderRadius: "10px", background: NUIT, transformOrigin: "0 50%" });
      F(bar, { scaleX: 0 }, { scaleX: 1, duration: 0.28, ease: "power3.out" }, c.tpan + 0.18 + i * 0.07);
      // le retard : la barre glisse et une part hachurée rouge s'ajoute
      var shift = (i + 1) * 24;
      F(bar, { x: 0 }, { x: shift, duration: 0.5, ease: "power2.inOut" }, c.tslip + i * 0.06);
      var late = el("div", null, pan, { position: "absolute", left: (start + len) + "px", top: y + "px", width: (shift + 30) + "px", height: "52px", borderRadius: "0 10px 10px 0",
        background: "repeating-linear-gradient(135deg, rgba(210,60,28,0.9) 0 10px, rgba(210,60,28,0.55) 10px 20px)", transformOrigin: "0 50%" });
      F(late, { scaleX: 0, x: 0 }, { scaleX: 1, x: shift - 30, duration: 0.5, ease: "power2.inOut" }, c.tslip + i * 0.06);
    });
    var tag = el("div", "puce", cam, { left: "560px", top: ((c.py || 820) + 520) + "px", background: ALERTE, color: "#fff" }, "retard");
    arrive(tag, c.tslip + 0.35, { s0: 1.3, d: 0.26 });
  };

  /* le budget : la jauge dépasse le prévu et passe au rouge */
  CARDS.budget = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    var x = c.bx || 340, y = c.by || 800, w = 400, h = 620;
    var pan = el("div", "panneau", cam, { left: (x - 120) + "px", top: y + "px", width: (w + 240) + "px", height: (h + 60) + "px" });
    arrive(pan, c.tpan, { s0: 1.1, y0: 40 });
    var frame = el("div", null, pan, { position: "absolute", left: "120px", top: "30px", width: w + "px", height: h + "px", border: "4px solid " + NUIT, borderRadius: "16px", overflow: "hidden" });
    var fill = el("div", null, frame, { position: "absolute", left: 0, right: 0, bottom: 0, height: "100%", background: NUIT, transformOrigin: "50% 100%" });
    var line = el("div", null, pan, { position: "absolute", left: "70px", top: (30 + h * 0.36) + "px", width: (w + 100) + "px", height: "0", borderTop: "5px dashed " + OR });
    el("div", "mono", pan, { position: "absolute", left: "36px", top: (30 + h * 0.36 - 44) + "px", fontSize: "24px", color: ORF }, "prévu");
    F(fill, { scaleY: 0, backgroundColor: NUIT }, { scaleY: 0.6, duration: 0.45, ease: "power2.out" }, c.tpan + 0.15);
    if (c.mode !== "bloque") {
      F(fill, { scaleY: 0.6 }, { scaleY: 0.97, duration: 0.7, ease: "power2.in" }, c.tover);
      F(fill, { backgroundColor: NUIT }, { backgroundColor: ALERTE, duration: 0.3, ease: "none" }, c.tover + 0.25);
    }
    var e = icon(pan, "euro", 120 + w / 2 - 70, 30 + h * 0.62, 140, "#fff", 4.5);
    F(e, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }, c.tpan + 0.35);
    if (c.mode === "bloque") {
      var cad = el("div", null, cam, { position: "absolute", left: (x + w - 40) + "px", top: (y - 60) + "px", width: "200px", height: "200px", borderRadius: "40px", background: NUIT,
        boxShadow: "0 20px 40px -16px rgba(0,0,0,.5)" });
      var ic2 = icon(cad, "cadenas", 30, 26, 140, OR, 6);
      F(cad, { opacity: 0, scale: 1.8, rotation: -14 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2)" }, c.tlock);
      draw(ic2._p, c.tlock + 0.1, 0.35);
      return;
    }
    var al = icon(cam, "alerte", x + w - 10, y - 40, 150, ALERTE, 4);
    F(al, { opacity: 0, scale: 0.4, rotation: -12 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.4)" }, c.tover + 0.45);
  };

  /* les corps de métier : chaos (liens qui cassent), pile (empilés), hub (reliés au « D ») */
  CARDS.metiers = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.mode === "hub" ? "" : "pb");
    var names = c.names || ["plomberie", "electricite", "maconnerie", "menuiserie", "peinture", "carrelage"];
    var cx = 540, cy = c.cy || 1140, R = 300;
    var nodes = names.map(function (n, i) {
      var a = -Math.PI / 2 + i * 2 * Math.PI / names.length, x = cx + R * Math.cos(a), y = cy + R * Math.sin(a) * 0.92;
      if (c.mode === "pile") { x = cx + ((i % 2) ? 34 : -34) + (i === 3 ? 18 : 0); y = cy + 300 - i * 118; }
      var d = el("div", null, cam, { position: "absolute", left: (x - 76) + "px", top: (y - 76) + "px", width: "152px", height: "152px", borderRadius: "34px", background: "#fff",
        boxShadow: "0 18px 40px -18px rgba(15,17,20,.38)", clipPath: "polygon(0 0, calc(100% - 26px) 0, 100% 26px, 100% 100%, 0 100%)" });
      icon(d, n, 26, 26, 100, NUIT, 3.6);
      return { el: d, x: x, y: y };
    });
    if (c.mode === "file" || c.mode === "cote") {
      var gap = c.mode === "file" ? 250 : 172;
      nodes.forEach(function (n, i) {
        var col = i % 3, row = Math.floor(i / 3);
        n.x = cx + (col - 1) * gap; n.y = cy + (row - 0.5) * (c.mode === "file" ? 300 : 172);
        n.el.style.left = (n.x - 76) + "px"; n.el.style.top = (n.y - 76) + "px";
      });
    }
    var lines = svgBox(cam, 0, 0, W, H); lines.style.zIndex = 0; cam.insertBefore(lines, cam.firstChild);
    if (c.mode === "file") {     // une succession d'artisans, chacun seul : ils arrivent l'un après l'autre, sans lien
      nodes.forEach(function (n, i) {
        F(n.el, { opacity: 0, x: 260, scale: 1.2 }, { opacity: 1, x: 0, scale: 1, duration: 0.3, ease: "power3.out" }, c.tin + i * 0.2);
        var q = el("div", null, cam, { position: "absolute", left: (n.x + 40) + "px", top: (n.y - 110) + "px", fontSize: "64px", fontWeight: "800", color: ALERTE }, "?");
        F(q, { opacity: 0, scale: 0.3, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: 0.22, ease: "back.out(2.5)" }, c.tq + i * 0.08);
      });
      F(nodes.map(function (n) { return n.el; }), { opacity: 1 }, { opacity: 0.55, duration: 0.3 }, c.tq);
      return;
    }
    if (c.mode === "cote") {     // juxtaposés sans être coordonnés : côte à côte, aucun lien, puis barrés
      nodes.forEach(function (n, i) { arrive(n.el, c.tin + i * 0.09, { s0: 1.3, d: 0.28 }); });
      if (c.tstrike) {
        var sx2 = svgBox(cam, 220, cy - 260, 640, 520, "0 0 640 520");
        var p2 = sv("path", { d: "M20 500 L620 20", stroke: ALERTE, "stroke-width": 24, "stroke-linecap": "round", fill: "none" }, sx2); draw(p2, c.tstrike, 0.22, "power3.out");
        F(nodes.map(function (n) { return n.el; }), { opacity: 1 }, { opacity: 0.45, duration: 0.2 }, c.tstrike + 0.1);
      }
      return;
    }
    if (c.mode === "pile") {
      nodes.forEach(function (n, i) {
        F(n.el, { opacity: 0, y: -700, rotation: (i % 2 ? 8 : -8) }, { opacity: 1, y: 0, rotation: (i % 2 ? 3 : -4), duration: 0.34, ease: "power2.in" }, c.tin + i * 0.16);
      });
      var wob = nodes.map(function (n) { return n.el; });
      F(wob, { rotation: function (i) { return i % 2 ? 3 : -4; } }, { rotation: function (i) { return i % 2 ? -5 : 6; }, duration: 0.5, ease: "sine.inOut" }, c.tin + names.length * 0.16 + 0.1);
      if (c.tstrike) {
        var sx = svgBox(cam, 250, cy - 260, 580, 640, "0 0 580 640");
        var p = sv("path", { d: "M30 610 L550 30", stroke: ALERTE, "stroke-width": 24, "stroke-linecap": "round", fill: "none" }, sx); draw(p, c.tstrike, 0.22, "power3.out");
        F(wob, { opacity: 1 }, { opacity: 0.45, duration: 0.2 }, c.tstrike + 0.1);
      }
      return;
    }
    nodes.forEach(function (n, i) { arrive(n.el, c.tin + i * 0.07, { s0: 1.3, d: 0.3 }); });
    if (c.mode === "chaos") {
      for (var i = 0; i < nodes.length; i++) {
        var a = nodes[i], b = nodes[(i + 2) % nodes.length];
        var p = sv("path", { d: "M" + a.x + " " + a.y + " L" + b.x + " " + b.y, stroke: FILET, "stroke-width": 5, "stroke-dasharray": "14 12", fill: "none" }, lines);
        F(p, { opacity: 0 }, { opacity: 1, duration: 0.15 }, c.tlink + i * 0.06);
        F(p, { stroke: FILET }, { stroke: ALERTE, opacity: 0.25, duration: 0.2 }, c.tbreak + i * 0.05);
        var mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
        var x = icon(cam, "croix", mx - 30, my - 30, 60, ALERTE, 7);
        F(x, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.2, ease: "back.out(3)" }, c.tbreak + i * 0.05);
      }
      F(nodes.map(function (n) { return n.el; }), { x: 0, y: 0 }, { x: function (i) { return [-26, 30, -18, 24, -30, 20][i % 6]; }, y: function (i) { return [18, -22, 26, -14, 20, -26][i % 6]; }, duration: 0.6, ease: "power2.out" }, c.tbreak);
    } else {      // hub : tout passe par Diagonales
      var hub = el("div", null, cam, { position: "absolute", left: (cx - 110) + "px", top: (cy - 110) + "px", width: "220px", height: "220px", borderRadius: "48px", background: NUIT,
        boxShadow: "0 26px 50px -18px rgba(26,35,64,.6)", clipPath: "polygon(0 0, calc(100% - 36px) 0, 100% 36px, 100% 100%, 0 100%)" });
      var im = el("img", null, hub, { position: "absolute", left: "48px", top: "50px", width: "124px" }); im.src = "assets/logo_d_light.png";
      arrive(hub, c.thub, { s0: 1.4, d: 0.34 });
      nodes.forEach(function (n, i) {
        var p = sv("path", { d: "M" + cx + " " + cy + " L" + n.x + " " + n.y, stroke: OR, "stroke-width": 6, fill: "none", "stroke-linecap": "round" }, lines);
        draw(p, c.thub + 0.15 + i * 0.06, 0.25, "power2.out");
      });
    }
  };

  /* appel à l'action : le bouton « En savoir plus » cliqué, puis le devis gratuit */
  CARDS.cta = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var by = c.by || 1000;
    var b = el("div", "bouton", cam, { left: "50%", top: by + "px" });
    b.style.marginLeft = "-340px"; b.style.width = "680px";
    el("span", null, b, null, c.btn || TH.bouton || "En savoir plus");
    var fl = el("span", "fl", b); var ic = icon(fl, "check", 0, 0, 40, NUIT, 0); ic.style.position = "relative";
    ic._p.setAttribute("d", "M18 46 46 18M24 18h22v22"); ic._p.setAttribute("stroke-width", "7");
    arrive(b, c.tbtn, { s0: 1.25, y0: 30, d: 0.34 });
    var cur = el("div", "curseur", cam, { left: "640px", top: (by + 60) + "px" });
    var cs = svgBox(cur, 0, 0, 92, 92, "0 0 64 64");
    sv("path", { d: "M14 6 L14 50 L25 40 L33 58 L41 54 L33 37 L48 37 Z", fill: "#fff", stroke: NUIT, "stroke-width": 3.6, "stroke-linejoin": "round" }, cs);
    // le curseur part du bas une fois le bouton posé (phrase dite vite : il arrivait avant le bouton, vu le 2026-10-22)
    var tcur = Math.max(c.tclick - 0.42, (c.tbtn || 0) + 0.12), dcur = Math.max(0.2, Math.min(0.42, c.tclick - tcur));
    F(cur, { opacity: 0, x: 220, y: 380 }, { opacity: 1, x: 0, y: 0, duration: dcur, ease: "power3.out" }, c.tclick - dcur);
    F(cur, { scale: 1 }, { scale: 0.86, duration: 0.07, yoyo: true, repeat: 1, ease: "power1.inOut" }, c.tclick);
    F(b, { scale: 1 }, { scale: 0.95, duration: 0.08, yoyo: true, repeat: 1, ease: "power1.inOut" }, c.tclick);
    var on = el("div", "onde", cam, { left: (655 - 30) + "px", top: (by + 64 - 30) + "px" });
    F(on, { opacity: 0.9, scale: 0.4 }, { opacity: 0, scale: 3.4, duration: 0.5, ease: "power2.out" }, c.tclick + 0.04, true);
    if (c.tdoc) {
      var doc = el("div", "panneau", cam, { left: "250px", top: (by + 210) + "px", width: "580px", height: "440px" });
      arrive(doc, c.tdoc, { s0: 1.1, y0: 120, d: 0.4 });
      el("div", null, doc, { position: "absolute", left: "44px", top: "40px", fontSize: "54px", fontWeight: "800", fontStretch: "110%", color: NUIT }, "DEVIS");
      el("div", "mono", doc, { position: "absolute", left: "46px", top: "108px", fontSize: "22px", color: "#9aa0a8" }, "votre projet");
      for (var i = 0; i < 4; i++) {
        var ln = el("div", null, doc, { position: "absolute", left: "46px", top: (170 + i * 50) + "px", width: (420 - (i % 2) * 120) + "px", height: "16px", borderRadius: "8px", background: "#e4e6ea", transformOrigin: "0 50%" });
        F(ln, { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out" }, c.tdoc + 0.2 + i * 0.06);
      }
      // texte du tampon : « GRATUIT » par défaut ; c.stamp pour un client dont le script ne dit pas « gratuit » (BT Services : « sans engagement ») ;
      // sans tstamp, pas de tampon (le script ne promet rien sur le devis)
      if (c.tstamp !== undefined && c.tstamp !== null) {
        var st = el("div", null, doc, { position: "absolute", left: (c.stampLeft || 290) + "px", top: "250px", padding: "10px 26px", border: "7px solid " + OR, borderRadius: "14px", color: ORF,
          fontSize: (c.stampSize || 56) + "px", fontWeight: "800", fontStretch: "110%", transform: "rotate(-9deg)", whiteSpace: "nowrap" }, c.stamp || "GRATUIT");
        F(st, { opacity: 0, scale: 2.2, rotation: -9 }, { opacity: 1, scale: 1, rotation: -9, duration: 0.22, ease: "power4.in" }, c.tstamp);
      }
    }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* la facture qui s'alourdit */
  CARDS.facture = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    var doc = el("div", "panneau", cam, { left: "170px", top: (c.py || 800) + "px", width: "740px", height: "720px" });
    arrive(doc, c.tdoc, { s0: 1.1, y0: 60, d: 0.36 });
    el("div", null, doc, { position: "absolute", left: "52px", top: "44px", fontSize: "58px", fontWeight: "800", fontStretch: "110%", color: NUIT }, "FACTURE");
    var lines = c.lines || 6;
    for (var i = 0; i < lines; i++) {
      var y = 150 + i * 70, red = i >= 3;
      var a = el("div", null, doc, { position: "absolute", left: "52px", top: y + "px", width: (300 - (i % 3) * 50) + "px", height: "18px", borderRadius: "9px", background: red ? "#f3c6bb" : "#e4e6ea", transformOrigin: "0 50%" });
      var b = el("div", null, doc, { position: "absolute", right: "52px", top: y + "px", width: "120px", height: "18px", borderRadius: "9px", background: red ? ALERTE : "#cfd3d9", transformOrigin: "100% 50%" });
      var t = red ? c.tadd + (i - 3) * 0.32 : c.tdoc + 0.2 + i * 0.07;
      F([a, b], { scaleX: 0 }, { scaleX: 1, duration: 0.24, ease: "power2.out" }, t);
      if (red) { var plus = el("div", null, doc, { position: "absolute", left: "8px", top: (y - 18) + "px", fontSize: "44px", fontWeight: "800", color: ALERTE }, "+");
        F(plus, { opacity: 0, scale: 2 }, { opacity: 1, scale: 1, duration: 0.2, ease: "power3.out" }, t); }
    }
    var tot = el("div", null, doc, { position: "absolute", left: "52px", right: "52px", top: "600px", height: "76px", borderTop: "4px solid " + NUIT, display: "flex", alignItems: "center", justifyContent: "space-between",
      fontSize: "40px", fontWeight: "800", fontStretch: "108%", color: NUIT }, "<span>TOTAL</span><span class='tv'></span>");
    var bar = el("div", null, tot.querySelector(".tv"), { width: "180px", height: "26px", borderRadius: "13px", background: NUIT, transformOrigin: "100% 50%" });
    F(bar, { scaleX: 0.6, backgroundColor: NUIT }, { scaleX: 1.6, backgroundColor: ALERTE, duration: 1.0, ease: "power2.in" }, c.tadd);
    F(doc, { rotation: 0 }, { rotation: -2.5, duration: 1.2, ease: "power1.inOut" }, c.tadd);
  };

  /* le logo : monde bleu nuit, le « D » se pose, le nom arrive */
  CARDS.logo = function (c, cam) {
    var bg = el("div", null, cam, { position: "absolute", inset: "-120px", background: NUIT });
    var gw = c.lw || TH.grand_w || 520;
    var g = el("div", null, cam, { position: "absolute", left: "50%", top: (c.ly || 640) + "px", width: gw + "px", marginLeft: (-gw / 2) + "px" });
    var im = el("img", null, g, { width: gw + "px", display: "block" }); im.src = "assets/logo_full_light.png";
    F(g, { opacity: 0, scale: 1.6, filter: "blur(18px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.5, ease: "power3.out" }, c.tlogo);
    if (c.title) title(cam, c.title, "centre");
    var ln = el("div", null, cam, { position: "absolute", left: "390px", top: (c.ly || 640) + (TH.grand_h || 660) + 60 + "px", width: "300px", height: "4px", background: OR, transformOrigin: "50% 50%" });
    F(ln, { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: "power3.out" }, c.tlogo + 0.3);
  };

  /* le plan qui se dessine : plans, exécution, contraintes techniques… puis le premier coup de marteau */
  CARDS.plan = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var ox = 130, oy = c.py || 780, sw = 820, sh = 640;
    var pan = el("div", "panneau", cam, { left: (ox - 40) + "px", top: (oy - 40) + "px", width: (sw + 80) + "px", height: (sh + 80) + "px" });
    arrive(pan, c.tplan - 0.1, { s0: 1.06, d: 0.3, b0: 4 });
    var s = svgBox(cam, ox, oy, sw, sh, "0 0 820 640");
    var walls = ["M20 20 H800 V620 H20 Z", "M20 300 H360", "M440 300 H800", "M360 20 V180", "M360 250 V300", "M560 300 V620", "M200 300 V460", "M200 540 V620"];
    walls.forEach(function (d, i) { var p = sv("path", { d: d, fill: "none", stroke: NUIT, "stroke-width": i ? 9 : 14, "stroke-linecap": "square" }, s); draw(p, c.tplan + i * 0.07, 0.4, "power2.out"); });
    // portes (arcs) et fenêtres
    ["M360 180 A70 70 0 0 1 430 250", "M200 460 A80 80 0 0 0 280 540"].forEach(function (d) { var p = sv("path", { d: d, fill: "none", stroke: NUIT, "stroke-width": 3, "stroke-dasharray": "6 6" }, s); F(p, { opacity: 0 }, { opacity: 1, duration: 0.3 }, c.tplan + 0.5); });
    // 02 exécution : les cotes
    if (c.texe) {
      var cot = sv("g", {}, s);
      [["M20 -6 H800", 410, -14, "8,20 m"], ["M826 20 V620", 0, 0, ""]].forEach(function () {});
      var c1 = sv("path", { d: "M20 662 H800 M20 650 V674 M800 650 V674", stroke: ORF, "stroke-width": 3, fill: "none" }, cot);
      var c2 = sv("path", { d: "M842 20 V620 M830 20 H854 M830 620 H854", stroke: ORF, "stroke-width": 3, fill: "none" }, cot);
      draw(c1, c.texe, 0.4); draw(c2, c.texe + 0.1, 0.4);
      var t1 = el("div", "mono", cam, { position: "absolute", left: (ox + 330) + "px", top: (oy + 684) + "px", fontSize: "26px", color: ORF }, c.cote1 || "8,10 m");
      F(t1, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.25 }, c.texe + 0.3);
      var hatch = sv("path", { d: "M380 40 L540 40 L540 280 L380 280 Z", fill: "rgba(198,168,96,0.18)", stroke: OR, "stroke-width": 3, "stroke-dasharray": "10 8" }, s);
      F(hatch, { opacity: 0 }, { opacity: 1, duration: 0.3 }, c.texe + 0.2);
    }
    // 03 contraintes techniques : la poutre (mur porteur) et les réseaux
    if (c.ttech) {
      var beam = sv("path", { d: "M20 300 H800", stroke: OR, "stroke-width": 22, fill: "none", "stroke-linecap": "butt" }, s); draw(beam, c.ttech, 0.4, "power3.out");
      var net = sv("path", { d: "M600 600 V420 H760 M600 420 V340", stroke: "#3b82c4", "stroke-width": 5, fill: "none", "stroke-dasharray": "14 10" }, s); draw(net, c.ttech + 0.2, 0.4);
      var tg = el("div", "puce or", cam, { left: (ox + 470) + "px", top: (oy + 250) + "px", height: "60px", fontSize: "26px" }, "mur porteur");
      arrive(tg, c.ttech + 0.25, { s0: 1.2, d: 0.26 });
    }
    (c.steps || []).forEach(function (st) { puce(cam, st.text, st.x, st.y, st.t, st); });
    if (c.thammer) {
      var hm = el("div", null, cam, { position: "absolute", left: "690px", top: (oy + 330) + "px", width: "260px", height: "260px", transformOrigin: "20% 90%" });
      var hs = svgBox(hm, 0, 0, 260, 260, "0 0 64 64");
      sv("path", { d: "M13 51l23-23", stroke: "#8a6f2f", "stroke-width": 6, "stroke-linecap": "round", fill: "none" }, hs);
      sv("path", { d: "M30 13l9-7 19 19-7 9-8-8-6 6-11-11 6-6z", fill: NUIT, stroke: NUIT, "stroke-width": 2, "stroke-linejoin": "round" }, hs);
      F(hm, { opacity: 0, rotation: 40, x: 120, y: -80 }, { opacity: 1, rotation: 40, x: 0, y: 0, duration: 0.25, ease: "power3.out" }, c.thammer - 0.45);
      F(hm, { rotation: 40 }, { rotation: -18, duration: 0.16, ease: "power4.in" }, c.thammer - 0.16);
      var sh2 = el("div", "onde", cam, { left: "690px", top: (oy + 540) + "px", borderColor: NUIT });
      F(sh2, { opacity: 0.9, scale: 0.4 }, { opacity: 0, scale: 3, duration: 0.45, ease: "power2.out" }, c.thammer, true);
      F(cam, { x: 0 }, { x: 10, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }, c.thammer);
    }
  };

  /* un chiffre qui roule (48 h, 10 ans, 20 ans…) dans son icône */
  CARDS.chiffre = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var cy = c.cy || 1080;
    if (c.ring) {
      var s = svgBox(cam, 540 - 290, cy - 290, 580, 580, "0 0 580 580");
      sv("circle", { cx: 290, cy: 290, r: 260, fill: "none", stroke: "#dfe2e6", "stroke-width": 26 }, s);
      var arc = sv("circle", { cx: 290, cy: 290, r: 260, fill: "none", stroke: OR, "stroke-width": 26, "stroke-linecap": "round", transform: "rotate(-90 290 290)" }, s);
      draw(arc, c.tnum, c.dnum || 0.9, "power2.out");
    }
    if (c.icon) { var ic = icon(cam, c.icon, 540 - (c.isize || 520) / 2, cy - (c.isize || 520) / 2 - (c.iy || 0), c.isize || 520, c.iconColor || "#dfe2e6", c.isw || 2.2);
      draw(ic._p, c.tnum - 0.2, 0.6); }
    var box = el("div", null, cam, { position: "absolute", left: "0", right: "0", top: (cy - 150) + "px", textAlign: "center", color: NUIT, fontWeight: "800", fontStretch: "112%", fontSize: (c.nsize || 250) + "px", lineHeight: "1" });
    var n = el("span", null, box); var u = el("span", null, box, { fontSize: ((c.nsize || 250) * 0.42) + "px", marginLeft: "18px", color: ORF }, c.unit || "");
    roll(n, c.from || 0, c.to, c.tnum, c.dnum || 0.9);
    arrive(box, c.tnum, { s0: 1.4, d: 0.3 });
    [["below", cy + 330], ["above", cy - 420]].forEach(function (pr) {
      var b = c[pr[0]]; if (!b) return;
      var tx = el("div", null, cam, { position: "absolute", left: "0", right: "0", top: (b.top || pr[1]) + "px", textAlign: "center", color: NUIT, fontWeight: "800", fontStretch: "110%",
        fontSize: (b.size || 72) + "px", textTransform: "uppercase" }, b.text);
      arrive(tx, b.t, { s0: 1.2, y0: 30, d: 0.28 });
    });
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* le téléphone qui reçoit le compte rendu de chantier */
  CARDS.tel = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var ph = el("div", null, cam, { position: "absolute", left: "290px", top: (c.py || 720) + "px", width: "500px", height: "900px", borderRadius: "70px", background: "#0e1013", padding: "22px",
      boxShadow: "0 40px 80px -30px rgba(15,17,20,.6)" });
    var sc = el("div", null, ph, { position: "absolute", inset: "22px", borderRadius: "52px", background: "#eef0f2", overflow: "hidden" });
    el("div", null, sc, { position: "absolute", left: "0", right: "0", top: "0", height: "120px", background: "#fff", borderBottom: "1px solid #e1e4e8" });
    var hd = el("div", null, sc, { position: "absolute", left: "30px", top: "54px", display: "flex", alignItems: "center", gap: "14px" });
    var av = el("div", null, hd, { width: "52px", height: "52px", borderRadius: "14px", background: NUIT, position: "relative" });
    var im = el("img", null, av, { position: "absolute", left: "12px", top: "12px", width: "28px" }); im.src = "assets/logo_d_light.png";
    el("div", null, hd, { fontSize: "26px", fontWeight: "700", color: NUIT }, TH.nom || "");
    arrive(ph, c.tphone, { s0: 1.15, y0: 120, d: 0.4 });
    var bub = el("div", null, sc, { position: "absolute", left: "26px", right: "60px", top: "170px", background: "#fff", borderRadius: "26px 26px 26px 8px", padding: "18px", boxShadow: "0 8px 20px -10px rgba(0,0,0,.25)" });
    var pim = el("div", null, bub, { height: "300px", borderRadius: "16px", overflow: "hidden", position: "relative" });
    var ii = el("img", null, pim, { width: "100%", height: "100%", objectFit: "cover" }); ii.src = c.photo;
    el("div", null, bub, { marginTop: "14px", fontSize: "28px", fontWeight: "700", color: NUIT }, c.msg || "Compte rendu de chantier");
    el("div", "mono", bub, { marginTop: "6px", fontSize: "20px", color: "#8a9099" }, c.msg2 || "photos · avancement · prochaines étapes");
    arrive(bub, c.tmsg, { s0: 0.8, y0: 40, d: 0.32, ease: "back.out(1.6)" });
    if (c.tmsg2) {
      var b2 = el("div", null, sc, { position: "absolute", right: "26px", top: "640px", background: NUIT, color: "#fff", borderRadius: "26px 26px 8px 26px", padding: "18px 24px", fontSize: "28px", fontWeight: "600" }, c.reply || "Parfait, merci");
      arrive(b2, c.tmsg2, { s0: 0.8, y0: 30, d: 0.3, ease: "back.out(1.6)" });
    }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* sceau (Fédération Française du Bâtiment, Architectes des Bâtiments de France) — en texte, sans logo de tiers */
  CARDS.sceau = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var cy = c.cy || 1110, r = 270;
    var s = svgBox(cam, 540 - r - 30, cy - r - 30, 2 * r + 60, 2 * r + 60, "0 0 " + (2 * r + 60) + " " + (2 * r + 60));
    var C = r + 30;
    var o1 = sv("circle", { cx: C, cy: C, r: r, fill: "#fff", stroke: NUIT, "stroke-width": 10 }, s);
    var o2 = sv("circle", { cx: C, cy: C, r: r - 34, fill: "none", stroke: OR, "stroke-width": 4 }, s);
    draw(o1, c.tseal, 0.5); draw(o2, c.tseal + 0.12, 0.5);
    var rr = r - 60;   // cercle complet qui part du bas : le texte, centré à 50 %, est en haut et n'est jamais coupé
    var defs = sv("defs", {}, s); var arc = sv("path", { id: c.id + "arc", d: "M " + C + " " + (C + rr) + " A " + rr + " " + rr + " 0 1 1 " + C + " " + (C - rr) + " A " + rr + " " + rr + " 0 1 1 " + C + " " + (C + rr) }, defs);
    var tx = sv("text", { "font-family": "Martian, monospace", "font-size": 30, fill: NUIT, "letter-spacing": 2 }, s);
    var tp = sv("textPath", { href: "#" + c.id + "arc", startOffset: "50%", "text-anchor": "middle" }, tx); tp.textContent = c.ring || "";
    F(tx, { opacity: 0 }, { opacity: 1, duration: 0.3 }, c.tseal + 0.3);
    var mid = el("div", null, cam, { position: "absolute", left: "0", right: "0", top: (cy - 40) + "px", textAlign: "center", color: NUIT, fontWeight: "800", fontStretch: "110%", fontSize: (c.msize || 64) + "px", lineHeight: "1.02" }, c.mid || "");
    arrive(mid, c.tseal + 0.2, { s0: 1.3, d: 0.3 });
    if (c.icon) { var ic = icon(cam, c.icon, 540 - 60, cy - 170, 120, OR, 4.5); draw(ic._p, c.tseal + 0.3, 0.4); }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* mosaïque de réalisations */
  CARDS.mosaique = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    (c.tiles || []).forEach(function (tile) {
      var p = el("div", "photo", cam, { left: tile.x + "px", top: tile.y + "px", width: tile.w + "px", height: tile.h + "px" });
      var im = el("img", null, p); im.src = tile.src; if (tile.pos) im.style.objectPosition = tile.pos;
      F(p, { opacity: 0, scale: 1.3, y: 60, filter: "blur(10px)" }, { opacity: 1, scale: 1, y: 0, filter: "blur(0px)", duration: 0.34, ease: "power3.out" }, tile.t);
      F(im, { scale: 1.15 }, { scale: 1.0, duration: Math.max(1, c.t1 - tile.t), ease: "power1.out" }, tile.t);
    });
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* une réalisation : grande photo à pan coupé + étiquette de lieu + puces */
  CARDS.projet = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    (c.photos || []).forEach(function (ph) { var p = photo(cam, ph.src, ph.x, ph.y, ph.w, ph.h, ph.t, { pos: ph.pos, until: ph.until || c.t1, z0: ph.z0, z1: ph.z1 });
      if (ph.tout) F(p, { opacity: 1 }, { opacity: 0, y: -40, duration: 0.2, ease: "power2.in" }, ph.tout); });
    (c.pins || []).forEach(function (pn) { var tg = el("div", "pin", cam, { left: pn.x + "px", top: pn.y + "px" }); el("span", "dot", tg); el("span", null, tg, null, pn.text);
      F(tg, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.28, ease: "power3.out" }, pn.t); });
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
    if (c.merge) {   // deux appartements superposés réunis en un duplex : deux boîtes qui s'ouvrent l'une sur l'autre + l'escalier
      var m = c.merge, s = svgBox(cam, m.x, m.y, 420, 420, "0 0 420 420");
      var a = sv("path", { d: "M30 30 H390 V200 H30 Z", fill: "#fff", stroke: NUIT, "stroke-width": 8 }, s);
      var b = sv("path", { d: "M30 220 H390 V390 H30 Z", fill: "#fff", stroke: NUIT, "stroke-width": 8 }, s);
      draw(a, m.t, 0.35); draw(b, m.t + 0.1, 0.35);
      var sep = sv("path", { d: "M30 210 H390", stroke: OR, "stroke-width": 16 }, s);
      F(sep, { opacity: 1 }, { opacity: 0, duration: 0.01 }, m.t + 0.1);
      F([a, b], { y: 0 }, { y: function (i) { return i ? -10 : 10; }, duration: 0.35, ease: "power3.inOut" }, m.tjoin);
      var st = sv("path", { d: "M120 330 H170 V290 H220 V250 H270 V210 H320 V170", fill: "none", stroke: OR, "stroke-width": 9, "stroke-linejoin": "round" }, s);
      draw(st, m.tjoin + 0.2, 0.5);
    }
    if (c.callout) { var co = c.callout; var tg2 = el("div", "puce nuit", cam, { left: co.x + "px", top: co.y + "px", fontSize: "30px" });
      var ck = icon(tg2, "check", 0, 0, 40, OR, 6); ck.style.position = "relative"; el("span", null, tg2, null, co.text);
      arrive(tg2, co.t, { s0: 1.2, x0: -20, d: 0.3 }); draw(ck._p, co.t + 0.15, 0.25); }
  };

  /* les combles : la charpente sous un toit de Paris (zinc et lucarnes) qui se dessine */
  CARDS.combles = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var s = svgBox(cam, 90, c.py || 860, 900, 560, "0 0 900 560");
    var parts = [
      ["M60 300 L200 90 H700 L840 300", 10], ["M40 300 H860", 8], ["M80 300 V540 H820 V300", 7],
      ["M290 90 V40 H330 V90", 6], ["M590 90 V40 H630 V90", 6],
      ["M250 300 V200 L300 150 L350 200 V300", 6], ["M550 300 V200 L600 150 L650 200 V300", 6],
      ["M200 90 L450 300 L700 90", 3.5], ["M450 90 V300", 3.5]
    ];
    parts.forEach(function (pp, i) { var p = sv("path", { d: pp[0], fill: "none", stroke: i >= 7 ? OR : NUIT, "stroke-width": pp[1], "stroke-linejoin": "round", "stroke-linecap": "round" }, s);
      draw(p, c.tdraw + i * 0.08, 0.45, "power2.out"); });
    for (var k = 0; k < 6; k++) { var z = sv("path", { d: "M" + (230 + k * 80) + " 100 L" + (150 + k * 110) + " 290", stroke: "#c3c8cf", "stroke-width": 2, fill: "none" }, s);
      F(z, { opacity: 0 }, { opacity: 1, duration: 0.3 }, c.tdraw + 0.5 + k * 0.03); }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* coches : « budget ✓ délais ✓ qualité ✓ », ou les engagements */
  CARDS.coches = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    (c.items || []).forEach(function (it, i) {
      var p = el("div", "panneau", cam, { left: "90px", top: it.y + "px", width: "900px", height: (it.h || 150) + "px" });
      arrive(p, it.t, { s0: 1.12, x0: -60, d: 0.32 });
      var ib = el("div", null, p, { position: "absolute", left: "26px", top: ((it.h || 150) / 2 - 50) + "px", width: "100px", height: "100px", borderRadius: "22px", background: "#eef0f3" });
      if (it.ic) icon(ib, it.ic, 14, 14, 72, NUIT, 3.6);
      if (it.small) el("div", "mono", p, { position: "absolute", left: "160px", top: ((it.h || 150) / 2 - 46) + "px", fontSize: "22px", color: ORF }, it.small);
      el("div", null, p, { position: "absolute", left: "160px", right: "130px", top: ((it.h || 150) / 2 - (it.small ? 12 : 26)) + "px", fontSize: (it.size || 46) + "px", fontWeight: "800", fontStretch: "108%",
        color: NUIT, textTransform: "uppercase", lineHeight: "1" }, it.text);
      if (it.nock) return;                                     // (avocate) liste sans coche : les métiers
      var ck = svgBox(p, 780, (it.h || 150) / 2 - 44, 88, 88, "0 0 64 64");
      sv("circle", { cx: 32, cy: 32, r: 30, fill: it.mark === "non" ? ALERTE : it.mark === "attente" ? NUIT : OR }, ck);
      var pk = sv("path", { d: it.mark === "non" ? "M21 21l22 22M43 21 21 43" : it.mark === "attente" ? "M22 16h20M22 48h20M24 16c0 10 16 12 16 16s-16 6-16 16M40 16c0 10-16 12-16 16s16 6 16 16" : "M17 33l10 10 20-20",
        fill: "none", stroke: "#fff", "stroke-width": it.mark === "attente" ? 4 : 7, "stroke-linecap": "round", "stroke-linejoin": "round" }, ck);
      F(ck, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.5)" }, (it.tck || it.t) + 0.18);
      draw(pk, (it.tck || it.t) + 0.26, 0.22, "power2.out");
    });
  };

  /* le calendrier du mois : quelques places seulement */
  CARDS.calendrier = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var x0 = 150, y0 = c.py || 860, cw = 112, chh = 104;
    var pan = el("div", "panneau", cam, { left: (x0 - 60) + "px", top: (y0 - 130) + "px", width: (7 * cw + 120) + "px", height: (5 * chh + 190) + "px" });
    arrive(pan, c.tcal, { s0: 1.1, y0: 40, d: 0.34 });
    var hd = el("div", null, pan, { position: "absolute", left: "0", right: "0", top: "0", height: "90px", background: NUIT, display: "flex", alignItems: "center", paddingLeft: "40px",
      color: "#fff", fontSize: "36px", fontWeight: "800", fontStretch: "108%" }, c.month || "CE MOIS-CI");
    var n = 0;
    for (var r = 0; r < 5; r++) for (var k = 0; k < 7; k++) {
      var cell = el("div", null, pan, { position: "absolute", left: (60 + k * cw) + "px", top: (120 + r * chh) + "px", width: (cw - 14) + "px", height: (chh - 14) + "px", borderRadius: "14px", background: "#eef0f3" });
      F(cell, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.18, ease: "power2.out" }, c.tcal + 0.1 + n * 0.008); n++;
    }
    (c.slots || [[0, 2], [1, 4], [2, 1]]).forEach(function (sl, i) {
      var cell = el("div", null, pan, { position: "absolute", left: (60 + sl[1] * cw) + "px", top: (120 + sl[0] * chh) + "px", width: (cw - 14) + "px", height: (chh - 14) + "px", borderRadius: "14px", background: OR });
      var ic = icon(cell, "check", (cw - 14) / 2 - 26, (chh - 14) / 2 - 26, 52, NUIT, 7);
      F(cell, { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.24, ease: "power3.out" }, c.tslots + i * 0.22);
      draw(ic._p, c.tslots + i * 0.22 + 0.12, 0.2);
    });
    if (c.tfull) { var fl = el("div", "puce nuit", cam, { left: "560px", top: (y0 + 5 * chh + 20) + "px" }, "places limitées"); arrive(fl, c.tfull, { s0: 1.3, d: 0.28 }); }
  };

  /* la question (« qui va le concevoir et le piloter ? ») : un grand point d'interrogation qui se trace */
  CARDS.question = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "centre");
    var s = svgBox(cam, 340, c.qy || 1060, 400, 520, "0 0 400 520");
    var q = sv("path", { d: "M90 150 C90 60 160 30 205 30 C270 30 320 75 320 140 C320 210 260 230 230 260 C205 285 200 310 200 350", fill: "none", stroke: OR, "stroke-width": 44, "stroke-linecap": "round" }, s);
    draw(q, c.tq, 0.6, "power2.inOut");
    var d = sv("circle", { cx: 200, cy: 450, r: 30, fill: OR }, s);
    F(d, { opacity: 0, attr: { r: 0 } }, { opacity: 1, attr: { r: 30 }, duration: 0.22, ease: "back.out(3)" }, c.tq + 0.55);
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* face à face : ce que font les autres (démolir, reconstruire) / ce qui manque (concevoir, finir) */
  CARDS.duo = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    (c.items || []).forEach(function (it) {
      var p = el("div", "panneau", cam, { left: it.x + "px", top: it.y + "px", width: "430px", height: "300px" });
      arrive(p, it.t, { s0: 1.15, y0: 40, d: 0.3 });
      icon(p, it.ic, 40, 40, 110, it.ok ? NUIT : "#9aa0a8", 3.6);
      el("div", null, p, { position: "absolute", left: "40px", top: "180px", fontSize: Math.min(48, Math.floor(350 / (it.text.length * 0.8))) + "px", fontWeight: "800", fontStretch: "108%",
        color: it.ok ? NUIT : "#9aa0a8", textTransform: "uppercase", whiteSpace: "nowrap" }, it.text);
      var mk = svgBox(p, 300, 36, 96, 96, "0 0 64 64");
      sv("circle", { cx: 32, cy: 32, r: 30, fill: it.ok ? OR : ALERTE }, mk);
      var pk = sv("path", { d: it.ok ? "M17 33l10 10 20-20" : "M20 20l24 24M44 20 20 44", fill: "none", stroke: "#fff", "stroke-width": 7, "stroke-linecap": "round" }, mk);
      F(mk, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.5)" }, it.tmark);
      draw(pk, it.tmark + 0.08, 0.2);
    });
  };

  /* bilingue : FR | EN, et le globe */
  CARDS.bilingue = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var g = icon(cam, "globe", 330, c.gy || 1000, 420, "#d3d7dc", 2.4); draw(g._p, c.tglobe, 0.8);
    var fr = el("div", "puce nuit", cam, { left: "200px", top: ((c.gy || 1000) + 150) + "px", height: "120px", fontSize: "64px", padding: "0 44px" }, "FR");
    var en = el("div", "puce or", cam, { left: "640px", top: ((c.gy || 1000) + 150) + "px", height: "120px", fontSize: "64px", padding: "0 44px" }, "EN");
    arrive(fr, c.tfr, { s0: 1.4, x0: -40, d: 0.3 }); arrive(en, c.ten, { s0: 1.4, x0: 40, d: 0.3 });
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* l'artisan injoignable : le journal d'appels se remplit d'appels sans réponse */
  CARDS.appels = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    var py = c.py || 760;
    var ph = el("div", null, cam, { position: "absolute", left: "290px", top: py + "px", width: "500px", height: "900px", borderRadius: "70px", background: "#0e1013", boxShadow: "0 40px 80px -30px rgba(15,17,20,.6)" });
    var sc = el("div", null, ph, { position: "absolute", inset: "22px", borderRadius: "52px", background: "#fff", overflow: "hidden" });
    el("div", null, sc, { position: "absolute", left: "34px", top: "60px", fontSize: "40px", fontWeight: "800", fontStretch: "106%", color: "#0f1114" }, "Récents");
    arrive(ph, c.tphone, { s0: 1.15, y0: 120, d: 0.38 });
    (c.calls || [0, 1, 2, 3]).forEach(function (_, i) {
      var r = el("div", null, sc, { position: "absolute", left: "26px", right: "26px", top: (140 + i * 118) + "px", height: "104px", borderBottom: "2px solid #eceef1", display: "flex", alignItems: "center", gap: "18px" });
      var ic = icon(r, "tel", 0, 0, 56, ALERTE, 4); ic.style.position = "relative";
      var tx = el("div", null, r);
      el("div", null, tx, { fontSize: "32px", fontWeight: "700", color: ALERTE }, c.who || "Artisan");
      el("div", "mono", tx, { fontSize: "20px", color: "#8a9099" }, c.what || "sans réponse");
      F(r, { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.24, ease: "power3.out" }, c.tcalls + i * 0.22);
    });
    var bd = el("div", null, cam, { position: "absolute", left: "730px", top: (py - 30) + "px", width: "96px", height: "96px", borderRadius: "50%", background: ALERTE, color: "#fff",
      display: "flex", alignItems: "center", justifyContent: "center", fontSize: "52px", fontWeight: "800" }, String((c.calls || [0, 1, 2, 3]).length));
    F(bd, { opacity: 0, scale: 0.2 }, { opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }, c.tcalls + 0.75);
  };

  /* la frise : de la conception à la livraison, un seul fil */
  CARDS.frise = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var y = c.fy || 1080, x0 = 150, x1 = 930;
    var base = el("div", null, cam, { position: "absolute", left: x0 + "px", top: y + "px", width: (x1 - x0) + "px", height: "10px", borderRadius: "5px", background: "#dfe2e6" });
    F(base, { opacity: 0 }, { opacity: 1, duration: 0.2 }, c.ta);
    var bar = el("div", null, cam, { position: "absolute", left: x0 + "px", top: y + "px", width: (x1 - x0) + "px", height: "10px", borderRadius: "5px", background: OR, transformOrigin: "0 50%" });
    F(bar, { scaleX: 0 }, { scaleX: 1, duration: Math.max(0.4, c.tb - c.ta), ease: "power1.inOut" }, c.ta + 0.1);
    for (var k = 0; k < 5; k++) {
      var dot = el("div", null, cam, { position: "absolute", left: (x0 + k * (x1 - x0) / 4 - 16) + "px", top: (y - 11) + "px", width: "32px", height: "32px", borderRadius: "50%", background: "#fff", border: "6px solid " + NUIT });
      F(dot, { scale: 0 }, { scale: 1, duration: 0.2, ease: "back.out(2)" }, c.ta + 0.1 + k * Math.max(0.1, (c.tb - c.ta) / 4));
    }
    var puck = el("div", null, cam, { position: "absolute", left: (x0 - 60) + "px", top: (y - 55) + "px", width: "120px", height: "120px", borderRadius: "28px", background: NUIT,
      boxShadow: "0 20px 40px -16px rgba(26,35,64,.6)", clipPath: "polygon(0 0, calc(100% - 22px) 0, 100% 22px, 100% 100%, 0 100%)" });
    var im = el("img", null, puck, { position: "absolute", left: "28px", top: "28px", width: "64px" }); im.src = "assets/logo_d_light.png";
    F(puck, { x: 0, opacity: 0 }, { x: 0, opacity: 1, duration: 0.2 }, c.ta);
    F(puck, { x: 0 }, { x: x1 - x0, duration: Math.max(0.4, c.tb - c.ta), ease: "power1.inOut" }, c.ta + 0.1);
    var A = el("div", "puce nuit", cam, { left: "90px", top: (y + 90) + "px" }); var ia = icon(A, c.ica || "regle", 0, 0, 46, OR, 4); ia.style.position = "relative"; el("span", null, A, null, c.a);
    arrive(A, c.ta, { s0: 1.25, y0: 20, d: 0.28 });
    var B = el("div", "puce or", cam, { right: "90px", top: (y + 90) + "px" }); var ib = icon(B, c.icb || "cle", 0, 0, 46, NUIT, 4); ib.style.position = "relative"; el("span", null, B, null, c.b);
    arrive(B, c.tb, { s0: 1.25, y0: 20, d: 0.28 });
  };

  /* des finitions approximatives : le carrelage dont les carreaux ne tombent pas juste */
  CARDS.finitions = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    var x0 = 190, y0 = c.py || 800, sz = 170, g = 6;
    var pan = el("div", "panneau", cam, { left: (x0 - 50) + "px", top: (y0 - 50) + "px", width: (4 * sz + 3 * g + 100) + "px", height: (4 * sz + 3 * g + 100) + "px", background: "#d9dbdf" });
    arrive(pan, c.tgrid, { s0: 1.08, d: 0.3 });
    var bad = c.bad || [[1, 2, 7, 10, -8], [2, 1, -9, 6, 6], [3, 3, 12, -8, -5], [0, 3, -6, -12, 9]];
    var badmap = {}; bad.forEach(function (b) { badmap[b[0] + "," + b[1]] = b; });
    for (var r = 0; r < 4; r++) for (var k = 0; k < 4; k++) {
      var t = el("div", null, cam, { position: "absolute", left: (x0 + k * (sz + g)) + "px", top: (y0 + r * (sz + g)) + "px", width: sz + "px", height: sz + "px", background: "#fbfbfa",
        boxShadow: "inset 0 0 0 1px #e3e5e8" });
      F(t, { opacity: 0, scale: 0.7 }, { opacity: 1, scale: 1, duration: 0.18, ease: "power2.out" }, c.tgrid + 0.08 + (r * 4 + k) * 0.015);
      var b = badmap[r + "," + k];
      if (b) {
        F(t, { x: 0, y: 0, rotation: 0 }, { x: b[2], y: b[3], rotation: b[4], duration: 0.28, ease: "back.out(2)" }, c.tbad + (r + k) * 0.05);
        var o = el("div", null, cam, { position: "absolute", left: (x0 + k * (sz + g) - 14) + "px", top: (y0 + r * (sz + g) - 14) + "px", width: (sz + 28) + "px", height: (sz + 28) + "px",
          borderRadius: "50%", border: "6px solid " + ALERTE });
        F(o, { opacity: 0, scale: 1.6 }, { opacity: 1, scale: 1, duration: 0.22, ease: "power3.out" }, c.tbad + 0.3 + (r + k) * 0.05);
      }
    }
  };


  /* ---------- cartes ajoutées pour les clients de l'agence de Rayan (kit_motion) ---------- */

  /* agenda du mois (sans aucun chiffre inventé : des cases, pas des dates)
     marks : [{r, k, t, kind: "sign" | "ok" | "x" | "cur", text}] cases marquées à leur instant ;
     move  : {cells: [[r, k, t], …], text} -> la case « démarrage » saute de case en case (repoussée), chaque case quittée est barrée ;
     arc   : {from: [r, k], to: [r, k], t, text} -> une flèche courbe entre deux cases, avec sa légende */
  CARDS.agenda = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.pb ? "pb" : "");
    var x0 = 150, y0 = c.py || 860, cw = 112, chh = 104;
    var pan = el("div", "panneau", cam, { left: (x0 - 60) + "px", top: (y0 - 130) + "px", width: (7 * cw + 120) + "px", height: (5 * chh + 190) + "px" });
    arrive(pan, c.tcal, { s0: 1.1, y0: 40, d: 0.34 });
    el("div", null, pan, { position: "absolute", left: "0", right: "0", top: "0", height: "90px", background: NUIT, display: "flex", alignItems: "center", paddingLeft: "40px",
      color: "#fff", fontSize: "36px", fontWeight: "800", fontStretch: "108%" }, c.month || "PLANNING");
    var n = 0, cx = function (k) { return x0 + k * cw; }, cy = function (r) { return y0 + r * chh; };
    for (var r = 0; r < 5; r++) for (var k = 0; k < 7; k++) {
      var cell = el("div", null, cam, { position: "absolute", left: cx(k) + "px", top: cy(r) + "px", width: (cw - 14) + "px", height: (chh - 14) + "px", borderRadius: "14px", background: "#eef0f3" });
      F(cell, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.18, ease: "power2.out" }, c.tcal + 0.1 + n * 0.008); n++;
    }
    function tag(r, k, kind, t, text) {
      var bg = kind === "sign" ? NUIT : kind === "x" ? "#f6d4cc" : OR;
      var d = el("div", null, cam, { position: "absolute", left: cx(k) + "px", top: cy(r) + "px", width: (cw - 14) + "px", height: (chh - 14) + "px", borderRadius: "14px", background: bg });
      var ic = kind === "sign" ? icon(d, "contrat", (cw - 14) / 2 - 28, (chh - 14) / 2 - 28, 56, "#fff", 4.5) : kind === "x" ? icon(d, "croix", (cw - 14) / 2 - 24, (chh - 14) / 2 - 24, 48, ALERTE, 7)
        : icon(d, kind === "cur" ? "calendrier" : "check", (cw - 14) / 2 - 26, (chh - 14) / 2 - 26, 52, NUIT, kind === "cur" ? 5 : 7);
      F(d, { opacity: 0, scale: 1.8 }, { opacity: 1, scale: 1, duration: 0.24, ease: "power3.out" }, t);
      if (kind !== "cur") draw(ic._p, t + 0.12, 0.2);
      if (text) { var p = el("div", "puce" + (kind === "sign" ? " nuit" : kind === "x" ? "" : " or"), cam, { left: Math.min(760, Math.max(90, cx(k) - 60)) + "px", top: (cy(r) - 92) + "px", height: "62px", fontSize: "28px" }, text);
        if (kind === "x") { p.style.background = ALERTE; p.style.color = "#fff"; }
        arrive(p, t + 0.08, { s0: 1.25, y0: 16, d: 0.26 }); }
      return d;
    }
    (c.marks || []).forEach(function (m) { tag(m.r, m.k, m.kind, m.t, m.text); });
    if (c.move) {
      var cells = c.move.cells, tok = tag(cells[0][0], cells[0][1], "cur", cells[0][2], c.move.text);
      for (var i = 1; i < cells.length; i++) {
        var a = cells[i - 1], b = cells[i];
        F(tok, { x: (cx(a[1]) - cx(cells[0][1])), y: (cy(a[0]) - cy(cells[0][0])) }, { x: (cx(b[1]) - cx(cells[0][1])), y: (cy(b[0]) - cy(cells[0][0])), duration: 0.36, ease: "power3.inOut" }, b[2], true);
        tag(a[0], a[1], "x", b[2] + 0.18);
      }
      if (c.move.late) { var lt = el("div", "puce", cam, { left: "700px", top: (y0 - 122) + "px", height: "64px", fontSize: "30px", background: ALERTE, color: "#fff" }, c.move.late);
        arrive(lt, c.move.tlate || cells[cells.length - 1][2] + 0.3, { s0: 1.3, d: 0.26 }); }
    }
    if (c.weeks) {     // des semaines entières perdues : une bande rouge hachurée par ligne, puis sa légende
      c.weeks.rows.forEach(function (r, i) {
        var t = c.weeks.t + i * (c.weeks.step || 0.28);
        var band = el("div", null, cam, { position: "absolute", left: (x0 - 8) + "px", top: (cy(r) - 6) + "px", width: (7 * cw - 0) + "px", height: (chh - 2) + "px", borderRadius: "16px",
          background: "repeating-linear-gradient(135deg, rgba(200,40,30,0.85) 0 12px, rgba(200,40,30,0.55) 12px 24px)", transformOrigin: "0 50%" });
        F(band, { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power3.out" }, t);
        var tx = el("div", "puce", cam, { left: "830px", top: (cy(r) + 8) + "px", height: "60px", fontSize: "26px", background: ALERTE, color: "#fff" }, (c.weeks.text || "semaine") + " " + (i + 1));
        arrive(tx, t + 0.12, { s0: 1.25, x0: 30, d: 0.24 });
      });
    }
    if (c.arc) {
      var A = c.arc, ax = cx(A.from[1]) + (cw - 14) / 2, ay = cy(A.from[0]) + (chh - 14) / 2, bx = cx(A.to[1]) + (cw - 14) / 2, by = cy(A.to[0]) + (chh - 14) / 2;
      var sv0 = svgBox(cam, 0, 0, W, H), vert = Math.abs(bx - ax) < 10, my = Math.min(ay, by) - 150, pth, hd, lx, ly;
      if (vert) {      // même colonne (deux semaines plus tard) : la flèche contourne par la droite
        pth = sv("path", { d: "M" + (ax + 52) + " " + ay + " C" + (ax + 300) + " " + ay + " " + (bx + 300) + " " + by + " " + (bx + 58) + " " + by, fill: "none", stroke: OR, "stroke-width": 9, "stroke-linecap": "round", "stroke-dasharray": "2 16" }, sv0);
        hd = sv("path", { d: "M" + (bx + 84) + " " + (by - 18) + " L" + (bx + 58) + " " + by + " L" + (bx + 84) + " " + (by + 18), fill: "none", stroke: OR, "stroke-width": 9, "stroke-linecap": "round", "stroke-linejoin": "round" }, sv0);
        lx = ax + 240; ly = (ay + by) / 2 - 34;
      } else {
        pth = sv("path", { d: "M" + ax + " " + (ay - 40) + " C" + ax + " " + my + " " + bx + " " + my + " " + bx + " " + (by - 46), fill: "none", stroke: OR, "stroke-width": 9, "stroke-linecap": "round", "stroke-dasharray": "2 16" }, sv0);
        hd = sv("path", { d: "M" + (bx - 16) + " " + (by - 70) + " L" + bx + " " + (by - 44) + " L" + (bx + 16) + " " + (by - 70), fill: "none", stroke: OR, "stroke-width": 9, "stroke-linecap": "round", "stroke-linejoin": "round" }, sv0);
        lx = (ax + bx) / 2 - 170; ly = my - 40;
      }
      draw(pth, A.t, 0.55, "power2.inOut");
      F(hd, { opacity: 0 }, { opacity: 1, duration: 0.12 }, A.t + 0.5);
      if (A.text) { var lb = el("div", "puce nuit", cam, { left: lx + "px", top: ly + "px", fontSize: "34px" }, A.text); arrive(lb, A.t + 0.25, { s0: 1.25, d: 0.28 }); }
    }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* le devis : lignes qui s'écrivent, « prix » coché, « date de démarrage » vide et barrée ; mode pile : des devis tombent et s'empilent */
  CARDS.devis = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.pb ? "pb" : "");
    var y0 = c.py || 780;
    function doc(x, y, w, h, t, rot) {
      var d = el("div", "panneau", cam, { left: x + "px", top: y + "px", width: w + "px", height: h + "px" });
      el("div", null, d, { position: "absolute", left: "44px", top: "38px", fontSize: "54px", fontWeight: "800", fontStretch: "110%", color: NUIT }, "DEVIS");
      el("div", "mono", d, { position: "absolute", left: "46px", top: "104px", fontSize: "22px", color: "#9aa0a8" }, c.sub || "rénovation");
      for (var i = 0; i < 3; i++) { var ln = el("div", null, d, { position: "absolute", left: "46px", top: (160 + i * 44) + "px", width: (w - 140 - (i % 2) * 120) + "px", height: "14px", borderRadius: "7px", background: "#e4e6ea", transformOrigin: "0 50%" });
        F(ln, { scaleX: 0 }, { scaleX: 1, duration: 0.25, ease: "power2.out" }, t + 0.15 + i * 0.05); }
      F(d, { opacity: 0, y: -260, rotation: rot || 0, scale: 1.08 }, { opacity: 1, y: 0, rotation: rot || 0, scale: 1, duration: 0.34, ease: c.mode === "pile" ? "power2.in" : "power3.out" }, t);
      return d;
    }
    if (c.mode === "pile") {
      (c.drops || []).forEach(function (t, i) { doc(170 + (i % 2 ? 26 : -18), y0 + 120 - i * 34, 740, 520, t, i % 2 ? 3.5 : -4); });
      if (c.tq) { var b = el("div", "puce", cam, { left: "530px", top: (y0 + 690) + "px", background: ALERTE, color: "#fff" }, c.qtext || "sans réponse"); arrive(b, c.tq, { s0: 1.3, d: 0.26 });
        [[150, y0 + 40], [860, y0 + 200], [200, y0 + 560]].forEach(function (p, i) { var q = el("div", null, cam, { position: "absolute", left: p[0] + "px", top: p[1] + "px", fontSize: "110px", fontWeight: "800", color: ALERTE }, "?");
          F(q, { opacity: 0, scale: 0.3, rotation: -20 }, { opacity: 1, scale: 1, rotation: (i - 1) * 10, duration: 0.24, ease: "back.out(2.6)" }, c.tq + 0.1 + i * 0.08); }); }
      return;
    }
    var d = doc(170, y0, 740, 700, c.tdoc);
    if (c.tflou !== undefined) {
      F(d, { filter: "blur(0px)" }, { filter: "blur(9px)", duration: 0.5, ease: "power2.in" }, c.tflou, true);
      var fq = el("div", null, cam, { position: "absolute", left: "0", right: "0", top: (y0 + 250) + "px", textAlign: "center", fontSize: "200px", fontWeight: "800", color: ALERTE }, "?");
      F(fq, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.26, ease: "back.out(2.6)" }, c.tflou + 0.35);
    }
    function row(y, txt, t, ok) {
      var r = el("div", null, d, { position: "absolute", left: "46px", right: "46px", top: y + "px", height: "96px", borderTop: "3px solid #eceef1", display: "flex", alignItems: "center", justifyContent: "space-between",
        fontSize: "40px", fontWeight: "800", fontStretch: "108%", color: NUIT }, "<span>" + txt + "</span>");
      var mk = svgBox(r, 0, 0, 80, 80, "0 0 64 64"); mk.style.position = "relative";
      sv("circle", { cx: 32, cy: 32, r: 30, fill: ok ? OR : ALERTE }, mk);
      var pk = sv("path", { d: ok ? "M17 33l10 10 20-20" : "M20 20l24 24M44 20 20 44", fill: "none", stroke: "#fff", "stroke-width": 7, "stroke-linecap": "round" }, mk);
      F(r, { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.26, ease: "power3.out" }, t);
      F(mk, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.5)" }, t + 0.2); draw(pk, t + 0.28, 0.2);
      return r;
    }
    if (c.tprix !== undefined) row(330, c.prix || "PRIX", c.tprix, true);
    if (c.tdate !== undefined) { var r2 = row(450, c.date || "DATE DE DÉMARRAGE", c.tdate, false);
      var dash = el("div", null, d, { position: "absolute", left: "46px", top: "560px", fontSize: "34px", fontWeight: "700", color: "#9aa0a8" }, c.vide || "— à définir —");
      F(dash, { opacity: 0 }, { opacity: 1, duration: 0.3 }, c.tdate + 0.3); }
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* la courbe : le budget engagé monte (barres), la valeur du bien reste à plat (rouge) ou monte (couleur du client) */
  CARDS.courbe = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.pb ? "pb" : "");
    var ox = 150, oy = c.py || 820, gw = 780, gh = 560;
    var pan = el("div", "panneau", cam, { left: (ox - 60) + "px", top: (oy - 50) + "px", width: (gw + 120) + "px", height: (gh + 150) + "px" });
    arrive(pan, c.tpan, { s0: 1.08, y0: 40, d: 0.34 });
    var s = svgBox(cam, ox, oy, gw, gh, "0 0 " + gw + " " + gh);
    var ax = sv("path", { d: "M0 0 V" + gh + " H" + gw, fill: "none", stroke: "#c3c8cf", "stroke-width": 4 }, s); draw(ax, c.tpan + 0.1, 0.35);
    var n = 5, bw = 90;
    for (var i = 0; i < n; i++) {
      var hgt = 80 + i * 90, b = sv("rect", { x: 40 + i * 150, y: gh - hgt, width: bw, height: hgt, rx: 10, fill: c.barFill || "#d9dce1" }, s);
      F(b, { attr: { y: gh, height: 0 } }, { attr: { y: gh - hgt, height: hgt }, duration: 0.3, ease: "power3.out" }, c.tbars + i * 0.1);
    }
    var lab1 = el("div", "puce", cam, { left: "90px", top: (oy + gh + 28) + "px", fontSize: "28px", height: "60px" }, c.barText || "budget engagé");
    arrive(lab1, c.tbars + 0.2, { s0: 1.2, d: 0.26 });
    var up = c.mode === "monte", col = up ? OR : ALERTE;
    var d = up ? "M40 " + (gh - 60) + " C 250 " + (gh - 120) + " 420 " + (gh - 280) + " " + (gw - 40) + " 60" : "M40 " + (gh - 70) + " C 260 " + (gh - 90) + " 480 " + (gh - 60) + " " + (gw - 40) + " " + (gh - 95);
    var ln = sv("path", { d: d, fill: "none", stroke: col, "stroke-width": 12, "stroke-linecap": "round" }, s); draw(ln, c.tline, 0.7, "power2.inOut");
    var dot = sv("circle", { cx: gw - 40, cy: up ? 60 : gh - 95, r: 18, fill: col }, s);
    F(dot, { opacity: 0, attr: { r: 0 } }, { opacity: 1, attr: { r: 18 }, duration: 0.2, ease: "back.out(3)" }, c.tline + 0.65);
    var lab2 = el("div", "puce", cam, { left: "560px", top: (oy + gh + 28) + "px", fontSize: "28px", height: "60px", background: col, color: up ? NUIT : "#fff" }, c.lineText || "valeur du bien");
    arrive(lab2, c.tline + 0.4, { s0: 1.2, d: 0.26 });
    (c.chips || []).forEach(function (p) { puce(cam, p.text, p.x, p.y, p.t, p); });
  };

  /* trois entreprises (storytelling) : trois cartes, puis le sort de chacune à son instant */
  CARDS.trois = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.pb ? "pb" : "");
    var y = c.py || 900, xs = [90, 400, 710], fates = c.fates || [];
    xs.forEach(function (x, i) {
      var p = el("div", "panneau", cam, { left: x + "px", top: y + "px", width: "280px", height: "430px" });
      icon(p, "maison", 70, 50, 140, NUIT, 3.6);
      el("div", "mono", p, { position: "absolute", left: "0", right: "0", top: "220px", textAlign: "center", fontSize: "24px", color: "#8a9099" }, "entreprise");
      el("div", null, p, { position: "absolute", left: "0", right: "0", top: "250px", textAlign: "center", fontSize: "110px", fontWeight: "800", fontStretch: "110%", color: NUIT }, String(i + 1));
      arrive(p, c.tin + i * 0.16, { s0: 1.3, y0: 40, d: 0.3 });
      var f = fates[i]; if (!f) return;
      var bad = el("div", null, cam, { position: "absolute", left: (x + 20) + "px", top: (y + 450) + "px", width: "240px", display: "flex", flexDirection: "column", alignItems: "center", gap: "10px" });
      var ic = icon(bad, f.ic, 0, 0, 110, ALERTE, 4.6); ic.style.position = "relative";
      el("div", null, bad, { fontSize: "30px", fontWeight: "800", fontStretch: "106%", color: ALERTE, textAlign: "center", lineHeight: "1.05", textTransform: "uppercase" }, f.text);
      arrive(bad, f.t, { s0: 1.3, y0: 30, d: 0.28 });
      F(p, { opacity: 1, filter: "blur(0px)" }, { opacity: f.fade ? 0.25 : 0.55, filter: f.blur ? "blur(5px)" : "blur(0px)", duration: 0.4, ease: "power2.out" }, f.t + 0.1, true);
    });
  };

  /* jalons d'un parcours : une colonne de moments (icône + grand chiffre + légende) qui arrivent chacun sur son mot */
  CARDS.jalons = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var y0 = c.py || 760, step = c.step || 250;
    var rail = el("div", null, cam, { position: "absolute", left: "176px", top: (y0 + 40) + "px", width: "8px", height: ((c.items || []).length - 1) * step + "px", borderRadius: "4px", background: "#dfe2e6", transformOrigin: "50% 0" });
    F(rail, { scaleY: 0 }, { scaleY: 1, duration: Math.max(0.5, ((c.items || [{}])[(c.items || []).length - 1].t || 1) - (c.items[0].t || 0)), ease: "none" }, c.items[0].t);
    (c.items || []).forEach(function (it, i) {
      var y = y0 + i * step;
      var puck = el("div", null, cam, { position: "absolute", left: "110px", top: (y - 30) + "px", width: "140px", height: "140px", borderRadius: "30px", background: i === c.items.length - 1 ? OR : NUIT,
        clipPath: "polygon(0 0, calc(100% - 24px) 0, 100% 24px, 100% 100%, 0 100%)" });
      icon(puck, it.ic, 30, 30, 80, i === c.items.length - 1 ? NUIT : "#fff", 4);
      arrive(puck, it.t, { s0: 1.4, d: 0.3 });
      var big = el("div", null, cam, { position: "absolute", left: "290px", top: (y - 34) + "px", fontSize: (it.size || 96) + "px", fontWeight: "800", fontStretch: "112%", color: NUIT, lineHeight: "1", whiteSpace: "nowrap" }, it.big);
      arrive(big, it.t + 0.06, { s0: 1.25, x0: 30, d: 0.3 });
      var sm = el("div", null, cam, { position: "absolute", left: "294px", top: (y + 70) + "px", right: "80px", fontSize: "34px", fontWeight: "700", fontStretch: "104%", color: ENCRE2, textTransform: "uppercase", lineHeight: "1.05" }, it.small);
      F(sm, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.26, ease: "power3.out" }, it.t + 0.16);
    });
  };

  /* la propriété vue de haut : la maison et son jardin, la parcelle voisine qui s'ajoute, le terrain de pétanque (avec la vraie photo),
     puis la voiturette qui roule de la maison au terrain (Les Maisons de Demain, la preuve d'Éguilles) */
  CARDS.propriete = function (c, cam) {
    label(cam, c.label); title(cam, c.title);
    var x0 = 90, y0 = c.py || 800, pw = 900, ph = 640;
    var pan = el("div", "panneau", cam, { left: x0 + "px", top: y0 + "px", width: pw + "px", height: ph + "px", background: "#eef1ea" });
    arrive(pan, c.tplan, { s0: 1.08, y0: 40, d: 0.36 });
    var s = svgBox(cam, x0, y0, pw, ph, "0 0 " + pw + " " + ph);
    // la parcelle d'origine : jardin, maison (toit en croupe), allée
    var lot = sv("path", { d: "M40 40 H500 V600 H40 Z", fill: "#dfe8d2", stroke: NUIT, "stroke-width": 5 }, s); draw(lot, c.tplan + 0.15, 0.5);
    // la maison vue du ciel : toit de tuiles à quatre pans (faîtage au centre), arbres du jardin
    var mais = sv("path", { d: "M120 110 H370 V300 H120 Z", fill: "#c8704a", stroke: NUIT, "stroke-width": 6 }, s);
    F(mais, { opacity: 0, scale: 0.8, transformOrigin: "245px 205px" }, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)" }, c.tplan + 0.3);
    var toit = sv("path", { d: "M120 110 L195 205 H295 L370 110 M120 300 L195 205 M370 300 L295 205", fill: "none", stroke: "#7c3b22", "stroke-width": 5 }, s); draw(toit, c.tplan + 0.45, 0.4);
    [[90, 470, 46], [200, 520, 38], [420, 420, 50], [430, 560, 34]].forEach(function (a, i) {
      var tr = sv("circle", { cx: a[0], cy: a[1], r: a[2], fill: "#9cbf7c", stroke: "#5f8a45", "stroke-width": 4 }, s);
      F(tr, { opacity: 0, attr: { r: 0 } }, { opacity: 1, attr: { r: a[2] }, duration: 0.25, ease: "back.out(2)" }, c.tplan + 0.5 + i * 0.06);
    });
    // la parcelle voisine : en pointillés, puis achetée (couleur du client)
    var vois = sv("path", { d: "M520 40 H860 V600 H520 Z", fill: "rgba(0,0,0,0)", stroke: "#9aa0a8", "stroke-width": 5, "stroke-dasharray": "16 12" }, s);
    F(vois, { opacity: 0 }, { opacity: 1, duration: 0.3 }, c.tplan + 0.4);
    if (c.tparcelle !== undefined) {
      F(vois, { fill: "rgba(0,0,0,0)", stroke: "#9aa0a8" }, { fill: "rgba(253,192,2,0.18)", stroke: OR, duration: 0.35, ease: "power2.out" }, c.tparcelle, true);
      var tg = el("div", "puce or", cam, { left: (x0 + 520) + "px", top: (y0 - 40) + "px", height: "62px", fontSize: "28px" }, c.parcelle || "parcelle voisine");
      arrive(tg, c.tparcelle + 0.1, { s0: 1.25, y0: 16, d: 0.26 });
    }
    if (c.tpetanque !== undefined && c.photo) {   // le vrai terrain du client, posé dans la parcelle voisine
      var phv = el("div", "photo", cam, { left: (x0 + 528) + "px", top: (y0 + 48) + "px", width: "324px", height: "544px", borderRadius: "10px" });
      var im = el("img", null, phv); im.src = c.photo; im.style.objectPosition = c.photoPos || "45% 50%";
      F(phv, { opacity: 0, scale: 1.25, filter: "blur(10px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.4, ease: "power3.out" }, c.tpetanque);
      F(im, { scale: 1.15 }, { scale: 1.0, duration: Math.max(1, c.t1 - c.tpetanque), ease: "power1.out" }, c.tpetanque);
      var pt2 = el("div", "puce nuit", cam, { left: (x0 + 560) + "px", top: (y0 + 500) + "px", height: "60px", fontSize: "26px" }, c.petanque || "terrain de pétanque");
      arrive(pt2, c.tpetanque + 0.25, { s0: 1.25, y0: 14, d: 0.26 });
    } else if (c.tpetanque !== undefined) {   // le terrain dessiné : sable, cadre de bois, trois boules qui roulent
      var court = sv("rect", { x: 580, y: 300, width: 220, height: 260, rx: 6, fill: "#e8d7a8", stroke: "#a07a3c", "stroke-width": 6 }, s);
      F(court, { opacity: 0, attr: { height: 0 } }, { opacity: 1, attr: { height: 260 }, duration: 0.35, ease: "power3.out" }, c.tpetanque);
      [[640, 360], [700, 440], [745, 500]].forEach(function (b, i) {
        var bo = sv("circle", { cx: b[0], cy: b[1], r: 14, fill: "#7d838c", stroke: NUIT, "stroke-width": 3 }, s);
        F(bo, { opacity: 0, attr: { cx: b[0] - 120, cy: b[1] + 40 } }, { opacity: 1, attr: { cx: b[0], cy: b[1] }, duration: 0.3, ease: "power2.out" }, c.tpetanque + 0.25 + i * 0.12);
      });
    }
    if (c.tcart !== undefined) {       // la voiturette : de la maison au terrain, par l'allée
      var path = "M245 330 C245 460 380 470 480 430";       // s'arrête à l'entrée de la parcelle voisine (sinon sous la photo)
      var al = sv("path", { d: path, fill: "none", stroke: "#9aa0a8", "stroke-width": 5, "stroke-dasharray": "4 14", "stroke-linecap": "round" }, s); draw(al, c.tcart, 0.4);
      var cart = sv("g", {}, s);
      sv("rect", { x: -46, y: -27, width: 92, height: 54, rx: 12, fill: OR, stroke: NUIT, "stroke-width": 5 }, cart);
      sv("rect", { x: -18, y: -21, width: 40, height: 42, rx: 6, fill: "#ffffff", stroke: NUIT, "stroke-width": 4 }, cart);
      [[-28, 31], [28, 31], [-28, -31], [28, -31]].forEach(function (w) { sv("rect", { x: w[0] - 11, y: w[1] - 6, width: 22, height: 12, rx: 4, fill: NUIT }, cart); });
      var pt = { u: 0 }, P0 = [245, 330], P1 = [245, 460], P2 = [380, 470], P3 = [480, 430];
      var bez = function (u, a, b, cc, d) { var v = 1 - u; return v * v * v * a + 3 * v * v * u * b + 3 * v * u * u * cc + u * u * u * d; };
      var place = function () { var u = pt.u, x = bez(u, P0[0], P1[0], P2[0], P3[0]), y = bez(u, P0[1], P1[1], P2[1], P3[1]);
        var u2 = Math.min(1, u + 0.02), x2 = bez(u2, P0[0], P1[0], P2[0], P3[0]), y2 = bez(u2, P0[1], P1[1], P2[1], P3[1]);
        cart.setAttribute("transform", "translate(" + x + " " + y + ") rotate(" + (Math.atan2(y2 - y, x2 - x) * 180 / Math.PI) + ")"); };
      place(); F(cart, { opacity: 0 }, { opacity: 1, duration: 0.2 }, c.tcart + 0.1);
      tl.fromTo(pt, { u: 0 }, { u: 1, duration: Math.max(0.8, (c.tcart_fin || c.tcart + 1.6) - c.tcart - 0.1), ease: "power1.inOut", immediateRender: false, onUpdate: place }, c.tcart + 0.15);
      var vt = el("div", "puce nuit", cam, { left: (x0 + 40) + "px", top: (y0 + ph + 26) + "px", height: "62px", fontSize: "28px" }, c.cart || "voiturette");
      arrive(vt, c.tcart + 0.2, { s0: 1.25, y0: 16, d: 0.26 });
    }
  };

  /* des matériaux qui ne tiennent pas : un mur de briques qui se monte, puis se fend (fissure rouge) et perd une brique */
  CARDS.fissure = function (c, cam) {
    label(cam, c.label); title(cam, c.title, "pb");
    var x0 = 150, y0 = c.py || 860, bw = 190, bh = 86, g = 10, rows = 6, cols = 4;
    var pan = el("div", "panneau", cam, { left: (x0 - 60) + "px", top: (y0 - 60) + "px", width: (cols * (bw + g) + 110) + "px", height: (rows * (bh + g) + 110) + "px", background: "#e9e4dc" });
    arrive(pan, c.twall, { s0: 1.08, d: 0.3 });
    var drop = c.drop || [2, 1], n = 0;
    for (var r = 0; r < rows; r++) for (var k = 0; k < cols + (r % 2 ? 0 : 0); k++) {
      var off = (r % 2) ? -bw / 2 : 0, x = x0 + off + k * (bw + g), w = bw;
      if (r % 2 && k === 0) { x = x0; w = bw / 2 - g / 2; }
      var b = el("div", null, cam, { position: "absolute", left: x + "px", top: (y0 + (rows - 1 - r) * (bh + g)) + "px", width: w + "px", height: bh + "px", borderRadius: "8px",
        background: "linear-gradient(180deg, #c8704a, #b25d3a)", boxShadow: "inset 0 -6px 0 rgba(0,0,0,.12)" });
      F(b, { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.18, ease: "power2.out" }, c.twall + 0.1 + n * 0.025); n++;
      if (r === drop[0] && k === drop[1]) F(b, { y: 0, rotation: 0, opacity: 1 }, { y: 520, rotation: 28, opacity: 0, duration: 0.6, ease: "power2.in" }, c.tcrack + 0.35, true);
    }
    var sv0 = svgBox(cam, x0 - 40, y0 - 40, cols * (bw + g) + 80, rows * (bh + g) + 80);
    var cr = sv("path", { d: "M300 10 L270 120 L320 190 L250 300 L300 380 L230 520 L260 640", fill: "none", stroke: ALERTE, "stroke-width": 10, "stroke-linecap": "round", "stroke-linejoin": "round" }, sv0);
    draw(cr, c.tcrack, 0.35, "power3.in");
    F(cam, { x: 0 }, { x: 8, duration: 0.05, yoyo: true, repeat: 3, ease: "none" }, c.tcrack + 0.3, true);
  };

  /* carton de fin : logo, zone, bouton cliqué */
  CARDS.fin = function (c, cam) {
    var fw = c.lw || TH.fin_w || 400;
    var g = el("div", null, cam, { position: "absolute", left: "50%", top: (c.ly || 420) + "px", width: fw + "px", marginLeft: (-fw / 2) + "px" });
    var im = el("img", null, g, { width: fw + "px", display: "block" }); im.src = "assets/logo_full_navy.png";
    F(g, { opacity: 0, scale: 1.4, filter: "blur(14px)" }, { opacity: 1, scale: 1, filter: "blur(0px)", duration: 0.45, ease: "power3.out" }, c.tlogo);
    var z = el("div", "mono", cam, { position: "absolute", left: "0", right: "0", top: ((c.ly || 420) + (c.zdy || TH.fin_zdy || 540)) + "px", textAlign: "center", fontSize: "32px", color: ORF }, c.zone || TH.zone || "");
    F(z, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.3 }, c.tlogo + 0.25);
    if (c.title) title(cam, c.title, "centre");
    if (c.title2) title(cam, c.title2, "centre");
    CARDS.cta({ label: null, title: null, by: c.by || 1190, tbtn: c.tbtn, tclick: c.tclick, tdoc: null, btn: c.btn }, cam);   // c.btn : texte du bouton par pub (06/11, JF Toiture)
    if (c.tdevis) { var d = el("div", "puce or", cam, { left: "50%", top: ((c.by || 1190) + 170) + "px", fontSize: "34px" }, c.devis || "devis gratuit");
      d.style.marginLeft = "-150px"; arrive(d, c.tdevis, { s0: 1.25, d: 0.28 }); }
  };

  /* étiquette de lieu posée sur un b-roll */
  /* ================= avocate (SCH, droit des étrangers, 2026-10-28) ================= */
  /* le courrier de la préfecture.
     vue "enveloppe" : l'enveloppe tombe dans le cadre (tenv) ; topen : la lettre en sort.
     vue "lettre"    : la lettre (tdoc : arrivée ; suite = déjà là, pour enchaîner deux cartes sur le même document) ; tlines : les lignes
                       se tracent ; tref : tampon REFUS (refus = déjà tamponnée) ; tart : les articles de loi se brouillent, des « ? » ;
                       thl : la phrase « Vous disposez d'un délai… » surlignée ; notes : [{t, text, x, y}] annotations de l'avocate ;
                       cam : [{t, s, x, y, d}] mouvements de caméra sur la lettre (zoom s, décalage en px). */
  CARDS.courrier = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.tcls);
    var L = c.lx || 150, T = c.ly || 690, LW = 780, LH = 1120;
    // caméra sur la lettre : elle bouge dans une fenêtre SOUS le titre (sinon le zoom passe par-dessus le titre — vu le 2026-10-28)
    var ct = c.cam ? (c.ct || 640) : 0;
    var win = el("div", null, cam, { position: "absolute", left: "0", top: ct + "px", width: W + "px", height: (H - ct) + "px", overflow: ct ? "hidden" : "visible" });
    var doc = el("div", null, win, { position: "absolute", left: "0", top: -ct + "px", width: W + "px", height: H + "px", transformOrigin: "540px " + (c.oy || 1100) + "px" });
    if (c.vue === "enveloppe") {
      var ew = 840, eh = 480, ex = (W - ew) / 2, ey = c.ey || 1000;
      var pack = el("div", null, doc, { position: "absolute", left: "0", top: "0", width: W + "px", height: H + "px" });
      if (c.topen !== undefined) {
        var lt0 = el("div", "lettre", pack, { left: (ex + 50) + "px", top: (ey + 24) + "px", width: (ew - 100) + "px", height: (eh - 40) + "px" });
        el("div", "ent", lt0, null, "PRÉFECTURE<small>DÉCISION</small>");
        for (var i = 0; i < 4; i++) el("div", "bar", lt0, { left: "64px", top: (180 + i * 46) + "px", width: (540 - (i % 2) * 150) + "px" });
        F(lt0, { y: 0 }, { y: -(c.dopen || 400), duration: 0.6, ease: "power3.out" }, c.topen);
      }
      var env = el("div", "enveloppe", pack, { left: ex + "px", top: ey + "px", width: ew + "px", height: eh + "px" });
      el("div", "ent", env, null, "PRÉFECTURE<small>LETTRE RECOMMANDÉE</small>");
      var fen = el("div", "fen", env, { left: "420px", top: "250px", width: "360px", height: "160px" });
      for (var j = 0; j < 3; j++) el("div", "bar", fen, { left: "28px", top: (34 + j * 38) + "px", width: (250 - j * 50) + "px", height: "12px" });
      var fl = svgBox(env, 0, 0, ew, eh, "0 0 " + ew + " " + eh);
      sv("path", { d: "M2 2 L" + (ew / 2) + " " + (eh * 0.46) + " L" + (ew - 2) + " 2", fill: "none", stroke: "#e2dbcf", "stroke-width": 3 }, fl);
      F(pack, { opacity: 0, y: -620, rotation: -9 }, { opacity: 1, y: 0, rotation: -2.5, duration: 0.6, ease: "power3.out" }, c.tenv);
    } else {
      var lt = el("div", "lettre", doc, { left: L + "px", top: T + "px", width: LW + "px", height: LH + "px" });
      el("div", "ent", lt, null, "PRÉFECTURE<small>LETTRE RECOMMANDÉE</small>");
      var dt = el("div", "bar", lt, { left: "520px", top: "70px", width: "196px" });
      el("div", "obj", lt, { top: "210px" }, "DÉCISION");
      var bars = [dt];
      [[300, 640], [342, 600], [384, 652], [426, 380]].forEach(function (b) { bars.push(el("div", "bar", lt, { left: "64px", top: b[0] + "px", width: b[1] + "px" })); });
      var loi = el("div", "loi", lt, { top: "486px" }, "Vu le code de l’entrée et du séjour des étrangers et du droit d’asile, notamment ses articles L.&nbsp;•••‑•• et R.&nbsp;•••‑•• ;");
      [[650, 630], [692, 560], [734, 650], [776, 300]].forEach(function (b) { bars.push(el("div", "bar", lt, { left: "64px", top: b[0] + "px", width: b[1] + "px" })); });
      var phr = el("div", "phr", lt, { top: "842px" }); var hl = el("span", "hl", phr);
      el("span", null, phr, null, "Vous disposez d’un délai pour contester cette décision.");
      [[990, 520], [1032, 300]].forEach(function (b) { bars.push(el("div", "bar", lt, { left: "64px", top: b[0] + "px", width: b[1] + "px" })); });
      if (!c.suite) arrive(lt, c.tdoc !== undefined ? c.tdoc : c.t0 + 0.02, { s0: 1.06, y0: 140, b0: 6, d: 0.45 });
      if (c.tlines !== undefined) bars.forEach(function (b, k) { F(b, { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: "power2.out" }, c.tlines + k * 0.035); });
      if (c.tloi !== undefined) F(loi, { opacity: 0, y: 14 }, { opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }, c.tloi);
      if (c.tart !== undefined) {
        F(loi, { filter: "blur(0px)" }, { filter: "blur(2.6px)", duration: 0.5, ease: "power1.inOut" }, c.tart + 0.15, true);
        [[30, 470], [700, 500], [690, 590]].forEach(function (q, k) {
          var m = el("div", "note", lt, { left: q[0] + "px", top: q[1] + "px", fontSize: "64px", color: ALERTE }, "?");
          F(m, { opacity: 0, scale: 0.3, rotation: -20 }, { opacity: 1, scale: 1, rotation: k % 2 ? 12 : -8, duration: 0.28, ease: "back.out(2.4)" }, c.tart + 0.25 + k * 0.16);
        });
      }
      if (c.thl !== undefined) F(hl, { scaleX: 0 }, { scaleX: 1, duration: c.dhl || 0.5, ease: c.dhl ? "none" : "power2.inOut" }, c.thl);
      else if (c.hl) gsap.set(hl, { scaleX: 1 }); else gsap.set(hl, { scaleX: 0 });
      if (c.tref !== undefined || c.refus) {
        var st = el("div", "tampon", lt, { left: "196px", top: "636px" }, "REFUS");
        if (c.tref !== undefined) {
          F(st, { opacity: 0, scale: 2.6, rotation: -11 }, { opacity: 1, scale: 1, rotation: -11, duration: 0.18, ease: "power4.in" }, c.tref);
          F(lt, { x: 0 }, { x: 7, duration: 0.04, repeat: 3, yoyo: true, ease: "none" }, c.tref + 0.18, true);
        } else gsap.set(st, { rotation: -11 });
      }
      (c.notes || []).forEach(function (n) {
        var nt = el("div", "note", lt, { left: n.x + "px", top: n.y + "px", fontSize: (n.size || 40) + "px" }, n.text);
        F(nt, { opacity: 0, x: -16 }, { opacity: 1, x: 0, duration: 0.3, ease: "power2.out" }, n.t);
        if (n.ul) { var u = el("div", null, lt, { position: "absolute", left: n.ul[0] + "px", top: n.ul[1] + "px", width: n.ul[2] + "px", height: "5px", borderRadius: "3px", background: OR, transformOrigin: "0 50%" });
          F(u, { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: "power2.out" }, n.t - 0.1); }
      });
    }
    var prev = c.cam0 ? { scale: c.cam0.s || 1, x: c.cam0.x || 0, y: c.cam0.y || 0 } : { scale: 1, x: 0, y: 0 };
    (c.cam || []).forEach(function (m) {
      var to = { scale: m.s || 1, x: m.x || 0, y: m.y || 0 };
      F(doc, { scale: prev.scale, x: prev.x, y: prev.y }, { scale: to.scale, x: to.x, y: to.y, duration: m.d || 0.8, ease: m.ease || "power2.inOut" }, m.t, !!m.noinit);
      prev = to;
    });
    if (c.cam0) gsap.set(doc, { scale: c.cam0.s || 1, x: c.cam0.x || 0, y: c.cam0.y || 0 });
  };

  /* la recherche sur internet : barre où la question se tape (q, tq), puis les réponses empilées
     items : [{t, src (« site internet », « forum »…), ic, dit (ce qu'elle dit), verdict : "ok" | "non" | "?"}] ;
     tclash : les réponses se contredisent (secousse, signe ≠ entre les deux premières). */
  CARDS.recherche = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.tcls);
    var sy = c.sy || 700, rh = c.rh || 236, ry0 = c.nobar ? sy : sy + 168;      // nobar : les réponses seules (« des réponses qui se contredisent »)
    var bar = el("div", "barre", cam, { left: "90px", top: sy + "px", width: "900px", display: c.nobar ? "none" : "flex" });
    var lp = icon(bar, "loupe", 0, 0, 50, NUIT, 4.5); lp.style.position = "relative"; lp.style.flex = "none";
    var tx = el("span", null, bar); var cur = el("span", "curs", bar);
    var tb = c.tbar !== undefined ? c.tbar : c.t0 + 0.04;
    if (!c.nobar) arrive(bar, tb, { s0: 1.08, y0: 30, d: 0.32 });
    if (c.q) {
      var o = { v: 0 }; tx.textContent = "";
      tl.fromTo(o, { v: 0 }, { v: c.q.length, duration: Math.min(1.1, c.q.length * 0.032), ease: "none", immediateRender: false,
        onUpdate: function () { tx.textContent = c.q.slice(0, Math.round(o.v)); } }, c.tq !== undefined ? c.tq : tb + 0.2);
    }
    var nb = Math.max(1, Math.floor((c.t1 - tb) / 0.5));
    F(cur, { opacity: 1 }, { opacity: 0, duration: 0.25, repeat: nb * 2 - 1, yoyo: true, ease: "steps(1)" }, tb + 0.3);
    var panes = [];
    (c.items || []).forEach(function (it, k) {
      var ry = ry0 + k * rh;
      var p = el("div", "panneau resultat", cam, { left: "90px", top: ry + "px", width: "900px", height: (rh - 26) + "px" });
      var ib = el("div", null, p, { position: "absolute", left: "28px", top: ((rh - 26) / 2 - 50) + "px", width: "100px", height: "100px", borderRadius: "50%", background: "#f1ebe1" });
      icon(ib, it.ic || "globe", 18, 18, 64, NUIT, 3.6);
      el("div", "src", p, null, it.src);
      el("div", "dit", p, null, "« " + it.dit + " »");
      if (it.verdict) {
        var vb = el("div", null, p, { position: "absolute", right: "30px", top: ((rh - 26) / 2 - 38) + "px", width: "76px", height: "76px", borderRadius: "50%",
          background: it.verdict === "non" ? ALERTE : it.verdict === "ok" ? OR : NUIT, display: "flex", alignItems: "center", justifyContent: "center",
          color: "#fff", fontSize: "50px", fontWeight: "700" }, it.verdict === "?" ? "?" : "");
        if (it.verdict !== "?") { var vi = icon(vb, it.verdict === "non" ? "croix" : "check", 12, 12, 52, "#fff", 7); }
        F(vb, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.4)" }, it.t + 0.28);
      }
      arrive(p, it.t, { s0: 1.1, x0: k % 2 ? 90 : -90, d: 0.32 });
      panes.push(p);
    });
    if (c.tclash !== undefined && panes.length > 1) {
      panes.forEach(function (p, k) { F(p, { x: 0 }, { x: k % 2 ? -10 : 10, duration: 0.05, repeat: 5, yoyo: true, ease: "none" }, c.tclash, true); });
      var ne = el("div", null, cam, { position: "absolute", left: "494px", top: (ry0 + rh - 26 - 33) + "px", width: "92px", height: "92px", borderRadius: "50%", background: ALERTE,
        color: "#fff", fontSize: "70px", fontWeight: "700", display: "flex", alignItems: "center", justifyContent: "center", lineHeight: "1", boxShadow: "0 16px 30px -12px rgba(0,0,0,.4)" }, "≠");
      F(ne, { opacity: 0, scale: 0.2, rotation: -40 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.2)" }, c.tclash);
    }
  };


  /* (avocate) des questions qui s'empilent : le titre (une ligne par question) reçoit un « ? » sable devant chaque ligne ; quand une
     question arrive, les précédentes s'estompent (une seule chose à lire) */
  CARDS.questions = function (c, cam) {
    label(cam, c.label);
    var box = title(cam, c.title, c.tcls); if (!box) return;
    var rows = box.querySelectorAll(".row");
    c.title.rows.forEach(function (row, k) {
      var ws = row.words || row, t = ws[0].t, r = rows[k];
      r.style.position = "relative"; r.style.paddingLeft = "0.9em"; r.style.marginBottom = (c.gap || 34) + "px";
      var q = el("span", null, r, { position: "absolute", left: "0", top: "0", color: OR, fontFamily: "Cormorant, Georgia, serif", fontStyle: "italic", fontWeight: "600" }, "?");
      F(q, { opacity: 0, scale: 0.3, rotation: -25 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.26, ease: "back.out(2.4)" }, t - 0.04);
      for (var j = 0; j < k; j++) F(rows[j], { opacity: 1 }, { opacity: c.dim || 0.32, duration: 0.25, ease: "power1.out" }, t - 0.05, true);
    });
  };

  /* (avocate) une semaine (ou des semaines) en cases : days = ["LUN", …] ; marks = [{k, t, kind : "ok" | "x" | "pause", text}] */
  CARDS.semaine = function (c, cam) {
    label(cam, c.label); title(cam, c.title, c.tcls);
    var days = c.days || ["LUN", "MAR", "MER", "JEU", "VEN"], n = days.length, cw = Math.min(176, Math.floor(900 / n)), x0 = (W - n * cw) / 2, y0 = c.py || 980;
    var tiles = days.map(function (d, k) {
      var tdiv = el("div", "panneau", cam, { left: (x0 + k * cw + 8) + "px", top: y0 + "px", width: (cw - 16) + "px", height: "250px" });
      el("div", null, tdiv, { position: "absolute", left: "0", right: "0", top: "0", height: "70px", background: NUIT, color: "#fff", fontSize: "30px", fontWeight: "600",
        letterSpacing: "0.12em", display: "flex", alignItems: "center", justifyContent: "center", borderRadius: "10px 10px 0 0" }, d);
      arrive(tdiv, (c.tin !== undefined ? c.tin : c.t0 + 0.05) + k * 0.07, { s0: 1.2, y0: 40, d: 0.28 });
      return tdiv;
    });
    (c.marks || []).forEach(function (m) {
      var tdiv = tiles[m.k], col = m.kind === "x" ? ALERTE : m.kind === "pause" ? NUIT : OR;
      var mk = svgBox(tdiv, (cw - 16) / 2 - 50, 116, 100, 100, "0 0 64 64");
      sv("circle", { cx: 32, cy: 32, r: 30, fill: col }, mk);
      var pk = sv("path", { d: m.kind === "x" ? "M21 21l22 22M43 21 21 43" : m.kind === "pause" ? "M25 20v24M39 20v24" : "M17 33l10 10 20-20", fill: "none", stroke: "#fff",
        "stroke-width": 7, "stroke-linecap": "round", "stroke-linejoin": "round" }, mk);
      F(mk, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.24, ease: "back.out(2.5)" }, m.t);
      draw(pk, m.t + 0.08, 0.2);
      if (m.kind === "x") F(tdiv, { opacity: 1 }, { opacity: 0.55, duration: 0.3 }, m.t + 0.3, true);
      if (m.text) { var pc = el("div", "puce nuit", cam, { left: Math.min(760, Math.max(90, x0 + m.k * cw - 40)) + "px", top: (y0 + 280) + "px", fontSize: "30px" }, m.text);
        arrive(pc, m.t + 0.1, { s0: 1.25, d: 0.26 }); }
    });
  };

  /* sortie pile sur la coupe (compose._cale_overlays) : disparaît sur l'image de la coupe, ou pendant le fondu d'un défilé (xo) */
  function sortie(e, o) {
    if (o.xo) F(e, { opacity: 1 }, { opacity: 0, duration: o.xo, immediateRender: false }, o.t1);
    else S(e, { opacity: 0 }, o.t1);
  }
  function overlays(root, list) {
    list.forEach(function (o) {
      if (o.kind === "pin") {
        var tg = el("div", "pin", root, { left: (o.x || 90) + "px", top: (o.y || 300) + "px" }); el("span", "dot", tg); el("span", null, tg, null, o.text);
        F(tg, { opacity: 0, x: -30 }, { opacity: 1, x: 0, duration: 0.28, ease: "power3.out" }, o.t0);
        sortie(tg, o);
      } else if (o.kind === "chip") {
        sortie(puce(root, o.text, o.x, o.y, o.t0, o), o);
      }
    });
  }

  window.DIAG = {
    build: function (SPEC) {
      setTheme();
      var root = document.getElementById("root");
      tl = gsap.timeline({ paused: true });
      var camwrap = document.getElementById("camwrap");
      (SPEC.punches || []).forEach(function (p) {
        F(camwrap, { scale: p.s || 1.08, filter: "blur(" + (p.b || 0) + "px)" }, { scale: 1, filter: "blur(0px)", duration: p.d || 0.32, ease: "power3.out" }, p.t, true);
      });
      captions(root, SPEC.caps || []);
      overlays(root, SPEC.overlays || []);
      cardWorld(root, SPEC.runs || []);
      (SPEC.cards || []).forEach(function (c) { var cam = cardShell(root, c); CARDS[c.kind](c, cam); });
      brand(root, SPEC.runs || [], SPEC.cards || []);
      wipes(root, SPEC.wipes || []);
      (SPEC.flashes || []).forEach(function (f) { var d = el("div", "flash", root); F(d, { opacity: f.o || 0.7 }, { opacity: 0, duration: f.d || 0.3, ease: "power2.out" }, f.t, true); });
      tl.to({}, { duration: SPEC.dur }, 0);
      return tl;
    }
  };
})();
