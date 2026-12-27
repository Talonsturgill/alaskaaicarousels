import React from 'react';
import {EASE, W, H, FPS, clamp01, resolveAt, sec, captionCards} from '../core';
import type {FilmData} from '../core';
import {MONO, SERIF} from '../props/props';

// Shared drawing parts for edition 2026-12-26-velocity-1 (the report-linking paper).
export const INK = '#0d1b24';
export const PAPER = '#f2ece0';
export const TEAL = '#35c2b0';
export const AMBER = '#f0a83a';
export const DIM = '#8a97a0';
export {MONO, SERIF};

export const at = (film: FilmData, line: string, word: string, occurrence?: number) =>
  resolveAt(occurrence ? {line, word, occurrence} : {line, word}, film.timing);

// progress 0..1 from frame a over d seconds, eased
export const ramp = (f: number, a: number, d: number, ease = EASE.standard) =>
  ease(clamp01((f - a) / Math.max(1, sec(d))));

export const lerp = (a: number, b: number, k: number) => a + (b - a) * k;

const rnd = (i: number) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};

// The research board: deep slate, faint grid, drifting motes with their own paths (live motion).
export const Board: React.FC<{f: number; tint?: string; v?: number}> = ({f, tint = '#12242f', v = 0}) => {
  const motes = [];
  for (let i = 0; i < 70; i++) {
    const sp = 0.25 + rnd(i) * 0.9;
    const ang = rnd(i + 99) * Math.PI * 2;
    const x = (rnd(i + 7) * W + Math.cos(ang) * f * sp + W * 4) % W;
    const y = (rnd(i + 13) * H + Math.sin(ang) * f * sp + H * 4) % H;
    const r = 1.5 + rnd(i + 21) * 3.5;
    const o = 0.12 + 0.18 * (0.5 + 0.5 * Math.sin(f / 17 + i));
    motes.push(<circle key={i} cx={x} cy={y} r={r} fill="#9fd8d0" opacity={o} />);
  }
  const grid = [];
  for (let gx = 0; gx <= W; gx += 60) grid.push(<line key={'x' + gx} x1={gx} y1={0} x2={gx} y2={H} stroke="#ffffff" strokeOpacity={0.035} />);
  for (let gy = 0; gy <= H; gy += 60) grid.push(<line key={'y' + gy} x1={0} y1={gy} x2={W} y2={gy} stroke="#ffffff" strokeOpacity={0.035} />);
  return (
    <g>
      <defs>
        <radialGradient id="v1bg" cx="50%" cy="36%" r="75%">
          <stop offset="0%" stopColor={tint} />
          <stop offset="100%" stopColor="#060d12" />
        </radialGradient>
      </defs>
      <rect x={0} y={0} width={W} height={H} fill="url(#v1bg)" />
      {grid}
      {motes}
      <Ground f={f} v={v} />
    </g>
  );
};

