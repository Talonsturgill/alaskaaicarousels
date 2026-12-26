import React from 'react';
import {W, H, clamp01, lerp, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BG, GOLD, PALE, DIM, MONOF, SERIFF, at, prog, fadeIn, noisePath} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V144Months: React.FC<Props> = ({film, shot, frame}) => {
  const a = at(film, 'l2', 'about');
  const m = at(film, 'l2', 'months');
  const n = 15, x0 = 140, cw = 800 / n;
  const lab = fadeIn(frame, m);
  const cont = fadeIn(frame, at(film, 'l2', 'seismic'));
  const wave = prog(frame, at(film, 'l2', 'noise'), 0.6, 0.0);
  const k = lerp(1.0, 1.05, clamp01((frame - shot.from) / shot.dur));
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <g transform={`translate(${540 - 540 * k} ${700 - 700 * k}) scale(${k})`}>
        {Array.from({length: n}).map((_, i) => {
          // cells fill in order so the fifteenth lands on "months"
          const hit = lerp(a, m, i / (n - 1));
          const u = clamp01((frame - hit + sec(0.12)) / sec(0.18));
          return (
            <g key={i}>
              <rect x={x0 + i * cw + 4} y={560} width={cw - 8} height={200} fill="none" stroke={DIM} strokeWidth={3} />
              <rect x={x0 + i * cw + 4} y={760 - 200 * u} width={cw - 8} height={200 * u} fill={i === n - 1 ? GOLD : PALE} opacity={i === n - 1 ? 1 : 0.8} />
            </g>
          );
        })}
        <text x={140} y={500} opacity={lab} fill={GOLD} fontFamily={SERIFF} fontSize={110} fontWeight={700}>15 MONTHS</text>
        <text x={140} y={850} opacity={cont} fill={PALE} fontFamily={MONOF} fontSize={48}>CONTINUOUS RECORDING</text>
        <path d={noisePath(140, 940, 960, lerp(6, 46, wave), frame, 1.3)} stroke={GOLD} strokeWidth={4} fill="none" opacity={lerp(0.35, 1, wave)} />
      </g>
    </svg>
  );
};
export default V144Months;
