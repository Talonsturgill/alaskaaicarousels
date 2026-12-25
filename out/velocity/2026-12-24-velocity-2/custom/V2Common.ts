// Shared drawing helpers for edition 2026-12-24-velocity-2 (Eielson microreactor hookup).
import {EASE, FPS, clamp01, resolveAt} from '../core';
import type {FilmData} from '../core';

export const C = {
  bg0: '#0c1622',
  bg1: '#132235',
  grid: '#1d3048',
  ink: '#e8eef5',
  dim: '#7f93a8',
  coal: '#e8953a',
  coalDeep: '#7a3e12',
  reactor: '#46d3ee',
  battery: '#7fdc8f',
  scada: '#f2d35b',
  steam: '#f4f7fb',
  soil: '#4a3a2c',
  soil2: '#3a2d22',
  concrete: '#8a939c',
};

export const MONO = "'IBM Plex Mono', 'DejaVu Sans Mono', monospace";
export const SANS = "'Inter', 'DejaVu Sans', sans-serif";

// frame at which a word is said
export const at = (film: FilmData, line: string, word: string, occurrence = 1) =>
  resolveAt({line, word, occurrence}, film.timing as any);

// eased progress from (word frame + lead) over dur seconds
export const prog = (frame: number, hit: number, durS = 0.4, leadS = 0, ease = EASE.standard) =>
  ease(clamp01((frame - (hit + leadS * FPS)) / Math.max(1, durS * FPS)));

// overshoot settle 0..1 -> slight bounce
export const pop = (u: number) => {
  if (u <= 0) return 0;
  if (u >= 1) return 1;
  return 1 + Math.sin(u * Math.PI * 1.5) * (1 - u) * 0.35 - (1 - u) * (1 - u) * 1.0 * (1 - u);
};

// slow camera push across a shot: scale about a point
export const push = (frame: number, from: number, dur: number, amount = 0.05) =>
  1 + amount * EASE.inOut(clamp01((frame - from) / Math.max(1, dur)));

// Round 2: safe text box (x 120 to 900, y 240 to 1248) and the 48 px floor (cap height, so font 64 and up).
import React from 'react';
export const SAFE = {x0: 120, x1: 900, y0: 240, y1: 1248, cx: 510};
export const F = {label: 64, head: 80, key: 200};
// Round 3: every label sits on a solid dark plate (T5: at least 4.5 to 1 at its rendered size, no snow on a letter)
export const PLATE = '#0b1520';
type Box = [number, number, number, number]; // x0, y0, x1, y1
// width estimate per glyph (em): mono 0.6, sans heavy caps about 0.66
export const textBox = (x: number, y: number, text: string, size: number, anchor = 'start', mono = true): Box => {
  const w = text.length * size * (mono ? 0.6 : 0.66);
  const x0 = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : x;
  return [x0 - 16, y - size * 0.86, x0 + w + 16, y + size * 0.3];
};
export const plate = (key: string, x: number, y: number, text: string, size: number,
  o: {fill?: string; anchor?: string; mono?: boolean; weight?: number; opacity?: number; bg?: string; ls?: number} = {}) => {
  const mono = o.mono !== false;
  const [x0, y0, x1, y1] = textBox(x, y, text, size, o.anchor || 'start', mono);
  return React.createElement('g', {key, opacity: o.opacity ?? 1},
    React.createElement('rect', {x: x0, y: y0, width: x1 - x0, height: y1 - y0, rx: 10, fill: o.bg || PLATE}),
    React.createElement('text', {x, y, textAnchor: o.anchor || 'start', fill: o.fill || '#e8eef5',
      fontFamily: mono ? MONO : SANS, fontWeight: o.weight ?? (mono ? 500 : 800), fontSize: size,
      letterSpacing: o.ls ?? 0}, text));
};
// the ILLUSTRATION tag, drawn by the shot at a readable size on a solid plate (kit tag is hidden)
export const TAG_BOX: Box = [104, 250, 600, 340];
export const tag = (o = 1) => plate('tag', SAFE.x0, 318, 'ILLUSTRATION', 64, {fill: '#dfe7ef', opacity: o});
export const bgStyle = {position: 'absolute' as const, inset: 0,
  background: `radial-gradient(circle at 50% 42%, ${C.bg1}, ${C.bg0})`};

export const bgOf = (c1: string, c0: string) => ({position: 'absolute' as const, inset: 0,
  background: `radial-gradient(circle at 50% 42%, ${c1}, ${c0})`});

// live motion that is not a camera move: falling snow (outdoor shots) and a slow light sweep (screens, paper)
export const snow = (frame: number, n = 70, y0 = 0, y1 = 1300, avoid: Box[] = []) =>
  React.createElement('g', {key: 'snow'}, ...Array.from({length: n}, (_, i) => {
    const sp = 2.2 + ((i * 37) % 10) / 4;
    const span = y1 - y0;
    const y = y0 + ((i * 131 + frame * sp) % span);
    const x = ((i * 97) % 1080) + Math.sin((frame + i * 13) / 18) * 14;
    const r = 5 + (i % 4) * 2.5;
    // a flake never crosses a label: it hides while it passes behind the label's box
    const hit = [TAG_BOX, ...avoid].some(([a, b, c, d]) => x > a - r - 8 && x < c + r + 8 && y > b - r - 8 && y < d + r + 8);
    return React.createElement('circle', {key: i, cx: x, cy: y, r, fill: '#ffffff', opacity: hit ? 0 : 0.55});
  }));
export const sweep = (frame: number, period = 75) => {
  const u = (frame % period) / period;
  const x = -500 + u * 2100;
  return React.createElement('rect', {key: 'sweep', x, y: -200, width: 260, height: 2400, fill: '#ffffff', opacity: 0.09,
    transform: `rotate(18 ${x + 130} 960)`});
};
