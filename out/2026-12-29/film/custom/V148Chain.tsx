import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, fromK, landK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const PX = 280.65, PY = 953.23; // Aleutian Islands, gazetteer point through this plate's projection

const V148Chain: React.FC<Props> = ({film, shot, frame}) => {
  const subF = wf(film, 'l4', 'subarea');
  const u = EASE.decel(clamp01((frame - shot.from) / Math.max(1, subF - shot.from)));
  const s = 1.3 - 0.3 * u;
  const lead = landK(frame, wf(film, 'l4', 'Aleutian'), 0.4);
  const lab = fromK(frame, wf(film, 'l4', 'Islands'), 0.25);
  const ex = 540 + (PX - 540) * s, ey = 930 + (PY - 930) * s;
  const lx = 300, ly = 404;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '540px 930px'}}>
        {plate('chain', frame, {cx: PX, cy: PY, key: 'ch'})}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={96} y={300} width={888} height={104} fill={C.sea} opacity={0.92} />
        <rect x={96} y={300} width={888} height={104} fill="none" stroke={C.furn} strokeWidth={2} />
        <text x={540} y={368} textAnchor="middle" fontFamily={MONO} fontSize={46} fontWeight={700} fill={C.snow} letterSpacing={1}>AI = ALEUTIAN ISLANDS SUBAREA</text>
        <line x1={lx} y1={ly} x2={lx + (ex - lx) * lead} y2={ly + (ey - ly) * lead} stroke={C.lip} strokeWidth={3} />
        {lead >= 1 ? <circle cx={ex} cy={ey} r={9} fill={C.snow} /> : null}
        <g opacity={lab} transform={`translate(0 ${(1 - lab) * 14})`}>
          <text x={ex - 160} y={ey + 108} fontFamily={MONO} fontSize={50} fontWeight={700} fill={C.snow} letterSpacing={3}>ALEUTIAN ISLANDS</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Chain;
