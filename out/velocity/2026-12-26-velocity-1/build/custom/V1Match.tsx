import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Chip, Frame, Reticle, at, ramp, lerp, camT, AMBER, TEAL, INK} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5-b: close on the query and its top match. The AI frame settles on the match on "ranking" and a
// thread ties the two on "similar".
const V1Match: React.FC<Props> = ({film, shot, frame: f}) => {
  const rk = at(film, 'l5', 'ranking');
  const sim = at(film, 'l5', 'similar');
  const lock = ramp(f, rk - sec(0.2), 0.2, EASE.decel);
  const thread = ramp(f, sim - sec(0.3), 0.3, EASE.inOut);
  const lab = ramp(f, at(film, 'l5', 'reports') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const zoom = lerp(1.0, 1.08, EASE.inOut(t));
  const ax = 120, bx = 560, y = 540, w = 380, h = 292;
  const pulse = 0.75 + 0.25 * Math.sin(f / 5);
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#152733" v={1} />
      <g transform={camT(zoom, 540, 680)}>
        <Card x={ax} y={y + Math.sin(f / 21) * 5} w={w} h={h} p={0} f={f} glow={0.9} glowColor={AMBER} />
        <Card x={bx} y={y + Math.sin(f / 21 + 2) * 5} w={w} h={h} p={9} f={f + 13} glow={thread * 0.9} glowColor={TEAL} />
        <path d={`M${ax + w} ${y + h / 2} Q540 ${y + h / 2 - 140} ${lerp(ax + w, bx, thread)} ${y + h / 2}`} fill="none" stroke={TEAL} strokeWidth={9} strokeLinecap="round" opacity={thread * pulse} />
        <Reticle x={bx} y={y} w={w} h={h} f={f} lock={lock} />
      </g>
      <Chip x={bx + w / 2} y={y + h + 70} text="TOP MATCH" k={lab} anchor="middle" color={TEAL} fg={INK} />
    </Frame>
  );
};
export default V1Match;
