import React from 'react';
import {EASE, clamp01} from '../core';
import {MONO} from '../props/props';
import {ABYSS, GOLD, LABEL, SNOW} from './V141Util';

// No.141 shared marks: the inked label, the ILLUSTRATION tag, the gold point and ring.
// Every label keeps its plate inside x 120 to 900 and y 240 to 1248, at 48 px or more.
export const X_MIN = 120;
export const X_MAX = 900;
export const textW = (text: string, size: number) => text.length * size * 0.64;
export const plateW = (text: string, size: number) => textW(text, size) + size * 0.7;

// A label that inks on left to right and is FULLY set by frame `by` (a spoken word's frame or the
// cut). `dur` frames of type-on end at `by`; a label set at a cut passes by = cut frame and dur 0.
export const Ink: React.FC<{
  text: string; x: number; y: number; f: number; by: number; size?: number; color?: string;
  anchor?: 'start' | 'middle' | 'end'; plate?: boolean; dur?: number; weight?: number; accent?: string; opacity?: number;
}> = ({text, x, y, f, by, size = 56, color = SNOW, anchor = 'start', plate = true, dur = 8, weight = 700, accent, opacity = 1}) => {
  const s = Math.max(48, size);
  const k = dur <= 0 ? (f >= by ? 1 : 0) : EASE.decel(clamp01((f - (by - dur)) / dur));
  if (k <= 0) return null;
  const w = plateW(text, s);
  let left = anchor === 'start' ? x - s * 0.35 : anchor === 'middle' ? x - w / 2 : x - w + s * 0.35;
  left = Math.max(X_MIN, Math.min(X_MAX - w, left));
  const tx = left + s * 0.35;
  const top = Math.max(240, y - s * 0.98);
  const ty = top + s * 0.98;
  const id = `ink-${text.replace(/[^A-Za-z0-9]/g, '')}-${Math.round(x)}-${Math.round(y)}`;
  return (
    <g opacity={opacity}>
      <defs>
        <clipPath id={id}>
          <rect x={left - 2} y={top - 4} width={(w + 4) * k} height={s * 1.44} />
        </clipPath>
      </defs>
      <g clipPath={`url(#${id})`}>
        {plate && <rect x={left} y={top} width={w} height={s * 1.36} rx={s * 0.16} fill={ABYSS} opacity={0.74} />}
        {accent && <rect x={left} y={top + s * 1.28} width={w} height={Math.max(3, s * 0.08)} fill={accent} />}
        <text x={tx} y={ty} textAnchor="start" fontFamily={MONO} fontWeight={weight} fontSize={s}
          fill={color} letterSpacing={s * 0.04}>{text}</text>
      </g>
    </g>
  );
};

// the ILLUSTRATION tag: top at y 262, 48 px, inside x 120 to 900
export const Tag: React.FC<{text: string; opacity?: number}> = ({text, opacity = 1}) => {
  const s = 48;
  const w = plateW(text, s);
  return (
    <g opacity={opacity}>
      <rect x={X_MIN} y={262} width={w} height={66} rx={8} fill={ABYSS} opacity={0.72} />
      <text x={X_MIN + s * 0.35} y={311} fontFamily={MONO} fontWeight={700} fontSize={s} fill={LABEL} letterSpacing={s * 0.04}>{text}</text>
    </g>
  );
};

// gold point inside a gold ring (the cell seen from far off, the deck's motif)
export const GoldPoint: React.FC<{x: number; y: number; r?: number; glow?: number; ring?: number}> = ({x, y, r = 22, glow = 0.5, ring = 1}) => (
  <g>
    <circle cx={x} cy={y} r={r * 1.6} fill={GOLD} opacity={0.12 * glow} />
    <circle cx={x} cy={y} r={r} fill="none" stroke={GOLD} strokeWidth={4} opacity={ring} />
    <circle cx={x} cy={y} r={5} fill={GOLD} />
  </g>
);


// A key-figure block (T5): lines stacked on ONE plate, each line at its own size (key figures 92 px or
// more), the plate kept inside x 120 to 900. `top` is the plate's top. Inks on left to right by `by`.
export type BLine = {text: string; size: number; color?: string};
export const blockH = (lines: BLine[]) => lines.reduce((a, l) => a + l.size * 1.02, 0) + lines[0].size * 0.24;
export const Block: React.FC<{
  lines: BLine[]; x: number; top: number; f: number; by: number; dur?: number; anchor?: 'start' | 'end' | 'middle'; opacity?: number;
}> = ({lines, x, top, f, by, dur = 8, anchor = 'start', opacity = 1}) => {
  const k = dur <= 0 ? (f >= by ? 1 : 0) : EASE.decel(clamp01((f - (by - dur)) / dur));
  if (k <= 0) return null;
  const pad = lines[0].size * 0.32;
  const w = Math.max(...lines.map((l) => textW(l.text, l.size))) + pad * 2;
  let left = anchor === 'start' ? x - pad : anchor === 'end' ? x - w + pad : x - w / 2;
  left = Math.max(X_MIN, Math.min(X_MAX - w, left));
  const h = blockH(lines);
  let cur = top + lines[0].size * 0.12;
  const id = `blk-${lines.map((l) => l.text).join('').replace(/[^A-Za-z0-9]/g, '')}-${Math.round(x)}-${Math.round(top)}`;
  return (
    <g opacity={opacity}>
      <defs><clipPath id={id}><rect x={left - 2} y={top - 4} width={(w + 4) * k} height={h + 8} /></clipPath></defs>
      <g clipPath={`url(#${id})`}>
        <rect x={left} y={top} width={w} height={h} rx={12} fill={ABYSS} opacity={0.78} />
        {lines.map((l, i) => {
          const base = cur + l.size * 0.84;
          cur += l.size * 1.02;
          return (
            <text key={i} x={anchor === 'end' ? left + w - pad : left + pad} y={base} textAnchor={anchor === 'end' ? 'end' : 'start'}
              fontFamily={MONO} fontWeight={700} fontSize={l.size} fill={l.color || SNOW} letterSpacing={l.size * 0.04}>{l.text}</text>
          );
        })}
      </g>
    </g>
  );
};

const V141Common: React.FC = () => null;
export default V141Common;
