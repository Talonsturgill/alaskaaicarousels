import {EASE, FPS, clamp01} from '../core';
export const BG = '#13201B';
export const GOLD = '#FFC72C';
export const PALE = '#E8EEEC';
export const DIM = '#3E4A44';
export const HALO = '#0B1512';
export const MONOF = "'JetBrains Mono', monospace";
export const SERIFF = 'Fraunces, Georgia, serif';
// Word onsets heard in the locked voice (faster-whisper on the mixed stem, seconds from frame 0).
// Visual actions key to these so each one lands on the word the viewer hears.
export const RT: Record<string, number> = {
  'l1:permafrost': 0.88, 'l1:rose': 2.38, 'l1:radians': 3.84, 'l1:thaw': 4.96, 'l1:fell': 5.72, 'l1:refreeze': 6.5,
  'l2:paper': 7.98, 'l2:two': 8.56, 'l2:scientists': 9.24, 'l2:fifteen': 11.5, 'l2:months': 12.1,
  'l3:authors': 14.12, 'l3:attribute': 14.38, 'l3:radians': 16.04, 'l3:shifts': 17.44, 'l3:from': 18.92,
  'l4:changes': 20.16, 'l4:itself': 21.2, 'l4:dominate': 21.74, 'l4:signals': 22.68,
  'l5:network': 24.54, 'l5:continuous': 25.96, 'l5:Fairbanks': 27.48, 'l5:September': 28.38, 'l5:end': 30.05,
};
export const fr = (s: number) => s * FPS;
// eased 0..1 starting at t0 seconds, lasting dur seconds
export const ez = (frame: number, t0: number, dur: number) => EASE.inOut(clamp01((frame - fr(t0)) / fr(dur)));
export const dec = (frame: number, t0: number, dur: number) => EASE.decel(clamp01((frame - fr(t0)) / fr(dur)));
// one rise and fall from t0 over dur seconds
export const bump = (frame: number, t0: number, dur: number) => Math.sin(Math.PI * clamp01((frame - fr(t0)) / fr(dur)));
export const monoW = (s: string, size: number) => s.length * 0.6 * size;
// keep a box of width w inside x 130..895
export const clampX = (x: number, w: number) => Math.max(130, Math.min(895 - w, x));
