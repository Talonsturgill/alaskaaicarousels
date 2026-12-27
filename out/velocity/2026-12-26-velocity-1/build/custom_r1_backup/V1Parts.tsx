import React from 'react';
import {EASE, W, H, clamp01, resolveAt, sec} from '../core';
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
export const Board: React.FC<{f: number; tint?: string}> = ({f, tint = '#12242f'}) => {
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
    </g>
  );
};

// Photo tile palettes: each report's photo is a different Alaska scene type, never an animal.
export const PALETTES = [
  ['#9cc3d5', '#4f7f96', '#c9b58f'], // coast: sky, sea, beach
  ['#b8c9d6', '#6f8f6a', '#4d6b4a'], // tundra
  ['#d7e3ea', '#a9c4d3', '#eef3f6'], // sea ice
  ['#a7bfd0', '#5c7d6b', '#7a6a55'], // river bank
  ['#c4b7cf', '#3f6a78', '#8fa69a'], // dusk shore
  ['#bcd0dc', '#2f5d73', '#d9cfb8'], // open water
];

// A tiny landscape photo with moving water lines.
export const Photo: React.FC<{x: number; y: number; w: number; h: number; p: number; f: number}> = ({x, y, w, h, p, f}) => {
  const pal = PALETTES[p % PALETTES.length];
  const hz = y + h * 0.42;
  const waves = [];
  for (let i = 0; i < 4; i++) {
    const yy = hz + h * 0.08 + i * h * 0.09;
    const off = ((f * (1.2 + i * 0.3) + i * 23) % 40) - 20;
    waves.push(<line key={i} x1={x + w * 0.1 + off} y1={yy} x2={x + w * 0.45 + off} y2={yy} stroke="#ffffff" strokeOpacity={0.45} strokeWidth={Math.max(1.5, h * 0.018)} strokeLinecap="round" />);
  }
  return (
    <g>
      <clipPath id={`ph${x | 0}_${y | 0}`}><rect x={x} y={y} width={w} height={h} rx={6} /></clipPath>
      <g clipPath={`url(#ph${x | 0}_${y | 0})`}>
        <rect x={x} y={y} width={w} height={h} fill={pal[0]} />
        <path d={`M${x} ${hz} L${x + w * 0.3} ${hz - h * 0.12} L${x + w * 0.55} ${hz - h * 0.04} L${x + w * 0.8} ${hz - h * 0.16} L${x + w} ${hz - h * 0.05} L${x + w} ${hz} Z`} fill={pal[1]} opacity={0.55} />
        <rect x={x} y={hz} width={w} height={h * 0.38} fill={pal[1]} />
        <path d={`M${x} ${y + h * 0.82} Q${x + w * 0.5} ${y + h * 0.74} ${x + w} ${y + h * 0.84} L${x + w} ${y + h} L${x} ${y + h} Z`} fill={pal[2]} />
        {waves}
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
export const Reticle: React.FC<{x: number; y: number; w: number; h: number; f: number; lock: number; read?: number; label?: boolean}> = ({x, y, w, h, f, lock, read = -1, label = true}) => {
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
      {label && (
        <g opacity={0.6 + 0.4 * pulse}>
          <rect x={x + w + 10 - 70} y={y - 62} width={70} height={40} rx={8} fill={TEAL} />
          <text x={x + w + 10 - 35} y={y - 33} fontFamily={MONO} fontSize={26} fontWeight={700} fill={INK} textAnchor="middle">AI</text>
        </g>
      )}
    </g>
  );
};

// A label chip at least 48 px tall.
export const Chip: React.FC<{x: number; y: number; text: string; k: number; color?: string; fg?: string; size?: number; anchor?: 'start' | 'middle'}> = ({x, y, text, k, color = PAPER, fg = INK, size = 34, anchor = 'start'}) => {
  if (k <= 0) return null;
  const w = text.length * size * 0.62 + 36;
  const h = Math.max(52, size + 22);
  const x0 = anchor === 'middle' ? x - w / 2 : x;
  return (
    <g opacity={k} transform={`translate(0, ${(1 - k) * 18})`}>
      <rect x={x0} y={y} width={w} height={h} rx={10} fill={color} />
      <text x={x0 + w / 2} y={y + h / 2 + size * 0.36} fontFamily={MONO} fontSize={size} fontWeight={700} fill={fg} textAnchor="middle" letterSpacing={1}>{text}</text>
    </g>
  );
};

// Camera: zoom about a point, plus a small drift; returns an svg transform string.
export const camT = (zoom: number, cx = 540, cy = 700, dx = 0, dy = 0) =>
  `translate(${cx + dx}, ${cy + dy}) scale(${zoom}) translate(${-cx}, ${-cy})`;

export const Frame: React.FC<{children: React.ReactNode}> = ({children}) => (
  <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{position: 'absolute', left: 0, top: 0}}>{children}</svg>
);

// The wall of reports used at frame 0 and at the payoff (same layout, so the film loops).
export const WALL = (() => {
  const out: {x: number; y: number; p: number}[] = [];
  const xs = [110, 400, 690];
  const ys = [330, 575, 820];
  let p = 0;
  for (const y of ys) for (const x of xs) out.push({x, y, p: p++ % 6});
  return out;
})();
export const CW = 280;
export const CH = 215;
export const DROP = 4; // the card that drops at frame 0 and lifts at the end

const V1Parts: React.FC = () => null;
export default V1Parts;
