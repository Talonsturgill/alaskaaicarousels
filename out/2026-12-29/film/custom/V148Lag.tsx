import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, fromK, landK, wf, swingLight} from './V148Kit';
import {Fig, NightSea} from './V148Fig';
import {FindBar} from './V148Cover';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-a: the year drawn to scale. Day 0 is January 1st, 2027 and day 410 is February 15th, 2028, so the
// invoice tick (day 379) sits far right and the due tick a month after it. The buyer waits on a crate and
// checks the time on "waits"; the bill leaves on "invoices" and reaches the invoice tick on "January".
const X0 = 136, X1 = 880;
const dx = (day: number) => X0 + ((X1 - X0) * day) / 410;
const TY = 560;

const V148Lag: React.FC<Props> = ({film, shot, frame}) => {
  const waitsF = wf(film, 'l3', 'waits');
  const invF = wf(film, 'l3', 'invoices');
  const janF = wf(film, 'l3', 'January');
  const look = landK(frame, waitsF, 0.35);
  const fill = EASE.inOut(clamp01((frame - waitsF) / Math.max(1, janF - sec(0.5) - waitsF)));
  const travel = EASE.inOut(clamp01((frame - invF) / Math.max(1, janF - invF)));
  const arrived = frame >= janF;
  const tick = fromK(frame, janF, 0.25);
  const ex = dx(0) + (dx(379) - dx(0)) * travel;
  const up = landK(frame, janF, 0.3);
  const s = 1 + 0.025 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '520px 700px'}}>
        <NightSea frame={frame} horizon={900} id="lag" />
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <path d="M-40 1060 L1120 1060 L1120 1920 L-40 1920 Z" fill="#0B141D" />
          <path d="M-40 1060 L1120 1060" stroke={C.lip} strokeWidth={1.5} opacity={0.6} />
          {/* the crate and the waiting buyer, under the far end of the year */}
          <rect x={250} y={960} width={150} height={100} fill="#13202B" stroke={C.lip} strokeWidth={2} />
          <Fig id="b1l" x={300} y={1060} s={1.0} face={1}
            pose={{cap: true, sit: 1, head: -10 + 24 * up, lS: 40 + 50 * look * (1 - up), lE: 90 * look * (1 - up), rS: 20 + 30 * up, rE: 30, item: 'none'}} />
        </svg>
      </div>
      {swingLight(frame, {id: 'lag', cx: 420, cy: 980, amp: 320, op: 0.32, period: 2.4})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <FindBar frame={frame} opacity={0.9} />
        {/* the track */}
        <line x1={X0} y1={TY} x2={X1} y2={TY} stroke={C.furn} strokeWidth={3} />
        <rect x={X0} y={TY - 9} width={(dx(365) - X0) * fill} height={18} fill={C.gold} opacity={0.85} />
        <line x1={dx(0)} y1={TY - 40} x2={dx(0)} y2={TY + 28} stroke={C.lip} strokeWidth={3} />
        <text x={X0} y={TY - 104} fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.snow}>JANUARY 1ST, 2027</text>
        <text x={X0} y={TY - 58} fontFamily={MONO} fontSize={30} fontWeight={600} fill={C.text2}>PRICES START</text>
        <text x={X0} y={TY + 56} fontFamily={MONO} fontSize={30} fontWeight={600} fill={C.text2} opacity={0.4 + 0.6 * fill}>2027 LANDINGS</text>
        {/* due date, a month after the invoices */}
        <line x1={dx(410)} y1={TY - 20} x2={dx(410)} y2={TY + 70} stroke={C.silver} strokeWidth={2} />
        <text x={884} y={TY + 116} textAnchor="end" fontFamily={MONO} fontSize={30} fontWeight={700} fill={C.lip}>FEBRUARY 15TH, 2028</text>
        <text x={884} y={TY + 156} textAnchor="end" fontFamily={MONO} fontSize={28} fontWeight={600} fill={C.text2}>FEES DUE</text>
        {/* invoice tick lands on "January" */}
        <g opacity={tick}>
          <line x1={dx(379)} y1={TY - 95} x2={dx(379)} y2={TY + 20} stroke={C.gold} strokeWidth={3} />
          <text x={884} y={TY - 150} textAnchor="end" fontFamily={MONO} fontSize={30} fontWeight={600} fill={C.snow}>INVOICES SENT BY</text>
          <text x={884} y={TY - 108} textAnchor="end" fontFamily={MONO} fontSize={34} fontWeight={700} fill={C.gold}>JANUARY 15TH, 2028</text>
        </g>
        {/* the bill */}
        {frame >= invF - sec(0.2) ? (
          <g transform={`translate(${ex - 30} ${TY - 20 - (arrived ? 0 : Math.abs(Math.sin(travel * Math.PI * 5)) * 10)})`}
            opacity={clamp01((frame - (invF - sec(0.2))) / sec(0.2))}>
            <rect x={0} y={0} width={60} height={40} fill={C.paper} stroke={C.lip} strokeWidth={2} />
            <path d="M0 0 L30 22 L60 0" fill="none" stroke="#8b979f" strokeWidth={2} />
          </g>
        ) : null}
      </svg>
    </div>
  );
};
export default V148Lag;
