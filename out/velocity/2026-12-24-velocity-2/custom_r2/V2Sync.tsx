// s2a: the base grid's scope. The planned reactor's wave drifts out of phase with the coal plant's and
// locks onto it on "step"; the IN STEP lamp lights on the same beat (one signal: the lock).
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, prog, push, tag, bgOf, sweep} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const wave = (x0: number, y0: number, w: number, amp: number, phase: number, t: number, cycles = 3) => {
  const pts: string[] = [];
  for (let i = 0; i <= 120; i++) {
    const u = i / 120;
    const y = y0 + Math.sin(u * Math.PI * 2 * cycles + phase - t) * amp;
    pts.push(`${(x0 + u * w).toFixed(1)},${y.toFixed(1)}`);
  }
  return pts.join(' ');
};

const V2Sync: React.FC<Props> = ({film, shot, frame}) => {
  const fStep = at(film, 'l2', 'step');
  const lock = prog(frame, fStep, 0.4, -0.3);
  const lamp = clamp01((frame - fStep) / 4);
  const t = frame * 0.16;
  const phase = (1 - lock) * 2.4 + Math.sin(frame * 0.06) * 0.3 * (1 - lock);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 510, oy = 700;
  return (
    <div style={bgOf('#0f3a30', '#05140f')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          <rect x={130} y={380} width={760} height={470} rx={14} fill="#050a10" stroke="#2b4461" strokeWidth={4} />
          {[0, 1, 2, 3, 4, 5, 6].map((i) => (
            <line key={`v${i}`} x1={130 + i * 126.7} y1={380} x2={130 + i * 126.7} y2={850} stroke={C.grid} strokeWidth={2} />
          ))}
          {[1, 2, 3].map((i) => (
            <line key={`h${i}`} x1={130} y1={380 + i * 117.5} x2={890} y2={380 + i * 117.5} stroke={C.grid} strokeWidth={2} />
          ))}
          <polyline points={wave(145, 615, 730, 140, 0, t)} fill="none" stroke={C.coal} strokeWidth={10} strokeLinecap="round" />
          <polyline points={wave(145, 615, 730, 140, phase, t)} fill="none" stroke={C.reactor} strokeWidth={8}
            strokeDasharray="24 14" strokeLinecap="round" />
        </g>
        {sweep(frame)}
        {tag()}
        <rect x={130} y={905} width={44} height={16} fill={C.coal} />
        <text x={190} y={935} fill={C.coal} fontFamily={MONO} fontSize={64}>COAL PLANT</text>
        <rect x={130} y={995} width={44} height={16} fill={C.reactor} />
        <text x={190} y={1025} fill={C.reactor} fontFamily={MONO} fontSize={64}>REACTOR</text>
        <circle cx={800} cy={975} r={52} fill={lamp > 0.5 ? C.battery : '#1c2a1e'} stroke={C.battery} strokeWidth={5} />
        <circle cx={800} cy={975} r={52 + 60 * clamp01((frame - fStep) / 14)} fill="none" stroke={C.battery}
          strokeWidth={5} opacity={frame >= fStep ? 1 - clamp01((frame - fStep) / 14) : 0} />
        <text x={900} y={1100} textAnchor="end" fill={lamp > 0.5 ? C.battery : C.dim} fontFamily={MONO} fontSize={64}>IN STEP</text>
      </svg>
    </div>
  );
};
export default V2Sync;
