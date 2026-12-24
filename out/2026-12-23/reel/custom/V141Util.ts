// No.141 (2026-12-23) deck Reel, shared timing and drawing helpers for the V141 shots.
import {EASE, clamp01, lerp, resolveAt} from '../core';
import type {FilmData} from '../core';

export const GOLD = '#FFC72C';
export const ICE = '#5AC8F0';
export const SNOW = '#F4F8FF';
export const RUST = '#C8542C';
export const ABYSS = '#020A12';
export const MIDW = '#06192A';
export const SHELFW = '#0B2C40';
export const LABEL = '#8FA3B3';

// frame of a spoken word (never a fraction or a frame count typed by hand)
export const wf = (film: FilmData, line: string, word: string, offset_s = 0) =>
  resolveAt({line, word, offset_s}, film.timing);

// 0..1 progress of an event that starts at frame `at` and takes `dur` frames
export const ramp = (f: number, at: number, dur: number, ease: (t: number) => number = EASE.decel) =>
  ease(clamp01((f - at) / Math.max(1, dur)));

// 0..1 across a shot
export const shotT = (f: number, from: number, dur: number) => clamp01((f - from) / Math.max(1, dur));

export const mix = lerp;

// deterministic pick of k indices out of n
export const pick = (n: number, k: number, seed: number): Set<number> => {
  const idx = Array.from({length: n}, (_, i) => i);
  let s = seed;
  for (let i = n - 1; i > 0; i--) {
    s = (s * 9301 + 49297) % 233280;
    const j = Math.floor((s / 233280) * (i + 1));
    [idx[i], idx[j]] = [idx[j], idx[i]];
  }
  return new Set(idx.slice(0, k));
};

// CSS-style 3D plane: a point (x, y) in plane px, the plane drawn with its origin (ox, oy) at screen
// (sx, sy), scaled by s, tilted back by `tilt` degrees about the horizontal axis through the origin,
// seen through a perspective distance `persp`. Returns screen px and the local scale there.
export const plane = (x: number, y: number, o: {ox: number; oy: number; sx: number; sy: number; s: number; tilt: number; persp: number; rot?: number}) => {
  const r = ((o.rot || 0) * Math.PI) / 180;
  const ux = x - o.ox, uy = y - o.oy;
  const dx = (ux * Math.cos(r) - uy * Math.sin(r)) * o.s;
  const dy = (ux * Math.sin(r) + uy * Math.cos(r)) * o.s;
  const t = (o.tilt * Math.PI) / 180;
  const yy = dy * Math.cos(t);
  const zz = dy * Math.sin(t); // CSS rotateX: z' = y sin t, so points above the origin (dy < 0) recede
  const k = o.persp / (o.persp - zz);
  return {x: o.sx + dx * k, y: o.sy + yy * k, k};
};

// The same plane as a CSS transform for a div whose own top-left is plane (0, 0).
export const planeCss = (o: {ox: number; oy: number; sx: number; sy: number; s: number; tilt: number; persp: number; rot?: number}) => ({
  position: 'absolute' as const,
  left: 0,
  top: 0,
  transformOrigin: '0 0',
  transform: `translate(${o.sx}px, ${o.sy}px) perspective(${o.persp}px) rotateX(${o.tilt}deg) scale(${o.s}) rotate(${o.rot || 0}deg) translate(${-o.ox}px, ${-o.oy}px)`,
});
