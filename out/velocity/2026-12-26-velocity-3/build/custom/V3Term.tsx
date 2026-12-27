import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, DIM, SERIF, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-b: two cards, AI and NCUA's "Super Intelligence", pulled together; the equals sign draws on "federal".
const V3Term: React.FC<Props> = ({film, shot, frame: f}) => {
  const hit = at(film, 'l2', 'federal');
  const eq = ramp(f, hit - sec(0.22), 0.22, EASE.inOut);
  const pull = EASE.inOut(clamp01((f - shot.from) / Math.max(1, hit - shot.from)));
  const lab = ramp(f, at(film, 'l2', 'word') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const gapY = lerp(90, 0, pull);
  const pulse = 1 + 0.03 * Math.sin(f / 4) * eq;
  return (
    <Frame>
      <Desk f={f} tint="#1b2a50" />
      <g transform={camT(lerp(1.04, 0.98, EASE.inOut(t)), 540, 700)}>
        <text x={540} y={340} fontFamily={MONO} fontSize={48} fontWeight={700} fill={DIM} textAnchor="middle">FEDERAL TERM</text>
        <g transform={`translate(0 ${-gapY})`}>
          <rect x={290} y={390} width={500} height={220} rx={24} fill={PAPER} />
          <text x={540} y={548} fontFamily={SERIF} fontSize={150} fontWeight={700} fill={INK} textAnchor="middle">AI</text>
        </g>
        <g transform={`translate(540 700) scale(${pulse})`} opacity={eq}>
          <rect x={-70 * eq} y={-34} width={140 * eq} height={20} rx={10} fill={GOLD} />
          <rect x={-70 * eq} y={14} width={140 * eq} height={20} rx={10} fill={GOLD} />
        </g>
        <g transform={`translate(0 ${gapY})`}>
          <rect x={150} y={790} width={780} height={230} rx={24} fill={NAVY} stroke={GOLD} strokeWidth={6} />
          <text x={540} y={880} fontFamily={SERIF} fontSize={72} fontWeight={700} fill={GOLD} textAnchor="middle">"Super</text>
          <text x={540} y={970} fontFamily={SERIF} fontSize={72} fontWeight={700} fill={GOLD} textAnchor="middle">Intelligence"</text>
        </g>
      </g>
      <Chip x={540} y={1050} text="SAME TECHNOLOGY" k={lab} color={PAPER} fg={INK} />
    </Frame>
  );
};
export default V3Term;
