import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AlaskaMap, Chip, Desk, Frame, HubRing, Marker, Stamp, at, fbk, lerp, ramp, GOLD, PAPER, MONO, INK, TEAL, DIM} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-a (hook) and s5-a (payoff): one Alaska map, Fairbanks plotted from the gazetteer through akProject.
// The camera scales about Fairbanks itself, so the point never moves on screen. The UAF marker sits on
// Fairbanks from frame 0 (E1) and never leaves it. The hub is an inset panel above the map that marks
// no ground; it is traced but never lit. Every word on screen is drawn in screen space, 52 px or more,
// inside x 120 to 900. s5-a ends in frame 0's state, so the film loops.
const INSET = {x: 600, y: 236, w: 290, h: 160};
const RING = {cx: 680, cy: 316, r: 50};

const V2Map: React.FC<Props> = ({film, shot, frame: f}) => {
  const [fx, fy] = fbk();
  const payoff = shot.line_id === 'l5';
  const end = film.plan.length_s * 30;
  const ping = (f % 36) / 36;

  let zoom = 1.0, stampK = 0, ringT = 0, stakeK = 0, reach = 0, pulse = 0, noneK = 0, settle = 0, hop = 0;
  if (!payoff) {
    zoom = lerp(1.0, 1.06, EASE.inOut(clamp01((f - shot.from) / shot.dur)));
    const d23 = at(film, 'l1', '23rd');
    stampK = clamp01((f - (d23 - sec(0.3))) / sec(0.3));
    const u = at(film, 'l1', 'UAF');
    const hk = clamp01((f - (u - sec(0.15))) / sec(0.4));
    hop = Math.sin(hk * Math.PI);
    ringT = ramp(f, at(film, 'l1', 'compete') - sec(0.35), 0.45, EASE.inOut);
    stakeK = ramp(f, at(film, 'l1', 'host') - sec(0.12), 0.25);
  } else {
    ringT = 1;
    reach = ramp(f, at(film, 'l5', 'compete') - sec(0.3), 0.45, EASE.inOut);
    const hub = at(film, 'l5', 'hub');
    pulse = f >= hub - sec(0.1) ? clamp01((f - (hub - sec(0.1))) / sec(0.9)) : 0;
    const pr = at(film, 'l5', 'promised');
    noneK = clamp01((f - (pr - sec(0.25))) / sec(0.25));
    settle = clamp01((f - (end - sec(0.45))) / sec(0.4));
  }
  const fade = 1 - EASE.inOut(settle);
  const bob = Math.sin(f / 11) * 4;
  // the reach: a dashed gold line from the marker's head toward the hub inset that stops short of it
  const hx = fx, hy = fy - 132;
  const tx = RING.cx - RING.r - 26, ty = INSET.y + INSET.h + 26;
  const k = 0.72 * reach;
  const ex = lerp(hx, tx, k), ey = lerp(hy, ty, k);
  return (
    <Frame>
      <Desk f={f} />
      <g transform={`translate(${fx}, ${fy}) scale(${zoom}) translate(${-fx}, ${-fy})`}>
        <AlaskaMap f={f} draw={1} />
        <circle cx={fx} cy={fy} r={18 + 90 * ping} fill="none" stroke={TEAL} strokeWidth={3} opacity={0.5 * (1 - ping)} />
        <circle cx={fx} cy={fy} r={11} fill={PAPER} stroke={INK} strokeWidth={3} />
      </g>
      {/* Fairbanks, labelled with its gazetteer name on a plate so no coastline crosses the letters */}
      <rect x={fx - 26 - 9 * 35.6 - 18} y={fy + 22} width={9 * 35.6 + 30} height={74} rx={10} fill="#08121a" fillOpacity={0.88} />
      <text x={fx - 30} y={fy + 78} fontFamily={MONO} fontSize={56} fontWeight={700} fill={PAPER} textAnchor="end" letterSpacing={2}>FAIRBANKS</text>
      {/* the hub inset: a framed panel off the map, it marks no ground */}
      {ringT > 0 && (
        <g opacity={fade * clamp01(ringT * 3)}>
          <rect x={INSET.x} y={INSET.y} width={INSET.w} height={INSET.h} rx={14} fill="#08121a" fillOpacity={0.9} stroke={DIM} strokeWidth={3} strokeDasharray="10 8" />
          <HubRing cx={RING.cx} cy={RING.cy} r={RING.r} trace={ringT} f={f} pulse={pulse} />
          <text x={RING.cx + RING.r + 22} y={RING.cy + 20} fontFamily={MONO} fontSize={58} fontWeight={700} fill="#c3ccd1" letterSpacing={3}>HUB</text>
        </g>
      )}
      {payoff && reach > 0 && (
        <g opacity={fade}>
          <line x1={hx} y1={hy} x2={ex} y2={ey} stroke={GOLD} strokeWidth={7} strokeDasharray="16 12" strokeLinecap="round" strokeDashoffset={-f * 1.5} />
          <circle cx={ex} cy={ey} r={9} fill={GOLD} />
        </g>
      )}
      {!payoff && <Chip x={520} y={995} text="CAN COMPETE" k={stakeK} color={GOLD} anchor="middle" size={58} />}
      {payoff && <g opacity={fade}><Stamp x={500} y={1040} lines={['NO MONEY PROMISED']} k={noneK} rot={-4} size={52} /></g>}
      <Marker x={fx} y={fy + bob * 0.5 - hop * 46} k={1} s={1} glow={payoff ? 0.4 + 0.3 * reach : 0.25 * hop} />
      {!payoff && <Stamp x={300} y={345} lines={['SIGNED', 'DEC 23']} k={stampK} rot={-5} size={56} />}
    </Frame>
  );
};
export default V2Map;
