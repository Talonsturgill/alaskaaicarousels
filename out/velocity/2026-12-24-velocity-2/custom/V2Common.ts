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
