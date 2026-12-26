import React from 'react';
import {W, H, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BG, GOLD, PALE, DIM, MONOF, SERIFF, at, prog, fadeIn, noisePath} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const X0 = 150, X1 = 930, YB = 900, YP = 560;
const ss = (a: number, b: number, t: number) => { const u = clamp01((t - a) / (b - a)); return u * u * (3 - 2 * u); };
// rise between t .22 and .46, plateau, fall between .62 and .86; rise and fall are scaled by their own progress
const curveY = (t: number, r: number, f: number) => YB - (YB - YP) * (ss(0.22, 0.46, t) * r - ss(0.62, 0.86, t) * f * r);

const V144Trace: React.FC<Props> = ({film, shot, frame}) => {
  const close = shot.shot_id === 's1b';
  const r = prog(frame, at(film, 'l1', 'rose'), 1.0, 0.0);
  const f = close ? 0 : prog(frame, at(film, 'l1', 'fell'), 0.9, 0.0);
  const reveal = close ? lerp(0.22, 0.56, r) : lerp(0.56, 0.92, clamp01(f * 1.05) );
  const tEnd = close ? Math.max(0.3, reveal) : Math.max(0.6, reveal);
  let d = '';
  for (let i = 0; i <= 200; i++) {
    const t = (i / 200) * tEnd;
    d += `${i ? 'L' : 'M'}${lerp(X0, X1, t).toFixed(1)},${curveY(t, close ? r : 1, f).toFixed(1)} `;
  }
  const tipT = tEnd, tipX = lerp(X0, X1, tipT), tipY = curveY(tipT, close ? r : 1, f);
  const num = fadeIn(frame, at(film, 'l1', 'radians'));
  const thaw = fadeIn(frame, at(film, 'l1', 'thaw'));
  const refr = close ? 0 : fadeIn(frame, at(film, 'l1', 'refreeze'));
  // lens: s1b sits close on the rise, s1c pulls out to the whole cycle
  const k = close ? lerp(1.18, 1.26, clamp01((frame - shot.from) / shot.dur)) : lerp(1.0, 0.96, clamp01((frame - shot.from) / shot.dur));
  const cx = close ? 420 : 540, cy = 720;
  const bx = lerp(X0, X1, 0.5);
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <g transform={`translate(${540 - cx * k} ${cy - cy * k}) scale(${k})`}>
        <path d={noisePath(X0, X1, 1090, 10, frame, 1)} stroke={DIM} strokeWidth={3} fill="none" />
        <line x1={X0} y1={YB} x2={X1} y2={YB} stroke={DIM} strokeWidth={3} strokeDasharray="10 10" />
        <path d={d} stroke={GOLD} strokeWidth={9} fill="none" strokeLinecap="round" strokeLinejoin="round" />
        <circle cx={tipX} cy={tipY} r={14} fill={GOLD} />
        <g opacity={num}>
          <line x1={bx} y1={YP} x2={bx} y2={YB} stroke={PALE} strokeWidth={4} />
          <line x1={bx - 22} y1={YP} x2={bx + 22} y2={YP} stroke={PALE} strokeWidth={4} />
          <line x1={bx - 22} y1={YB} x2={bx + 22} y2={YB} stroke={PALE} strokeWidth={4} />
          <text x={bx - 20} y={YP - 50} textAnchor="end" fill={GOLD} fontFamily={SERIFF} fontSize={92} fontWeight={700}>0.12</text>
          <text x={bx + 0} y={YP - 50} fill={GOLD} fontFamily={MONOF} fontSize={50}>RADIANS</text>
        </g>
        <text x={lerp(X0, X1, 0.24)} y={YB + 80} opacity={thaw} fill={PALE} fontFamily={MONOF} fontSize={50}>SPRING THAW</text>
        <text x={lerp(X0, X1, 0.5)} y={YB + 150} opacity={refr} fill={PALE} fontFamily={MONOF} fontSize={50}>AUTUMN REFREEZE</text>
      </g>
      <text x={150} y={340} fill={PALE} fontFamily={MONOF} fontSize={48} opacity={0.85}>SEISMIC PHASE, NEAR FAIRBANKS</text>
    </svg>
  );
};
export default V144Trace;
