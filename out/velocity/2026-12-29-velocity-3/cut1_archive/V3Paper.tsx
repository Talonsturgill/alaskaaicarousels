import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, push, slam, wf} from './V3Kit';
import {Room} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5a: the paper itself, one author on its byline; NOT PEER REVIEWED stamps on "preprint".
const V3Paper: React.FC<Props> = ({film, shot, frame}) => {
  const pF = wf(film, 'l5', 'preprint');
  const st = slam(frame, pF);
  const sway = Math.sin(frame / 14) * 0.6;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id="s5a" warm />
        <g transform={push(frame, shot.from, shot.dur, 0.05, 540, 700)}>
          <g transform={`rotate(${-3 + sway} 540 720)`}>
            <rect x={170} y={330} width={740} height={860} rx={6} fill={C.paper} />
            <text x={220} y={420} fontFamily={SANS} fontSize={56} fontWeight={800} fill={C.ink} letterSpacing={2}>PREPRINT</text>
            <text x={220} y={490} fontFamily={SANS} fontSize={48} fontWeight={600} fill="#55606A">DECEMBER 29TH</text>
            <line x1={220} y1={520} x2={860} y2={520} stroke="#9AA3AA" strokeWidth={3} />
            {[0, 1].map((i) => <rect key={i} x={220} y={556 + i * 44} width={i ? 420 : 620} height={24} rx={4} fill="#2C3740" />)}
            <text x={220} y={720} fontFamily={SANS} fontSize={48} fontWeight={700} fill={C.ink}>1 AUTHOR</text>
            {Array.from({length: 7}).map((_, i) => (
              <rect key={i} x={220} y={770 + i * 52} width={i % 3 === 2 ? 480 : 640} height={16} rx={3} fill="#B9BFC4" />
            ))}
          </g>
        </g>
        <g opacity={st.o} transform={`translate(540 860) rotate(-9) scale(${st.s})`}>
          <rect x={-390} y={-78} width={780} height={134} rx={10} fill="none" stroke={C.red} strokeWidth={9} />
          <text x={0} y={24} textAnchor="middle" fontFamily={SANS} fontSize={76} fontWeight={800} fill={C.red} letterSpacing={2}>NOT PEER REVIEWED</text>
        </g>
      </svg>
    </div>
  );
};
export default V3Paper;
