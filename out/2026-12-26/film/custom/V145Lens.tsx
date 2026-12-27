import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, Press, Room, at, pressTravel, rise, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1b: macro on one gold window. A press comes down from the start of the shot and stamps SEMS AUDIT on it on "audit".
const V145Lens: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const s = 1 + 0.06 * EASE.inOut(k);
  const tA = at(film, 'l1', 'audit');
  const tT = at(film, 'l1', 'three');
  const st = stamp(f, tA);
  const lab = rise(f, shot.from, 0.3); // on screen from the cut so it reads muted (the key for the gold window)
  const p = pressTravel(f, shot.from, tA, 0.3);
  const face = -80 + (700 - -80) * p;
  const glow = 0.85 + 0.15 * Math.sin(f / 5);
  const cells: React.ReactNode[] = [];
  // neighbours: this lens is window 15 (row 2, col 6); left and above are gold, right of col 7 on row 3 unlit
  for (let r = -2; r <= 2; r++) {
    for (let c = -2; c <= 2; c++) {
      const x = 540 + c * 430 - 180;
      const y = 640 + r * 430 - 180;
      const idx = (1 + r) * 10 + (5 + c);
      const lit = idx >= 0 && idx < 27;
      cells.push(
        <g key={`${r}${c}`}>
          <rect x={x - 26} y={y - 26} width={412} height={412} rx={40} fill="#0E171F" />
          <rect x={x} y={y} width={360} height={360} rx={30} fill={lit ? 'url(#v145gold)' : 'url(#v145lensoff)'} opacity={lit ? (r === 0 && c === 0 ? glow : 0.9) : 1} filter={lit ? 'url(#v145glow)' : undefined} />
          <path d={`M${x + 40} ${y + 50} Q${x + 180} ${y + 12} ${x + 320} ${y + 50}`} stroke="#fff" strokeOpacity={0.3} strokeWidth={10} fill="none" />
        </g>,
      );
    }
  }
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="console" f={f} glow={C.gold} />
      <g transform={`translate(540 640) scale(${s}) translate(-540 -640)`}>
        <rect x={-200} y={0} width={1480} height={1300} fill={C.steel} />
        {cells}
        {/* the audit stamp, ink on the steel above the lit lens */}
        <g opacity={st.o} transform={`translate(540 640) rotate(-7) scale(${st.s}) translate(-540 -640)`}>
          <rect x={360} y={570} width={360} height={140} rx={12} fill="none" stroke="#3A2600" strokeWidth={8} />
          <text x={540} y={632} textAnchor="middle" fontFamily={DISP} fontWeight={700} fontSize={50} letterSpacing={2} fill="#3A2600">SEMS</text>
          <text x={540} y={690} textAnchor="middle" fontFamily={DISP} fontWeight={700} fontSize={50} letterSpacing={2} fill="#3A2600">AUDIT</text>
        </g>
      </g>
      <Press x={540} face={face} w={360} color="#3A2600" />
      <g opacity={lab} transform={`translate(0 ${16 * (1 - lab)})`}>
        <rect x={120} y={960} width={840} height={110} rx={12} fill="#0A141E" opacity={0.9} />
        <text x={540} y={1032} textAnchor="middle" fontFamily={BODY} fontWeight={700} fontSize={50} letterSpacing={3} fill={C.gold}>AUDITED IN THREE YEARS</text>
      </g>
    </svg>
  );
};
export default V145Lens;