// The land the reports come from, under every shot (below the square window and the captions).
// Each shot gets its own stretch of Alaska land, matching the kinds of event the reports describe,
// and every variant moves (water, ice, smoke, rain), so the tall frame is full and never static.
export const Ground: React.FC<{f: number; v?: number}> = ({f, v = 0}) => {
  const Y0 = 1262;
  const ridge = (y: number, amp: number, ph: number, n = 12) => {
    let d = `M0 ${y}`;
    for (let i = 0; i <= n; i++) {
      const x = (i * W) / n;
      const yy = y - amp * (0.45 + 0.55 * Math.abs(Math.sin(i * 1.37 + ph)));
      d += ` L${x} ${yy}`;
    }
    return d + ` L${W} ${H} L0 ${H} Z`;
  };
  const wave = (n: number, y0: number, step: number, col = '#9fd8d0', sp = 0.6, op = 0.16) => {
    const out = [];
    for (let i = 0; i < n; i++) {
      const row = i % 6;
      const y = y0 + row * step + (i > 11 ? step / 2 : 0);
      const len = 60 + rnd(i + 5 + v) * 90;
      const x = ((rnd(i + 3 + v) * W + f * (sp + row * 0.18)) % (W + 200)) - 100;
      out.push(<line key={'wv' + i} x1={x} y1={y} x2={x + len} y2={y} stroke={col} strokeOpacity={op + row * 0.03} strokeWidth={4} strokeLinecap="round" />);
    }
    return out;
  };
  const sea = (y: number, top = '#123241') => (
    <g>
      <defs>
        <linearGradient id={'v1sea' + v} x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={top} />
          <stop offset="100%" stopColor="#07141b" />
        </linearGradient>
      </defs>
      <rect x={0} y={y} width={W} height={H - y} fill={`url(#v1sea${v})`} />
    </g>
  );
  const cabin = (x: number, y: number, i: number, tilt = 0) => (
    <g key={'cb' + i} transform={`rotate(${tilt} ${x + 22} ${y})`}>
      <rect x={x} y={y - 26} width={44} height={26} fill="#3a5560" />
      <path d={`M${x - 6} ${y - 26} L${x + 22} ${y - 46} L${x + 50} ${y - 26} Z`} fill="#2a434d" />
      <rect x={x + 16} y={y - 18} width={10} height={10} fill={AMBER} opacity={0.55 + 0.35 * Math.sin(f / 20 + i * 2)} />
    </g>
  );
  const spruce = (x: number, base: number, h: number, i: number, col = '#13261f') => (
    <path key={'sp' + i} d={`M${x} ${base - h} L${x + h * 0.22} ${base} L${x - h * 0.22} ${base} Z`} fill={col} />
  );
  const el: React.ReactNode[] = [];
  const k = ((v % 10) + 10) % 10;
  if (k === 0) { // a village shore: range, cabins, moving water
    el.push(<path key="r1" d={ridge(Y0 + 150, 130, 0.4)} fill="#1b3442" />, <path key="r2" d={ridge(Y0 + 210, 90, 2.1)} fill="#16303b" />);
    el.push(<path key="sn" d={`M340 ${Y0 + 30} l26 30 l-52 0 Z`} fill="#c9d8df" opacity={0.5} />, <g key="sea">{sea(1520)}</g>);
    el.push(<path key="sh" d={`M0 1528 Q270 ${1506 + 6 * Math.sin(f / 30)} 540 1522 T1080 1516 L1080 1540 L0 1540 Z`} fill="#2d4a4f" />);
    [[150, 1505], [300, 1515], [820, 1498]].forEach(([x, y], i) => el.push(cabin(x, y, i)));
    el.push(...wave(22, 1560, 52));
  } else if (k === 1) { // sea ice breaking up, floes drifting apart
    el.push(<path key="r1" d={ridge(Y0 + 90, 70, 1.3)} fill="#2a4250" />, <g key="sea">{sea(1360, '#1b3a4a')}</g>);
    for (let i = 0; i < 16; i++) {
      const row = i % 4, y = 1390 + row * 120 + rnd(i) * 30;
      const w = 120 + rnd(i + 40) * 150, dir = row % 2 ? -1 : 1;
      const x = ((rnd(i + 9) * (W + 300) + dir * f * (0.25 + row * 0.08)) % (W + 300) + W + 300) % (W + 300) - 200;
      el.push(<path key={'fl' + i} d={`M${x} ${y} l${w} ${8} l${-w * 0.12} ${36 + row * 8} l${-w * 0.8} ${-4} Z`} fill="#e3edf2" opacity={0.92 - row * 0.12} />);
    }
  } else if (k === 2) { // a river over its bank, fence posts standing in the water
    el.push(<path key="r1" d={ridge(Y0 + 120, 110, 0.9)} fill="#22392f" />, <path key="r2" d={ridge(Y0 + 190, 60, 3.1)} fill="#2d4a36" />);
    el.push(<rect key="riv" x={0} y={1440} width={W} height={H - 1440} fill="#5b4a37" />, ...wave(22, 1470, 60, '#d9c9a8', 1.1, 0.22));
    for (let i = 0; i < 9; i++) el.push(<rect key={'po' + i} x={60 + i * 118} y={1450 + i * 22} width={12} height={80} fill="#2a2018" />);
    el.push(<path key="wi" d={`M66 1480 L${66 + 8 * 118} ${1480 + 8 * 22}`} stroke="#2a2018" strokeWidth={4} />);
  } else if (k === 3) { // spruce hills under wildfire smoke
    el.push(<path key="r1" d={ridge(Y0 + 110, 120, 2.4)} fill="#2a2f2a" />, <rect key="gr" x={0} y={1480} width={W} height={H - 1480} fill="#17201a" />);
    for (let i = 0; i < 5; i++) {
      const rise = ((f * 0.5 + i * 90) % 420);
      el.push(<ellipse key={'sm' + i} cx={120 + i * 220 + Math.sin(f / 40 + i) * 30} cy={1460 - rise} rx={150 + rise * 0.3} ry={60 + rise * 0.1} fill="#6d625c" opacity={0.42 * (1 - rise / 420)} />);
    }
    el.push(<circle key="sun" cx={860} cy={1330} r={36} fill="#e0573a" opacity={0.75} />);
    for (let i = 0; i < 26; i++) el.push(spruce(10 + i * 42 + rnd(i) * 20, 1500 + (i % 3) * 40, 90 + rnd(i + 3) * 70, i));
  } else if (k === 4) { // an eroding bluff, a cabin leaning at the edge, surf cutting in
    el.push(<g key="sea">{sea(1430, '#1d4658')}</g>, ...wave(18, 1460, 70));
    el.push(<path key="bl" d={`M0 1350 L560 1350 L600 1420 L585 1520 L640 1700 L620 ${H} L0 ${H} Z`} fill="#5d4a36" />);
    el.push(<rect key="tp" x={0} y={1338} width={575} height={18} fill="#4f6b42" />, cabin(470, 1340, 7, 9));
    for (let i = 0; i < 3; i++) { const fall = (f * 1.2 + i * 70) % 220; el.push(<circle key={'cl' + i} cx={606 + i * 10 + fall * 0.08} cy={1430 + fall} r={8} fill="#5d4a36" opacity={1 - fall / 220} />); }
  } else if (k === 5) { // tundra flats with thaw ponds and a slump
    el.push(<path key="r1" d={ridge(Y0 + 60, 40, 0.2)} fill="#33452e" />, <rect key="tu" x={0} y={1330} width={W} height={H - 1330} fill="#4b5a35" />);
    for (let i = 0; i < 8; i++) el.push(<path key={'pg' + i} d={`M${i * 140} 1360 l70 120 l-50 150 l90 140`} stroke="#3a4729" strokeWidth={5} fill="none" />);
    [[200, 1450, 90], [620, 1540, 120], [900, 1420, 60], [380, 1680, 80]].forEach(([x, y, r], i) => {
      el.push(<ellipse key={'pd' + i} cx={x} cy={y} rx={r} ry={r * 0.32} fill="#2f5866" />);
      el.push(<ellipse key={'gl' + i} cx={x + Math.sin(f / 20 + i) * r * 0.4} cy={y - r * 0.06} rx={r * 0.3} ry={r * 0.05} fill="#cfe8ef" opacity={0.4} />);
    });
    el.push(<path key="sl" d="M700 1700 Q820 1640 960 1710 Q880 1800 760 1790 Z" fill="#5b4532" />);
  } else if (k === 6) { // mountains with a fresh landslide scar
    el.push(<path key="mt" d={`M0 1600 L260 ${Y0 + 40} L470 1500 L700 ${Y0 + 10} L1080 1560 L1080 ${H} L0 ${H} Z`} fill="#3d4a47" />);
    el.push(<path key="s1" d={`M215 ${Y0 + 100} L260 ${Y0 + 40} L305 ${Y0 + 100} Z`} fill="#dfe7ec" />, <path key="s2" d={`M650 ${Y0 + 80} L700 ${Y0 + 10} L755 ${Y0 + 80} Z`} fill="#dfe7ec" />);
    el.push(<path key="sc" d={`M690 ${Y0 + 110} L725 ${Y0 + 110} L820 1720 L640 1720 Z`} fill="#7a6248" />);
    for (let i = 0; i < 5; i++) { const t = ((f * 0.006 + i * 0.2) % 1); el.push(<circle key={'rk' + i} cx={705 + t * 60 + i * 6} cy={Y0 + 120 + t * 580} r={9} fill="#4a3b2c" />); }
    el.push(<rect key="vl" x={0} y={1720} width={W} height={H - 1720} fill="#1f2c2a" />);
  } else if (k === 7) { // rain falling on snow, a glaze crust forming
    el.push(<path key="r1" d={ridge(Y0 + 120, 100, 1.8)} fill="#8796a2" />, <rect key="sn" x={0} y={1420} width={W} height={H - 1420} fill="#c7d2da" />);
    el.push(<rect key="cr" x={0} y={1600} width={W} height={10} fill="#8fb3c8" />);
    for (let i = 0; i < 40; i++) { const y = ((rnd(i) * 660 + f * 9) % 660) + Y0; const x = rnd(i + 50) * W; el.push(<line key={'rn' + i} x1={x} y1={y} x2={x - 8} y2={y + 34} stroke="#4f6d86" strokeWidth={3} strokeOpacity={0.7} strokeLinecap="round" />); }
  } else if (k === 8) { // a bloom staining a bay
    el.push(<path key="r1" d={ridge(Y0 + 110, 90, 0.7)} fill="#2a4640" />, <g key="sea">{sea(1400, '#1c4a55')}</g>);
    [[240, 1520, 160, '#9b4a38'], [700, 1610, 200, '#6f9a44'], [460, 1760, 180, '#9b4a38']].forEach(([x, y, r, c], i) => {
      const s = 1 + 0.06 * Math.sin(f / 16 + i);
      el.push(<ellipse key={'bm' + i} cx={x as number} cy={y as number} rx={(r as number) * s} ry={(r as number) * 0.32 * s} fill={c as string} opacity={0.55} />);
    });
    el.push(...wave(14, 1430, 70, '#cfe8ef', 0.5, 0.12));
  } else { // a gravel beach with driftwood under a low range
    el.push(<path key="r1" d={ridge(Y0 + 140, 120, 2.7)} fill="#20384a" />, <g key="sea">{sea(1450, '#163b4d')}</g>, ...wave(16, 1480, 50));
    el.push(<path key="be" d={`M0 1680 Q540 ${1630 + 8 * Math.sin(f / 28)} 1080 1690 L1080 ${H} L0 ${H} Z`} fill="#6e6350" />);
    [[120, 1720, 180], [560, 1760, 240], [880, 1710, 140]].forEach(([x, y, l], i) => el.push(<line key={'dw' + i} x1={x} y1={y} x2={x + l} y2={y - 14} stroke="#a58b68" strokeWidth={12} strokeLinecap="round" />));
  }
  return (
    <g>
      <defs>
        <linearGradient id="v1fade" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#060d12" stopOpacity={0} />
          <stop offset="100%" stopColor="#060d12" stopOpacity={0.55} />
        </linearGradient>
      </defs>
      {el}
      <rect x={0} y={1700} width={W} height={H - 1700} fill="url(#v1fade)" />
    </g>
  );
};

