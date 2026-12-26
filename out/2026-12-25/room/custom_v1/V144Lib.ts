import {EASE, clamp01, resolveAt, sec} from '../core';
import type {FilmData} from '../core';
export const BG = '#13201B';
export const GOLD = '#FFC72C';
export const PALE = '#C9D3D6';
export const DIM = '#3E4A44';
export const MONOF = "'JetBrains Mono', monospace";
export const SERIFF = 'Fraunces, Georgia, serif';
export const at = (film: FilmData, line: string, word: string) => resolveAt({line, word}, film.timing);
// 0..1 progress that starts `lead` seconds before the word and runs `dur` seconds, eased
export const prog = (frame: number, hit: number, dur = 0.5, lead = 0.15) =>
  EASE.standard(clamp01((frame - (hit - sec(lead))) / sec(dur)));
export const fadeIn = (frame: number, hit: number, dur = 0.25) => clamp01((frame - hit + 2) / sec(dur));
// seismic noise trace, scrolls with frame so every shot keeps live motion
export const noisePath = (x0: number, x1: number, y: number, amp: number, frame: number, seed = 1) => {
  let d = '';
  for (let x = x0; x <= x1; x += 6) {
    const t = x * 0.045 + frame * 0.35 * seed;
    const v = Math.sin(t) * 0.5 + Math.sin(t * 2.3 + seed) * 0.3 + Math.sin(t * 5.1 + 2 * seed) * 0.2;
    d += `${x === x0 ? 'M' : 'L'}${x.toFixed(1)},${(y + v * amp).toFixed(1)} `;
  }
  return d;
};
