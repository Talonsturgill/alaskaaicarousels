import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, fromK, landK, lerp, push, wf} from './V2Kit';
import {MEMBER, Person, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5a: the Assembly chamber. DEC. 29 / AGENDA, FIRST READING seats on "Assembly"; the member lifts the draft off the
//      dais on "decides"; the gavel rests on its block, unstruck. No outcome is shown.
const PX = 540, PY = 1330, PS = 1.3;
const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});

const V2Chamber: React.FC<Props> = ({film, shot, frame}) => {
  const aF = wf(film, 'l5', 'assembly');
  const dF = wf(film, 'l5', 'decides');
  const ag = fromK(frame, aF, 0.35);
  const lift = landK(frame, dF, 0.4, EASE.inOut);
  const page = {x: lerp(400, 360, lift), y: lerp(1000, 760, lift), rot: lerp(0, -4, lift)};
  const pose = {
    left: {to: toFig(page.x + 10, page.y + 150), hand: 'grip' as const, bend: -1},
    right: {to: toFig(page.x + 330, page.y + 150), hand: 'grip' as const, bend: 1},
    lookX: -0.2, lookY: lerp(0.9, 0.4, lift), smile: 0.05, brow: lerp(0, 0.4, lift),
  };
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <g transform={push(frame, shot.from, shot.dur, 0.035, 540, 900)}>
        <rect x={0} y={0} width={1080} height={1920} fill="#4A3527" />
        {Array.from({length: 9}).map((_, i) => <rect key={i} x={i * 124 - 10} y={0} width={8} height={1000} fill="#2E2018" />)}
        {[0, 1, 2].map((i) => (
          <g key={i}>
            <rect x={90 + i * 330} y={300} width={220} height={440} fill="#2E3560" stroke="#C9B48A" strokeWidth={10} />
            <rect x={96 + i * 330} y={560} width={208} height={174} fill="#1F3A3A" />
            <path d={`M${200 + i * 330} 300 L${200 + i * 330} 740 M${90 + i * 330} 520 L${310 + i * 330} 520`} stroke="#C9B48A" strokeWidth={6} />
          </g>
        ))}
        <rect x={0} y={0} width={1080} height={1920} fill="#FFD08A" opacity={0.06} />
        <Person x={PX} y={PY} s={PS} look={MEMBER} pose={pose} frame={frame} id="mem" legs={false} />
        {/* the dais */}
        <path d="M-40 980 Q 540 930 1120 980 L1120 1920 L-40 1920 Z" fill="#6B4A32" stroke="#0B0F16" strokeWidth={3} />
        <path d="M-40 980 Q 540 930 1120 980 L1120 1004 Q 540 954 -40 1004 Z" fill="#8E6646" />
        {Array.from({length: 7}).map((_, i) => <path key={i} d={`M${-40 + i * 190} 1004 L${-40 + i * 190} 1920`} stroke="#4E3422" strokeWidth={5} />)}
        {/* microphone */}
        <path d="M720 980 L700 860" stroke="#1A1A1E" strokeWidth={6} />
        <rect x={690} y={830} width={22} height={40} rx={10} fill="#2A2A30" />
        {/* the gavel at rest on its block, unstruck */}
        <ellipse cx={860} cy={972} rx={70} ry={16} fill="#3B2618" />
        <rect x={800} y={950} width={120} height={22} rx={8} fill="#5B3B26" />
        <rect x={790} y={918} width={90} height={42} rx={14} fill="#7A5236" stroke="#0B0F16" strokeWidth={3} />
        <line x1={880} y1={940} x2={1010} y2={960} stroke="#7A5236" strokeWidth={12} strokeLinecap="round" />
        {/* the draft */}
        <g transform={`rotate(${page.rot} ${page.x + 170} ${page.y + 110})`}>
          <rect x={page.x + 6} y={page.y + 8} width={340} height={230} fill="#000" opacity={0.25} />
          <rect x={page.x} y={page.y} width={340} height={230} fill={C.paper} stroke="#B8AE98" strokeWidth={2} />
          {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={page.x + 26} y={page.y + 30 + i * 30} width={288 - (i % 3) * 40} height={9} fill="#9AA3AD" opacity={0.75} />)}
        </g>
        <Person x={PX} y={PY} s={PS} look={MEMBER} pose={pose} frame={frame} id="mem2" handsOnly />
      </g>
      <g opacity={ag} transform={`translate(0 ${(1 - ag) * 14})`}>
        <Tag x={150} y={410} text="DEC. 29" size={96} color={C.gold} />
        <Tag x={150} y={500} text="AGENDA, FIRST READING" size={54} color={C.snow} />
      </g>
    </svg>
  );
};
export default V2Chamber;
