import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Room, at, rise, useV145Fonts} from './V145Kit';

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
  // the sheet lowers on "go" and stays half filed in the slot, so the frame above the box is not empty
  const y = 380 + 140 * d + 40 * EASE.standard(sink);
  const tM = at(film, 'l6', 'Marine');
  const lab = rise(f, tM, 0.25);
  const bump = after > 0 ? 6 * Math.exp(-after / 4) * Math.sin(after * 1.8) : 0;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <clipPath id="v145slot"><rect x={0} y={0} width={1080} height={760} /></clipPath>
      <Room floor="desk" f={f} />
      <g transform={`translate(540 1110) scale(${1.3 - 0.04 * k}) translate(-540 -1110) translate(0 ${bump})`}>
        {/* the sheet, clipped where it enters the slot */}
        <g clipPath="url(#v145slot)">
          <g transform={`translate(270 ${y}) rotate(${-4 * (1 - d)})`}>
            <rect x={0} y={0} width={540} height={680} fill="#E9E6DC" filter="url(#v145shadow)" />
            <text x={40} y={110} fontFamily={DISP} fontWeight={650} fontSize={48} textLength={460} lengthAdjust="spacingAndGlyphs" fill="#22272B">PUBLIC COMMENT</text>
            {Array.from({length: 8}).map((_, i) => <rect key={i} x={40} y={230 + i * 44} width={420 - ((i * 53) % 120)} height={12} rx={3} fill="#B9B6AC" />)}
          </g>
        </g>
        {/* the docket box */}
        <rect x={150} y={740} width={780} height={360} rx={18} fill="url(#v145bezel)" filter="url(#v145shadow)" />
        <rect x={230} y={748} width={620} height={24} rx={8} fill="#05090D" />
        <rect x={200} y={860} width={680} height={170} rx={8} fill="#0A141E" stroke={lab > 0.5 ? C.gold : '#56636E'} strokeWidth={3} />
        <g>
          <text x={540} y={932} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={50} letterSpacing={2} fill={C.snow}>MARINE MINERALS</text>
          <text x={540} y={992} textAnchor="middle" fontFamily={BODY} fontWeight={800} fontSize={50} letterSpacing={2} fill={C.snow}>ADMINISTRATION</text>
        </g>
      </g>
    </svg>
  );
};
export default V145Tray;
