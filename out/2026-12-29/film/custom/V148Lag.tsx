import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, wf, lamp} from './V148Kit';
import {Fig, NightSea} from './V148Fig';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-a: the year drawn to scale, day 0 January 1st, 2027 at the left, the invoice tick at day 379 (January
// 15th, 2028) near the right. The buyer sits on a crate under the far end, where the bill will arrive. One
// motion at a time: he checks his watch on "bill"; the 2027 band starts filling on "waits"; the bill leaves
// on "invoices" and lands at the tick on "January", where the date lands in 90 px.
const X0 = 150, X1 = 870;
const dx = (day: number) => X0 + ((X1 - X0) * day) / 410;
const TY = 600;

const V148Lag: React.FC<Props> = ({film, shot, frame}) => {
  const billF = wf(film, 'l2', 'bill');
  const waitsF = wf(film, 'l2', 'waits');
  const invF = wf(film, 'l2', 'invoices');
  const janF = wf(film, 'l2', 'January');
  const check = landK(frame, billF, 0.3);
  const checkOff = fromK(frame, janF, 0.4);
  const watch = check; // he keeps his eyes on the watch: no swap back
  const fill = EASE.inOut(clamp01((frame - waitsF) / Math.max(1, invF - sec(0.1) - waitsF)));
  const travel = EASE.inOut(clamp01((frame - invF) / Math.max(1, janF - invF)));
  const arrived = frame >= janF;
  const date = landK(frame, janF, 0.2);
  const ex = dx(0) + (dx(379) - dx(0)) * travel;
  const s = 1 + 0.02 * EASE.standard(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const L = lamp(frame, {show: true, id: 'lag', px: 420, py: 760, len: 120, amp: 20, period: 2.8, r: 520, op: 0.34});
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transform: `scale(${s})`, transformOrigin: '700px 900px'}}>
        <NightSea frame={frame} horizon={940} id="lag" />
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <path d="M-40 1080 L1120 1080 L1120 1920 L-40 1920 Z" fill="#0B141D" />
          <path d="M-40 1080 L1120 1080" stroke={C.lip} strokeWidth={1.5} opacity={0.6} />
          {/* a gallows post for the lamp, the crate, and the waiting buyer under the far end of the year */}
          <path d="M330 1080 L330 760 L420 760" fill="none" stroke="#3A4A55" strokeWidth={8} />
        </svg>
        {L.glow}
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <rect x={580} y={1077} width={306} height={173} fill="#13202B" stroke={C.lip} strokeWidth={2} />
          <line x1={580} y1={1163} x2={886} y2={1163} stroke={C.lip} strokeWidth={1} opacity={0.5} />
          {/* seated, elbows on knees, facing the start of the year; on "bill" he lifts his wrist and looks at it */}
          <Fig id="b1l" x={760} y={1250 - (frame >= waitsF ? 7 * Math.abs(Math.sin((frame - waitsF) / 2.2)) : 0)} s={1.8} face={-1}
            pose={{cap: true, sit: 1, breath: frame, lean: 22 - 8 * watch, head: -18 + 4 * watch - 2 * (1 - watch), turn: 0.3,
              lS: 52 + 62 * watch, lE: 70 + 40 * watch, rS: 40, rE: 64, item: 'none', watch: true}} />
        </svg>
        {L.body}
      </div>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        {/* the track */}
        <line x1={X0} y1={TY} x2={X1} y2={TY} stroke={C.furn} strokeWidth={3} />
        <line x1={dx(0)} y1={TY - 36} x2={dx(0)} y2={TY + 30} stroke={C.lip} strokeWidth={3} />
        <line x1={dx(410)} y1={TY - 20} x2={dx(410)} y2={TY + 20} stroke={C.furn} strokeWidth={2} />
        <rect x={X0} y={TY - 9} width={(dx(365) - X0) * fill} height={18} fill={C.gold} opacity={0.85} />
        <text x={X0} y={TY + 76} fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.text2} opacity={0.45 + 0.55 * fill}>2027 LANDINGS</text>
        {/* the date lands with the bill on "January" */}
        <g opacity={date} transform={`translate(0 ${(1 - date) * -20})`}>
          <line x1={dx(379)} y1={TY - 40} x2={dx(379)} y2={TY + 24} stroke={C.gold} strokeWidth={4} />
          <text x={880} y={338} textAnchor="end" fontFamily={MONO} fontSize={48} fontWeight={600} fill={C.snow}>INVOICES BY</text>
          <text x={880} y={430} textAnchor="end" fontFamily={SANS} fontSize={90} fontWeight={800} fill={C.gold}>JANUARY 15TH</text>
          <text x={880} y={520} textAnchor="end" fontFamily={SANS} fontSize={90} fontWeight={800} fill={C.gold}>2028</text>
        </g>
        {/* the bill */}
        {frame >= invF - sec(0.2) ? (
          <g transform={`translate(${ex - 34} ${TY - 24 - (arrived ? 0 : Math.abs(Math.sin(travel * Math.PI * 4)) * 10)})`}
            opacity={clamp01((frame - (invF - sec(0.2))) / sec(0.2))}>
            <rect x={0} y={0} width={68} height={46} fill={C.paper} stroke={C.lip} strokeWidth={2} />
            <path d="M0 0 L34 26 L68 0" fill="none" stroke="#8b979f" strokeWidth={2} />
          </g>
        ) : null}
      </svg>
    </div>
  );
};
export default V148Lag;
