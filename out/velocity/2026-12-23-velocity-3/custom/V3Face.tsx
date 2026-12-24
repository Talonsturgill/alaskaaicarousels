import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {MONO} from '../props/props';
import {IllTag} from './V3Pod';

// 2026-12-23-velocity-3, s4b. The pod's screen: a drawn face outline (no real person), a scan line
// sweeps it and lands on "face", the brackets lock and turn green. Labelled as CLEAR's own phrase.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const CYAN = '#7fd3ff';
const GREEN = '#43d18a';

const V3Face: React.FC<Props> = ({film, shot, frame}) => {
  const tFace = resolveAt({line: 'l4', word: 'face'}, film.timing);
  const start = shot.from;
  const sweep = EASE.inOut(clamp01((frame - start) / Math.max(1, tFace - start)));
  const lock = EASE.decel(clamp01((frame - tFace) / sec(0.25)));
  const scanY = lerp(380, 1000, sweep);
  const jit = (1 - lock) * Math.sin(frame / 2.3) * 10;
  const col = lock > 0.5 ? GREEN : CYAN;
  const pulse = 0.5 + 0.5 * Math.sin(frame / 7);
  const idle = 380 + (((frame - tFace) * 9) % 620 + 620) % 620;
  const B = (x: number, y: number, sx: number, sy: number) => (
    <path d={`M ${x} ${y + sy * 70} L ${x} ${y} L ${x + sx * 70} ${y}`} stroke={col} strokeWidth={10} fill="none" strokeLinecap="round" />
  );
  const inset = lerp(0, 40, lock);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 50% 42%, #1b2a3a 0%, #0f161f 60%, #080b10 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={150} y={330} width={780} height={720} rx={36} fill="#0c1a28" stroke="#2b4157" strokeWidth={6} />
        <g transform={`translate(${jit} 0)`} stroke={CYAN} strokeWidth={5} fill="none" opacity={0.9}>
          <ellipse cx={540} cy={680} rx={170} ry={230} />
          <path d="M 455 630 q 30 -18 60 0" />
          <path d="M 565 630 q 30 -18 60 0" />
          <path d="M 540 650 L 528 735 L 552 740" />
          <path d="M 480 800 q 60 38 120 0" />
          <path d="M 370 660 q -20 30 0 60 M 710 660 q 20 30 0 60" />
        </g>
        {[0, 1, 2, 3, 4, 5].map((i) => (
          <circle key={i} cx={[455, 625, 540, 480, 600, 540][i]} cy={[620, 620, 700, 800, 800, 470][i]} r={8}
            fill={col} opacity={sweep > 0.15 * i ? 0.5 + 0.5 * lock : 0} />
        ))}
        {lock < 1 && <rect x={170} y={scanY - 4} width={740} height={8} fill={CYAN} opacity={0.85 * (1 - lock)} />}
        {lock > 0 && <rect x={170} y={idle} width={740} height={3} fill={GREEN} opacity={0.25} />}
        {B(300 + inset, 400 + inset, 1, 1)}{B(780 - inset, 400 + inset, -1, 1)}
        {B(300 + inset, 960 - inset, 1, -1)}{B(780 - inset, 960 - inset, -1, -1)}
        <text x={540} y={1108} textAnchor="middle" fontFamily={MONO} fontSize={56} fill="#e8eef5">"FACE FIRST"</text>
        <text x={540} y={1010} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={col} opacity={0.6 + 0.4 * (lock > 0 ? pulse : 0.5)}>
          {lock > 0.5 ? 'VERIFIED' : 'SCANNING'}
        </text>
      </svg>
      <IllTag />
    </div>
  );
};
export default V3Face;
