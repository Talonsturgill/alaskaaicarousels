// Section close: one white drag-embedment anchor (type shown) bites into the hatched seafloor on "seafloor".
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {C, MONO_F, after, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const BED = 760;

const V143Seabed: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const hitF = wordF(film, 'l1', 'seafloor') + 3;
  const drag = easeInOut(toward(frame, hitF, 0.55));
  const settle = easeOut(after(frame, hitF, 0.9));
  const ax = mix(360, 600, drag) + settle * 40;
  const dig = mix(-4, -30, drag) - settle * 6; // fluke rotation, degrees
  const sink = mix(-6, 34, drag) + settle * 10;
  const z = mix(1.0, 1.07, easeInOut(t));
  const labelF = wordF(film, 'l1', 'across');
  const labelOp = easeOut(after(frame, labelF, 0.3));
  const puff = cl((frame - hitF + 2) / 26);
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v143water" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.resin} stopOpacity={0.55} />
          <stop offset="100%" stopColor={C.cut} stopOpacity={0.95} />
        </linearGradient>
        <pattern id="v143hatch" width="22" height="22" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
          <rect width="22" height="22" fill={C.sed} />
          <line x1="0" y1="0" x2="0" y2="22" stroke={C.hatch} strokeWidth="3" />
        </pattern>
      </defs>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(540,${BED}) scale(${z}) translate(-540,${-BED})`}>
        <rect x={70} y={330} width={940} height={BED - 330} fill="url(#v143water)" />
        {Array.from({length: 26}, (_, i) => (
          <circle key={i} cx={100 + ((i * 97 + frame * 0.8) % 880)} cy={360 + ((i * 53) % 380)} r={2 + (i % 3)} fill={C.key} opacity={0.12} />
        ))}
        {/* chain up to the floating unit, out of frame */}
        <path d={`M ${ax - 250} ${BED - 14 + sink * 0.3} Q ${ax - 420} ${BED - 40} 70 380`} stroke={C.white} strokeWidth={6} fill="none" strokeDasharray="12 7" opacity={0.85} />
        {/* the anchor: shank and fluke */}
        <g transform={`translate(${ax},${BED + sink * 1.6}) rotate(${dig}) scale(1.7)`}>
          <path d="M -150 -6 L 10 -6 L 10 6 L -150 6 Z" fill={C.whiteShade} />
          <path d="M -150 -10 L -132 -10 L -132 10 L -150 10 Z" fill={C.white} />
          <path d="M -40 0 L 120 -60 L 150 4 L 20 44 Z" fill={C.white} stroke={C.whiteShade} strokeWidth={3} />
          <path d="M -40 0 L 120 -60 L 128 -44 L -20 10 Z" fill={C.snow} />
        </g>
        {/* sediment, cut open so the buried fluke reads through it */}
        <path d={`M 70 ${BED} Q 300 ${BED - 10} 540 ${BED + 4} T 1010 ${BED - 6} L 1010 1080 L 70 1080 Z`} fill="url(#v143hatch)" opacity={0.86} />
        <path d={`M ${ax - 260} ${BED + 2} Q ${ax - 120} ${BED + 26 * drag} ${ax + 40} ${BED + 8}`} stroke="#0B121A" strokeWidth={14} fill="none" opacity={0.7 * drag} />
        <path d={`M 70 ${BED} Q 300 ${BED - 10} 540 ${BED + 4} T 1010 ${BED - 6}`} stroke={C.label} strokeWidth={3} fill="none" />
        {puff > 0 && puff < 1 && Array.from({length: 12}, (_, i) => (
          <circle key={`p${i}`} cx={ax + 80 + Math.cos(i) * 90 * puff} cy={BED - 20 - Math.abs(Math.sin(i * 1.7)) * 120 * puff}
            r={6 + 10 * puff} fill={C.label} opacity={0.35 * (1 - puff)} />
        ))}
        <rect x={70} y={1080} width={940} height={30} fill={C.cut} />
      </g>
      <text x={540} y={420} fill={C.snow} fontFamily={MONO_F} fontSize={48} fontWeight={600} textAnchor="middle" opacity={labelOp}>DRAG EMBEDMENT TYPE</text>
      <text x={540} y={480} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle" opacity={labelOp * 0.9}>SECTION, NOT TO SCALE</text>
    </svg>
    <RoomLight frame={frame} top={1150} />
    </>
  );
};
export default V143Seabed;
