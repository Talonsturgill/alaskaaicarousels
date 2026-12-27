import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Plotter, Press, Room, at, lin, pressTravel, stamp, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3b: the operator's risk assessment form on a clipboard. A scan line works down it from "assess",
// a print head rides its rail and types the title on "operational technology", and a press stamps WOULD BE REQUIRED on "risk".
const V145Form: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tA = at(film, 'l3', 'assess');
  const tT = at(film, 'l3', 'operational');
  // the press lands on "risk" at the planned peak 15.347 s (frame 460), with its stamp sound
  const tK = Math.max(at(film, 'l3', 'risk'), sec(15.347));
  const title1 = 'OT CYBERSECURITY';
  const title2 = 'RISK ASSESSMENT';
  const typed = Math.floor(lin(f, tT, 1.2) * (title1.length + title2.length));
  const t1 = title1.slice(0, Math.min(typed, title1.length));
  const t2 = title2.slice(0, Math.max(0, typed - title1.length));
  const scan = lin(f, tA, 3.0);
  const st = stamp(f, tK);
  const rows = 9;
  const onL2 = typed > title1.length;
  const doneT = typed >= title1.length + title2.length;
  const park = doneT ? EASE.inOut(clamp01((f - (tT + sec(1.25))) / sec(0.3))) : 0;
  const headX = 230 + (onL2 ? t2.length : t1.length) * 35 + 10 + park * 200;
  const headDrop = (onL2 ? 176 : 120) - park * 90;
  const p = pressTravel(f, tK - sec(0.7), tK, 0.3);
  const face = -200 + (962 - -200) * p;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="desk2" f={f} />
      <g transform={`translate(540 660) rotate(${-2.5 + 1.5 * k}) scale(${0.98 + 0.07 * EASE.inOut(k)}) translate(-540 -660)`}>
        {/* clipboard */}
        <rect x={150} y={150} width={780} height={1060} rx={30} fill="#3B3226" filter="url(#v145shadow)" />
        <rect x={190} y={210} width={700} height={970} fill="#E9E6DC" />
        <rect x={420} y={128} width={240} height={86} rx={16} fill="#9AA6AF" />
        <rect x={450} y={150} width={180} height={30} rx={8} fill="#5E6B75" />
        <text x={230} y={312} fontFamily={BODY} fontWeight={800} fontSize={48} letterSpacing={2} fill="#3A3F44">OFFSHORE OPERATOR</text>
        <text x={230} y={382} fontFamily={DISP} fontWeight={650} fontSize={48} fill="#22272B">{t1}</text>
        <text x={230} y={440} fontFamily={DISP} fontWeight={650} fontSize={48} fill="#22272B">{t2}</text>
        <rect x={230} y={462} width={620} height={4} fill="#22272B" />
        {Array.from({length: rows}).map((_, i) => {
          const y = 500 + i * 70;
          const on = scan * rows > i;
          return (
            <g key={i}>
              <rect x={230} y={y} width={34} height={34} rx={4} fill="none" stroke="#5E646A" strokeWidth={3} />
              <rect x={290} y={y + 12} width={420 + ((i * 97) % 140)} height={10} rx={3} fill={on ? '#8C99A3' : '#C9C6BB'} />
            </g>
          );
        })}
        {/* the scan line */}
        <rect x={210} y={490 + scan * rows * 70} width={660} height={6} fill={C.snow} opacity={0.9 * (1 - st.o)} />
        <rect x={210} y={490 + scan * rows * 70 - 40} width={660} height={40} fill={C.snow} opacity={0.12 * (1 - st.o)} />
        <Plotter y={236} x0={170} x1={910} cx={Math.min(880, headX)} drop={headDrop} pen="#22272B" />
        <g opacity={st.o} transform={`translate(560 880) rotate(-8) scale(${st.s}) translate(-560 -880)`}>
          <rect x={250} y={800} width={620} height={160} rx={14} fill="#E9E6DC" opacity={0.6} />
          <rect x={250} y={800} width={620} height={160} rx={14} fill="none" stroke="#1B3A52" strokeWidth={10} />
          <text x={560} y={870} textAnchor="middle" fontFamily={DISP} fontWeight={750} fontSize={52} letterSpacing={3} fill="#1B3A52">WOULD BE</text>
          <text x={560} y={935} textAnchor="middle" fontFamily={DISP} fontWeight={750} fontSize={52} letterSpacing={3} fill="#1B3A52">REQUIRED</text>
        </g>
        {f < tK + sec(0.7) ? <Press x={560} face={face} w={560} color="#1B3A52" /> : null}
      </g>
    </svg>
  );
};
export default V145Form;
