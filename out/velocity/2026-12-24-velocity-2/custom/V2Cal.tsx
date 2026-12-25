// s1a and s5b: the bid window. Frame 0 says the story at feed size: 14 DAYS TO BID, Eielson AFB, the
// reactor grid hookup, and a 14-day bar from DEC 23 to JAN 6. s5b is the same framing: the bar is full and
// the deadline lands at key-number size (JAN 6 on "sixth", 2 PM on "two", ALASKA TIME on "Alaska").
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, SAFE, at, pop, prog, bgStyle, snow} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const BAR = {x0: 140, x1: 880, y: 985};

const V2Cal: React.FC<Props> = ({film, shot, frame}) => {
  const lastF = shot.from + shot.dur;
  const end = shot.line_id === 'l5' && frame < lastF - 6;  // the last 6 frames are frame 0 again (loop)
  let fill = 0, due = 0, big = 0, two = 0, ak = 0, reset = 0;
  if (!end) {
    const f14 = at(film, 'l1', 'fourteen');
    const fBid = at(film, 'l1', 'bid');
    fill = clamp01((frame - f14) / Math.max(1, fBid - f14));
    due = pop(prog(frame, fBid, 0.3, 0));
    if (shot.line_id === 'l5') { fill = 0; due = 0; }
  } else {
    const fSix = at(film, 'l5', 'sixth');
    const fTwo = at(film, 'l5', 'two');
    const fAk = at(film, 'l5', 'alaska');
    fill = 1;
    due = 1;
    big = pop(prog(frame, fSix, 0.32, -0.08));
    two = prog(frame, fTwo, 0.25, -0.05);
    ak = prog(frame, fAk, 0.25, -0.05);
    // the last half second drains the bar back to frame 0's state for the loop
    reset = clamp01((frame - (lastF - 18)) / 12);
    fill = 1 - reset;
  }
  const ticks = Array.from({length: 15}, (_, i) => BAR.x0 + (i * (BAR.x1 - BAR.x0)) / 14);
  const fx = BAR.x0 + fill * (BAR.x1 - BAR.x0);
  return (
    <div style={bgStyle}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <text x={SAFE.x0} y={322} fill={C.dim} fontFamily={MONO} fontSize={64} letterSpacing={1}>W911KB27RWP09</text>
        {!end ? (
          <g>
            <text x={SAFE.x0 - 8} y={655} fill={C.ink} fontFamily={SANS} fontWeight={800} fontSize={280}>14</text>
            <text x={535} y={540} fill={C.ink} fontFamily={SANS} fontWeight={800} fontSize={92}>DAYS</text>
            <text x={535} y={648} fill={C.coal} fontFamily={SANS} fontWeight={800} fontSize={92}>TO BID</text>
          </g>
        ) : (
          <g>
            <g transform={`translate(${SAFE.x0} 655) scale(${0.6 + 0.4 * big}) translate(${-SAFE.x0} -655)`} opacity={clamp01(big * 1.4)}>
              <text x={SAFE.x0 - 6} y={655} fill={C.coal} fontFamily={SANS} fontWeight={800} fontSize={230}>JAN 6</text>
            </g>
            <text x={SAFE.x0} y={440} fill={C.ink} fontFamily={SANS} fontWeight={800} fontSize={100}
              opacity={1 - clamp01(big * 2)}>BIDS DUE</text>
          </g>
        )}
        <text x={SAFE.x0} y={790} fill={C.ink} fontFamily={SANS} fontWeight={700} fontSize={84}
          opacity={end ? 1 - big : 1}>EIELSON AFB</text>
        <text x={SAFE.x0} y={872} fill={C.reactor} fontFamily={MONO} fontSize={64}
          opacity={end ? 1 - big : 1}>REACTOR GRID HOOKUP</text>
        {end ? (
          <g>
            <text x={SAFE.x0} y={800} fill={C.ink} fontFamily={SANS} fontWeight={800} fontSize={110} opacity={two}
              transform={`translate(0 ${(1 - two) * 30})`}>2 PM</text>
            <text x={900} y={800} textAnchor="end" fill={C.scada} fontFamily={SANS} fontWeight={800} fontSize={88} opacity={ak}
              transform={`translate(0 ${(1 - ak) * 30})`}>AK TIME</text>
            <text x={SAFE.x0} y={880} fill={C.dim} fontFamily={MONO} fontSize={64} opacity={ak}>JANUARY 6TH, 2027</text>
          </g>
        ) : null}
        {snow(frame, 55)}
        {/* the 14-day bar */}
        <rect x={BAR.x0} y={BAR.y - 14} width={BAR.x1 - BAR.x0} height={28} rx={14} fill="#1b2c40" />
        <rect x={BAR.x0} y={BAR.y - 14} width={Math.max(0, fx - BAR.x0)} height={28} rx={14} fill={C.coal} />
        {ticks.map((x, i) => (
          <rect key={i} x={x - 3} y={BAR.y - 34} width={6} height={68} fill={x <= fx + 1 ? C.coal : '#3a5170'} />
        ))}
        <circle cx={BAR.x1} cy={BAR.y} r={26 + 14 * due} fill={due > 0.5 ? C.scada : '#3a5170'} />
        <text x={BAR.x0 - 20} y={BAR.y + 102} fill={C.ink} fontFamily={MONO} fontSize={64}>DEC 23</text>
        <text x={BAR.x1 + 20} y={BAR.y + 102} textAnchor="end" fill={due > 0.5 ? C.scada : C.ink} fontFamily={MONO} fontSize={64}>JAN 6</text>
      </svg>
    </div>
  );
};
export default V2Cal;