// Each report's photo is its own drawn event type (never an animal). p % 9 picks the subject,
// p >= 9 draws a sibling report of the same kind (mirrored, another hour), for matches.
export const SUBJECTS = ['shore', 'sea ice', 'flood', 'smoke', 'bloom', 'thaw', 'slide', 'rain on snow', 'bluff'];
const SKY = ['#9cc3d5', '#cfe0ea', '#a9bccb', '#d9a46a', '#a8c8d0', '#b8c9d6', '#b5c6d4', '#c3ccd6', '#9fc0d3'];
export const Photo: React.FC<{x: number; y: number; w: number; h: number; p: number; f: number}> = ({x, y, w, h, p, f}) => {
  const sub = ((p % 9) + 9) % 9;
  const vr = Math.floor(p / 9);
  const id = `ph${x | 0}_${y | 0}_${p}`;
  const X = (u: number) => (vr % 2 ? x + w * (1 - u) : x + w * u);
  const Y = (v: number) => y + h * v;
  const sw = Math.max(1.5, h * 0.02);
  const drift = (sp: number, span: number, ph = 0) => (((f * sp + ph) % span) + span) % span;
  const el: React.ReactNode[] = [];
  const sky = SKY[sub];
  const hill = (v: number, col: string, k = 0) =>
    <path key={'h' + v + k} d={`M${X(0)} ${Y(v)} L${X(0.22)} ${Y(v - 0.14)} L${X(0.42)} ${Y(v - 0.05)} L${X(0.66)} ${Y(v - 0.2)} L${X(0.86)} ${Y(v - 0.07)} L${X(1)} ${Y(v - 0.1)} L${X(1)} ${Y(1)} L${X(0)} ${Y(1)} Z`} fill={col} />;
  const waves = (v0: number, n: number, col = '#ffffff', op = 0.5) => {
    for (let i = 0; i < n; i++) {
      const o = drift(0.6 + i * 0.2, 0.5, i * 0.13) - 0.25;
      el.push(<line key={'w' + v0 + i} x1={X(0.08 + o)} y1={Y(v0 + i * 0.07)} x2={X(0.36 + o)} y2={Y(v0 + i * 0.07)} stroke={col} strokeOpacity={op} strokeWidth={sw} strokeLinecap="round" />);
    }
  };
  if (sub === 0) { // a quiet shore: surf, wet sand, driftwood
    el.push(hill(0.42, '#6d8ea0'), <rect key="sea" x={x} y={Y(0.42)} width={w} height={h * 0.3} fill="#4f7f96" />);
    waves(0.48, 3);
    el.push(<path key="sand" d={`M${X(0)} ${Y(0.72)} Q${X(0.5)} ${Y(0.64)} ${X(1)} ${Y(0.74)} L${X(1)} ${Y(1)} L${X(0)} ${Y(1)} Z`} fill="#cdb98f" />);
    el.push(<line key="drift" x1={X(0.58)} y1={Y(0.86)} x2={X(0.86)} y2={Y(0.81)} stroke="#7a5b3c" strokeWidth={sw * 2.4} strokeLinecap="round" />);
    el.push(<path key="foam" d={`M${X(0)} ${Y(0.71)} Q${X(0.5)} ${Y(0.63 + 0.01 * Math.sin(f / 9))} ${X(1)} ${Y(0.73)}`} stroke="#ffffff" strokeOpacity={0.8} strokeWidth={sw * 1.3} fill="none" />);
  } else if (sub === 1) { // sea ice breaking up, dark leads opening
    el.push(<rect key="sea" x={x} y={Y(0.38)} width={w} height={h * 0.62} fill="#27485a" />);
    const fl = [[0.02, 0.42, 0.3, 0.16], [0.36, 0.45, 0.26, 0.12], [0.66, 0.4, 0.34, 0.18], [0.08, 0.66, 0.36, 0.2], [0.5, 0.64, 0.24, 0.14], [0.78, 0.7, 0.24, 0.22]];
    fl.forEach(([u, v, a, b], i) => {
      const o = 0.012 * Math.sin(f / 30 + i);
      el.push(<path key={'f' + i} d={`M${X(u + o)} ${Y(v)} L${X(u + a + o)} ${Y(v + 0.02)} L${X(u + a * 0.9 + o)} ${Y(v + b)} L${X(u + 0.04 + o)} ${Y(v + b * 0.9)} Z`} fill="#eef4f7" />);
    });
  } else if (sub === 2) { // a river over its bank, fence posts in the water
    el.push(hill(0.4, '#5f7d64'), <rect key="riv" x={x} y={Y(0.48)} width={w} height={h * 0.52} fill="#8a7458" />);
    waves(0.56, 4, '#e9dcc4', 0.55);
    for (let i = 0; i < 5; i++) el.push(<rect key={'post' + i} x={X(0.12 + i * 0.18) - sw} y={Y(0.6 + i * 0.05)} width={sw * 2} height={h * 0.16} fill="#3b2e22" />);
    el.push(<line key="wire" x1={X(0.12)} y1={Y(0.64)} x2={X(0.84)} y2={Y(0.84)} stroke="#3b2e22" strokeWidth={sw * 0.8} />);
  } else if (sub === 3) { // wildfire smoke over spruce
    for (let i = 0; i < 3; i++) {
      const rise = drift(0.25, 0.3, i * 0.1);
      el.push(<ellipse key={'sm' + i} cx={X(0.25 + i * 0.25)} cy={Y(0.32 - rise)} rx={w * 0.2} ry={h * 0.12} fill="#8d7f78" opacity={0.55} />);
    }
    el.push(<rect key="gr" x={x} y={Y(0.78)} width={w} height={h * 0.22} fill="#3b3a2c" />);
    for (let i = 0; i < 9; i++) {
      const u = 0.04 + i * 0.115, tall = 0.3 + 0.1 * ((i * 7) % 3);
      el.push(<path key={'tr' + i} d={`M${X(u)} ${Y(0.8 - tall)} L${X(u + 0.05)} ${Y(0.8)} L${X(u - 0.05)} ${Y(0.8)} Z`} fill="#1f2a20" />);
    }
    el.push(<circle key="sun" cx={X(0.78)} cy={Y(0.2)} r={h * 0.07} fill="#e0573a" opacity={0.85} />);
  } else if (sub === 4) { // a bloom staining the water
    el.push(hill(0.36, '#6a8c80'), <rect key="sea" x={x} y={Y(0.36)} width={w} height={h * 0.64} fill="#3f7383" />);
    [[0.3, 0.6, 0.2], [0.62, 0.72, 0.16], [0.45, 0.85, 0.22]].forEach(([u, v, r], i) => {
      const k = 1 + 0.06 * Math.sin(f / 14 + i);
      el.push(<ellipse key={'bl' + i} cx={X(u)} cy={Y(v)} rx={w * r * k} ry={h * r * 0.45 * k} fill={i === 1 ? '#7bab4a' : '#b4553f'} opacity={0.75} />);
    });
  } else if (sub === 5) { // a thaw slump: the tundra caving in
    el.push(<rect key="tun" x={x} y={Y(0.4)} width={w} height={h * 0.6} fill="#7d8f5a" />);
    el.push(<path key="pit" d={`M${X(0.18)} ${Y(0.58)} Q${X(0.5)} ${Y(0.48)} ${X(0.84)} ${Y(0.6)} Q${X(0.7)} ${Y(0.95)} ${X(0.4)} ${Y(0.92)} Z`} fill="#5b4532" />);
    el.push(<path key="wall" d={`M${X(0.18)} ${Y(0.58)} Q${X(0.5)} ${Y(0.48)} ${X(0.84)} ${Y(0.6)}`} stroke="#d8d2c0" strokeWidth={sw * 1.6} fill="none" />);
    el.push(<ellipse key="pond" cx={X(0.52)} cy={Y(0.82)} rx={w * 0.12} ry={h * 0.05} fill="#41606d" />);
  } else if (sub === 6) { // a landslide scar down the mountain
    el.push(<path key="mt" d={`M${X(0)} ${Y(0.9)} L${X(0.45)} ${Y(0.12)} L${X(1)} ${Y(0.85)} L${X(1)} ${Y(1)} L${X(0)} ${Y(1)} Z`} fill="#6f7d74" />);
    el.push(<path key="snow" d={`M${X(0.37)} ${Y(0.26)} L${X(0.45)} ${Y(0.12)} L${X(0.54)} ${Y(0.27)} Z`} fill="#f1f4f6" />);
    el.push(<path key="scar" d={`M${X(0.46)} ${Y(0.3)} L${X(0.56)} ${Y(0.3)} L${X(0.74)} ${Y(0.98)} L${X(0.4)} ${Y(0.98)} Z`} fill="#9a7a58" />);
    for (let i = 0; i < 4; i++) { const v = 0.4 + drift(0.004, 0.55, i * 0.14); el.push(<circle key={'rk' + i} cx={X(0.5 + (v - 0.3) * 0.3)} cy={Y(v)} r={sw * 1.4} fill="#5a4630" />); }
  } else if (sub === 7) { // rain falling on snow, a glaze crust
    el.push(<rect key="snow" x={x} y={Y(0.6)} width={w} height={h * 0.4} fill="#e9eef2" />, hill(0.62, '#dfe7ec', 1));
    el.push(<rect key="crust" x={x} y={Y(0.8)} width={w} height={h * 0.035} fill="#9fc6dc" />);
    for (let i = 0; i < 14; i++) { const v = drift(0.03, 0.6, i * 0.077); el.push(<line key={'r' + i} x1={X(0.05 + i * 0.068)} y1={Y(v)} x2={X(0.03 + i * 0.068)} y2={Y(v + 0.08)} stroke="#4f6d86" strokeWidth={sw} strokeLinecap="round" />); }
  } else { // a bluff eroding under a leaning cabin
    el.push(<rect key="sea" x={x} y={Y(0.5)} width={w} height={h * 0.5} fill="#3f6f86" />);
    waves(0.62, 3);
    el.push(<path key="bl" d={`M${X(0)} ${Y(0.4)} L${X(0.55)} ${Y(0.4)} L${X(0.62)} ${Y(0.55)} L${X(0.58)} ${Y(0.7)} L${X(0.66)} ${Y(1)} L${X(0)} ${Y(1)} Z`} fill="#8a6e4f" />);
    el.push(<rect key="top" x={X(0)} y={Y(0.37)} width={w * 0.56} height={h * 0.05} fill="#6f8c55" transform={vr % 2 ? `translate(${-w * 0.56} 0)` : undefined} />);
    el.push(<g key="cab" transform={`rotate(${vr % 2 ? -9 : 9} ${X(0.5)} ${Y(0.38)})`}><rect x={X(0.4) - (vr % 2 ? w * 0.16 : 0)} y={Y(0.22)} width={w * 0.16} height={h * 0.16} fill="#a8473a" /><path d={`M${X(0.38)} ${Y(0.22)} L${X(0.48)} ${Y(0.12)} L${X(0.58)} ${Y(0.22)} Z`} fill="#4a2f28" /></g>);
  }
  const dusk = vr > 0 ? <rect x={x} y={y} width={w} height={h} fill={vr === 1 ? '#f0a83a' : '#2a3f6a'} opacity={0.13} /> : null;
  return (
    <g>
      <clipPath id={id}><rect x={x} y={y} width={w} height={h} rx={6} /></clipPath>
      <g clipPath={`url(#${id})`}>
        <rect x={x} y={y} width={w} height={h} fill={sky} />
        {el}
        {dusk}
      </g>
    </g>
  );
};

