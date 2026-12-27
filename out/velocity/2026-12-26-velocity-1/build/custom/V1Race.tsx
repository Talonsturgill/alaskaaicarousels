import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Chip, Frame, at, ramp, lerp, camT, AMBER, PAPER, INK, DIM, MONO} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5-a: one query, two rankings. On "outperforms" the text-and-images column pulls the matching
// reports to the top; the text-only column leaves them low. Qualitative only: no scores exist here.
const V1Race: React.FC<Props> = ({film, shot, frame: f}) => {
  const op = at(film, 'l5', 'outperforms');
  const k = ramp(f, op - sec(0.35), 0.45, EASE.inOut);
  const lab = ramp(f, at(film, 'l5', 'report') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const zoom = lerp(1.05, 1.0, EASE.inOut(t));
  const slotY = (s: number) => 640 + s * 150;
  // [palette, matches query, slot before, slot after] for each column
  const right: [number, boolean, number, number][] = [[3, false, 0, 2], [0, true, 1, 0], [0, true, 2, 1]];
  const left: [number, boolean, number, number][] = [[3, false, 0, 0], [2, false, 1, 1], [0, true, 2, 2]];
  const col = (cards: typeof right, x0: number, move: boolean) =>
    cards.map(([p, m, a, b], i) => (
      <Card key={x0 + '-' + i} x={x0 + Math.sin(f / 20 + i) * 3} y={move ? lerp(slotY(a), slotY(b), k) : slotY(a) + Math.sin(f / 19 + i) * 4} w={200} h={135} p={p} f={f + i * 5} glow={m ? 0.9 : 0} glowColor={AMBER} />
    ));
  return (
    <Frame>
      <Board f={f} tint="#132430" />
      <g transform={camT(zoom, 540, 700)}>
        <Card x={415} y={300} w={250} h={175} p={0} f={f} glow={0.9} glowColor={AMBER} />
        <text x={290} y={590} fontFamily={MONO} fontSize={34} fontWeight={700} fill={DIM} textAnchor="middle">TEXT ONLY</text>
        <text x={790} y={590} fontFamily={MONO} fontSize={34} fontWeight={700} fill={PAPER} textAnchor="middle">TEXT AND IMAGES</text>
        <line x1={540} y1={560} x2={540} y2={1100} stroke={DIM} strokeWidth={3} opacity={0.5} />
        {col(left, 190, false)}
        {col(right, 690, true)}
      </g>
      <Chip x={540} y={495} text="SAME QUERY, TWO RANKINGS" k={lab} anchor="middle" size={30} />
    </Frame>
  );
};
export default V1Race;
