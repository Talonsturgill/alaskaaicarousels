/* akday.js — ONE DECEMBER DAY ON COOK INLET, Carousel No.132's deck furniture.
 *
 * Committed 2026-12-04. DECK FURNITURE, shared across all nine slides on
 * purpose (bespoke_check strips <script src> as house harness, the same
 * reasoning as akinlet.js, aknight.js and akrail.js): the fixtures every frame
 * must carry identically, the sun arc glyph that is the deck's progress motif,
 * and one plan projection over the committed Cook Inlet DEM so every map frame
 * agrees about where Beluga, Nikiski, Anchorage and JBER are. Each slide's
 * drawing (hachure, engraving, streamlines, stipple, contours, aurora, the
 * renders) is its own code.
 *
 *   AKDAY.fixtures({n: 4, of: 9, sun: 0.5, polaris: false, light: false})
 *     wordmark top left, counter top right, the sun arc glyph beside the
 *     counter, the site fixture bottom left. `sun` is the dot's position on the
 *     day's arc, 0 at the left horizon (dawn) to 1 at the right horizon (dusk);
 *     `sun: 'below'` draws a hollow ring under the horizon (blue hour) and
 *     `sun: 'none'` draws no dot and a gold Polaris above the arc (night).
 *     `light: true` sets the fixtures in night ink for the one light frame.
 *   AKDAY.plan(box, view) -> {px(lon, lat) -> [x, y], ll(x, y) -> [lon, lat],
 *     kmPerPx} an equirectangular plan scaled by cos(lat0), north up, fitted
 *     so the lon/lat view fills `box` [x, y, w, h] in design px.
 *   AKDAY.dem() -> the smoothed Cook Inlet DEM (AKS.loadDEM + AKS.smoothDEM,
 *     requires akscribe.js), cached per page.
 *   AKDAY.PLACES the deck's named points, [lon, lat], from
 *     assets/geo/alaska-places.json and ak-generation-20mw.geo.json.
 */
