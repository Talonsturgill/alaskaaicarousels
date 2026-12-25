// s4b: the ground opens (illustrative cross section). The buried utilidor carrying the steam pipe and power
// cables cuts in on "utilidor", the overhead line strings between poles on "lines", steam flows on "move".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, at, pop, prog, push, tag, bgOf, snow} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V2Utilidor: React.FC<Props> = ({film, shot, frame}) => {
  const fUt = at(film, 'l4', 'utilidor');
  const fLn = at(film, 'l4', 'lines');
  const fMv = at(film, 'l4', 'move');
  const ut = pop(prog(frame, fUt, 0.4, -0.12));
  const ln = prog(frame, fLn, 0.5, -0.15);
  const mv = prog(frame, fMv, 0.3, -0.05);
  const s = push(frame, shot.from, shot.dur, 0.04);
  const ox = 510, oy = 760;
  const ground = 640;
  const flow = (frame * 4) % 64;
  return (
    <div style={bgOf('#3a2a4c', '#140c1c')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* soil */}
          <rect x={120} y={ground} width={780} height={380} fill={C.soil} />
          {Array.from({length: 26}, (_, i) => (
            <circle key={i} cx={140 + ((i * 97) % 740)} cy={ground + 30 + ((i * 53) % 340)} r={5} fill={C.soil2} />
          ))}
          <line x1={120} y1={ground} x2={900} y2={ground} stroke="#c9d6e2" strokeWidth={5} />
          {/* utilidor box, cut in */}
          <g opacity={clamp01(ut * 1.3)} transform={`translate(0 ${(1 - ut) * 40})`}>
            <rect x={170} y={730} width={680} height={220} rx={10} fill="#2a2f35" stroke={C.concrete} strokeWidth={14} />
            <line x1={200} y1={800} x2={820} y2={800} stroke={C.steam} strokeWidth={36} strokeLinecap="round"
              strokeDasharray="40 24" strokeDashoffset={-flow * mv} />
            {[0, 1, 2].map((i) => (
              <line key={i} x1={200} y1={875 + i * 22} x2={820} y2={875 + i * 22} stroke={C.reactor} strokeWidth={10} />
            ))}
          </g>
          {/* overhead line on poles */}
          {[220, 510, 800].map((x, i) => (
            <g key={i} opacity={ln}>
              <rect x={x - 7} y={430} width={14} height={ground - 430} fill="#8b6b4a" />
              <rect x={x - 40} y={440} width={80} height={10} fill="#8b6b4a" />
            </g>
          ))}
          <path d="M 220 445 Q 365 495 510 445 Q 655 495 800 445" fill="none" stroke={C.reactor} strokeWidth={6}
            strokeDasharray={`${700 * ln} 700`} />
        </g>
        {snow(frame, 40, 0, 640)}
        {tag()}
        <g opacity={clamp01(ut * 1.3)}>
          <text x={120} y={1105} fill={C.ink} fontFamily={SANS} fontWeight={800} fontSize={80}>NEW UTILIDOR</text>
        </g>
        <text x={900} y={400} textAnchor="end" fill={C.reactor} fontFamily={MONO} fontSize={64} opacity={ln}>OVERHEAD</text>
      </svg>
    </div>
  );
};
export default V2Utilidor;
