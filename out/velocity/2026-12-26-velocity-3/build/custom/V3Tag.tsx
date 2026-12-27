import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, Branch, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-b: close on one branch; the LOW-INCOME DESIGNATION tag swings in and hooks on "low-income".
const V3Tag: React.FC<Props> = ({film, shot, frame: f}) => {
  const hit = at(film, 'l4', 'low-income');
  const k = EASE.decel(clamp01((f - (hit - sec(0.55))) / sec(0.55)));
  const swing = f >= hit ? Math.sin((f - hit) / 4) * 14 * Math.exp(-(f - hit) / 14) : lerp(-40, 0, k);
  const lab = ramp(f, at(film, 'l4', 'tag') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  return (
    <Frame>
      <Desk f={f} tint="#5c4a16" />
      <g transform={camT(lerp(1.0, 1.06, EASE.inOut(t)), 540, 760)}>
        <Branch x={360} y={1080} s={3.4} glow={k > 0.95 ? 1 : 0} />
        <g transform={`translate(${lerp(1000, 700, k)} ${lerp(300, 520, k)}) rotate(${swing})`}>
          <line x1={0} y1={-140} x2={0} y2={0} stroke={GOLD} strokeWidth={5} />
          <rect x={-200} y={0} width={400} height={230} rx={22} fill={GOLD} />
          <circle cx={0} cy={30} r={12} fill={NAVY} />
          <text x={0} y={120} fontFamily={MONO} fontSize={52} fontWeight={800} fill={INK} textAnchor="middle">LOW-INCOME</text>
          <text x={0} y={186} fontFamily={MONO} fontSize={52} fontWeight={800} fill={INK} textAnchor="middle">DESIGNATION</text>
        </g>
      </g>
      <Chip x={540} y={330} text="REQUIRED, NOT SUFFICIENT" k={lab} color={NAVY} fg={PAPER} />
    </Frame>
  );
};
export default V3Tag;
