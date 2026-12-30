import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, swingLight} from './V148Kit';
import {Fig} from './V148Fig';
import {CoverLayer} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Ring: React.FC<{x: number; y: number; r: number; k: number; dash: number; ai?: boolean}> = ({x, y, r, k, dash, ai}) => {
  const circ = 2 * Math.PI * r;
  const da = dash > 0 ? `${circ / 18 * (1 - 0.45 * dash)} ${circ / 18 * 0.45 * dash + 0.001}` : undefined;
  return (
    <g opacity={k} transform={`translate(${x} ${y}) scale(${0.6 + 0.4 * k}) translate(${-x} ${-y})`}>
      <circle cx={x} cy={y} r={r} fill="none" stroke={ai ? C.gold : C.silver} strokeWidth={ai ? 6 : 4} strokeDasharray={da} />
      {ai ? <text x={x} y={y + 13} textAnchor="middle" fontFamily={MONO} fontSize={36} fontWeight={800} fill={C.gold}>AI</text> : null}
    </g>
  );
};

// s6-a, from above: the plan's five EM projects land as five hollow rings, the fifth on "five"; the AI one is
// named; the official presents them on "NOAA". s6-b, the payoff: the plan's own clause lands under the rings
// on "pending" and every ring turns dashed. It holds through "resources", then settles into frame 0.
const V148Rings: React.FC<Props> = ({film, shot, frame}) => {
  const fiveF = wf(film, 'l6', 'five');
  if (shot.shot_id === 's6-a') {
    const projF = wf(film, 'l6', 'projects');
    const noaaF = wf(film, 'l6', 'NOAA');
    const name = fromK(frame, projF, 0.25);
    const pres = landK(frame, noaaF, 0.35);
    const XS = [200, 335, 470, 605, 740];
    const rot = 2 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: '#1E3330', overflow: 'hidden'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <g transform={`rotate(${rot} 540 700)`}>
            {Array.from({length: 30}).map((_, i) => (
              <line key={i} x1={-100} y1={200 + i * 40} x2={1180} y2={200 + i * 40} stroke={C.silver} strokeWidth={0.8} opacity={0.07} />
            ))}
            <rect x={110} y={330} width={860} height={560} fill="#0B1520" stroke={C.furn} strokeWidth={2} />
          </g>
          <text x={150} y={400} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.text2}>EM PROJECTS NMFS INTENDS</text>
          <text x={150} y={446} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.text2}>TO SUPPORT IN 2027</text>
          {XS.map((x, i) => {
            const k = landK(frame, fiveF - sec(0.09) * (4 - i), 0.18, EASE.decel);
            return <Ring key={i} x={x} y={600} r={54} k={k} dash={0} ai={i === 2} />;
          })}
          <g opacity={name} transform={`translate(0 ${(1 - name) * 12})`}>
            <line x1={470} y1={660} x2={470} y2={700} stroke={C.gold} strokeWidth={3} />
            <text x={470} y={748} textAnchor="middle" fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.gold}>AI TOOLS FOR EM VIDEO</text>
          </g>
          <Fig id="nm6" x={880} y={1110} s={1.2} face={-1}
            pose={{tie: true, head: 4, rS: 40 + 70 * pres, rE: 20 - 10 * pres, lS: -6, lE: 6, coat: '#121E2B'}} />
        </svg>
        {swingLight(frame, {id: 'r6a', cx: 470, cy: 650, amp: 300, op: 0.22, color: '#CFE6FF', period: 2.4})}
      </div>
    );
  }
  // s6-b, the payoff hold and the settle into frame 0
  const penF = wf(film, 'l6', 'pending');
  const resF = wf(film, 'l6', 'resources');
  const lastF = shot.from + shot.dur;
  const cl = landK(frame, penF, 0.22);
  const dash = fromK(frame, penF, 0.5);
  const outK = EASE.inOut(clamp01((frame - (lastF - sec(0.72))) / sec(0.28)));
  const loopK = EASE.inOut(clamp01((frame - (lastF - sec(0.42))) / sec(0.36)));
  const breathe = 1 + 0.01 * Math.sin((frame - shot.from) / 18);
  const XS = [180, 325, 470, 615, 760];
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: '#070D14', overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}} opacity={1 - outK}>
        {Array.from({length: 30}).map((_, i) => (
          <line key={i} x1={-100} y1={200 + i * 40} x2={1180} y2={200 + i * 40} stroke={C.silver} strokeWidth={0.8} opacity={0.07} />
        ))}
        <text x={150} y={380} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.text2}>2027 EM PROJECTS, NMFS PLAN</text>
        <g transform={`translate(470 540) scale(${breathe}) translate(-470 -540)`}>
          {XS.map((x, i) => <Ring key={i} x={x} y={540} r={60} k={1} dash={dash} ai={i === 2} />)}
        </g>
        <g opacity={cl} transform={`translate(0 ${(1 - cl) * 18})`}>
          <text x={150} y={760} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.snow}>"PENDING</text>
          <text x={150} y={836} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.snow}>AVAILABILITY OF</text>
          <text x={150} y={912} fontFamily={SANS} fontSize={64} fontWeight={800} fill={C.snow}>STAFF RESOURCES"</text>
          <line x1={150} y1={950} x2={150 + 560 * fromK(frame, resF, 0.5)} y2={950} stroke={C.gold} strokeWidth={4} />
        </g>
      </svg>
      {swingLight(frame, {id: 'r6b', cx: 470, cy: 640, amp: 280, op: 0.2 * (1 - outK), color: '#FFE2A8', period: 2.8})}
      {loopK > 0 ? (
        <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, opacity: loopK}}>
          <CoverLayer film={film} frame={frame} fill={0} />
        </div>
      ) : null}
    </div>
  );
};
export default V148Rings;
