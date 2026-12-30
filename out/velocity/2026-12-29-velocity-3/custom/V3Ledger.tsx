import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, slam, wf} from './V3Kit';
import {Ground, Holder, Illo, Room, Stamp, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// The score board: the six forecast cards pinned in six columns against one white line, the paper's baseline.
// Direction only, never a size: the claims give California no per-model numbers, so every card sits the same
// fixed step below (California) or above (Alaska) the line.
// s2b California 2019 to 2026: the cards fly up into their columns from below (carrying the lift from s2a), and on
//     "lost" all six drop below the line and turn red; SIX OF SIX BELOW stamps on "main"; the line is named on "baseline".
// s3b Alaska 2019 to 2026: the cards rise from below and settle just above the same line on "baseline"; ZERO WEIGHTS
//     REFIT on "retraining"; the lens lands on the primary model's card on "sliver"; its ROC pair seats after it.
const LINE = 700, CW = 92, CH = 120, STEP = 14;
export const COLX = [205, 327, 449, 571, 693, 815];

const Head: React.FC<{x: number; y: number; nn: boolean}> = ({x, y, nn}) =>
  nn ? (
    <g transform={`translate(${x} ${y})`}>
      <polygon points="0,-24 21,-12 21,12 0,24 -21,12 -21,-12" fill="#17394B" stroke={C.ice} strokeWidth={3} />
      <circle cx={-8} cy={-5} r={4} fill={C.ice} /><circle cx={8} cy={-5} r={4} fill={C.ice} /><circle cx={0} cy={8} r={4} fill={C.ice} />
    </g>
  ) : (
    <g transform={`translate(${x} ${y})`}>
      <circle r={22} fill={C.skin} stroke={C.ink} strokeWidth={3} />
      <path d="M-22 -3 Q-20 -24 0 -24 Q20 -24 22 -3 Q11 -13 -22 -3 Z" fill={C.ink} />
    </g>
  );

const Card: React.FC<{cx: number; top: number; nn: boolean; mode: number; ak: boolean}> = ({cx, top, nn, mode, ak}) => {
  // mode 0: the forecast card as carried; 1: marked (red below in California, gold above in Alaska)
  const base = nn ? '#3C8DB5' : '#B7853F';
  const fill = mode > 0.5 ? (ak ? C.gold : C.red) : C.paper;
  return (
    <g transform={`translate(${cx - CW / 2} ${top})`}>
      <rect x={-4} y={-14} width={CW + 8} height={14} rx={3} fill="#1E3445" />
      <circle cx={CW / 2} cy={-7} r={6} fill={C.snow} />
      <rect x={0} y={0} width={CW} height={CH} rx={6} fill={fill} stroke={C.ink} strokeWidth={3} />
      {mode > 0.5 ? (
        ak ? <path d={`M${CW / 2 - 26} 84 L${CW / 2 + 26} 84 L${CW / 2} 36 Z`} fill={C.ink} />
           : <path d={`M${CW / 2 - 26} 36 L${CW / 2 + 26} 36 L${CW / 2} 84 Z`} fill={C.paper} />
      ) : (
        [0, 1, 2, 3].map((i) => <rect key={i} x={14 + i * 18} y={CH - 16 - (18 + i * 14)} width={12} height={18 + i * 14} fill={base} />)
      )}
    </g>
  );
};

const V3Ledger: React.FC<Props> = ({film, shot, frame}) => {
  const ak = shot.shot_id === 's3b';
  const enter = EASE.decel(clamp01((frame - shot.from) / 11));
  const rows: React.ReactNode[] = [];
  let extra: React.ReactNode = null;
  let lensNode: React.ReactNode = null;
  if (!ak) {
    const lF = wf(film, 'l2', 'lost');
    const mF = wf(film, 'l2', 'main');
    const bF = wf(film, 'l2', 'baseline');
    const drop = landK(frame, lF, 0.25, EASE.accel);
    COLX.forEach((x, i) => {
      const neutral = LINE - CH / 2;
      const top = neutral + (1 - enter) * 620 + drop * (CH / 2 + STEP);
      rows.push(<g key={i}><Head x={x} y={480} nn={i >= 4} /><Card cx={x} top={top} nn={i >= 4} mode={frame >= lF - 2 ? 1 : 0} ak={false} /></g>);
    });
    const st = slam(frame, mF);
    const b = fromK(frame, bF, 0.3);
    extra = (
      <>
        <Stamp cx={510} cy={950} rot={-6} w={640} h={120} text="SIX OF SIX BELOW" size={72} o={st.o} s={st.s} />
        <g opacity={b}><Tag x={150} y={672} text="PAPER'S BASELINE" size={48} /></g>
      </>
    );
  } else {
    const bF = wf(film, 'l3', 'baseline');
    const rF = wf(film, 'l3', 'retraining');
    const sF = wf(film, 'l3', 'sliver');
    const rise = landK(frame, bF, Math.max(0.2, (bF - shot.from) / 30), EASE.decel);
    COLX.forEach((x, i) => {
      const above = LINE - STEP - CH;
      const top = above + (1 - rise) * 640;
      rows.push(<g key={i}><Head x={x} y={480} nn={i >= 4} /><Card cx={x} top={top} nn={i >= 4} mode={1} ak /></g>);
    });
    const r = fromK(frame, rF, 0.3);
    const lens = landK(frame, sF, 0.35, EASE.decel);
    const roc = fromK(frame, sF + 14, 0.3);
    const lx = COLX[0], ly = LINE - STEP / 2;
    const Z = 4;
    lensNode = (
      <g opacity={lens} transform={`translate(${lx} ${ly}) scale(${0.6 + 0.4 * lens}) translate(${-lx} ${-ly})`}>
        <circle cx={lx} cy={ly} r={104} fill={C.panel} />
        <clipPath id="lensc"><circle cx={lx} cy={ly} r={98} /></clipPath>
        <g clipPath="url(#lensc)">
          {/* four times: the card's lower edge, the step, then the line */}
          <rect x={lx - 140} y={ly - STEP / 2 * Z - 200} width={280} height={200} fill={C.gold} />
          <rect x={lx - 140} y={ly - STEP / 2 * Z - 12} width={280} height={12} fill={C.ink} />
          <rect x={lx - 140} y={ly + STEP / 2 * Z - 3 * Z} width={280} height={6 * Z} fill={C.snow} />
        </g>
        <circle cx={lx} cy={ly} r={104} fill="none" stroke={C.snow} strokeWidth={7} />
        <line x1={lx + 74} y1={ly + 74} x2={lx + 130} y2={ly + 130} stroke={C.snow} strokeWidth={14} strokeLinecap="round" />
      </g>
    );
    extra = (
      <>
        <g opacity={fromK(frame, bF + 2, 0.3)}><Tag x={370} y={790} text="PAPER'S BASELINE" size={48} color="#DDE3E8" /></g>
        <g opacity={r * (1 - fromK(frame, sF, 0.25))}><Tag x={510} y={930} text="ZERO WEIGHTS REFIT" size={56} anchor="middle" color={C.ice} /></g>
        <g opacity={roc}>
          <Tag x={510} y={880} text="ROC SCORE" size={48} anchor="middle" color={C.dim} plate={false} />
          <Tag x={150} y={945} text="BASELINE" size={48} color={C.snow} plate={false} />
          <text x={150} y={1060} textLength={330} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={100} fontWeight={800} fill={C.snow}>0.7634</text>
          <Tag x={530} y={945} text="PRIMARY MODEL" size={48} color={C.gold} plate={false} />
          <text x={540} y={1060} textLength={330} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={100} fontWeight={800} fill={C.gold}>0.7689</text>
        </g>
      </>
    );
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id={shot.shot_id} warm={!ak} />
        {/* below the square, in the tall frame only: the six stand on their ground and watch the board */}
        <Ground ak={ak} frame={frame} id={`w-${shot.shot_id}`} top={1330} />
        {COLX.map((x, i) => (
          <Holder key={i} id={`w${shot.shot_id}${i}`} x={x} y={1700} s={1.6} nn={i >= 4} sign="none" up={0}
            head={ak ? -8 : (frame >= wf(film, 'l2', 'lost') ? 14 : -8)} bob={Math.sin(frame / 9 + i) * 2} />
        ))}
        <g transform={push(frame, shot.from, shot.dur, 0.025, 510, LINE)}>
          <rect x={120} y={330} width={780} height={790} rx={18} fill={C.panel} stroke={C.line} strokeWidth={4} />
          <rect x={150} y={1120} width={30} height={260} fill="#2B3A47" />
          <rect x={840} y={1120} width={30} height={260} fill="#2B3A47" />
          {[0, 1, 2, 3, 4, 5].map((i) => <line key={i} x1={COLX[i]} y1={515} x2={COLX[i]} y2={880} stroke={C.line} strokeWidth={2} opacity={0.5} />)}
          <clipPath id={`board-${shot.shot_id}`}><rect x={120} y={330} width={780} height={790} rx={18} /></clipPath>
          <g clipPath={`url(#board-${shot.shot_id})`}>{rows}</g>
          <line x1={140} y1={LINE} x2={880} y2={LINE} stroke={C.snow} strokeWidth={6} />
          {lensNode}
        </g>
        <Tag x={510} y={412} text={ak ? 'ALASKA, 2019 TO 2026' : 'CALIFORNIA, 2019 TO 2026'} size={48} anchor="middle" plate={false} color={ak ? C.ice : C.sand} />
        {extra}
        <Illo />
      </svg>
    </div>
  );
};
export default V3Ledger;
