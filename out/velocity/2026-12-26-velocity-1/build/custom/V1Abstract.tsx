import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Chip, Frame, at, ramp, lerp, camT, AMBER, PAPER, INK, SERIF} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-a: a close-up on the paper's abstract. A highlighter sweeps the one example it gives.
const V1Abstract: React.FC<Props> = ({film, shot, frame: f}) => {
  const ex = at(film, 'l3', 'example');
  const hl = ramp(f, ex - sec(0.3), 0.45, EASE.inOut);
  const lab = ramp(f, at(film, 'l3', "paper's") - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const dx = lerp(14, -14, EASE.inOut(t));
  const bars = [0.92, 0.88, 0.7, -1, -2, 0.9, 0.84, 0.6];
  return (
    <Frame>
      <Board f={f} tint="#1a2a2c" />
      <g transform={`${camT(lerp(1.0, 1.04, t), 540, 700, dx, 0)} rotate(-2 540 700)`}>
        <rect x={110} y={330} width={860} height={760} rx={10} fill="#000" opacity={0.35} transform="translate(10 14)" />
        <rect x={110} y={330} width={860} height={760} rx={10} fill={PAPER} />
        <text x={170} y={420} fontFamily={SERIF} fontSize={54} fontWeight={700} fill={INK}>Abstract</text>
        {bars.map((b, i) => {
          const y = 480 + i * 70;
          if (b < -1) return null;
          if (b < 0) {
            return (
              <g key={i}>
                <rect x={160} y={y - 8} width={lerp(0, 700, clamp01(hl * 2))} height={64} rx={6} fill={AMBER} opacity={0.75} />
                <rect x={160} y={y + 58} width={lerp(0, 470, clamp01(hl * 2 - 1))} height={64} rx={6} fill={AMBER} opacity={0.75} />
                <text x={176} y={y + 40} fontFamily={SERIF} fontSize={50} fontStyle="italic" fill={INK}>(e.g., a dead whale washed</text>
                <text x={176} y={y + 106} fontFamily={SERIF} fontSize={50} fontStyle="italic" fill={INK}>ashore in Alaska)</text>
              </g>
            );
          }
          return <rect key={i} x={170} y={y + 14} width={740 * b} height={18} rx={4} fill="#b9b2a5" />;
        })}
      </g>
      <Chip x={540} y={1040} text="FROM THE ABSTRACT" k={lab} anchor="middle" />
    </Frame>
  );
};
export default V1Abstract;
