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
const TXT = 'AI = ALEUTIAN ISLANDS';

// s4-b: the footnote, already filled on "Aleutian", rides at the top while the camera pulls back to the same chain that sat
// unlabelled under frame 0. On "Islands" a leader runs from the footnote to the gazetteer point and the
// label lands there. Nothing is ringed or shaded: no claim says where the subarea's edge runs.
const V148Chain: React.FC<Props> = ({film, shot, frame}) => {
  const islF = wf(film, 'l4', 'Islands');
  const u = EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const s = 1.03 - 0.03 * u; // a slow creep back; the leader is the only motion that lands
  const lead = landK(frame, islF, 0.3);
  const lab = fromK(frame, islF, 0.2);
  const ex = OX + (PX - OX) * s, ey = OY + (PY - OY) * s;
  const lx = 280, ly = 330; // the leader drops from the top of frame, where the page's footnote was
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: `${OX}px ${OY}px`}}>
        <div style={{position: 'absolute', left: 0, top: CHAIN_DY, width: 1080, height: 1920}}>
          {plate('chain', frame, {cx: PX, cy: PY - CHAIN_DY, key: 'ch'})}
        </div>
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        {/* the plate's top edge fades into the ground (no hard band), as on the payoff */}
        <defs>
          <linearGradient id="chtop" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.plate} stopOpacity={1} />
            <stop offset="0.35" stopColor={C.plate} stopOpacity={1} />
            <stop offset="1" stopColor={C.plate} stopOpacity={0} />
          </linearGradient>
        </defs>
        <rect x={0} y={0} width={1080} height={300} fill="url(#chtop)" />
        {/* the footnote from the notice rides at the top: the leader's source */}
        <rect x={124} y={252} width={640} height={78} fill={C.plate} stroke={C.gold} strokeWidth={2} />
        <text x={146} y={308} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.snow}><tspan fill={C.gold}>AI</tspan>{TXT.slice(2)}</text>
        {lead > 0 ? <line x1={lx} y1={ly} x2={lx + (ex - lx) * lead} y2={ly + (ey - ly) * lead} stroke={C.gold} strokeWidth={3} /> : null}
        {lead >= 1 ? <circle cx={ex} cy={ey} r={9} fill={C.snow} stroke={C.gold} strokeWidth={3} /> : null}
        <g opacity={lab} transform={`translate(0 ${(1 - lab) * 12})`}>
          <rect x={ex + 18} y={ey - 4} width={500} height={70} fill={C.plate} opacity={0.82} />
          <text x={ex + 30} y={ey + 50} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.snow}>ALEUTIAN ISLANDS</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Chain;