(function (global) {
  "use strict";
  var AKDAY = {};
  var SVGNS = "http://www.w3.org/2000/svg";

  AKDAY.PLACES = {
    anchorage: [-149.9003, 61.2181],
    jber: [-149.7458, 61.2536],
    beluga: [-151.0356, 61.1861],        // Beluga plant, EIA, on the Beluga River Unit's shore
    nikiski: [-151.3777, 60.6765],       // Nikiski Combined Cycle, EIA, beside Kenai LNG
    kenai: [-151.2583, 60.5544],
    homer: [-151.5483, 59.6425]
  };

  AKDAY.INK = { gold: "#FFC72C", phantom: "#5AC8F0", sun: "#E3967A", snow: "#F4F8FF",
                site: "#8FA3B5", night: "#0B1626" };

  function el(tag, attrs, parent) {
    var e = document.createElement(tag);
    for (var k in attrs) {
      if (k === "text") e.textContent = attrs[k];
      else if (k === "style") e.style.cssText = attrs[k];
      else e.setAttribute(k, attrs[k]);
    }
    (parent || document.body).appendChild(e);
    return e;
  }
  function sv(tag, attrs, parent) {
    var e = document.createElementNS(SVGNS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    parent.appendChild(e);
    return e;
  }

  /* The four-point Polaris, gold, as SVG so the grade never touches it. */
  AKDAY.polaris = function (parent, cx, cy, r) {
    var p = sv("path", { d: "M" + cx + " " + (cy - r) + " L" + (cx + r * 0.22) + " " + (cy - r * 0.22) +
      " L" + (cx + r) + " " + cy + " L" + (cx + r * 0.22) + " " + (cy + r * 0.22) +
      " L" + cx + " " + (cy + r) + " L" + (cx - r * 0.22) + " " + (cy + r * 0.22) +
      " L" + (cx - r) + " " + cy + " L" + (cx - r * 0.22) + " " + (cy - r * 0.22) + " Z",
      fill: AKDAY.INK.gold }, parent);
    return p;
  };

  AKDAY.fixtures = function (o) {
    o = o || {};
    var ink = o.light ? "#0B1626" : "#F4F8FF";
    var dim = o.light ? "#2A3A4C" : "#B8C6CF";
    var wm = el("div", { "class": "akday-wordmark", text: "ALASKA.AI",
      style: "position:absolute;left:80px;top:80px;font-family:'Fraunces',serif;font-weight:600;" +
             "font-size:26px;letter-spacing:0.14em;color:" + ink + ";line-height:1;z-index:20" });
    if (o.polaris) {
      var ps = document.createElementNS(SVGNS, "svg");
      ps.setAttribute("width", "30"); ps.setAttribute("height", "30");
      ps.setAttribute("style", "position:absolute;left:258px;top:76px;z-index:20");
      document.body.appendChild(ps);
      AKDAY.polaris(ps, 15, 15, 13);
    }
    el("div", { "class": "akday-counter", text: pad(o.n) + " / " + pad(o.of || 9),
      style: "position:absolute;right:80px;top:81px;font-family:'JetBrains Mono',monospace;font-weight:500;" +
             "font-size:24px;letter-spacing:0.06em;color:" + dim + ";line-height:1;z-index:20" });
    /* the sun arc glyph: a horizon hairline and the low December arc */
    var g = document.createElementNS(SVGNS, "svg");
    g.setAttribute("width", "120"); g.setAttribute("height", "34");
    g.setAttribute("data-decorative", "");
    g.setAttribute("style", "position:absolute;left:752px;top:72px;z-index:20;overflow:visible");
    document.body.appendChild(g);
    var base = 28, x0 = 6, x1 = 114, top = 8;
    sv("line", { x1: 0, y1: base, x2: 120, y2: base, stroke: dim, "stroke-width": 1.2, opacity: 0.8 }, g);
    sv("path", { d: "M" + x0 + " " + base + " Q60 " + (top - 12) + " " + x1 + " " + base,
      fill: "none", stroke: dim, "stroke-width": 1, "stroke-dasharray": "2 3", opacity: 0.7 }, g);
    if (typeof o.sun === "number") {
      var t = Math.max(0, Math.min(1, o.sun));
      var px = (1 - t) * (1 - t) * x0 + 2 * (1 - t) * t * 60 + t * t * x1;
      var py = (1 - t) * (1 - t) * base + 2 * (1 - t) * t * (top - 12) + t * t * base;
      if (t <= 0.02 || t >= 0.98) {   // a half disc on the horizon
        sv("path", { d: "M" + (px - 6) + " " + base + " A6 6 0 0 1 " + (px + 6) + " " + base + " Z",
          fill: AKDAY.INK.sun }, g);
      } else sv("circle", { cx: px, cy: py, r: 5.5, fill: AKDAY.INK.sun }, g);
    } else if (o.sun === "below") {
      sv("circle", { cx: 100, cy: base + 7, r: 5, fill: "none", stroke: AKDAY.INK.sun, "stroke-width": 1.6 }, g);
    } else if (o.sun === "none") {
      AKDAY.polaris(g, 60, -2, 7);
    }
    el("div", { "class": "akday-site", "data-decorative": "", text: "alaskaaihq.com",
      style: "position:absolute;left:80px;top:1290px;font-family:'JetBrains Mono',monospace;font-size:19px;" +
             "letter-spacing:0.04em;color:" + (o.light ? "#3A4A5C" : AKDAY.INK.site) + ";line-height:1;z-index:20;" +
             "text-shadow:0 0 3px " + (o.light ? "rgba(240,240,236,0.9)" : "rgba(5,11,24,0.95)") +
             ",0 0 6px " + (o.light ? "rgba(240,240,236,0.6)" : "rgba(5,11,24,0.7)") });
    return wm;
  };
  function pad(n) { return (n < 10 ? "0" : "") + n; }

  AKDAY.plan = function (box, view) {
    var lat0 = (view.north + view.south) / 2, k = Math.cos(lat0 * Math.PI / 180);
    var spanX = (view.east - view.west) * k, spanY = view.north - view.south;
    var s = Math.max(box[2] / spanX, box[3] / spanY);       // cover the box
    var cxl = (view.east + view.west) / 2, cyl = (view.north + view.south) / 2;
    var bx = box[0] + box[2] / 2, by = box[1] + box[3] / 2;
    return {
      s: s, k: k, kmPerPx: 111.2 / s,
      px: function (lon, lat) { return [bx + (lon - cxl) * k * s, by - (lat - cyl) * s]; },
      ll: function (x, y) { return [cxl + (x - bx) / (k * s), cyl - (y - by) / s]; }
    };
  };

  var demP = {};
  AKDAY.dem = function (r, passes) {
    r = r == null ? 2 : r; passes = passes == null ? 2 : passes;
    var key = r + ":" + passes;
    if (!demP[key]) {
      demP[key] = global.AKS.loadDEM(AKDAY.base() + "/geo/ak-cookinlet-dem")
        .then(function (d) { return (r === 0 || passes === 0) ? d : global.AKS.smoothDEM(d, r, passes); });
    }
    return demP[key];
  };
  /* the resolved assets base, read off this script's own src */
  AKDAY.base = function () {
    var s = document.querySelector("script[src*='akday.js']");
    return s ? s.src.replace(/\/js\/akday\.js.*$/, "") : "";
  };

  global.AKDAY = AKDAY;
})(typeof window !== "undefined" ? window : globalThis);
