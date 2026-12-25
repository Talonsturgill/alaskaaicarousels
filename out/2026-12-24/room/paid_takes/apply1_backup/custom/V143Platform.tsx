// Low elevation: the steel Osprey Platform topsides above the inlet (legs below the waterline drawn in
// phantom, from no survey), the lamp runs across its steel on "Platform". The planned floating unit
// beside it is only a white dashed outline.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {C, MONO_F, after, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const WL = 780; // waterline

const V143Platform: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const peakF = wordF(film, 'l3', 'Platform') + 4;
  const sweep = easeInOut(toward(frame, peakF, 0.5));
  const glow = cl(1 - Math.abs(frame - peakF) / 14);
  const legendF = wordF(film, 'l3', 'would');
  const legend = easeOut(after(frame, legendF, 0.3));
  const tilt = mix(30, -10, easeInOut(t));
  const sx = mix(140, 720, sweep);
  const glintOp = cl(1 - Math.abs(frame - peakF) / 12);
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v143sea" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.resin} stopOpacity={0.6} />
          <stop offset="100%" stopColor={C.room} />
        </linearGradient>
        <linearGradient id="v143st" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#A9B2B9" />
          <stop offset="100%" stopColor={C.steelDark} />
        </linearGradient>
        <linearGradient id="v143glint" x1="0" y1="0" x2="1" y2="0">
          <stop offset="0%" stopColor={C.key} stopOpacity={0} />
          <stop offset="50%" stopColor={C.key} stopOpacity={0.75} />
          <stop offset="100%" stopColor={C.key} stopOpacity={0} />
        </linearGradient>
        <clipPath id="v143top"><rect x={0} y={0} width={W} height={WL} /></clipPath>
      </defs>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(0,${tilt})`}>
        <rect x={0} y={WL} width={W} height={400} fill="url(#v143sea)" />
        <line x1={0} y1={WL} x2={W} y2={WL} stroke={C.label} strokeWidth={2} opacity={0.6} />
        {/* legs below the waterline, phantom */}
        {[250, 330, 470, 550].map((x) => (
          <line key={x} x1={x} y1={WL} x2={x + (x < 400 ? -30 : 30)} y2={1100} stroke={C.steel} strokeWidth={6} strokeDasharray="10 9" opacity={0.45} />
        ))}
        {/* topsides, steel */}
        <g clipPath="url(#v143top)">
          {[250, 330, 470, 550].map((x) => (
            <rect key={x} x={x - 9} y={640} width={18} height={WL - 640} fill="url(#v143st)" />
          ))}
          <rect x={200} y={600} width={400} height={42} fill="url(#v143st)" stroke="#3A4249" strokeWidth={3} />
          <rect x={222} y={520} width={150} height={80} fill={C.steel} stroke="#3A4249" strokeWidth={3} />
          <rect x={380} y={540} width={190} height={60} fill={C.steelDark} stroke="#3A4249" strokeWidth={3} />
          <rect x={250} y={470} width={90} height={50} fill={C.weather} opacity={0.9} />
          <line x1={520} y1={540} x2={650} y2={430} stroke={C.steel} strokeWidth={8} />
          <line x1={650} y1={430} x2={650} y2={500} stroke={C.steel} strokeWidth={2} />
          <line x1={210} y1={600} x2={120} y2={470} stroke={C.steel} strokeWidth={9} />
          <rect x={570} y={586} width={110} height={14} fill={C.steel} />
          <ellipse cx={625} cy={586} rx={60} ry={8} fill={C.key} opacity={0.35} />
          {Array.from({length: 8}, (_, i) => (
            <line key={i} x1={210 + i * 50} y1={642} x2={235 + i * 50} y2={700} stroke={C.steelDark} strokeWidth={4} />
          ))}
          <rect x={sx - 90} y={420} width={180} height={WL - 420} fill="url(#v143glint)" opacity={0.85 * glintOp} />
          <rect x={200} y={470} width={480} height={310} fill={C.key} opacity={0.18 * glow} />
        </g>
        {/* planned floating unit beside it, outline only */}
        <path d={`M 700 ${WL - 70} L 1040 ${WL - 70} L 1040 ${WL + 20} L 712 ${WL + 20} Q 690 ${WL - 25} 700 ${WL - 70} Z`} fill="none" stroke={C.white}
          strokeWidth={3} strokeDasharray="12 9" opacity={0.85} />
        {[780, 860, 940].map((x) => (
          <ellipse key={x} cx={x} cy={WL - 92} rx={32} ry={22} fill="none" stroke={C.white} strokeWidth={3} strokeDasharray="8 7" opacity={0.75} />
        ))}
      </g>
      <g opacity={legend}>
        <rect x={150} y={336} width={44} height={44} fill={C.steel} />
        <text x={212} y={374} fill={C.snow} fontFamily={MONO_F} fontSize={48} fontWeight={600}>STEEL MEANS BUILT</text>
        <rect x={150} y={404} width={44} height={44} fill="none" stroke={C.white} strokeWidth={3} strokeDasharray="7 5" />
        <text x={212} y={442} fill={C.label} fontFamily={MONO_F} fontSize={48} fontWeight={600}>WHITE MEANS PLANNED</text>
      </g>
      <text x={540} y={1100} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle" opacity={0.8}>TOPSIDES SKETCHED, LEGS NOT SURVEYED</text>
    </svg>
    <RoomLight frame={frame} top={1150} />
    </>
  );
};
export default V143Platform;
