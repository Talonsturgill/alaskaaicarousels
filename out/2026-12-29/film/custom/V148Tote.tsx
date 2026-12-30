import React from 'react';
import {EASE, clamp01, settle, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, wf} from './V148Kit';
import {Sablefish} from './V148Fig';
import {FindBar} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-b, straight down into a tote of whole sablefish: the price seats on "three", and on "round" a silver
// line runs around one whole fish, head and tail, because round weight is the whole fish.
const V148Tote: React.FC<Props> = ({film, shot, frame}) => {
  const threeF = wf(film, 'l2', 'three');
  const roundF = wf(film, 'l2', 'round');
  const u = clamp01((frame - (threeF - sec(0.22))) / sec(0.22));
  const card = {o: clamp01(u * 2), y: (1 - settle(u)) * -70};
  const ring = fromK(frame, roundF, 0.4);
  const rot = -1.5 + 3 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const per = 2 * (420 + 120);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: '#3A342A', overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`rotate(${rot} 540 880)`}>
          {/* dock planks seen from above */}
          {Array.from({length: 12}).map((_, i) => (
            <rect key={i} x={-200} y={300 + i * 120} width={1480} height={114} fill={i % 2 ? "#4A4236" : "#544A3C"} stroke="#2A251E" strokeWidth={3} />
          ))}
          {/* the tote */}
          <rect x={150} y={560} width={780} height={540} rx={26} fill="#0E1B26" stroke={C.lip} strokeWidth={4} />
          <rect x={180} y={590} width={720} height={480} rx={16} fill="#09131B" stroke={C.furn} strokeWidth={2} />
          <Sablefish x={540} y={690} s={1.4} rot={-2} />
          <Sablefish x={520} y={830} s={1.4} rot={3} />
          <Sablefish x={560} y={970} s={1.4} rot={-1} />
          {ring > 0 ? (
            <rect x={540 - 290} y={830 - 70} width={580} height={140} rx={60} fill="none" stroke={C.snow} strokeWidth={4}
              strokeDasharray={`${per * ring} ${per}`} transform={`rotate(3 520 830)`} />
          ) : null}
        </g>
      </svg>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <FindBar frame={frame} opacity={0.9} />
        {/* halibut stays in its own box, on its own basis */}
        <rect x={124} y={350} width={300} height={150} fill="#0A1520" stroke={C.furn} strokeWidth={2} />
        <text x={144} y={396} fontFamily={MONO} fontSize={30} fontWeight={700} fill={C.text2}>HALIBUT $9.05</text>
        <text x={144} y={436} fontFamily={MONO} fontSize={24} fontWeight={600} fill={C.lip}>HEADED AND GUTTED</text>
        <text x={144} y={470} fontFamily={MONO} fontSize={24} fontWeight={600} fill={C.lip}>WEIGHT</text>
        <g opacity={card.o} transform={`translate(0 ${card.y})`}>
          <rect x={470} y={330} width={420} height={230} fill="#0A1520" stroke={C.silver} strokeWidth={3} />
          <text x={494} y={380} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.text2} letterSpacing={2}>SABLEFISH</text>
          <text x={494} y={480} fontFamily={SANS} fontSize={100} fontWeight={800} fill={C.snow} letterSpacing={-3}>$2.33</text>
          <text x={494} y={530} fontFamily={MONO} fontSize={24} fontWeight={600} fill={C.lip}>ROUND WEIGHT, ALASKA-WIDE</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Tote;
