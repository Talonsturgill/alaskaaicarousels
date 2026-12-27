import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Room, at, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s6a: a comment sheet drops into the docket slot on "go".
const V145Tray: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tG = at(film, 'l6', 'go');
  const d = EASE.accel(clamp01((f - shot.from) / Math.max(1, tG - shot.from)));
  const after = Math.max(0, f - tG);
  const sink = Math.min(1, after / sec(0.5));
  const y = 120 + 420 * d + 380 * EASE.standard(sink);
  const bump = after > 0 ? 6 * Math.exp(-after / 4) * Math.sin(after * 1.8) : 0;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <clipPath id="v145slot"><rect x={0} y={0} width={1080} height={760} /></clipPath>
      <Room />
      <g transform={`translate(540 700) scale(${1.04 - 0.04 * k}) translate(-540 -700) translate(0 ${bump})`}>
        {/* the sheet, clipped where it enters the slot */}
        <g clipPath="url(#v145slot)">
          <g transform={`translate(270 ${y}) rotate(${-4 * (1 - d)})`}>
            <rect x={0} y={0} width={540} height={680} fill="#E9E6DC" filter="url(#v145shadow)" />
            <text x={40} y={70} fontFamily={MONOF} fontSize={24} letterSpacing={3} fill="#5E646A">PUBLIC COMMENT</text>
            <text x={40} y={130} fontFamily={DISP} fontWeight={650} fontSize={40} fill="#22272B">ON THE</text>
            <text x={40} y={180} fontFamily={DISP} fontWeight={650} fontSize={40} fill="#22272B">PROPOSED RULE</text>
            {Array.from({length: 8}).map((_, i) => <rect key={i} x={40} y={230 + i * 44} width={420 - ((i * 53) % 120)} height={12} rx={3} fill="#B9B6AC" />)}
          </g>
        </g>
        {/* the docket box */}
        <rect x={150} y={740} width={780} height={360} rx={18} fill="url(#v145bezel)" filter="url(#v145shadow)" />
        <rect x={230} y={748} width={620} height={24} rx={8} fill="#05090D" />
        <rect x={290} y={880} width={500} height={150} rx={8} fill="#26323C" stroke="#56636E" strokeWidth={2} />
        <text x={540} y={945} textAnchor="middle" fontFamily={BODY} fontWeight={700} fontSize={40} letterSpacing={3} fill={C.grey}>MMA</text>
        <text x={540} y={995} textAnchor="middle" fontFamily={MONOF} fontSize={28} letterSpacing={3} fill={C.grey}>DOCKET</text>
      </g>
    </svg>
  );
};
export default V145Tray;
