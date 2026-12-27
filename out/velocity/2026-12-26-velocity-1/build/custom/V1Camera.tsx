import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Chip, Frame, Photo, Reticle, at, ramp, lerp, camT, AMBER, PAPER, TEAL, INK, MONO} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-a: method one, CAMERA. A report's notes and its photo slide together on "fuses" and become
// one row of cells, part notes, part picture.
const V1Camera: React.FC<Props> = ({film, shot, frame: f}) => {
  const fu = at(film, 'l4', 'fuses');
  const join = ramp(f, fu - sec(0.4), 0.4, EASE.accel);
  const cells = clamp01((f - fu) / sec(1.1));
  const head = ramp(f, at(film, 'l4', 'images') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const zoom = lerp(1.06, 1.0, EASE.inOut(t));
  const N = 14;
  const lx = lerp(110, 300, join), rx = lerp(640, 450, join);
  const fadeIn = 1 - ramp(f, fu, 0.3);
  return (
    <Frame>
      <Board f={f} tint="#132632" />
      <g transform={camT(zoom, 540, 700)}>
        <g opacity={fadeIn}>
          <rect x={lx} y={470} width={330} height={230} rx={12} fill={PAPER} />
          {[0.85, 0.7, 0.9, 0.6, 0.75].map((b, i) => <rect key={i} x={lx + 24} y={500 + i * 38} width={280 * b} height={16} rx={4} fill={TEAL} opacity={0.85} />)}
          <text x={lx + 165} y={745} fontFamily={MONO} fontSize={30} fontWeight={700} fill={PAPER} textAnchor="middle">TEXT</text>
          <rect x={rx} y={470} width={330} height={230} rx={12} fill={PAPER} />
          <Photo x={rx + 18} y={488} w={294} h={194} p={4} f={f} />
          <text x={rx + 165} y={745} fontFamily={MONO} fontSize={30} fontWeight={700} fill={PAPER} textAnchor="middle">IMAGE</text>
        </g>
        {f >= fu - sec(0.05) && <circle cx={540} cy={585} r={lerp(20, 260, ramp(f, fu - sec(0.05), 0.35))} fill="none" stroke={PAPER} strokeWidth={6} opacity={1 - ramp(f, fu, 0.4)} />}
        {Array.from({length: N}, (_, i) => {
          const k = clamp01(cells * N - i);
          const mix = (i * 7) % 3 === 0 ? AMBER : TEAL;
          const hgt = 60 + 70 * Math.abs(Math.sin(i * 1.9 + f / 14));
          return <rect key={i} x={150 + i * 56} y={860 - hgt * k} width={44} height={hgt * k} rx={6} fill={mix} opacity={0.9} />;
        })}
        <Reticle x={150} y={730} w={780} h={140} f={f} lock={ramp(f, fu, 0.3)} label />
      </g>
      <Chip x={540} y={330} text="CAMERA" k={head} anchor="middle" size={48} color={TEAL} fg={INK} />
    </Frame>
  );
};
export default V1Camera;
