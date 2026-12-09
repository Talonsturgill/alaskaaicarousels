/* akgeo.js — Alaska cartography helpers for slide code (requires d3 loaded).
 *
 * Exists because of a trap discovered on run 2026-07-08: calling
 * proj.fitExtent(...) with a SMALL lon/lat bbox polygon distorts the conic
 * fit and renders the full-state land polygon as a giant fill disc plus a
 * mis-scaled map. The reliable recipe is: fit the FULL state first, then
 * scale by a zoom factor and re-translate so a target lon/lat lands at a
 * chosen screen point — with a STROKE-ONLY coastline at high zoom.
 *
 * Usage:
 *   <script src="@@ASSETS@@/js/d3.v7.min.js"></script>
 *   <script src="@@ASSETS@@/js/akgeo.js"></script>
 *   const ak   = await (await fetch("@@ASSETS@@/geo/alaska-state.geo.json")).json();
 *   // full-state hero map (canonical projection, parallels 55/65, rotate 154):
 *   const proj = AKGeo.alaskaProjection(ak, [[80, 250], [1000, 1160]]);
 *   // regional zoom: put the Stak site at screen (780, 470) at 8.5x:
 *   AKGeo.zoomTo(proj, ak, [-148.6, 69.82], [780, 470], 8.5);
 *   const path = d3.geoPath(proj);
 *   svg.append("path").attr("d", path(ak.features[0]))
 *     .attr("fill", "none")            // STROKE-ONLY at zoom; never fill
 *     .attr("stroke", "#5ac8f0");
 *
 * At zoom > ~2 always draw the land as stroke-only: the polygon's far edges
 * project to enormous coordinates and any fill reads as a solid disc.
 */
