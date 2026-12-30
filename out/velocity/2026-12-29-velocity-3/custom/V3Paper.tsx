import React from 'react';
import {EASE} from "../core";
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, landK, fromK, push, slam, wf} from './V3Kit';
import {Illo, Room, Stamp} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5a: the paper itself, one author on its byline. The author's arm (the pen hand from s4b, now holding a rubber
//      stamp) is already raised over the page at the cut and brings the stamp down on "preprint":
//      NOT PEER REVIEWED prints inside its border, and the stamp lifts away.
const SCX = 510, SCY = 880, ROT = -8;

const V3Paper: React.FC<Props> = ({film, shot, frame}) => {
  const pF = wf(film, 'l5', 'preprint');
  const st = slam(frame, pF);
  const down = landK(frame, pF, 0.3, EASE.accel);
  const lift = fromK(frame, pF + 2, 0.45, EASE.decel);
  const toolY = SCY + 110 - 300 * (1 - down) - 330 * lift;
  const toolX = SCX + 60 * (1 - down) + 120 * lift;
  const sway = Math.sin(frame / 14) * 0.6;
  const coat = '#C8B79A';
  const shake = frame >= pF && frame < pF + 6 ? Math.sin((frame - pF) * 2.4) * 3 * (1 - (frame - pF) / 6) : 0;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id="s5a" warm />
        <rect x={0} y={1000} width={1080} height={920} fill="#3A2C1C" />
        <rect x={0} y={1000} width={1080} height={10} fill="#5A4426" />
        <g transform={`translate(0 ${shake}) ${push(frame, shot.from, shot.dur, 0.035, 510, 720)}`}>
          <g transform={`rotate(${-3 + sway} 510 720)`}>
            <rect x={178} y={338} width={680} height={770} rx={6} fill="#000" opacity={0.35} />
            <rect x={170} y={330} width={680} height={770} rx={6} fill={C.paper} />
            <text x={220} y={420} fontFamily={SANS} fontSize={56} fontWeight={800} fill={C.ink} textLength={290} lengthAdjust="spacingAndGlyphs">PREPRINT</text>
            <text x={220} y={488} fontFamily={SANS} fontSize={48} fontWeight={600} fill="#55606A" textLength={380} lengthAdjust="spacingAndGlyphs">DECEMBER 29TH</text>
            <line x1={220} y1={516} x2={800} y2={516} stroke="#9AA3AA" strokeWidth={3} />
            {[0, 1].map((i) => <rect key={i} x={220} y={548 + i * 44} width={i ? 400 : 580} height={24} rx={4} fill="#2C3740" />)}
            <text x={220} y={700} fontFamily={SANS} fontSize={48} fontWeight={700} fill={C.ink} textLength={250} lengthAdjust="spacingAndGlyphs">1 AUTHOR</text>
            {Array.from({length: 4}).map((_, i) => (
              <rect key={i} x={220} y={740 + i * 46} width={i % 3 === 2 ? 440 : 580} height={16} rx={3} fill="#B9BFC4" />
            ))}
          </g>
        </g>
        <Stamp cx={SCX} cy={SCY} rot={ROT} w={640} h={124} text="NOT PEER REVIEWED" size={74} o={st.o} s={st.s} plate={false} />
        {/* the author's arm and the rubber stamp */}
        <g transform={`translate(${toolX} ${toolY}) rotate(${ROT})`}>
          <rect x={-300} y={-62} width={600} height={124} rx={12} fill="none" />
          <rect x={-260} y={-150} width={520} height={70} rx={10} fill="#6B4A2B" stroke={C.ink} strokeWidth={4} />
          <rect x={-300} y={-84} width={600} height={22} rx={4} fill="#8E2F22" stroke={C.ink} strokeWidth={3} />
          <rect x={-40} y={-250} width={80} height={110} rx={14} fill="#4A3320" stroke={C.ink} strokeWidth={4} />
          <circle cx={0} cy={-262} r={46} fill="#5A3E26" stroke={C.ink} strokeWidth={4} />
        </g>
        <path d={`M1120 ${toolY - 420} Q${toolX + 220} ${toolY - 380} ${toolX + 30} ${toolY - 300}`} stroke={coat} strokeWidth={46} strokeLinecap="round" fill="none" />
        <circle cx={toolX + 26} cy={toolY - 296} r={26} fill={C.skin} stroke={C.ink} strokeWidth={3} />
        <Illo />
      </svg>
    </div>
  );
};
export default V3Paper;
