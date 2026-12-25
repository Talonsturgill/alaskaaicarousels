// Long section of the six existing steel lines. s4-a: the six light one after another, landing on
// "pipelines", then the subsea three are named. s4-b: insert on the landfall, the onshore three carry
// the light ashore on "ashore". Lines are schematic, sizes not claimed.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {C, MONO_F, after, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const SHORE_X = 600;
const BED_Y = 820;
const GROUND_Y = 690;
const subPath = (k: number) => `M 210 ${BED_Y - 6 + k * 16} L 470 ${BED_Y - 6 + k * 16} Q 560 ${BED_Y - 6 + k * 16} ${SHORE_X} ${GROUND_Y + 20 + k * 16}`;
const onPath = (k: number) => `M ${SHORE_X} ${GROUND_Y + 20 + k * 16} L 1000 ${GROUND_Y + 20 + k * 16}`;

const V143Lines: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const pipesF = wordF(film, 'l4', 'pipelines') + 9;
  const subF = wordF(film, 'l4', 'under');
  const ashoreF = wordF(film, 'l4', 'ashore') + 2;
  // six lights, one per line, the sixth on "pipelines"
  const lit = (i: number) => (id === 's4-a' ? easeOut(cl((frame - (pipesF - (5 - i) * 6 - 6)) / 6)) : 1);
  const subLab = id === 's4-a' ? easeOut(after(frame, subF + 3, 0.3)) : 1;
  const pulse = id === 's4-b' ? easeInOut(toward(frame, ashoreF, 0.6)) : 0;
  const z = id === 's4-a' ? 1 : mix(2.0, 2.12, easeInOut(t));
  const fx = id === 's4-a' ? mix(530, 560, easeInOut(t)) : SHORE_X + 40;
  const fy = id === 's4-a' ? 720 : GROUND_Y + 40;
  const pipe = (d: string, i: number, k: number) => (
    <g key={`${i}`}>
      <path d={d} stroke="#1E252B" strokeWidth={12} fill="none" />
      <path d={d} stroke={lit(i) > 0 ? C.steel : C.steelDark} strokeWidth={9} fill="none" opacity={mix(0.35, 1, lit(i))} />
      <path d={d} stroke={C.key} strokeWidth={2} fill="none" opacity={0.6 * lit(i)} transform="translate(0,-3)" />
    </g>
  );
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v143lw" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.resin} stopOpacity={0.5} />
          <stop offset="100%" stopColor={C.cut} />
        </linearGradient>
        <pattern id="v143lh" width="20" height="20" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
          <rect width="20" height="20" fill={C.sed} />
          <line x1="0" y1="0" x2="0" y2="20" stroke={C.hatch} strokeWidth="3" />
        </pattern>
        <pattern id="v143soil" width="24" height="24" patternUnits="userSpaceOnUse">
          <rect width="24" height="24" fill={C.soil2} />
          <circle cx="6" cy="8" r="2" fill={C.soil1} />
          <circle cx="17" cy="18" r="2.5" fill={C.soil1} />
        </pattern>
        <linearGradient id="v143pulse" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor={C.key} stopOpacity={0} />
          <stop offset="50%" stopColor={C.snow} stopOpacity={0.95} />
          <stop offset="100%" stopColor={C.key} stopOpacity={0} />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(540,720) scale(${z}) translate(${-fx},${-fy})`}>
        {/* water over the seabed, then the shore and the ground */}
        <path d={`M 80 560 L ${SHORE_X - 20} 560 L ${SHORE_X - 20} ${GROUND_Y} L ${SHORE_X} ${GROUND_Y} L ${SHORE_X} 1080 L 80 1080 Z`} fill="url(#v143lw)" />
        <path d={`M 80 ${BED_Y} L 470 ${BED_Y} Q 560 ${BED_Y} ${SHORE_X} ${GROUND_Y} L 1000 ${GROUND_Y} L 1000 1080 L 80 1080 Z`} fill="url(#v143lh)" />
        <path d={`M ${SHORE_X} ${GROUND_Y} L 1000 ${GROUND_Y} L 1000 1080 L ${SHORE_X + 40} 1080 Q ${SHORE_X - 10} 900 ${SHORE_X} ${GROUND_Y} Z`} fill="url(#v143soil)" />
        <line x1={80} y1={560} x2={SHORE_X - 20} y2={560} stroke={C.label} strokeWidth={2} opacity={0.6} />
        <path d={`M 80 ${BED_Y} L 470 ${BED_Y} Q 560 ${BED_Y} ${SHORE_X} ${GROUND_Y} L 1000 ${GROUND_Y}`} stroke={C.label} strokeWidth={3} fill="none" />
        {/* platform topsides at the left, steel, legs phantom */}
        <rect x={130} y={470} width={130} height={30} fill={C.steel} />
        <rect x={146} y={430} width={60} height={40} fill={C.steelDark} />
        {[150, 240].map((x) => (
          <line key={x} x1={x} y1={500} x2={x} y2={BED_Y} stroke={C.steel} strokeWidth={5} strokeDasharray="9 8" opacity={0.5} />
        ))}
        {[0, 1, 2].map((k) => pipe(subPath(k), k, k))}
        {[0, 1, 2].map((k) => pipe(onPath(k), k + 3, k))}
        {pulse > 0 && pulse < 1 && [0, 1, 2].map((k) => (
          <rect key={`p${k}`} x={mix(SHORE_X - 60, 860, pulse)} y={GROUND_Y + 12 + k * 16} width={90} height={14} fill="url(#v143pulse)" />
        ))}
        <text x={SHORE_X + 14} y={GROUND_Y - 18} fill={C.label} fontFamily={MONO_F} fontSize={id === 's4-a' ? 36 : 22} fontWeight={600}>SHORE</text>
        <g opacity={id === 's4-a' ? subLab : 0}>
          <text x={340} y={id === 's4-a' ? 640 : 760} fill={C.snow} fontFamily={MONO_F} fontSize={id === 's4-a' ? 46 : 24} fontWeight={600} textAnchor="middle">THREE SUBSEA</text>
          <text x={340} y={id === 's4-a' ? 694 : 786} fill={C.label} fontFamily={MONO_F} fontSize={id === 's4-a' ? 40 : 20} textAnchor="middle">ABOUT 2 MI</text>
        </g>
        {id === 's4-b' && (
          <g>
            <text x={SHORE_X + 60} y={GROUND_Y + 96} fill={C.snow} fontFamily={MONO_F} fontSize={24} fontWeight={600}>THREE ONSHORE</text>
            <text x={SHORE_X + 60} y={GROUND_Y + 122} fill={C.label} fontFamily={MONO_F} fontSize={20}>ABOUT 1.7 MI</text>
          </g>
        )}
      </g>
      <text x={540} y={1100} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle" opacity={0.8}>EXISTING LINES, SCHEMATIC</text>
    </svg>
    <RoomLight frame={frame} top={1150} />
    </>
  );
};
export default V143Lines;
