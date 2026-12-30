import {EASE, clamp01, resolveAt, sec} from '../core';
import type {FilmData} from '../core';

// Edition 2026-12-29-velocity-2: Sitka's draft data center pause (Ordinance 2026-32).
export const C = {
  sky0: '#1B2440', sky1: '#3B3F63', sky2: '#C9826A', dusk: '#E7A77A',
  night: '#0E1626', deep: '#132034', line: '#2C3F57', ink: '#141B26',
  snow: '#F4EFE6', dim: '#A9B6C6', gold: '#F5B942', warm: '#FFD58A', amber: '#F09A3E',
  red: '#E2523B', teal: '#3FA7A0', ice: '#8CC8E6', sea: '#1E3A52', sea2: '#14293D',
  wood: '#7A5236', wood2: '#5B3B26', paper: '#F3EDE0', paperInk: '#22303D', hi: '#FFE45C',
  roof: '#3A4457', wall1: '#C65F4A', wall2: '#5E8C9A', wall3: '#D9B26A', wall4: '#6F7FA6', wall5: '#8A6A9E',
  forest: '#1F3A3A', forest2: '#173030', mtn: '#3A4F6B', mtn2: '#2B3C55',
};
export const SANS = "Inter, 'DejaVu Sans', sans-serif";
export const MONO = "'JetBrains Mono', 'DejaVu Sans Mono', monospace";
export const SERIF = "'DejaVu Serif', Georgia, serif";

/** Frame of a spoken word (throws on a word the voice does not say). */
export const wf = (film: FilmData, line: string, word: string, occurrence = 1) =>
  resolveAt({line, word, occurrence}, film.timing);

/** 0 to 1 over dur seconds, ending exactly on frame `at` (the action lands ON the word). */
export const landK = (frame: number, at: number, dur: number, ease = EASE.standard) =>
  ease(clamp01((frame - (at - sec(dur))) / Math.max(1, sec(dur))));

/** 0 to 1 over dur seconds, starting on frame `at`. */
export const fromK = (frame: number, at: number, dur: number, ease = EASE.decel) =>
  ease(clamp01((frame - at) / Math.max(1, sec(dur))));

export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

/** A slow camera move for the shot, as an svg transform about a focal point. */
export const push = (frame: number, from: number, dur: number, amt = 0.04, cx = 540, cy = 700) => {
  const k = EASE.inOut(clamp01((frame - from) / Math.max(1, dur)));
  const s = 1 + amt * k;
  return `translate(${cx} ${cy}) scale(${s}) translate(${-cx} ${-cy})`;
};

/** Stamp landing: opacity and scale with a small settle, never past 1.08 so its words stay inside the safe box. */
export const slam = (frame: number, at: number) => {
  const t = (frame - at) / 30;
  if (t < -0.07) return {o: 0, s: 1.08};
  if (t < 0) { const u = (t + 0.07) / 0.07; return {o: u, s: 1.08 - 0.08 * u}; }
  return {o: 1, s: 1 + 0.025 * Math.exp(-t * 9) * Math.cos(t * 30)};
};

/** Every letter stays inside this box, in the tall frame and in the square window y 330 to 1410. */
export const SAFE = {x0: 124, x1: 896, y0: 380, y1: 1230, cx: 510};
export const SQ = {y0: 330, y1: 1410};

/** Seeded random in 0..1. */
export const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
