// s1b: overhead of the base (illustrative). The dashed PLANNED REACTOR site outlines on "reactor", the pin
// lands on "Eielson", the base grid lights on "grid" and the missing hookup dashes in on "hookup".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, at, pop, prog, push, tag, bgOf, snow, plate, textBox} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const BLDG: [number, number, number, number][] = [
  [520, 660, 90, 60], [630, 650, 70, 80], [720, 690, 110, 55], [560, 760, 120, 50], [700, 780, 80, 70],
  [600, 860, 100, 45], [740, 880, 90, 60],
];

const V2Base: React.FC<Props> = ({film, shot, frame}) => {
  const fRe = at(film, 'l1', 'reactor');
  const fEi = at(film, 'l1', 'eielson');
  const fGr = at(film, 'l1', 'grid');
  const fHk = at(film, 'l1', 'hookup');
  const re = prog(frame, fRe, 0.35, -0.05);
  const pin = pop(prog(frame, fEi, 0.35, -0.12));
  const gr = prog(frame, fGr, 0.3, -0.05);
  const hk = prog(frame, fHk, 0.5, -0.05);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 510, oy = 760;
  return (
    <div style={bgOf('#22352a', '#0b140e')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* tundra and a river */}
          <rect x={120} y={380} width={780} height={700} rx={22} fill="#15241c" stroke="#2a4033" strokeWidth={4} />
          <path d="M 120 1010 C 300 960 420 1060 620 1000 S 860 960 900 990" stroke="#2c5872" strokeWidth={22} fill="none" />
          {/* runway */}
          <g transform="rotate(-18 510 560)">
            <rect x={160} y={530} width={700} height={56} fill="#39414a" />
            {Array.from({length: 12}, (_, i) => (
              <rect key={i} x={185 + i * 56} y={555} width={30} height={6} fill="#cfd6dd" />
            ))}
          </g>
          {/* base buildings */}
          {BLDG.map(([x, y, w, h], i) => (
            <rect key={i} x={x} y={y} width={w} height={h} fill="#55606b" stroke={gr > 0.5 ? C.scada : '#6d7884'}
              strokeWidth={gr > 0.5 ? 5 : 3} />
          ))}
          {/* coal plant with its stack */}
          <rect x={790} y={940 - 120} width={90} height={80} fill="#5a4a3a" stroke={C.coal} strokeWidth={4} />
          <circle cx={858} cy={836} r={14} fill={C.coal} />
          {/* base grid lines */}
          <path d="M 835 860 L 760 905 L 650 885 L 600 785 L 690 730 L 560 690" fill="none" stroke={C.scada}
            strokeWidth={6} opacity={gr} />
          {/* planned reactor site */}
          <g opacity={re}>
            <rect x={160} y={800} width={190} height={150} rx={10} fill="none" stroke={C.reactor} strokeWidth={6}
              strokeDasharray="18 12" />
            {plate('smr', 255, 892, 'SMR', 72, {anchor: 'middle', mono: false, fill: C.reactor})}
          </g>
          {/* the hookup that does not exist yet */}
          <path d="M 350 875 L 600 785" fill="none" stroke={C.reactor} strokeWidth={8} strokeDasharray={`20 16`}
            strokeDashoffset={-frame * 1.5} opacity={hk} />
        </g>
        {/* labels outside the push so they stay in the safe box */}
        {snow(frame, 60, 0, 1300, [textBox(120, 1070, 'PLANNED REACTOR', 64), textBox(510, 445, 'EIELSON AFB', 84, 'middle', false),
          textBox(240, 765, 'HOOKUP?', 64), [130, 780, 380, 960], [500, 440, 620, 620]])}
        {tag()}
        {plate('planned', 120, 1070, 'PLANNED REACTOR', 64, {fill: C.reactor, opacity: re})}
        <g opacity={clamp01(pin * 1.3)}>
          <g transform={`translate(560 ${600 - (1 - pin) * 120})`}>
            <path d="M 0 0 C -34 -46 -40 -70 -40 -86 A 40 40 0 1 1 40 -86 C 40 -70 34 -46 0 0 Z" fill="#e0453a" />
            <circle cx={0} cy={-86} r={15} fill="#fff" />
          </g>
          {plate('eaf', 510, 445, 'EIELSON AFB', 84, {anchor: 'middle', mono: false})}
        </g>
        {plate('hk', 240, 765, 'HOOKUP?', 64, {fill: C.reactor, opacity: hk})}
      </svg>
    </div>
  );
};
export default V2Base;
