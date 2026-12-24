import React from 'react';
import {EASE, clamp01} from '../core';
import {MONO} from '../props/props';
import {ABYSS, GOLD, LABEL, SNOW} from './V141Util';

// No.141 shared marks: the inked label, the ILLUSTRATION tag, the gold point and ring.

// A label that inks on left to right from frame `at` (a spoken word's frame).
export const Ink: React.FC<{
  text: string; x: number; y: number; f: number; at: number; size?: number; color?: string;
  anchor?: 'start' | 'middle' | 'end'; plate?: boolean; dur?: number; weight?: number; accent?: string;
}> = ({text, x, y, f, at, size = 56, color = SNOW, anchor = 'start', plate = true, dur = 9, weight = 700, accent}) => {
  const k = EASE.decel(clamp01((f - at) / dur));
  if (k <= 0) return null;
  const w = text.length * size * 0.62 + size * 0.7;
  const left = anchor === 'start' ? x - size * 0.35 : anchor === 'middle' ? x - w / 2 : x - w + size * 0.35;
  const id = `ink-${text.replace(/[^A-Za-z0-9]/g, '')}-${Math.round(x)}-${Math.round(y)}`;
  return (
    <g>
      <defs>
        <clipPath id={id}>
          <rect x={left - 4} y={y - size * 1.1} width={(w + 8) * k} height={size * 1.6} />
        </clipPath>
      </defs>
      <g clipPath={`url(#${id})`}>
        {plate && <rect x={left} y={y - size * 0.98} width={w} height={size * 1.36} rx={size * 0.16} fill={ABYSS} opacity={0.72} />}
        {accent && <rect x={left} y={y + size * 0.3} width={w} height={Math.max(3, size * 0.08)} fill={accent} />}
        <text x={x} y={y} textAnchor={anchor} fontFamily={MONO} fontWeight={weight} fontSize={size}
          fill={color} letterSpacing={size * 0.04}>{text}</text>
      </g>
    </g>
  );
};

export const Tag: React.FC<{text: string; opacity?: number}> = ({text, opacity = 1}) => (
  <g opacity={opacity}>
    <rect x={70} y={104} width={text.length * 17 + 36} height={46} rx={8} fill={ABYSS} opacity={0.7} />
    <text x={88} y={136} fontFamily={MONO} fontWeight={600} fontSize={27} fill={LABEL} letterSpacing={2}>{text}</text>
  </g>
);

// gold point inside a gold ring (the cell below 3 px, the deck's motif)
export const GoldPoint: React.FC<{x: number; y: number; r?: number; glow?: number; ring?: number}> = ({x, y, r = 22, glow = 0.5, ring = 1}) => (
  <g>
    <circle cx={x} cy={y} r={r * 1.6} fill={GOLD} opacity={0.12 * glow} />
    <circle cx={x} cy={y} r={r} fill="none" stroke={GOLD} strokeWidth={4} opacity={ring} />
    <circle cx={x} cy={y} r={5} fill={GOLD} />
  </g>
);

const V141Common: React.FC = () => null;
export default V141Common;
