import React from 'react';
import {EASE, clamp01, settle, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, swingLight} from './V148Kit';
import {Fig, Halibut, NightSea} from './V148Fig';
import {FindBar} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-a: the buyer lowers a headed and gutted halibut onto the dock scale on "nine"; the 2027 standard price
// card seats on "five"; on "gutted" a gold line traces the square cut where the head was.
const V148Scale: React.FC<Props> = ({film, shot, frame}) => {
  const nineF = wf(film, 'l2', 'nine');
  const fiveF = wf(film, 'l2', 'five');
  const gutF = wf(film, 'l2', 'gutted');
  const lower = landK(frame, nineF, 0.55, EASE.inOut);
  const u = clamp01((frame - (fiveF - sec(0.22))) / sec(0.22));
  const card = {o: clamp01(u * 2), y: (1 - settle(u)) * -70};
  const cut = fromK(frame, gutF, 0.35);
  // the needle swings when the fish lands and settles by the price
  const t = (frame - nineF) / 30;
  const needle = frame < nineF ? -60 : 38 - 60 * Math.exp(-t * 5) * Math.cos(t * 16);
  const fishY = 790 - 150 * (1 - lower);
  const enter = fromK(frame, shot.from, 0.3, EASE.decel);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <NightSea frame={frame} horizon={700} id="scale" top="#1A140E" low="#3A2A18" sea="#120E0A" line={0.2} />
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <defs><radialGradient id="lamp" cx="420" cy="560" r="520" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#8A6A3A" stopOpacity={0.55 + 0.05 * Math.sin(frame / 5)} /><stop offset="1" stopColor="#8A6A3A" stopOpacity={0} /></radialGradient></defs>
        <rect x={0} y={0} width={1080} height={1920} fill="url(#lamp)" />
      </svg>
      {swingLight(frame, {id: 'scale', cx: 420, cy: 700, amp: 280, op: 0.3, period: 2.2})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <path d="M-40 1000 L1120 1000 L1120 1920 L-40 1920 Z" fill="#0B141D" />
        <path d="M-40 1000 L1120 1000" stroke={C.lip} strokeWidth={1.5} opacity={0.6} />
        {/* dial scale: a hanging hook, the dial, and the pan */}
        <line x1={380} y1={300} x2={380} y2={520} stroke={C.silver} strokeWidth={4} />
        <circle cx={380} cy={590} r={78} fill="#0A1520" stroke={C.lip} strokeWidth={4} />
        {Array.from({length: 11}).map((_, i) => {
          const a = ((-120 + i * 24) * Math.PI) / 180;
          return <line key={i} x1={380 + 62 * Math.sin(a)} y1={590 - 62 * Math.cos(a)} x2={380 + 72 * Math.sin(a)} y2={590 - 72 * Math.cos(a)} stroke={C.silver} strokeWidth={2} />;
        })}
        <line x1={380} y1={590} x2={380 + 58 * Math.sin((needle * Math.PI) / 180)} y2={590 - 58 * Math.cos((needle * Math.PI) / 180)} stroke={C.gold} strokeWidth={4} strokeLinecap="round" />
        <circle cx={380} cy={590} r={7} fill={C.gold} />
        <line x1={380} y1={668} x2={260} y2={800 + 12 * lower} stroke={C.silver} strokeWidth={2} />
        <line x1={380} y1={668} x2={500} y2={800 + 12 * lower} stroke={C.silver} strokeWidth={2} />
        <path d={`M200 ${800 + 12 * lower} L560 ${800 + 12 * lower} L520 ${846 + 12 * lower} L240 ${846 + 12 * lower} Z`} fill="#13202B" stroke={C.lip} strokeWidth={3} />
        <Halibut x={380} y={fishY} s={0.78} rot={-4} headed />
        {cut > 0 ? (
          <g opacity={cut}>
            <line x1={380 - 117} y1={fishY - 48} x2={380 - 117} y2={fishY - 48 + 96 * cut} stroke={C.gold} strokeWidth={5} />
          </g>
        ) : null}
        {/* the buyer, whose hands lower the fish */}
        <Fig id="b1s" x={110} y={1110} s={1.3} face={1}
          pose={{cap: true, head: -18, rS: 120 - 40 * lower, rE: -30 + 20 * lower, lS: 100 - 30 * lower, lE: -20, lean: 6}} />
        {/* the 2027 standard price card */}
        <g opacity={card.o * enter} transform={`translate(0 ${card.y})`}>
          <rect x={560} y={380} width={330} height={330} fill="#0A1520" stroke={C.silver} strokeWidth={3} />
          <text x={584} y={432} fontFamily={MONO} fontSize={36} fontWeight={700} fill={C.text2} letterSpacing={2}>HALIBUT</text>
          <line x1={584} y1={452} x2={868} y2={452} stroke={C.furn} strokeWidth={1.5} />
          <text x={725} y={562} textAnchor="middle" fontFamily={SANS} fontSize={108} fontWeight={800} fill={C.snow} letterSpacing={-3}>$9.05</text>
          <text x={725} y={622} textAnchor="middle" fontFamily={MONO} fontSize={26} fontWeight={600} fill={C.lip}>HEADED AND GUTTED</text>
          <text x={725} y={668} textAnchor="middle" fontFamily={MONO} fontSize={26} fontWeight={600} fill={C.lip}>WEIGHT, ALASKA-WIDE</text>
        </g>
        <FindBar frame={frame} opacity={0.9} />
      </svg>
    </div>
  );
};
export default V148Scale;
