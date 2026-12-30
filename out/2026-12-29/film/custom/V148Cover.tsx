import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, goldSweep, hair, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V148Cover: React.FC<Props> = ({film, shot, frame}) => {
  const open = shot.shot_id === 's1-a';
  let band = 0, sweep = 0, tag = 0;
  if (open) {
    const pf = wf(film, 'l1', 'percent');
    sweep = landK(frame, pf, 0.8);
    band = 1;
    tag = fromK(frame, wf(film, 'l1', 'billed'), 0.25);
  } else {
    const rf = wf(film, 'l6', 'resources', 0.14);
    sweep = 1;
    band = 1 - landK(frame, rf, 0.45);
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('unalaska', frame, {cx: 468, cy: 930})}
      {hair('unalaska')}
      {goldSweep('unalaska', sweep, 468, 930, band, shot.shot_id)}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <text x={96} y={168} fontFamily={MONO} fontSize={40} fontWeight={600} fill={C.text2} letterSpacing={3}>OBSERVER FEE, NORTH PACIFIC</text>
        <text x={88} y={430} fontFamily={SANS} fontSize={270} fontWeight={800} fill={C.text} letterSpacing={-6}>1.65</text>
        <text x={96} y={560} fontFamily={SANS} fontSize={118} fontWeight={700} fill={C.text} letterSpacing={2}>PERCENT</text>
        <text x={98} y={636} fontFamily={MONO} fontSize={44} fontWeight={500} fill={C.silver} letterSpacing={2}>OF EX-VESSEL VALUE</text>
        {tag > 0 ? (
          <g opacity={tag} transform={`translate(0 ${(1 - tag) * 18})`}>
            <rect x={96} y={680} width={560} height={78} fill={C.sea} stroke={C.lip} strokeWidth={2} />
            <text x={122} y={734} fontFamily={MONO} fontSize={46} fontWeight={700} fill={C.snow} letterSpacing={2}>BILLED TO BUYERS</text>
          </g>
        ) : null}
        <line x1={468.5} y1={930.2} x2={430} y2={1048} stroke={C.lip} strokeWidth={2} />
        <circle cx={468.5} cy={930.2} r={7} fill={C.snow} />
        <text x={300} y={1094} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.snow} letterSpacing={3}>UNALASKA</text>
      </svg>
    </div>
  );
};
export default V148Cover;
