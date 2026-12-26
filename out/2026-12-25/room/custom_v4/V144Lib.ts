import React from 'react';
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
  'l1:Fairbanks': 0.33, 'l1:permafrost': 1.17, 'l1:site': 1.81, 'l1:zero': 2.59, 'l1:radians': 3.65, 'l1:geometric': 5.35,
  'l1:rose': 6.27, 'l1:thaw': 7.19, 'l1:fell': 7.99, 'l1:refreeze': 8.75,
  'l2:paper': 10.26, 'l2:two': 10.84, 'l2:scientists': 11.52, 'l2:fifteen': 13.78, 'l2:months': 14.38,
  'l3:authors': 16.4, 'l3:attribute': 16.66, 'l3:radians': 18.45, 'l3:shifts': 19.72, 'l3:from': 21.2,
  'l4:changes': 22.44, 'l4:ground': 23.2, 'l4:itself': 23.48, 'l4:dominate': 24.02, 'l4:signals': 24.96,
  'l5:network': 26.82, 'l5:continuous': 28.24, 'l5:Fairbanks': 29.76, 'l5:September': 30.66, 'l5:end': 32.33,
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

// Captions drawn here (kit captions off): cards keyed to heard word onsets, numbers never split.
const CARDS: [number, string][][] = [
  [[0.0, 'At a Fairbanks area'], [1.17, 'permafrost site'], [2.59, '0.12 radians'], [4.51, 'is how far'], [5.35, 'geometric phase'], [6.27, 'rose in the thaw'], [7.51, 'and fell'], [8.31, 'in the refreeze'], [9.55, '']],
  [[9.78, 'Now a paper with'], [10.84, 'two UAF scientists'], [12.14, 'reports that swing'], [13.34, 'from about'], [13.78, '15 months of'], [14.96, 'seismic noise'], [15.98, '']],
  [[16.28, 'The authors'], [16.66, 'attribute'], [16.98, '0.06 radians'], [19.16, 'to seasonal shifts'], [20.2, 'in where the noise'], [20.94, 'comes from'], [21.78, '']],
  [[22.04, 'They say changes'], [22.84, 'in the ground itself'], [24.02, 'dominate'], [24.48, 'the signals'], [25.28, 'they observed'], [26.18, '']],
  [[26.69, 'The network is set'], [27.62, 'to stay in'], [28.24, 'continuous'], [28.78, 'operation'], [29.22, 'near Fairbanks'], [30.24, 'until September'], [31.06, '2027'], [32.48, '']],
];
export const captionAt = (t: number) => {
  for (const line of CARDS) for (let i = 0; i < line.length - 1; i++) if (t >= line[i][0] && t < line[i + 1][0]) return line[i][1];
  return '';
};
export const Captions = ({frame}: {frame: number}) => {
  const text = captionAt(frame / FPS);
  if (!text) return null;
  const w = text.length * 0.6 * 60 + 44;
  return React.createElement('svg', {width: 1080, height: 1920, style: {position: 'absolute', left: 0, top: 0}},
    React.createElement('rect', {x: 540 - w / 2, y: 1150, width: w, height: 104, rx: 16, fill: '#0A1116', stroke: '#F4EFE6', strokeWidth: 3}),
    React.createElement('text', {x: 540, y: 1222, textAnchor: 'middle', fill: '#F4EFE6', fontFamily: MONOF, fontSize: 60, fontWeight: 700}, text));
};

// The ILLUSTRATION disclosure, drawn here at 48 px (kit tag off) in a band no other element enters (y 250..322;
// every component keeps its drawing below y 352). Captions sit at y 1150..1254, inside the square window y 70..1290.
export const Tag = () =>
  React.createElement('svg', {width: 1080, height: 1920, style: {position: 'absolute', left: 0, top: 0}},
    React.createElement('rect', {x: 130, y: 250, width: 386, height: 72, rx: 10, fill: '#0A1116', stroke: '#F4EFE6', strokeWidth: 2}),
    React.createElement('text', {x: 150, y: 304, fill: '#F4EFE6', fontFamily: MONOF, fontSize: 48, fontWeight: 700}, 'ILLUSTRATION'));
// an opaque plate behind a label so no line or dash ever runs through its letters
export const plateBox = (x: number, y: number, t: string, size: number, anchor: 'start' | 'middle' | 'end' = 'start', serif = false) => {
  const w = t.length * (serif ? 0.5 : 0.6) * size + 24;
  const x0 = anchor === 'start' ? x - 12 : anchor === 'middle' ? x - w / 2 : x - w + 12;
  return {x: x0, y: y - size * 0.78 - 4, width: w, height: size + 8};
};
