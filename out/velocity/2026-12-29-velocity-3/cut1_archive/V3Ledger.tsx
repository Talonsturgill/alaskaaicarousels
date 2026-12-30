import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, slam, wf} from './V3Kit';
import {Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// The ledger: one row per forecaster, one vertical line for the ETAS baseline.
// s2b California 2019 to 2026: the six bars run and stop short of the line on "lost" (red);
//     SIX OF SIX BELOW seats on "main"; the baseline line is named on "baseline".
// s3b Alaska 2019 to 2026: the six bars run and cross the same line by a sliver; ZERO WEIGHTS REFIT
//     on "retraining"; the lens lands on the sliver on "sliver"; the ROC pair seats after it.
const LX = 200, BASE = 760, Y0 = 520, DY = 92;
const CA = [82, 64, 110, 70, 96, 124];      // illustrative distance short of the line
const AK = [15, 11, 10, 9, 5, 5];           // illustrative sliver past the line (neural nets least)

const Head: React.FC<{x: number; y: number; nn: boolean}> = ({x, y, nn}) =>
  nn ? (
    <g transform={`translate(${x} ${y})`}>
      <polygon points="0,-22 19,-11 19,11 0,22 -19,11 -19,-11" fill="#17394B" stroke={C.ice} strokeWidth={3} />
      <circle cx={-7} cy={-5} r={3.5} fill={C.ice} /><circle cx={7} cy={-5} r={3.5} fill={C.ice} /><circle cx={0} cy={7} r={3.5} fill={C.ice} />
    </g>
  ) : (
    <g transform={`translate(${x} ${y})`}>
      <circle r={20} fill={C.skin} stroke={C.ink} strokeWidth={3} />
      <path d="M-20 -3 Q-18 -22 0 -22 Q18 -22 20 -3 Q10 -12 -20 -3 Z" fill={C.ink} />
    </g>
  );

const V3Ledger: React.FC<Props> = ({film, shot, frame}) => {
  const ak = shot.shot_id === 's3b';
  const keyF = ak ? wf(film, 'l3', 'sliver') : wf(film, 'l2', 'lost');
  const runStart = shot.from + 4;
  const runEnd = ak ? wf(film, 'l3', 'only') : keyF;
  const run = EASE.inOut(clamp01((frame - runStart) / Math.max(1, runEnd - runStart)));
  const lostK = ak ? 0 : landK(frame, keyF, 0.2);
  const lens = ak ? landK(frame, keyF, 0.35, EASE.decel) : 0;
  const rows = (ak ? AK : CA).map((d, i) => {
    const target = ak ? BASE + d : BASE - d;
    const x1 = LX + 70 + (target - LX - 70) * run;
    const col = ak ? (i >= 4 ? C.ice : C.gold) : lostK > 0.5 ? C.red : '#B9A27E';
    return (
      <g key={i}>
        <Head x={LX + 20} y={Y0 + i * DY} nn={i >= 4} />
        <rect x={LX + 70} y={Y0 + i * DY - 20} width={Math.max(0, x1 - LX - 70)} height={40} rx={6} fill={col} />
      </g>
    );
  });
  let extra: React.ReactNode = null;
  if (ak) {
    const rF = wf(film, 'l3', 'retraining');
    const r = fromK(frame, rF, 0.3);
    const roc = fromK(frame, keyF + 14, 0.3);
    const lx = BASE + 8, ly = Y0;
    extra = (
      <>
        <g opacity={r * (1 - roc)}><Tag x={540} y={1150} text="ZERO WEIGHTS REFIT" size={56} anchor="middle" color={C.ice} /></g>
        {/* the lens: the top row's tip at five times, centred on the baseline line */}
        <g opacity={lens} transform={`translate(${lx} ${ly}) scale(${0.6 + 0.4 * lens}) translate(${-lx} ${-ly})`}>
          <circle cx={lx} cy={ly} r={112} fill="#0A1520" />
          <clipPath id="lensc"><circle cx={lx} cy={ly} r={106} /></clipPath>
          <g clipPath="url(#lensc)">
            <rect x={lx - 200} y={ly - 100} width={200 + AK[0] * 5 - 8 * 5} height={200} fill={C.gold} />
            <line x1={lx - 8 * 5} y1={ly - 120} x2={lx - 8 * 5} y2={ly + 120} stroke={C.snow} strokeWidth={14} />
          </g>
          <circle cx={lx} cy={ly} r={112} fill="none" stroke={C.snow} strokeWidth={7} />
          <line x1={lx + 80} y1={ly + 80} x2={lx + 140} y2={ly + 140} stroke={C.snow} strokeWidth={14} strokeLinecap="round" />
        </g>
        <g opacity={roc}>
          <text x={150} y={1104} fontFamily={SANS} fontSize={48} fontWeight={700} fill={C.dim}>BASELINE ROC</text>
          <text x={150} y={1200} fontFamily={SANS} fontSize={96} fontWeight={800} fill={C.snow}>0.7634</text>
          <text x={540} y={1104} fontFamily={SANS} fontSize={48} fontWeight={700} fill={C.gold}>PRIMARY MODEL</text>
          <text x={540} y={1200} fontFamily={SANS} fontSize={96} fontWeight={800} fill={C.gold}>0.7689</text>
        </g>
      </>
    );
  } else {
    const mF = wf(film, 'l2', 'main');
    const bF = wf(film, 'l2', 'baseline');
    const st = slam(frame, mF);
    const b = fromK(frame, bF, 0.3);
    extra = (
      <>
        <g opacity={st.o} transform={`translate(520 ${Y0 + 2.5 * DY}) rotate(-6) scale(${st.s})`}>
          <rect x={-370} y={-72} width={740} height={124} rx={10} fill="#08111A" opacity={0.8} stroke={C.red} strokeWidth={7} />
          <text x={0} y={26} textAnchor="middle" fontFamily={SANS} fontSize={74} fontWeight={800} fill={C.red}>SIX OF SIX BELOW</text>
        </g>
        <g opacity={b}><Tag x={BASE} y={1150} text="ETAS BASELINE" size={56} anchor="middle" /></g>
      </>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id={shot.shot_id} warm={!ak} />
        <g transform={push(frame, shot.from, shot.dur, 0.03, BASE, Y0 + 2 * DY)}>
          <rect x={130} y={430} width={820} height={600} rx={16} fill={C.panel} stroke={C.line} strokeWidth={3} />
          <Tag x={170} y={395} text={ak ? 'ALASKA, 2019 TO 2026' : 'CALIFORNIA, 2019 TO 2026'} size={52} plate={false} color={ak ? C.ice : C.sand} />
          {rows}
          <line x1={BASE} y1={460} x2={BASE} y2={1000} stroke={C.snow} strokeWidth={6} />
        </g>
        {extra}
      </svg>
    </div>
  );
};
export default V3Ledger;
