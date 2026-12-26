import React from 'react';
import {W, H, clamp01, lerp, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BG, GOLD, PALE, DIM, MONOF, at, prog, fadeIn} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const CX = 540, CY = 690, R = 280;

const V144Sources: React.FC<Props> = ({film, shot, frame}) => {
  const s = prog(frame, at(film, 'l3', 'shifts'), 0.6, 0.05);
  const arcOn = fadeIn(frame, at(film, 'l3', 'where'));
  const lab = fadeIn(frame, at(film, 'l3', 'from'));
  const th1 = -150, th2 = -30;
  const th = lerp(th1, th2, s);
  const rad = (d: number) => (d * Math.PI) / 180;
  // incoming wavefronts travel from the ring edge toward the middle along the current bearing
  const fronts = [0, 1, 2].map((i) => {
    const u = ((frame / sec(1.2)) + i / 3) % 1;
    const rr = lerp(R + 60, 90, u);
    const px = CX + rr * Math.cos(rad(th)), py = CY + rr * Math.sin(rad(th));
    const span = 26;
    const p1 = [CX + rr * Math.cos(rad(th - span)), CY + rr * Math.sin(rad(th - span))];
    const p2 = [CX + rr * Math.cos(rad(th + span)), CY + rr * Math.sin(rad(th + span))];
    return {d: `M${p1[0]},${p1[1]} A${rr},${rr} 0 0 1 ${p2[0]},${p2[1]}`, o: Math.sin(u * Math.PI), key: i, px, py};
  });
  const ghost = [CX + (R + 40) * Math.cos(rad(th1)), CY + (R + 40) * Math.sin(rad(th1))];
  const arcR = R + 40;
  const a1 = [CX + arcR * Math.cos(rad(th1)), CY + arcR * Math.sin(rad(th1))];
  const a2 = [CX + arcR * Math.cos(rad(th2)), CY + arcR * Math.sin(rad(th2))];
  const k = lerp(1.0, 0.95, clamp01((frame - shot.from) / shot.dur));
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <g transform={`translate(${CX - CX * k} ${CY - CY * k}) scale(${k})`}>
        <circle cx={CX} cy={CY} r={R} fill="none" stroke={DIM} strokeWidth={4} />
        <circle cx={CX} cy={CY} r={R * 0.55} fill="none" stroke={DIM} strokeWidth={2} strokeDasharray="8 10" />
        <text x={CX} y={CY - R - 70} textAnchor="middle" fill={PALE} fontFamily={MONOF} fontSize={48}>N</text>
        <circle cx={ghost[0]} cy={ghost[1]} r={12} fill={PALE} opacity={0.5 * s} />
        <path d={`M${a1[0]},${a1[1]} A${arcR},${arcR} 0 0 1 ${a2[0]},${a2[1]}`} stroke={PALE} strokeWidth={4} fill="none" strokeDasharray="6 10" opacity={arcOn} />
        {fronts.map((fr) => (
          <path key={fr.key} d={fr.d} stroke={GOLD} strokeWidth={8} fill="none" strokeLinecap="round" opacity={fr.o} />
        ))}
        <text x={CX} y={CY + 16} textAnchor="middle" fill={PALE} fontFamily={MONOF} fontSize={48}>NEAR FAIRBANKS</text>
        <text x={CX} y={CY + R + 95} textAnchor="middle" opacity={lab} fill={GOLD} fontFamily={MONOF} fontSize={54}>NOISE SOURCE BEARING</text>
      </g>
    </svg>
  );
};
export default V144Sources;
