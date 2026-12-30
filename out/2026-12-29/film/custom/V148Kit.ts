// Shared helpers for deck Reel No.148 (The Hundred Waterlines). No JSX here, so install does not register it.
import React from 'react';
import {Img, staticFile} from 'remotion';
import {EASE, clamp01, resolveAt, sec} from '../core';

export const C = {
  plate: '#03070C', sea: '#07101A', silver: '#B4C3CC', lip: '#DCE6EC', snow: '#F4F8FF', dash: '#7E8E98',
  furn: '#8A99A3', text: '#F4F8FF', text2: '#A7B4BC', gold: '#FFC72C', paper: '#E8EDF0', ink: '#0B1520',
};
export const SANS = 'Inter, "Inter Display", Helvetica, Arial, sans-serif';
export const MONO = '"JetBrains Mono", "DejaVu Sans Mono", monospace';

/** frame of a spoken word */
export const wf = (film: any, line: string, word: string, offset_s = 0): number =>
  resolveAt({line, word, offset_s} as any, film.timing);

/** 0..1 progress of an arrival that ENDS on frame `at` (lands on its word), lasting `d` seconds */
export const landK = (frame: number, at: number, d = 0.25, ease = EASE.standard): number =>
  ease(clamp01((frame - (at - sec(d))) / Math.max(1, sec(d))));

/** 0..1 progress that STARTS on frame `at` */
export const fromK = (frame: number, at: number, d = 0.3, ease = EASE.standard): number =>
  ease(clamp01((frame - at) / Math.max(1, sec(d))));

const h = React.createElement;

/** A plate image filling the frame, with a slow light band raking out across its waterlines. */
export function plate(name: string, frame: number, opts: {cx?: number; cy?: number; dim?: number; period?: number; key?: string} = {}) {
  const {cx = 540, cy = 900, dim = 0, period = 3.2} = opts;
  const t = (frame / 30) % period / period;
  const r = 60 + t * 1500;
  const id = `rk-${name}-${opts.key || 'a'}`;
  const src = staticFile(`v148/${name}.png`);
  return h('div', {style: {position: 'absolute', left: 0, top: 0, width: 1080, height: 1920}},
    h(Img, {src, style: {position: 'absolute', left: 0, top: 0, width: 1080, height: 1920}}),
    h('svg', {width: 1080, height: 1920, style: {position: 'absolute', left: 0, top: 0}},
      h('defs', null,
        h('radialGradient', {id: id + 'g', cx, cy, r: r + 170, gradientUnits: 'userSpaceOnUse'},
          h('stop', {offset: Math.max(0, (r - 170) / (r + 170)), stopColor: '#fff', stopOpacity: 0}),
          h('stop', {offset: r / (r + 170), stopColor: '#fff', stopOpacity: 1}),
          h('stop', {offset: 1, stopColor: '#fff', stopOpacity: 0})),
        h('mask', {id: id + 'm'}, h('rect', {x: 0, y: 0, width: 1080, height: 1920, fill: `url(#${id}g)`}))),
      h('image', {href: src, x: 0, y: 0, width: 1080, height: 1920, mask: `url(#${id}m)`,
        style: {filter: 'brightness(2.1) contrast(1.15)'}, opacity: 0.85 * (1 - 0.6 * t)}),
      dim > 0 ? h('rect', {x: 0, y: 0, width: 1080, height: 1920, fill: C.plate, opacity: dim}) : null));
}

/** a full-frame gold layer revealed by a sweep around (cx, cy), k in 0..1 */
export function goldSweep(name: string, k: number, cx: number, cy: number, opacity = 1, key = 'a') {
  if (k <= 0 || opacity <= 0) return null;
  const id = `gs-${name}-${key}`;
  const a = Math.min(k, 0.9999) * Math.PI * 2;
  const R = 2400;
  const x = cx + R * Math.sin(a), y = cy - R * Math.cos(a);
  const d = k >= 0.9999 ? `M0 0H1080V1920H0Z` : `M${cx} ${cy}L${cx} ${cy - R}A${R} ${R} 0 ${a > Math.PI ? 1 : 0} 1 ${x} ${y}Z`;
  return h('svg', {width: 1080, height: 1920, style: {position: 'absolute', left: 0, top: 0}, opacity},
    h('defs', null, h('mask', {id}, h('path', {d, fill: '#fff'}))),
    h('image', {href: staticFile(`v148/${name}_gold.png`), x: 0, y: 0, width: 1080, height: 1920, mask: `url(#${id})`}));
}

export function hair(name: string, opacity = 1) {
  return h(Img, {src: staticFile(`v148/${name}_hair.png`), style: {position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, opacity}});
}

/** A hanging work light swinging on its hook: a soft pool of light that sways across the scene. */
export function swingLight(frame: number, o: {id: string; cx: number; cy: number; amp?: number; r?: number; color?: string; op?: number; period?: number; blend?: string}) {
  const {id, cx, cy, amp = 260, r = 520, color = '#FFE2A8', op = 0.28, period = 2.6, blend = 'screen'} = o;
  const x = cx + amp * Math.sin((frame / 30) * (2 * Math.PI / period));
  return h('svg', {width: 1080, height: 1920, style: {position: 'absolute', left: 0, top: 0, mixBlendMode: blend as any}},
    h('defs', null, h('radialGradient', {id: `sw-${id}`, cx: x, cy, r, gradientUnits: 'userSpaceOnUse'},
      h('stop', {offset: 0, stopColor: color, stopOpacity: op}),
      h('stop', {offset: 1, stopColor: color, stopOpacity: 0}))),
    h('rect', {x: 0, y: 0, width: 1080, height: 1920, fill: `url(#sw-${id})`}));
}
