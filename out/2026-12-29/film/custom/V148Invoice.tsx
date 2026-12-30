import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-b, close and low on the buyer's raised hand: the 2027 bill drops into it on "eight", its due date
// printed in 90 px on its face. It drops from inside the safe area, so no text ever crosses y 240.
const V148Invoice: React.FC<Props> = ({film, shot, frame}) => {
  const eightF = wf(film, 'l2', 'eight');
  // the envelope flutters down from the top of frame through the shot and drops the last stretch into the glove on "eight"
  const fall = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, eightF - shot.from)));
  const show = clamp01((frame - shot.from) / sec(0.12));
  const flut = frame < eightF ? (1 - fall) : 0;
  const t = Math.max(0, (frame - eightF) / 30);
  const dip = frame >= eightF ? 16 * Math.exp(-t * 7) * Math.cos(t * 20) : 0;
  const ey = 250 + (470 - 250) * fall + dip;
  const caught = frame >= eightF;
  const hand = caught ? dip * 0.6 : 26 * (1 - fall);
  const drift = (frame - shot.from) / 30;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0, transform: `scale(1.06) translate(${-6 * drift}px, 0)`, transformOrigin: '540px 960px'}}>
        {/* close on the dock beside the buyer's crate: planks run away from the lens, the piling and the notice post behind */}
        <rect x={0} y={0} width={1080} height={1920} fill="#0B141D" />
        {Array.from({length: 26}).map((_, i) => (
          <g key={i}>
            <rect x={-40} y={i * 76} width={1160} height={70} fill={i % 2 ? '#15212C' : '#121D27'} />
            <line x1={-40} y1={i * 76} x2={1120} y2={i * 76} stroke={C.silver} strokeWidth={1.2} opacity={0.25} />
            <circle cx={120 + (i * 137) % 820} cy={i * 76 + 35} r={4} fill={C.silver} opacity={0.35} />
          </g>
        ))}
        <rect x={40} y={980} width={300} height={300} fill="#1A2731" stroke={C.lip} strokeWidth={3} />
        <line x1={40} y1={1130} x2={340} y2={1130} stroke={C.lip} strokeWidth={1.5} opacity={0.5} />
      </svg>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        {/* sleeve and an open work glove reach up from the bottom of frame, fingers spread to take the envelope */}
        <g transform={`translate(0 ${40 + hand})`}>
          <path d="M600 2000 L860 2000 L700 1040 L600 1040 Z" fill={C.silver} />
          <path d="M608 1996 L852 1996 L694 1046 L606 1046 Z" fill="#0E1A27" />
          <rect x={592} y={1010} width={116} height={40} rx={8} fill="#3A2E22" stroke={C.silver} strokeWidth={3} />
          <path d="M600 1014 Q590 960 604 930 L700 930 Q714 960 704 1014 Z" fill="#5B4A36" stroke={C.silver} strokeWidth={3} />
          {[0, 1, 2, 3].map((i) => (
            <rect key={i} x={606 + i * 24} y={caught ? 900 : 872} width={20} height={caught ? 48 : 70} rx={10} fill="#5B4A36" stroke={C.silver} strokeWidth={3} />
          ))}
          <rect x={560} y={caught ? 930 : 944} width={52} height={22} rx={11} fill="#5B4A36" stroke={C.silver} strokeWidth={3}
            transform={`rotate(${caught ? -30 : -55} 600 950)`} />
        </g>
        <g opacity={show} transform={`translate(${130 + 46 * flut * Math.sin((frame - shot.from) / 5)} ${ey}) rotate(${-4 + 4 * fall + 9 * flut * Math.sin((frame - shot.from) / 4)} 385 260)`}>
          <rect x={0} y={0} width={770} height={540} fill={C.paper} stroke={C.lip} strokeWidth={3} />
          <path d="M0 0 L385 120 L770 0" fill="none" stroke="#9aa5ad" strokeWidth={3} />
          <text x={28} y={210} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.ink}>INVOICE</text>
          <text x={28} y={300} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.ink}>2027 FEE</text>
          <rect x={430} y={250} width={300} height={260} rx={130} fill="none" stroke="#7a1f1f" strokeWidth={5} transform="rotate(-8 580 380)" />
          <text x={580} y={410} textAnchor="middle" fontFamily={SANS} fontSize={90} fontWeight={800} fill="#7a1f1f" transform="rotate(-8 580 380)">2028</text>
        </g>
      </svg>
    </div>
  );
};
export default V148Invoice;