// A field report card: photo plus written notes (grey bars), with a small REPORT header.
export const Card: React.FC<{
  x: number; y: number; w: number; h: number; p: number; f: number;
  glow?: number; glowColor?: string; lit?: number; dim?: number; pin?: boolean; clock?: boolean;
}> = ({x, y, w, h, p, f, glow = 0, glowColor = TEAL, lit = 0, dim = 0, pin = false, clock = false}) => {
  const ph = h * 0.52;
  const pad = w * 0.06;
  const bars = [0.86, 0.7, 0.78, 0.5];
  return (
    <g opacity={1 - dim * 0.65}>
      <rect x={x + 6} y={y + 10} width={w} height={h} rx={12} fill="#000" opacity={0.35} />
      {glow > 0 && <rect x={x - 8} y={y - 8} width={w + 16} height={h + 16} rx={18} fill="none" stroke={glowColor} strokeWidth={6} opacity={glow} />}
      <rect x={x} y={y} width={w} height={h} rx={12} fill={PAPER} />
      <Photo x={x + pad} y={y + pad} w={w - pad * 2} h={ph} p={p} f={f} />
      {bars.map((b, i) => {
        const yy = y + pad + ph + h * 0.08 + i * h * 0.085;
        const full = (w - pad * 2) * b;
        const k = clamp01(lit * 4 - i);
        return (
          <g key={i}>
            <rect x={x + pad} y={yy} width={full} height={h * 0.035} rx={3} fill="#b9b2a5" />
            {k > 0 && <rect x={x + pad} y={yy} width={full * k} height={h * 0.035} rx={3} fill={TEAL} />}
          </g>
        );
      })}
      {pin && (
        <g transform={`translate(${x + w - pad - h * 0.07}, ${y + h - pad - h * 0.07})`}>
          <path d={`M0 ${-h * 0.06} a${h * 0.04} ${h * 0.04} 0 1 1 0.1 0 L0 ${h * 0.03} Z`} fill={AMBER} />
        </g>
      )}
      {clock && (
        <g transform={`translate(${x + w - pad - h * 0.2}, ${y + h - pad - h * 0.07})`}>
          <circle r={h * 0.045} fill="none" stroke={INK} strokeWidth={2.5} />
          <line x1={0} y1={0} x2={0} y2={-h * 0.03} stroke={INK} strokeWidth={2.5} />
          <line x1={0} y1={0} x2={h * 0.022} y2={0} stroke={INK} strokeWidth={2.5} />
        </g>
      )}
    </g>
  );
};

