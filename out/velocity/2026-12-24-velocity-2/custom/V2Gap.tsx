// s4a: the obstacle in frame. Side view (illustrative): the planned reactor on the left, the base on the right,
// open frozen ground between. Electricity leaves the reactor on "electricity" and stops at the ground's edge;
// steam leaves on "steam" and stops too. NO PATH marks the break on "still".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, at, prog, push, tag, bgOf, snow} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V2Gap: React.FC<Props> = ({film, shot, frame}) => {
  const fEl = at(film, 'l4', 'electricity');
  const fSt = at(film, 'l4', 'steam');
  const fStill = at(film, 'l4', 'would');
  const el = prog(frame, fEl, 0.45, -0.1);
  const st = prog(frame, fSt, 0.45, -0.1);
  const no = prog(frame, fStill, 0.2, 0);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 510, oy = 800;
  const ground = 900;
  const stop = 470;
  const elX = 330 + (stop - 330) * el;
  const stX = 330 + (stop - 330) * st;
  const jitter = el >= 1 ? Math.sin(frame * 1.7) * 4 : 0;
  return (
    <div style={bgOf('#5b7c9c', '#2a3e52')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          <rect x={0} y={ground} width={1080} height={300} fill="#dfe8f0" opacity={0.9} />
          <line x1={120} y1={ground} x2={900} y2={ground} stroke="#c9d6e2" strokeWidth={5} />
          {/* planned reactor */}
          <rect x={140} y={620} width={190} height={ground - 620} rx={8} fill="none" stroke={C.reactor} strokeWidth={6}
            strokeDasharray="18 12" />
          <text x={235} y={790} textAnchor="middle" fill={C.reactor} fontFamily={SANS} fontWeight={800} fontSize={72}>SMR</text>
          {/* base buildings */}
          <rect x={660} y={660} width={110} height={ground - 660} fill="#55606b" />
          <rect x={780} y={720} width={110} height={ground - 720} fill="#4a5560" />
          {/* electricity */}
          <line x1={330} y1={680} x2={elX} y2={680 + jitter} stroke={C.reactor} strokeWidth={10} strokeLinecap="round" opacity={el > 0 ? 1 : 0} />
          {/* steam */}
          <line x1={330} y1={830} x2={stX} y2={830} stroke={C.steam} strokeWidth={22} strokeLinecap="round"
            strokeDasharray="30 14" strokeDashoffset={-frame * 3} opacity={st > 0 ? 1 : 0} />
          {st >= 1 ? [0, 1, 2].map((i) => {
            const u = ((frame * 0.05) + i / 3) % 1;
            return <circle key={i} cx={stop + 10 + u * 30} cy={830 - u * 60} r={10 + u * 18} fill="#e8eef5" opacity={(1 - u) * 0.6} />;
          }) : null}
          {/* the break */}
          <g opacity={no}>
            <line x1={stop + 40} y1={640} x2={stop + 40} y2={ground - 10} stroke="#e0453a" strokeWidth={8} strokeDasharray="20 14" />
          </g>
        </g>
        {snow(frame, 70, 0, 900)}
        {tag()}
        <text x={120} y={480} fill={C.reactor} fontFamily={MONO} fontSize={64} opacity={el}>POWER</text>
        <text x={120} y={560} fill={C.steam} fontFamily={MONO} fontSize={64} opacity={st}>STEAM</text>
        <text x={900} y={560} textAnchor="end" fill="#ff6b5e" fontFamily={SANS} fontWeight={800} fontSize={80} opacity={no}>NO PATH</text>
      </svg>
    </div>
  );
};
export default V2Gap;
