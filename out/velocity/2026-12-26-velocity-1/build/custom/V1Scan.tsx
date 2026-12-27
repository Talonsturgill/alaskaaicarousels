import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Chip, Frame, Reticle, at, ramp, lerp, camT, TEAL, WALL, CW, CH, DROP} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-b: close on one field report. The AI frame locks on it on "aimed" and reads the photo,
// then the notes, line by line.
const V1Scan: React.FC<Props> = ({film, shot, frame: f}) => {
  const lockF = at(film, 'l1', 'aimed');
  const endF = at(film, 'l1', 'events') + sec(0.3);
  const lock = ramp(f, lockF - sec(0.15), 0.15, EASE.decel);
  const read = clamp01((f - lockF) / Math.max(1, endF - lockF));
  const zoom = lerp(1.0, 1.08, EASE.inOut(clamp01((f - shot.from) / Math.max(1, shot.dur))));
  const x = 170, y = 380, w = 740, h = 570;
  const chip = ramp(f, at(film, 'l1', 'unusual') - sec(0.12), 0.25);
  // neighbours peek in at the edges, so this is one report among many
  return (
    <Frame>
      <Board f={f} />
      <g transform={camT(zoom, 540, 660)}>
        <g opacity={0.5}>
          <Card x={-260} y={420} w={CW * 1.3} h={CH * 1.3} p={1} f={f} />
          <Card x={960} y={470} w={CW * 1.3} h={CH * 1.3} p={3} f={f + 11} />
        </g>
        <Card x={x} y={y + Math.sin(f / 25) * 4} w={w} h={h} p={WALL[DROP].p} f={f} lit={read * 1.05} glow={lock * 0.8} />
        <Reticle x={x} y={y} w={w} h={h * 0.6} f={f} lock={lock} read={read < 1 && f >= lockF ? read * 1.0 : -1} />
      </g>
      <Chip x={540} y={1010} text="PHOTO AND FIELD NOTES" k={chip} anchor="middle" />
    </Frame>
  );
};
export default V1Scan;
