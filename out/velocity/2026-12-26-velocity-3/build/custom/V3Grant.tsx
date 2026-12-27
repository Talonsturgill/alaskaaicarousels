import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, Branch, at, ramp, lerp, camT, GOLD, PAPER, NAVY, INK, SERIF, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-b: a grant card sails down and lands in the credit union's doorway on "grant"; the door lights.
const V3Grant: React.FC<Props> = ({film, shot, frame: f}) => {
  const land = at(film, 'l1', 'grant');
  const k = EASE.decel(clamp01((f - (land - sec(0.7))) / sec(0.7)));
  const x = lerp(880, 540, k), y = lerp(330, 700, k), rot = lerp(24, -4, k);
  const glow = f >= land ? clamp01((f - land) / sec(0.25)) : 0;
  const lab = ramp(f, at(film, 'l1', 'union') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const bob = Math.sin(f / 5) * 6 * (1 - k);
  return (
    <Frame>
      <Desk f={f} tint="#185450" />
      <g transform={camT(lerp(1.0, 1.05, EASE.inOut(t)), 540, 800)}>
        <rect x={0} y={1000} width={1080} height={8} fill={PAPER} opacity={0.15} />
        <Branch x={540} y={1000} s={2.6} glow={glow} />
        {glow > 0 && <circle cx={540} cy={860} r={lerp(60, 220, glow)} fill={GOLD} opacity={0.22 * (1 - glow * 0.6)} />}
        <g transform={`translate(${x} ${y + bob}) rotate(${rot})`}>
          <rect x={-150} y={-92} width={300} height={184} rx={12} fill="#000" opacity={0.3} transform="translate(8 10)" />
          <rect x={-150} y={-92} width={300} height={184} rx={12} fill={PAPER} stroke={GOLD} strokeWidth={6} />
          <text x={0} y={-14} fontFamily={SERIF} fontSize={60} fontWeight={700} fill={INK} textAnchor="middle">GRANT</text>
          <text x={0} y={56} fontFamily={MONO} fontSize={48} fontWeight={700} fill={GOLD} textAnchor="middle">$25,000</text>
        </g>
      </g>
      <Chip x={540} y={334} text="NCUA GRANT ROUND" k={lab} color={NAVY} fg={PAPER} />
    </Frame>
  );
};
export default V3Grant;
