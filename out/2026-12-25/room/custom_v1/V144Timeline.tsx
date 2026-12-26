import React from 'react';
import {W, H, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BG, GOLD, PALE, DIM, MONOF, at, prog, fadeIn, noisePath} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V144Timeline: React.FC<Props> = ({film, shot, frame}) => {
  const x0 = 140, xj = 440, xe = 900, y = 720;
  const c = lerp(0.12, 1, prog(frame, at(film, 'l5', 'continuous'), 0.5, 0.3));
  const flag = clamp01((c - 0.85) / 0.15);
  const xr = lerp(xj, xe, c);
  const k = lerp(1.04, 1.0, clamp01((frame - shot.from) / shot.dur));
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <g transform={`translate(${540 - 540 * k} ${y - y * k}) scale(${k})`}>
        {Array.from({length: 15}).map((_, i) => (
          <rect key={i} x={x0 + i * 20 + 2} y={y - 60} width={16} height={60} fill={PALE} opacity={0.7} />
        ))}
        <text x={x0} y={y - 100} fill={PALE} fontFamily={MONOF} fontSize={48}>15 MONTHS STUDIED</text>
        <line x1={x0} y1={y + 20} x2={xe} y2={y + 20} stroke={DIM} strokeWidth={6} strokeDasharray="12 12" />
        <line x1={xj} y1={y + 20} x2={xr} y2={y + 20} stroke={GOLD} strokeWidth={14} strokeLinecap="round" />
        <path d={noisePath(xj, Math.max(xj + 6, xr), y + 120, 14, frame, 1.1)} stroke={GOLD} strokeWidth={4} fill="none" opacity={0.8} />
        <g transform={`translate(${xe} ${y + 20}) scale(1 ${flag})`}>
          <line x1={0} y1={0} x2={0} y2={-200} stroke={GOLD} strokeWidth={8} />
          <path d="M0,-200 L90,-170 L0,-140 Z" fill={GOLD} />
        </g>
      </g>
    </svg>
  );
};
export default V144Timeline;