// The AI protagonist: a teal reading frame (corner brackets with a sweeping read line).
export const Reticle: React.FC<{x: number; y: number; w: number; h: number; f: number; lock: number; read?: number; label?: boolean; labelK?: number; labelLeft?: boolean}> = ({x, y, w, h, f, lock, read = -1, label = true, labelK = 1, labelLeft = false}) => {
  const gap = lerp(40, 0, lock);
  const L = Math.min(w, h) * 0.22;
  const sw = 7;
  const c = (cx: number, cy: number, sx: number, sy: number, k: number) => (
    <path key={k} d={`M${cx + sx * gap} ${cy + sy * (gap + L)} L${cx + sx * gap} ${cy + sy * gap} L${cx + sx * (gap + L)} ${cy + sy * gap}`} fill="none" stroke={TEAL} strokeWidth={sw} strokeLinecap="round" strokeLinejoin="round" />
  );
  const pulse = 0.5 + 0.5 * Math.sin(f / 4);
  return (
    <g>
      {c(x - 10, y - 10, -1, -1, 1)}
      {c(x + w + 10, y - 10, 1, -1, 2)}
      {c(x - 10, y + h + 10, -1, 1, 3)}
      {c(x + w + 10, y + h + 10, 1, 1, 4)}
      {read >= 0 && read <= 1 && (
        <g>
          <rect x={x} y={y + h * read - 3} width={w} height={6} fill={TEAL} opacity={0.9} />
          <rect x={x} y={y + h * read - 40} width={w} height={40} fill={TEAL} opacity={0.12} />
        </g>
      )}
      {label && labelK > 0 && (() => {
        const lx = Math.min(Math.max(labelLeft ? x - 10 : x + w + 10 - 104, 120), 900 - 104);
        const ly = y - 92;
        return (
          <g opacity={(0.7 + 0.3 * pulse) * labelK}>
            <rect x={lx} y={ly} width={104} height={68} rx={10} fill={TEAL} />
            <text x={lx + 52} y={ly + 51} fontFamily={MONO} fontSize={52} fontWeight={700} fill={INK} textAnchor="middle">AI</text>
          </g>
        );
      })()}
    </g>
  );
};