(function (global) {
  "use strict";

  function feature(geo) {
    // accept a FeatureCollection, a Feature, or raw geometry
    if (geo && geo.type === "FeatureCollection") return geo;
    if (geo && geo.type === "Feature") return geo;
    return { type: "Feature", geometry: geo };
  }

  /* Canonical Alaska projection (see assets/geo/alaska-places.json), fitted
   * to the FULL state within `extent` = [[x0,y0],[x1,y1]]. */
  function alaskaProjection(geo, extent) {
    if (typeof d3 === "undefined") throw new Error("AKGeo requires d3");
    return d3.geoConicEqualArea()
      .parallels([55, 65])
      .rotate([154, 0])
      .fitExtent(extent || [[0, 0], [1080, 1350]], feature(geo));
  }

  /* Zoom an already-fitted projection so `lonlat` lands at screen `targetXY`
   * at `zoom` times the full-state scale. Mutates and returns `proj`.
   * If `geo` is passed and `proj` is missing, a full-canvas baseline fit is
   * created first (one-call convenience). */
  function zoomTo(proj, geo, lonlat, targetXY, zoom) {
    if (!proj) proj = alaskaProjection(geo, [[0, 0], [1080, 1350]]);
    proj.scale(proj.scale() * (zoom || 1));
    const s = proj(lonlat);
    const t = proj.translate();
    proj.translate([t[0] + (targetXY[0] - s[0]), t[1] + (targetXY[1] - s[1])]);
    return proj;
  }

  /* Projected bounds of `geo` under `proj`, as [[x0,y0],[x1,y1]]. */
  function bounds(proj, geo) {
    if (typeof d3 === "undefined") throw new Error("AKGeo requires d3");
    return d3.geoPath(proj).bounds(feature(geo));
  }

  /* Fit ONE axis exactly and let the other fall where it falls (2026-08-30).
   *
   * d3's fitExtent/fitSize preserve aspect: they fit the SMALLER dimension of
   * the box and centre on the other. So the natural way to ask for a full width
   * band -- fitExtent([[110, 0], [980, 1]], geo) -- scales on the 1 and renders
   * a sliver, silently. Run 2026-08-30 lost a hard fail and a review round to
   * exactly that call. A projection onto one axis is a legitimate thing to want
   * (a seam, a strip map, a grazing section), and this is how to ask for it.
   *
   *   AKGeo.fitAxis(proj, geo, [110, 980], 'x')            // span x exactly
   *   AKGeo.fitAxis(proj, geo, [110, 980], 'x', {at: 1108}) // ... centred on y=1108
   *
   * `span` is [a0, a1] on `axis` ('x' or 'y'). opts.at, when given, is where the
   * OTHER axis's centre lands. Mutates and returns `proj`, so d3.geoPath(proj)
   * keeps working and every derived coordinate stays in one place -- which is
   * the point, because rescaling the OUTPUT coordinates by hand afterwards
   * leaves the projection and the drawing disagreeing about where things are.
   */
  function fitAxis(proj, geo, span, axis, opts) {
    if (typeof d3 === "undefined") throw new Error("AKGeo requires d3");
    var f = feature(geo), o = opts || {};
    var a0 = Math.min(span[0], span[1]), a1 = Math.max(span[0], span[1]);
    if (!(a1 - a0 > 0)) throw new Error("AKGeo.fitAxis: span has no length");
    var i = (axis === "y") ? 1 : 0, j = 1 - i;
    // a generous square baseline, so the measured extent is well conditioned
    proj.fitExtent([[0, 0], [1000, 1000]], f);
    var b = bounds(proj, f), len = b[1][i] - b[0][i];
    if (!(len > 0)) throw new Error("AKGeo.fitAxis: no extent on " + axis);
    proj.scale(proj.scale() * (a1 - a0) / len);
    b = bounds(proj, f);
    var t = proj.translate(), d = [0, 0];
    d[i] = a0 - b[0][i];
    d[j] = (o.at === undefined) ? 0 : o.at - (b[0][j] + b[1][j]) / 2;
    proj.translate([t[0] + d[0], t[1] + d[1]]);
    return proj;
  }

  /* Plot a place from the gazetteer and declare it for qa.py (2026-12-09).
   *
   * The owner: maps must be geographically correct. A map put Nikiski on the
   * wrong shore of Cook Inlet. Every labeled place now comes from
   * assets/geo/ak-gazetteer.json (USGS GNIS, built by scripts/gazetteer_build.py)
   * through the slide's own projection, never a lon/lat or a screen point typed
   * by hand. Each call records the place in window.__akMap, and qa.py runs
   * scripts/geo_check.py on it: a label drawn away from its projected point, a
   * place not in the gazetteer, or a place label the slide prints without
   * declaring it, FAILs the frame.
   *
   *   const gaz = await (await fetch("@@ASSETS@@/geo/ak-gazetteer.json")).json();
   *   const [x, y] = AKGeo.place(proj, gaz, "Nikiski", "NIKISKI");
   *   // then draw the dot at x, y and the label beside it
   *
   * An area (Cook Inlet, Kenai Peninsula, a river) has no single point: pass the
   * label's own point as opts.at, and qa.py checks it sits inside the area.
   * Call it after every zoomTo/fitAxis, so the declared projection is the one
   * the slide drew with. */
  function norm(s) {
    return String(s || "").toLowerCase().replace(/\u0121/g, "g").replace(/['\u2019.]/g, "")
      .replace(/[^a-z0-9]+/g, " ").trim();
  }
  function place(proj, gaz, name, label, opts) {
    var key = norm(name), hit = null;
    ((gaz && gaz.places) || []).forEach(function (p) {
      [p.name, p.gnis_name].concat(p.aliases || []).forEach(function (n) {
        if (n && norm(n) === key && !hit) hit = p;
      });
    });
    if (!hit) throw new Error("AKGeo.place: " + name + " is not in assets/geo/ak-gazetteer.json; add it from USGS GNIS first");
    if (typeof proj.parallels !== "function") throw new Error("AKGeo.place: declare a conicEqualArea projection (AKGeo.alaskaProjection)");
    var xy = (opts && opts.at) ? opts.at : proj([hit.lon, hit.lat]);
    var m = global.__akMap || (global.__akMap = { projection: null, places: [] });
    m.projection = { type: "conicEqualArea", parallels: proj.parallels(), rotate: proj.rotate(),
                     center: proj.center(), scale: proj.scale(), translate: proj.translate() };
    m.places.push({ place: hit.name, at: [xy[0], xy[1]], label: label || hit.name });
    return [xy[0], xy[1]];
  }

  global.AKGeo = { alaskaProjection: alaskaProjection, zoomTo: zoomTo,
                   fitAxis: fitAxis, bounds: bounds, place: place };
})(typeof window !== "undefined" ? window : globalThis);
