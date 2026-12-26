import React from 'react';
import {W, H, FPS, clamp01, lerp, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GOLD, PALE, HALO, MONOF, RT, fr, ez} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
// One record, drawn once: fifteen month cells of nonstop seismic noise, the pen filling the last on "fifteen".
const X0 = 120, CW = 52, Y0 = 540, Y1 = 860;

const trace = (x0: number, x1: number, y: number, frame: number) => {
  let d = '';
  for (let x = x0; x <= x1; x += 3) {
    const u = x * 0.11 + frame * 0.9;
    const v = Math.sin(u) * 0.45 + Math.sin(u * 2.7 + 1.3) * 0.3 + Math.sin(u * 6.1 + 0.4) * 0.25;
    const env = 0.55 + 0.45 * Math.sin(x * 0.013 + 1.1);
    d += `${x === x0 ? 'M' : 'L'}${x},${(y + v * 70 * env).toFixed(1)} `;
  }
  return d;
};

const V144Months: React.FC<Props> = ({shot, frame}) => {
  // the pen: already past month 6 on the cut, reaches the end of month 15 on "fifteen"
  const pen = lerp(X0 + 4 * CW, X0 + 15 * CW, ez(frame, RT['l2:fifteen'] - 0.85, 0.97));
  const brk = settle(clamp01((frame - fr(RT['l2:months']) + 2) / fr(0.35)));
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect width={W} height={H} fill="#0F1A16" />
      <rect x={90} y={470} width={900} height={460} rx={12} fill="#18261F" stroke="#2C3D35" strokeWidth={3} />
      <text x={140} y={410} fill={PALE} fontFamily={MONOF} fontSize={56} fontWeight={700}>RECORDED NONSTOP</text>
      {Array.from({length: 15}, (_, i) => {
        const x = X0 + i * CW;
        const full = clamp01((pen - x) / CW);
        const last = i === 14;
        return (
          <g key={i}>
            <rect x={x + 2} y={Y0} width={CW - 4} height={Y1 - Y0} rx={4} fill={last && full >= 1 ? GOLD : '#2E4A3E'} opacity={last && full >= 1 ? 0.45 : 0.35 + 0.55 * full} />
            <rect x={x + 2} y={Y0} width={CW - 4} height={Y1 - Y0} rx={4} fill="none" stroke="#56705F" strokeWidth={2} />
          </g>
        );
      })}
      <clipPath id="v144pen"><rect x={X0} y={Y0 - 10} width={Math.max(0, pen - X0)} height={Y1 - Y0 + 20} /></clipPath>
      <path d={trace(X0, X0 + 15 * CW, (Y0 + Y1) / 2, frame)} stroke={GOLD} strokeWidth={4} fill="none" clipPath="url(#v144pen)" />
      <line x1={pen} y1={Y0 - 16} x2={pen} y2={Y1 + 16} stroke={PALE} strokeWidth={5} />
      <circle cx={pen} cy={(Y0 + Y1) / 2} r={10} fill={PALE} />
      <text x={X0} y={910} fill={PALE} fontFamily={MONOF} fontSize={48}>MONTH 1</text>
      <text x={X0 + 15 * CW} y={910} textAnchor="end" fill={GOLD} fontFamily={MONOF} fontSize={48} fontWeight={700}>MONTH 15</text>
      <g opacity={Math.min(1, brk)} transform={`translate(0 ${lerp(30, 0, Math.min(1, brk))})`}>
        <path d={`M${X0},985 L${X0},1005 L${X0 + 15 * CW},1005 L${X0 + 15 * CW},985`} stroke={GOLD} strokeWidth={6} fill="none" />
        <text x={540} y={1075} textAnchor="middle" fill={GOLD} fontFamily={MONOF} fontSize={64} fontWeight={700}
          stroke={HALO} strokeWidth={8} paintOrder="stroke">ABOUT 15 MONTHS</text>
      </g>
    </svg>
  );
};
export default V144Months;