// A label chip: type at least 50 px, always inside x 120 to 900, wraps to two lines when wider.
export const chipLines = (text: string, size: number) => {
  if (text.includes('|')) return text.split('|');
  const cw = size * 0.62;
  if (text.length * cw + 40 <= 780) return [text];
  const words = text.split(' ');
  let best = [text], bestW = 1e9;
  for (let i = 1; i < words.length; i++) {
    const a = words.slice(0, i).join(' '), b = words.slice(i).join(' ');
    const m = Math.max(a.length, b.length);
    if (m < bestW) { bestW = m; best = [a, b]; }
  }
  return best;
};
export const Chip: React.FC<{x: number; y: number; text: string; k: number; color?: string; fg?: string; size?: number; anchor?: 'start' | 'middle'}> = ({x, y, text, k, color = PAPER, fg = INK, size = 50, anchor = 'start'}) => {
  if (k <= 0) return null;
  const sz = Math.max(50, size);
  const lines = chipLines(text, sz);
  const w = Math.min(780, Math.max(...lines.map((l) => l.length)) * sz * 0.62 + 40);
  const lh = sz * 1.12;
  const h = lines.length * lh + 22;
  let x0 = anchor === 'middle' ? x - w / 2 : x;
  x0 = Math.min(Math.max(x0, 120), 900 - w);
  return (
    <g opacity={k} transform={`translate(0, ${(1 - k) * 18})`}>
      <rect x={x0} y={y} width={w} height={h} rx={10} fill={color} />
      {lines.map((l, i) => (
        <text key={i} x={x0 + w / 2} y={y + 11 + lh * i + lh * 0.5 + sz * 0.36} fontFamily={MONO} fontSize={sz} fontWeight={700} fill={fg} textAnchor="middle">{l}</text>
      ))}
    </g>
  );
};

