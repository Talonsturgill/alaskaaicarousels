import {EASE, clamp01, resolveAt, sec} from '../core';
import type {FilmData} from '../core';

// Edition 2026-12-29-velocity-3: six California-schooled forecasters sit the Alaska test.
export const C = {
  bg: '#0C1721', bg2: '#132331', panel: '#101E2A', line: '#2B4356',
  snow: '#F3EFE6', dim: '#9DB0BF', gold: '#F2B640', red: '#E2583D',
  ice: '#8CC8E6', iceDark: '#2E5A74', sand: '#D2A86C', sandDark: '#7D5F38',
  coat: '#E9E2D3', coatNN: '#BFE3F4', skin: '#D9C3A5', paper: '#EEE8DB', ink: '#1A242D',
};
export const SANS = "Inter, 'DejaVu Sans', sans-serif";
export const MONO = "'JetBrains Mono', monospace";

/** Frame of a spoken word (throws on a word the voice does not say). */
export const wf = (film: FilmData, line: string, word: string, occurrence = 1) =>
  resolveAt({line, word, occurrence}, film.timing);

/** 0 to 1 over dur seconds, ending exactly on frame `at` (the action lands ON the word). */
export const landK = (frame: number, at: number, dur: number, ease = EASE.standard) =>
  ease(clamp01((frame - (at - sec(dur))) / sec(dur)));

/** 0 to 1 over dur seconds, starting on frame `at`. */
export const fromK = (frame: number, at: number, dur: number, ease = EASE.decel) =>
  ease(clamp01((frame - at) / sec(dur)));

/** A slow push for the shot: scale 1 to 1 + amt over the shot, about a focal point. */
export const push = (frame: number, from: number, dur: number, amt = 0.04, cx = 540, cy = 680) => {
  const k = EASE.inOut(clamp01((frame - from) / Math.max(1, dur)));
  const s = 1 + amt * k;
  return `translate(${cx} ${cy}) scale(${s}) translate(${-cx} ${-cy})`;
};

/** Overshoot settle for stamps: 0 to 1, scale 1.1 to 1 with a small bounce (never past 1.1, so text stays in the safe box). */
export const slam = (frame: number, at: number) => {
  const t = (frame - at) / 30;
  if (t < -0.12) return {o: 0, s: 1.1};
  if (t < 0) { const u = (t + 0.12) / 0.12; return {o: u, s: 1.1 - 0.1 * u}; }
  return {o: 1, s: 1 + 0.03 * Math.exp(-t * 9) * Math.cos(t * 30)};
};

/** The safe box every letter stays inside, in the tall frame and the square (window y 168 to 1248). */
export const SAFE = {x0: 120, x1: 900, y0: 240, y1: 1248, cx: 510};
