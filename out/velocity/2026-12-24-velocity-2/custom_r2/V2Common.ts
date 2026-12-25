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
// the ILLUSTRATION tag, drawn by the shot at a readable size (kit tag is hidden)
export const tag = (o = 1) =>
  React.createElement('text', {x: SAFE.x0, y: 318, fill: '#9fb3c8', fontFamily: MONO, fontSize: 64,
    letterSpacing: 2, opacity: 0.85 * o}, 'ILLUSTRATION');
export const bgStyle = {position: 'absolute' as const, inset: 0,
  background: `radial-gradient(circle at 50% 42%, ${C.bg1}, ${C.bg0})`};

export const bgOf = (c1: string, c0: string) => ({position: 'absolute' as const, inset: 0,
  background: `radial-gradient(circle at 50% 42%, ${c1}, ${c0})`});

// live motion that is not a camera move: falling snow (outdoor shots) and a slow light sweep (screens, paper)
export const snow = (frame: number, n = 70, y0 = 0, y1 = 1300) =>
  React.createElement('g', {key: 'snow'}, ...Array.from({length: n}, (_, i) => {
    const sp = 2.2 + ((i * 37) % 10) / 4;
    const span = y1 - y0;
    const y = y0 + ((i * 131 + frame * sp) % span);
    const x = ((i * 97) % 1080) + Math.sin((frame + i * 13) / 18) * 14;
    return React.createElement('circle', {key: i, cx: x, cy: y, r: 5 + (i % 4) * 2.5, fill: '#ffffff', opacity: 0.55});
  }));
export const sweep = (frame: number, period = 75) => {
  const u = (frame % period) / period;
  const x = -500 + u * 2100;
  return React.createElement('rect', {key: 'sweep', x, y: -200, width: 260, height: 2400, fill: '#ffffff', opacity: 0.09,
    transform: `rotate(18 ${x + 130} 960)`});
};
