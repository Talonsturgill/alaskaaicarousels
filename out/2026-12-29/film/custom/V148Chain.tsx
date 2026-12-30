import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, fromK, landK, plate, wf} from './V148Kit';
import {CHAIN_DY} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
// Aleutian Islands, the gazetteer point through this plate's projection (map_chain.json), map origin (0, CHAIN_DY)
const PX = 280.65, PY = 953.23 + CHAIN_DY;
const OX = 540, OY = 980;
const TXT = 'AI = ALEUTIAN ISLANDS SUBAREA';

// s4-b: the blank fills on the cut ("Aleutian"), and the camera pulls back to the same chain that sat
// unlabelled under frame 0. On "Islands" a leader runs from the footnote to the gazetteer point and the
// label lands there. Nothing is ringed or shaded: no claim says where the subarea's edge runs.
const V148Chain: React.FC<Props> = ({film, shot, frame}) => {
  const islF = wf(film, 'l4', 'Islands');
  const subF = wf(film, 'l4', 'subarea');
  const u = EASE.decel(clamp01((frame - shot.from) / Math.max(1, subF - shot.from)));
  const s = 1.18 - 0.18 * u;
  const n = Math.round(TXT.length * clamp01((frame - shot.from) / sec(0.35)));
  const lead = landK(frame, islF, 0.3);
  const lab = fromK(frame, islF, 0.2);
  const ex = OX + (PX - OX) * s, ey = OY + (PY - OY) * s;
  const lx = 300, ly = 486;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: `${OX}px ${OY}px`}}>
        <div style={{position: 'absolute', left: 0, top: CHAIN_DY, width: 1080, height: 1920}}>
          {plate('chain', frame, {cx: PX, cy: PY - CHAIN_DY, key: 'ch'})}
        </div>
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <rect x={124} y={330} width={772} height={156} fill={C.paper} />
        <text x={150} y={376} fontFamily={MONO} fontSize={26} fontWeight={700} fill="#4b5964">FEE NOTICE, TABLE 1 FOOTNOTE</text>
        <text x={150} y={446} fontFamily={MONO} fontSize={40} fontWeight={800} fill={C.ink}>{TXT.slice(0, n)}</text>
        <rect x={150} y={410} width={76} height={48} fill={C.gold} opacity={0.35} />
        {lead > 0 ? <line x1={lx} y1={ly} x2={lx + (ex - lx) * lead} y2={ly + (ey - ly) * lead} stroke={C.gold} strokeWidth={3} /> : null}
        {lead >= 1 ? <circle cx={ex} cy={ey} r={9} fill={C.snow} stroke={C.gold} strokeWidth={3} /> : null}
        <g opacity={lab} transform={`translate(0 ${(1 - lab) * 12})`}>
          <rect x={ex + 18} y={ey - 2} width={410} height={58} fill={C.plate} opacity={0.8} />
          <text x={ex + 30} y={ey + 42} fontFamily={MONO} fontSize={40} fontWeight={700} fill={C.snow} letterSpacing={1}>ALEUTIAN ISLANDS</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Chain;