// Camera: zoom about a point, plus a small drift; returns an svg transform string.
export const camT = (zoom: number, cx = 540, cy = 700, dx = 0, dy = 0) =>
  `translate(${cx + dx}, ${cy + dy}) scale(${zoom}) translate(${-cx}, ${-cy})`;

export const TAG_Y = 246;
// Captions drawn here (kit captions off) in the kit's style and rect, so the last card clears before
// the music credit lands on the same rect (credit from the voice's end less 0.15 s; judge T1, round 2).
export const Captions: React.FC<{film: FilmData; f: number}> = ({film, f}) => {
  const lines = film.timing.lines;
  if (!lines.length) return null;
  const cards = captionCards(lines, 20);
  const creditFrom = lines[lines.length - 1].end_s - 0.15;
  const t = f / FPS;
  const c = cards.filter((x, i) => {
    const end = Math.min(x.t + x.d + 0.15, i === cards.length - 1 ? creditFrom - 0.05 : 1e9);
    return t >= x.t + 0.03 && t < end;
  }).pop();
  if (!c) return null;
  const fs = 64;
  const w = Math.min(900, c.text.length * fs * 0.6 + 64);
  const k = EASE.decel(clamp01((t - c.t - 0.03) / 0.12));
  return (
    <g opacity={k} transform={`translate(0,${(1 - k) * 8})`}>
      <rect x={510 - w / 2} y={1130} width={w} height={104} rx={18} fill="#0A1418" stroke="#F4EEE0" strokeWidth={3} />
      <text x={510} y={1204} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={fs} fill="#F4EEE0">{c.text}</text>
    </g>
  );
};
export const Frame: React.FC<{children: React.ReactNode; tag?: boolean; film?: FilmData; f?: number}> = ({children, tag = true, film, f}) => (
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>
    {children}
    {tag && (
      <g>
        <rect x={900 - 420} y={TAG_Y} width={420} height={66} rx={8} fill="rgba(6,13,18,0.72)" stroke={AMBER} strokeWidth={3} />
        <text x={900 - 210} y={TAG_Y + 50} fontFamily={MONO} fontSize={50} fontWeight={700} fill={AMBER} textAnchor="middle">ILLUSTRATION</text>
      </g>
    )}
    {film && f !== undefined && <Captions film={film} f={f} />}
  </svg>
);

// The wall of reports used at frame 0 and at the payoff (same layout, so the film loops).
export const WALL = (() => {
  const out: {x: number; y: number; p: number}[] = [];
  const xs = [130, 410, 690];
  const ys = [486, 690, 894];
  let p = 0;
  for (const y of ys) for (const x of xs) out.push({x, y, p: p++ % 9});
  return out;
})();
export const CW = 260;
export const CH = 190;
export const DROP = 4; // the card that drops at frame 0 and lifts at the end

const V1Parts: React.FC = () => null;
export default V1Parts;
