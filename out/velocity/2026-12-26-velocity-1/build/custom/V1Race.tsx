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
  const close = shot.shot_id === 's5-b';
  const zoom = close ? lerp(1.3, 1.38, EASE.inOut(t)) : lerp(1.04, 1.0, EASE.inOut(t));
  const qland = ramp(f, at(film, 'l5', 'authors') - sec(0.35), 0.35, EASE.decel);
  const slotY = (s: number) => 680 + s * 140;
  // [palette, matches query, slot before, slot after] for each column
  const right: [number, boolean, number, number][] = [[3, false, 0, 2], [9, true, 1, 0], [18, true, 2, 1]];
  const left: [number, boolean, number, number][] = [[3, false, 0, 0], [7, false, 1, 1], [9, true, 2, 2]];
  const col = (cards: typeof right, x0: number, move: boolean) =>
    cards.map(([p, m, a, b], i) => (
      <Card key={x0 + '-' + i} x={x0 + Math.sin(f / 20 + i) * 3} y={move ? lerp(slotY(a), slotY(b), k) : slotY(a) + Math.sin(f / 19 + i) * 4} w={190} h={125} p={p} f={f + i * 5} glow={m ? 0.9 : 0} glowColor={AMBER} />
    ));
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#132430" v={close ? 8 : 7} />
      <g transform={close ? camT(zoom, 750, 800, -210, -90) : camT(zoom, 540, 700)}>
        <g opacity={close ? 0 : qland} transform={`translate(0, ${close ? 0 : lerp(-240, 0, qland)})`}><Card x={150} y={336} w={230} h={156} p={0} f={f} glow={0.9} glowColor={AMBER} /></g>
        {!close && <line x1={540} y1={520} x2={540} y2={1090} stroke={DIM} strokeWidth={3} opacity={0.5} />}
        {!close && col(left, 205, false)}
        {col(right, 655, true)}
      </g>
      {!close && <Chip x={420} y={346} text="SAME QUERY, TWO RANKINGS" k={lab} />}
      {!close && <Chip x={300} y={516} text="TEXT ONLY" k={1} anchor="middle" color="#4b5a63" fg={PAPER} />}
      {!close && <Chip x={750} y={516} text="TEXT AND|IMAGES" k={1} anchor="middle" color={PAPER} />}
      {close && <Chip x={540} y={336} text="TEXT AND IMAGES" k={1} anchor="middle" color={PAPER} />}
    </Frame>
  );
};
export default V1Race;
