import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Chip, Frame, at, ramp, lerp, camT, AMBER, PAPER, TEAL, INK, DIM} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-b: method two, ASTRA, a separate step. A query report with a place and a time; on "reranks"
// the candidate list reorders so the reports near in place and time rise.
const V1Astra: React.FC<Props> = ({film, shot, frame: f}) => {
  const rr = at(film, 'l4', 'reranks');
  const k = ramp(f, rr - sec(0.35), 0.45, EASE.inOut);
  const head = ramp(f, at(film, 'l4', 'place') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const zoom = lerp(1.0, 1.05, EASE.inOut(t));
  // candidates: [palette, near in place and time?, slot before, slot after]
  const C: [number, boolean, number, number][] = [[2, false, 0, 2], [0, true, 1, 0], [3, false, 2, 3], [5, true, 3, 1]];
  const slotY = (s: number) => 445 + s * 165;
  const spin = f / 4;
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#142531" v={6} />
      <g transform={camT(zoom, 540, 700)}>
        <Card x={90} y={520} w={330} h={250} p={0} f={f} pin clock glow={0.9} glowColor={AMBER} />
        <g transform="translate(255, 840)">
          <path d="M-60 -20 a22 22 0 1 1 0.1 0 L-60 30 Z" fill={AMBER} />
          <circle cx={40} cy={4} r={30} fill="none" stroke={PAPER} strokeWidth={6} />
          <line x1={40} y1={4} x2={40 + 22 * Math.sin(spin)} y2={4 - 22 * Math.cos(spin)} stroke={PAPER} strokeWidth={6} strokeLinecap="round" />
        </g>
        {C.map(([p, near, a, b], i) => {
          const y = lerp(slotY(a), slotY(b), k);
          const x = 520 + (near ? -20 * Math.sin(Math.PI * k) : 20 * Math.sin(Math.PI * k));
          return <Card key={i} x={x} y={y} w={210} h={148} p={p} f={f + i * 7} pin={near} clock={near} glow={near ? k * 0.9 : 0} glowColor={AMBER} dim={near ? 0 : k * 0.6} />;
        })}
        <line x1={460} y1={440} x2={460} y2={1090} stroke={DIM} strokeWidth={3} opacity={0.5} />
        <rect x={505} y={slotY(0) - 15} width={240} height={2 * 165} rx={14} fill="none" stroke={TEAL} strokeWidth={5} opacity={k} />
      </g>
      <Chip x={540} y={334} text="ASTRA" k={head} anchor="middle" size={48} color={AMBER} fg={INK} />
    </Frame>
  );
};
export default V1Astra;
