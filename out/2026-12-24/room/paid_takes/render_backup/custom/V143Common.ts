// Shared palette and timing helpers for edition 2026-12-24 ("Not Built Yet"). No JSX here.
import {FPS, resolveAt, sec} from '../core';

export const C = {
  room: '#050B14', wall: '#0B1724', slate: '#1C2D3C', pool: '#2B4256', cut: '#101E2B',
  resin: '#54706F', sed: '#1A2530', hatch: '#3A4A52', soil1: '#2A2722', soil2: '#3B342B',
  white: '#E3E8EB', whiteShade: '#B9C3CA', steel: '#8C969E', steelDark: '#5E6870', weather: '#5F5148',
  key: '#D8E4EF', snow: '#F4F8FF', label: '#A9B6C2', fixture: '#46545F', gold: '#FFC72C', ink: '#2B4256',
};
export const SANS = "Archivo, 'Helvetica Neue', Helvetica, Arial, sans-serif";
export const MONO_F = "'JetBrains Mono', 'DejaVu Sans Mono', Menlo, monospace";

export const cl = (x: number) => Math.max(0, Math.min(1, x));
export const mix = (a: number, b: number, t: number) => a + (b - a) * t;
export const easeOut = (t: number) => 1 - Math.pow(1 - cl(t), 3);
export const easeInOut = (t: number) => {
  const x = cl(t);
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
};
export const backOut = (t: number) => {
  const x = cl(t);
  const c1 = 1.70158;
  const c3 = c1 + 1;
  return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2);
};

// Frame of a spoken word, from the locked voice timing.
export const wordF = (film: any, line: string, word: string, occurrence?: number): number =>
  resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing);

// 0 to 1 progress of an action that lands at frame `peakF` after `durS` seconds.
export const toward = (frame: number, peakF: number, durS: number) =>
  cl((frame - (peakF - sec(durS))) / sec(durS));
// 0 to 1 progress starting at `startF` for `durS` seconds.
export const after = (frame: number, startF: number, durS: number) => cl((frame - startF) / sec(durS));
export const S = (s: number) => sec(s);

// Frame of the idx-th word (0 based) of a line, read by position so a rewritten caption word (line 5's
// 'Still, 7.7 miles' card) never breaks a cue.
export const wordI = (film: any, line: string, idx: number, end = false): number => {
  const lt = (film.timing.lines as any[]).find((l) => l.line_id === line);
  const w = lt.words[idx];
  return Math.round((end ? w.e : w.s) * FPS);
};
// Type scale (debate look-1, props_and_labels): every label 56 px or more, key numerals cap 90 or more
// (JetBrains Mono Bold caps sit at 0.73 em, so 128 px for cap 93), text inside x 140 to 880, y 260 to 1230.
export const T = {label: 56, key: 128, keyXL: 152, safeX0: 140, safeX1: 880, safeY0: 260, safeY1: 1230};
