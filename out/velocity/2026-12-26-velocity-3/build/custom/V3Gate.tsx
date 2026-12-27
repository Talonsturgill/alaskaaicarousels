import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip2, Branch, at, ramp, lerp, camT, GOLD, PAPER, NAVY, CORAL, DIM, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-a: credit unions roll toward the grant gate; on "only" the bar drops and only the tagged ones pass.
const ROW = [{tag: false}, {tag: true}, {tag: false}, {tag: true}, {tag: false}];
const V3Gate: React.FC<Props> = ({film, shot, frame: f}) => {
  const drop = at(film, 'l4', 'only');
  const bar = ramp(f, drop - sec(0.18), 0.18, EASE.accel);
  const bounce = f >= drop ? Math.sin((f - drop) / 2) * 10 * Math.max(0, 1 - (f - drop) / sec(0.4)) : 0;
  const lab = ramp(f, at(film, 'l4', 'unions') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const sec_ = (f - shot.from) / 30;
  return (
    <Frame>
      <Desk f={f} tint="#2a3f86" />
      <g transform={camT(lerp(0.98, 1.04, EASE.inOut(t)), 540, 820)}>
        <rect x={0} y={906} width={1080} height={5} fill={PAPER} opacity={0.15} />
        <rect x={0} y={1016} width={1080} height={6} fill={PAPER} opacity={0.2} />
        {ROW.map((r, i) => {
          if (r.tag) return null;
          // Untagged branches (back lane) roll up and halt behind the lowered bar, left of the post.
          const rank = ROW.filter((q, j) => !q.tag && j < i).length;
          const x = Math.min(-60 - i * 150 + sec_ * 170 + 300, 400 - rank * 160);
          return <g key={i} opacity={f >= drop ? 0.6 : 1}><Branch x={x} y={900} s={0.72} f={f + i * 5} /></g>;
        })}
        {ROW.map((r, i) => {
          if (!r.tag) return null;
          // Tagged branches (front lane) roll through the gate: both are past the post by about 16.5 s and glow once through.
          const rank = ROW.filter((q, j) => q.tag && j < i).length;
          const x = 660 - rank * 200 + sec_ * 210;
          return <Branch key={i} x={x} y={1010} s={0.9} tag={1} f={f + i * 5} glow={x > 600 ? 1 : 0} />;
        })}
        <rect x={520} y={720} width={26} height={310} rx={6} fill={PAPER} />
        {/* The bar swings down to the LEFT of the post, across the back lane where the untagged branches wait. */}
        <g transform={`rotate(${lerp(80, 0, bar) - bounce} 533 800)`}>
          <rect x={203} y={786} width={330} height={28} rx={14} fill={CORAL} />
          {[0, 1, 2, 3].map((i) => <rect key={i} x={235 + i * 80} y={786} width={36} height={28} fill={PAPER} />)}
        </g>
        <text x={540} y={690} fontFamily={MONO} fontSize={48} fontWeight={700} fill={GOLD} textAnchor="middle" opacity={bar}>LOW-INCOME TAG ONLY</text>
      </g>
      <Chip2 x={540} y={300} lines={['ABOUT $3.47 MILLION', 'NATIONWIDE, EXPECTED']} k={lab} color={PAPER} fg={NAVY} />
    </Frame>
  );
};
export default V3Gate;
