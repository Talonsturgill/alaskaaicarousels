// Section close (APPLY-1): the s1-a anchor glyph enlarged, pentagon fluke and T bar shank on a dashed chain,
// bites into the hatched seafloor on "seafloor" + 0.1 and ploughs a dashed furrow. The Cook Inlet locator
// card holds from s1-a. No other text but the caption.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Caustics, Motes} from './V143Room';
import {Locator} from './V143Mooring';
import {C, after, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const BED = 800;

const V143Seabed: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const hitF = wordF(film, 'l1', 'seafloor') + 3;
  const drag = easeInOut(toward(frame, hitF, 0.4));
  const settle = easeOut(after(frame, hitF, 1.0));
  const ax = mix(330, 560, drag) + settle * 70;
  const dig = mix(-4, 24, drag) + settle * 4; // fluke pitch down into the bed, degrees
  const sink = mix(-30, 26, drag) + settle * 12;
  const z = mix(1.0, 1.06, easeInOut(t));
  const puff = cl((frame - hitF + 1) / 24);
  const furrowX0 = 120;
  const furrowX1 = ax - 30;
  const fluke = 'M 0 -14 L 16 -14 L 27 0 L 16 14 L 0 14 Z';
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v143water" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.resin} stopOpacity={0.6} />
          <stop offset="100%" stopColor={C.cut} stopOpacity={1} />
        </linearGradient>
        <pattern id="v143hatch" width="24" height="24" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
          <rect width="24" height="24" fill={C.sed} />
          <line x1="0" y1="0" x2="0" y2="24" stroke={C.hatch} strokeWidth="3" />
        </pattern>
      </defs>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(540,${BED}) scale(${z}) translate(-540,${-BED})`}>
        <rect x={-100} y={180} width={1280} height={BED - 180} fill="url(#v143water)" />
        <Caustics frame={frame} x={-100} y={200} w={1280} h={BED - 240} n={10} op={0.3} amp={20} color="#8FB0AC" />
        <Motes frame={frame} x={-60} y={220} w={1200} h={BED - 260} n={34} op={0.25} />
        <path d={`M -100 ${BED} Q 300 ${BED - 12} 540 ${BED + 4} T 1180 ${BED - 6} L 1180 2400 L -100 2400 Z`} fill={C.sed} />
        {/* the chain up to the hull, out of frame, dashed like links */}
        <path d={`M ${ax - 44} ${BED + sink - 4} Q ${ax - 330} ${BED - 60} -40 300`} stroke={C.white} strokeWidth={7} fill="none"
          strokeDasharray="16 8" opacity={0.9} />
        {/* the anchor glyph of s1-a, enlarged: shank, T bar, pentagon fluke */}
        <g transform={`translate(${ax},${BED + sink}) rotate(${dig}) scale(5.6)`}>
          <line x1={0} y1={0} x2={-30} y2={0} stroke={C.white} strokeWidth={5} />
          <line x1={-30} y1={-9} x2={-30} y2={9} stroke={C.white} strokeWidth={5} />
          <path d={fluke} fill={C.white} stroke={C.snow} strokeWidth={1} />
          <path d="M 0 -14 L 16 -14 L 27 0 L 0 0 Z" fill={C.snow} />
        </g>
        {/* sediment to the foot of the frame, cut open so the buried fluke reads through it */}
        <path d={`M -100 ${BED} Q 300 ${BED - 12} 540 ${BED + 4} T 1180 ${BED - 6} L 1180 2400 L -100 2400 Z`} fill="url(#v143hatch)"
          opacity={0.5} />
        {/* dashed furrow ploughed behind the fluke */}
        {drag > 0.05 && (
          <path d={`M ${furrowX0} ${BED + 4} Q ${(furrowX0 + furrowX1) / 2} ${BED + 30 * drag} ${furrowX1} ${BED + sink * 0.6 + 6}`}
            stroke={C.snow} strokeWidth={6} fill="none" strokeDasharray="18 12" opacity={0.85} />
        )}
        <path d={`M -100 ${BED} Q 300 ${BED - 12} 540 ${BED + 4} T 1180 ${BED - 6}`} stroke={C.label} strokeWidth={4} fill="none" />
        {puff > 0 && puff < 1 && Array.from({length: 14}, (_, i) => (
          <circle key={`p${i}`} cx={ax + 100 + Math.cos(i) * 120 * puff} cy={BED - 20 - Math.abs(Math.sin(i * 1.7)) * 150 * puff}
            r={8 + 14 * puff} fill={C.label} opacity={0.4 * (1 - puff)} />
        ))}
      </g>
      <Locator x={600} y={262} w={280} h={240} op={1} />
    </svg>
  );
};
export default V143Seabed;
