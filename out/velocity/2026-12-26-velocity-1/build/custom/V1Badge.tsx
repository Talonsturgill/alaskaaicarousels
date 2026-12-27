import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Chip, Frame, at, ramp, lerp, camT, AMBER, DIM, PAPER, INK} from './V1Parts';
import {Token} from './V1Authors';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-b: the split. Five badges move left under Arizona State and Woodwell, the two amber badges
// hold right under Anchorage, the consortium's home city.
const V1Badge: React.FC<Props> = ({film, shot, frame: f}) => {
  const split = ramp(f, at(film, 'l2', 'Alaska') - sec(0.3), 0.4, EASE.inOut);
  const az = ramp(f, at(film, 'l2', 'Tribal') - sec(0.12), 0.25);
  const anc = ramp(f, at(film, 'l2', 'Consortium') - sec(0.12), 0.25);
  const zoom = lerp(1.0, 1.06, EASE.inOut(clamp01((f - shot.from) / Math.max(1, shot.dur))));
  const five = [[240, 500], [420, 470], [330, 640], [190, 700], [460, 680]];
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#172b30" v={3} />
      <g transform={camT(zoom, 540, 650)}>
        <line x1={575} y1={lerp(650, 400, split)} x2={575} y2={lerp(650, 860, split)} stroke={PAPER} strokeWidth={4} strokeDasharray="14 12" opacity={0.5 * split} />
        {five.map(([x, y], i) => (
          <Token key={i} x={lerp(540 + (x - 330) * 0.4, x, split)} y={y + Math.sin(f / 18 + i) * 6} s={0.85} color={DIM} k={lerp(1, 0.75, split)} />
        ))}
        <Token x={lerp(560, 740, split)} y={540 + Math.sin(f / 16) * 6} s={1.15} color={AMBER} />
        <Token x={lerp(600, 880, split)} y={720 + Math.sin(f / 16 + 2) * 6} s={1.15} color={AMBER} />
      </g>
      <Chip x={120} y={880} text="ARIZONA STATE AND WOODWELL" k={az} color="#d8dee2" />
      <Chip x={900} y={880} text="ANCHORAGE" k={anc} anchor="middle" color={AMBER} fg={INK} />
    </Frame>
  );
};
export default V1Badge;
