import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, wf} from './V148Kit';
import {NightSea} from './V148Fig';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-b, close on the buyer: the 2027 bill drops into the hand on "eight", its due date printed on its face.
const V148Invoice: React.FC<Props> = ({film, shot, frame}) => {
  const eightF = wf(film, 'l3', 'eight');
  const fall = EASE.accel(clamp01((frame - (eightF - sec(0.35))) / sec(0.35)));
  const t = Math.max(0, (frame - eightF) / 30);
  const dip = frame >= eightF ? 18 * Math.exp(-t * 7) * Math.cos(t * 20) : 0;
  const ey = -300 + (600 - -300) * fall + dip;
  const caught = frame >= eightF;
  const lean = 4 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <NightSea frame={frame} horizon={980} id="inv" top="#6F8FAE" low="#C9B48E" sea="#2A3E52" line={0.5} />
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        {/* the buyer's sleeve and gloved hand reach up from the bottom of frame and take the envelope */}
        <g transform={`translate(-110 ${30 + (caught ? dip * 0.6 : 30 * (1 - fall))})`}>
          <path d="M120 1300 L260 1300 L470 1010 L410 960 Z" fill={C.silver} />
          <path d="M128 1296 L254 1296 L462 1012 L412 970 Z" fill="#0E1A27" />
          <path d="M406 1000 Q380 940 420 918 L500 912 Q530 916 528 944 L520 1010 Q470 1040 430 1024 Z" fill="#0E1A27" stroke={C.silver} strokeWidth={4} strokeLinejoin="round" />
        </g>
        <g transform={`translate(340 ${ey}) rotate(${-6 + 6 * fall})`}>
          <rect x={0} y={0} width={520} height={380} fill={C.paper} stroke={C.lip} strokeWidth={3} />
          <path d="M0 0 L260 150 L520 0" fill="none" stroke="#9aa5ad" strokeWidth={3} />
          <text x={34} y={226} fontFamily={MONO} fontSize={30} fontWeight={700} fill={C.ink}>INVOICE, 2027 FEE</text>
          <rect x={30} y={248} width={460} height={58} fill="none" stroke="#7a1f1f" strokeWidth={3} />
          <text x={260} y={288} textAnchor="middle" fontFamily={MONO} fontSize={28} fontWeight={800} fill="#7a1f1f">DUE BY FEBRUARY 15TH, 2028</text>
        </g>
        <g transform={`translate(-110 ${30 + (caught ? dip * 0.6 : 30 * (1 - fall))})`}>
          <path d="M498 914 Q540 890 560 930 L540 956 Q520 962 506 950 Z" fill="#0E1A27" stroke={C.silver} strokeWidth={4} strokeLinejoin="round" />
        </g>
      </svg>
    </div>
  );
};
export default V148Invoice;
