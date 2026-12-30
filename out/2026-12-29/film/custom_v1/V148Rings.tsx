import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, hair, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const XS = [170, 355, 540, 725, 910], RY = 650, R = 72;

const V148Rings: React.FC<Props> = ({film, shot, frame}) => {
  const fiveF = wf(film, 'l6', 'five');
  const penF = wf(film, 'l6', 'pending');
  const cl = landK(frame, penF, 0.22);
  const dash = fromK(frame, penF, 0.5);
  const head = fromK(frame, shot.from, 0.3);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('kodiak', frame, {cx: 300, cy: 330, key: 'r'})}
      {hair('kodiak', 0.8)}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <circle cx={300} cy={330} r={7} fill={C.snow} />
        <text x={400} y={250} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.snow} letterSpacing={3}>KODIAK ISLAND</text>
        <line x1={300} y1={330} x2={420} y2={268} stroke={C.lip} strokeWidth={2} />
        <rect x={60} y={480} width={960} height={600} fill={C.plate} opacity={0.55} />
        <text x={540} y={548} textAnchor="middle" opacity={head} fontFamily={MONO} fontSize={46} fontWeight={700} fill={C.text2} letterSpacing={2}>2027 EM PROJECTS</text>
        {XS.map((x, i) => {
          // the five rings arrive one after another and the fifth seats on "five"
          const k = landK(frame, fiveF - sec(0.12) * (4 - i), 0.2, EASE.decel);
          const circ = 2 * Math.PI * R;
          return (
            <g key={x} opacity={k} transform={`translate(${x} ${RY}) scale(${0.6 + 0.4 * k})`}>
              <circle r={R} fill="none" stroke={i === 2 ? C.snow : C.silver} strokeWidth={i === 2 ? 7 : 5}
                strokeDasharray={dash > 0 ? `${18 - 8 * dash} ${8 * dash + 0.01}` : `${circ} 0`} />
            </g>
          );
        })}
        <g opacity={landK(frame, fiveF, 0.2)}>
          <line x1={540} y1={RY + R + 6} x2={540} y2={RY + R + 36} stroke={C.lip} strokeWidth={3} />
          <text x={540} y={RY + R + 90} textAnchor="middle" fontFamily={MONO} fontSize={46} fontWeight={700} fill={C.snow} letterSpacing={1}>AI TOOLS FOR EM VIDEO</text>
        </g>
        {cl > 0 ? (
          <g opacity={cl} transform={`translate(540 960) scale(${1 + 0.12 * (1 - cl)}) translate(-540 -960)`}>
            <text x={540} y={942} textAnchor="middle" fontFamily={SANS} fontSize={62} fontWeight={800} fill={C.text}>"PENDING AVAILABILITY</text>
            <text x={540} y={1016} textAnchor="middle" fontFamily={SANS} fontSize={62} fontWeight={800} fill={C.text}>OF STAFF RESOURCES"</text>
            <text x={540} y={1066} textAnchor="middle" fontFamily={MONO} fontSize={40} fontWeight={500} fill={C.text2} letterSpacing={2}>THE PLAN'S OWN WORDS</text>
          </g>
        ) : null}
      </svg>
    </div>
  );
};
export default V148Rings;
