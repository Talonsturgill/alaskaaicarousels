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
const INSET = {x: 140, y: 252, w: 255, h: 156};
const RING = {cx: 210, cy: 330, r: 46};

const V2Map: React.FC<Props> = ({film, shot, frame: f}) => {
  const [fx, fy] = fbk();
  const payoff = shot.line_id === 'l5';
  const end = film.plan.length_s * 30;
  const ping = (f % 36) / 36;

  let zoom = 1.0, press = 0, ringT = 0, stakeK = 0, reach = 0, pulse = 0, noneK = 0, settle = 0, hop = 0;
  if (!payoff) {
    zoom = lerp(1.0, 1.06, EASE.inOut(clamp01((f - shot.from) / shot.dur)));
    const d23 = at(film, 'l1', '23rd');
    const pk = clamp01((f - (d23 - sec(0.3))) / sec(0.5));
    press = pk > 0 && pk < 1 ? Math.sin(pk * Math.PI) : 0;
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
  // it rises straight up off the marker, then runs left above the map and stops 50 px short of the inset
  const hx = fx, hy = fy - 136, cy2 = RING.cy, tx = INSET.x + INSET.w + 50;
  const l1 = hy - cy2, l2 = hx - tx, dist = (l1 + l2) * reach;
  const ex = dist <= l1 ? hx : hx - (dist - l1);
  const ey = dist <= l1 ? hy - dist : cy2;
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
          <text x={RING.cx + RING.r + 22} y={RING.cy + 20} fontFamily={MONO} fontSize={54} fontWeight={700} fill="#c3ccd1" letterSpacing={2}>HUB</text>
        </g>
      )}
      {payoff && reach > 0 && (
        <g opacity={fade}>
          <path d={dist <= l1 ? `M${hx} ${hy} L${ex} ${ey}` : `M${hx} ${hy} L${hx} ${cy2} L${ex} ${ey}`} fill="none" stroke={GOLD} strokeWidth={7} strokeDasharray="16 12" strokeLinecap="round" strokeLinejoin="round" strokeDashoffset={-f * 1.5} />
          <circle cx={ex} cy={ey} r={9} fill={GOLD} />
        </g>
      )}
      {!payoff && <Chip x={520} y={995} text="CAN COMPETE" k={stakeK} color={GOLD} anchor="middle" size={58} />}
      {payoff && <g opacity={fade}><Stamp x={500} y={995} lines={['NO MONEY PROMISED']} k={noneK} rot={-3} size={52} /></g>}
      <Marker x={fx} y={fy + bob * 0.5 - hop * 46} k={1} s={1} glow={payoff ? 0.4 + 0.3 * reach : 0.25 * hop} />
      {/* the date stamp is on the desk from frame 0 (the bill was signed before the film opens), presses
          again on "23rd", and comes back in the payoff's last settle so the loop's last frame is frame 0 */}
      {(!payoff || settle > 0) && (
        <g opacity={payoff ? EASE.inOut(settle) : 1} transform={`translate(650, 340) scale(${1 + 0.1 * press}) translate(-650, -340)`}>
          <Stamp x={650} y={340} lines={['SIGNED', 'DECEMBER 23RD']} k={1} rot={-3} size={48} />
        </g>
      )}
    </Frame>
  );
};
export default V2Map;
