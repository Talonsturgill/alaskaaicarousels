import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, lamp, plate} from './V148Kit';
import {CHAIN_DY} from './V148Cover';
import {Fig} from './V148Fig';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Ring: React.FC<{x: number; y: number; r: number; k: number; dash: number; spin?: number; ai?: boolean}> = ({x, y, r, k, dash, spin = 0, ai}) => {
  const circ = 2 * Math.PI * r;
  const da = dash > 0 ? `${circ / 18 * (1 - 0.45 * dash)} ${circ / 18 * 0.45 * dash + 0.001}` : undefined;
  return (
    <g opacity={k} transform={`translate(${x} ${y}) scale(${0.6 + 0.4 * k}) translate(${-x} ${-y})`}>
      <circle cx={x} cy={y} r={r} fill="none" stroke={ai ? C.gold : C.silver} strokeWidth={ai ? 6 : 4} strokeDasharray={da}
        strokeDashoffset={spin} />
      {ai ? <text x={x} y={y + 17} textAnchor="middle" fontFamily={MONO} fontSize={48} fontWeight={800} fill={C.gold}>AI</text> : null}
    </g>
  );
};

// The plan lists five EM projects; the AI one is the fifth and last (C65, C67), so it is the rightmost ring.
// s6-a: the five land left to right, the fifth on "five"; it is named on "projects"; the official presents the
// row on "NOAA". s6-b, the payoff: the plan's clause lands under the rings on "pending" and every ring turns
// dashed; it holds past the last word, then a hard match cut on the beat returns to frame 0.
const V148Rings: React.FC<Props> = ({film, shot, frame}) => {
  const fiveF = wf(film, 'l6', 'five');
  if (shot.shot_id === 's6-a') {
    const projF = wf(film, 'l6', 'projects');
    const noaaF = wf(film, 'l6', 'NOAA');
    const name = landK(frame, projF, 0.2);
    const pres = landK(frame, noaaF, 0.35);
    const XS = [190, 310, 430, 550, 670];
    const L = lamp(frame, {id: 'r6a', px: 470, py: 240, len: 50, amp: 20, period: 3.2, r: 600, op: 0.22, color: '#CFE6FF'});
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: '#1E3330', overflow: 'hidden'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          {Array.from({length: 30}).map((_, i) => (
            <line key={i} x1={-100} y1={200 + i * 40} x2={1180} y2={200 + i * 40} stroke={C.silver} strokeWidth={0.8} opacity={0.07} />
          ))}
          <rect x={110} y={330} width={800} height={560} fill="#0B1520" stroke={C.furn} strokeWidth={2} />
        </svg>
        {L.glow}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <text x={150} y={420} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.text2}>FIVE EM PROJECTS</text>
          <text x={150} y={476} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.text2}>IN THE 2027 PLAN</text>
          {XS.map((x, i) => {
            const k = landK(frame, fiveF - sec(0.09) * (4 - i), 0.18, EASE.decel);
            return <Ring key={i} x={x} y={610} r={52} k={k} dash={0} ai={i === 4} />;
          })}
          {/* the official at the board's edge opens her hand toward the row on "NOAA" */}
          <Fig id="nm6" x={985} y={1110} s={1.16} face={-1}
            pose={{tie: true, breath: frame, stance: 0.4, lean: 2 + 6 * pres, head: -4 + 10 * pres, turn: 0.6,
              lS: 10 + 50 * pres, lE: 30 - 20 * pres, rS: 6, rE: 14, coat: '#121E2B'}} />
        </svg>
        {L.body}
      </div>
    );
  }
  // s6-b, the payoff hold, then the hard match cut into frame 0
  // One signal per word (plan 5). "pending": only the clause lands, with the chime. "availability": the five rings
  // turn dashed and start to turn. "staff": the official lowers her hand and drops her eyes to the clause.
  // "resources": the underline. Each change sits at least 6 frames from the next.
  const avF = wf(film, 'l6', 'availability');
  const penF = wf(film, 'l6', 'pending');
  const staffF = wf(film, 'l6', 'staff');
  const resF = wf(film, 'l6', 'resources');
  const drop = landK(frame, staffF, 0.3);
  const cl = landK(frame, penF, 0.22);
  const dash = fromK(frame, avF, 0.4);
  const spin = frame >= avF ? -(frame - avF) * 2.4 : 0; // the dashed rings turn like a wait: pending
  const breathe = 1 + 0.008 * Math.sin((frame - shot.from) / 18);
  const XS = [180, 325, 470, 615, 760];
  const LP = lamp(frame, {id: 'r6b', px: 470, py: 120, len: 80, amp: 20, period: 3.2, r: 640, op: 0.2});
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      {/* the payoff sits on frame 0's own engraved chart, dimmed, so the replay opens on the same ground */}
      <div style={{position: 'absolute', left: 0, top: CHAIN_DY, width: 1080, height: 1920}}>
        {plate('chain', frame, {cx: 700, cy: 840, key: 'r6b', dim: 0.15})}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="r6top" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={C.plate} stopOpacity={1} />
            <stop offset="1" stopColor={C.plate} stopOpacity={0} />
          </linearGradient>
        </defs>
        <rect x={0} y={0} width={1080} height={1240} fill={C.plate} opacity={0.3} />
        <rect x={0} y={0} width={1080} height={300} fill="url(#r6top)" />
        <text x={150} y={400} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.text2}>EM PROJECTS, 2027 PLAN</text>
        <g transform={`translate(470 550) scale(${breathe}) translate(-470 -550)`}>
          {XS.map((x, i) => <Ring key={i} x={x} y={550} r={60} k={1} dash={dash} spin={spin} ai={i === 4} />)}
        </g>
        <g opacity={cl} transform={`translate(0 ${(1 - cl) * 18})`}>
          <text x={150} y={770} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.snow}>"PENDING</text>
          <text x={150} y={846} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.snow}>AVAILABILITY OF</text>
          <text x={150} y={922} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.snow}>STAFF RESOURCES"</text>
          <line x1={150} y1={960} x2={150 + 646 * fromK(frame, resF, 0.5)} y2={960} stroke={C.gold} strokeWidth={4} />
        </g>
        <Fig id="nm6b" x={968} y={1240} s={1.7} face={-1}
          pose={{tie: true, breath: frame, stance: 0.4, lean: 8 - 4 * drop, head: 6 - 22 * drop, turn: 0.6,
            lS: 25 - 27 * drop, lE: 10 + 6 * drop, rS: 6, rE: 14, coat: '#121E2B'}} />
      </svg>
      {LP.glow}
      {LP.body}
    </div>
  );
};
export default V148Rings;
