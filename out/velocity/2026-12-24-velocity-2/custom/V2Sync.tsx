// s2a: the base control panel. The planned reactor's wave is brought into phase with the coal plant's.
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, prog, push} from './V2Common';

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
  const fMod = at(film, shot.line_id, 'modified');
  const fSync = at(film, shot.line_id, 'synchronize');
  const knob = prog(frame, fMod, 0.45, -0.1);
  const lock = prog(frame, fSync, 0.42, -0.3);
  const lamp = prog(frame, fSync, 0.15, 0.05);
  const t = frame * 0.16;
  const phase = (1 - lock) * 2.3 + Math.sin(frame * 0.05) * 0.25 * (1 - lock);
  const s = push(frame, shot.from, shot.dur, 0.06);
  const ox = 540, oy = 700;
  return (
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 50% 40%, ${C.bg1}, ${C.bg0})`}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* panel bezel */}
          <rect x={90} y={330} width={900} height={760} rx={28} fill="#0a121c" stroke="#2b4461" strokeWidth={4} />
          <text x={130} y={392} fill={C.dim} fontFamily={MONO} fontSize={40} letterSpacing={3}>BASE GRID CONTROLS</text>
          {/* scope */}
          <rect x={130} y={420} width={820} height={420} rx={10} fill="#050a10" stroke="#1f3550" strokeWidth={3} />
          {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => (
            <line key={`v${i}`} x1={130 + i * 117} y1={420} x2={130 + i * 117} y2={840} stroke={C.grid} strokeWidth={2} />
          ))}
          {[0, 1, 2, 3].map((i) => (
            <line key={`h${i}`} x1={130} y1={420 + i * 140} x2={950} y2={420 + i * 140} stroke={C.grid} strokeWidth={2} />
          ))}
          <polyline points={wave(140, 630, 800, 120, 0, t)} fill="none" stroke={C.coal} strokeWidth={8} strokeLinecap="round" />
          <polyline points={wave(140, 630, 800, 120, phase, t)} fill="none" stroke={C.reactor} strokeWidth={7}
            strokeDasharray="22 14" strokeLinecap="round" opacity={0.95} />
          {/* legend */}
          <rect x={150} y={866} width={34} height={12} fill={C.coal} />
          <text x={198} y={890} fill={C.coal} fontFamily={MONO} fontSize={46}>COAL CHPP</text>
          <rect x={494} y={866} width={34} height={12} fill={C.reactor} />
          <text x={540} y={890} fill={C.reactor} fontFamily={MONO} fontSize={46}>PLANNED REACTOR</text>
          {/* control knob that gets modified */}
          <g transform={`translate(300 990) rotate(${-70 + knob * 110})`}>
            <circle r={62} fill="#1a2a3c" stroke="#3d5a7a" strokeWidth={5} />
            <rect x={-6} y={-58} width={12} height={36} rx={5} fill={C.ink} />
          </g>
          <text x={390} y={972} fill={C.dim} fontFamily={MONO} fontSize={46}>CONTROLS</text>
          <text x={390} y={1030} fill={knob > 0.5 ? C.scada : C.dim} fontFamily={MONO} fontSize={46}>
            {knob > 0.5 ? 'MODIFIED' : 'CURRENT'}
          </text>
          {/* in-phase lamp */}
          <circle cx={830} cy={990} r={40} fill={lamp > 0.5 ? C.battery : '#203020'}
            stroke={C.battery} strokeWidth={4} opacity={0.5 + 0.5 * lamp} />
          <circle cx={830} cy={990} r={40 + 50 * clamp01(lamp) } fill="none" stroke={C.battery}
            strokeWidth={4} opacity={(1 - clamp01((frame - fSync) / 18)) * (lamp > 0 ? 1 : 0)} />
          <text x={830} y={1078} textAnchor="middle" fill={lamp > 0.5 ? C.battery : C.dim} fontFamily={MONO} fontSize={46}>IN STEP</text>
        </g>
      </svg>
    </div>
  );
};
export default V2Sync;
