// Low elevation (APPLY-1): the steel Osprey Platform topsides above the inlet, the lamp runs across the
// steel on "Platform" + 0.13. PLANNED lands beside the white dashed hull on "convert" + 0.1, BUILT beside the
// steel on "already" + 0.1. The sea runs to the foot of the frame. Exported Topsides is s4-a's first frame.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Caustics, Lbl} from './V143Room';
import {C, after, backOut, cl, easeInOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

export const WL = 780; // waterline

export const Topsides: React.FC<{sweepX?: number; glint?: number; glow?: number}> = ({sweepX = -999, glint = 0, glow = 0}) => (
  <g>
    <defs>
      <linearGradient id="v143st" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor="#A9B2B9" />
        <stop offset="100%" stopColor={C.steelDark} />
      </linearGradient>
      <linearGradient id="v143glint" x1="0" y1="0" x2="1" y2="0">
        <stop offset="0%" stopColor={C.key} stopOpacity={0} />
        <stop offset="50%" stopColor={C.key} stopOpacity={0.8} />
        <stop offset="100%" stopColor={C.key} stopOpacity={0} />
      </linearGradient>
      <clipPath id="v143top"><rect x={0} y={0} width={W} height={WL} /></clipPath>
    </defs>
    <g clipPath="url(#v143top)">
      {[250, 330, 470, 550].map((x) => (
        <rect key={x} x={x - 10} y={640} width={20} height={WL - 640} fill="url(#v143st)" />
      ))}
      <rect x={200} y={600} width={400} height={42} fill="url(#v143st)" stroke="#3A4249" strokeWidth={3} />
      <rect x={222} y={520} width={150} height={80} fill={C.steel} stroke="#3A4249" strokeWidth={3} />
      <rect x={380} y={540} width={190} height={60} fill={C.steelDark} stroke="#3A4249" strokeWidth={3} />
      <rect x={250} y={470} width={90} height={50} fill={C.weather} />
      <line x1={520} y1={540} x2={650} y2={430} stroke={C.steel} strokeWidth={8} />
      <line x1={650} y1={430} x2={650} y2={500} stroke={C.steel} strokeWidth={3} />
      <line x1={210} y1={600} x2={150} y2={480} stroke={C.steel} strokeWidth={9} />
      {Array.from({length: 8}, (_, i) => (
        <line key={i} x1={210 + i * 50} y1={642} x2={235 + i * 50} y2={700} stroke={C.steelDark} strokeWidth={4} />
      ))}
      <rect x={sweepX - 90} y={420} width={180} height={WL - 420} fill="url(#v143glint)" opacity={0.9 * glint} />
      <rect x={200} y={470} width={480} height={310} fill={C.key} opacity={0.2 * glow} />
    </g>
  </g>
);

export const Sea: React.FC<{frame: number; top: number}> = ({frame, top}) => (
  <g>
    <defs>
      <linearGradient id="v143sea" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor={C.resin} stopOpacity={0.75} />
        <stop offset="45%" stopColor={C.cut} />
        <stop offset="100%" stopColor={C.room} />
      </linearGradient>
    </defs>
    <rect x={-200} y={top} width={1480} height={2400} fill="url(#v143sea)" />
    <Caustics frame={frame} x={-200} y={top + 10} w={1480} h={700} n={12} op={0.32} amp={12} color="#8FB0AC" speed={0.16} />
    <line x1={-200} y1={top} x2={1280} y2={top} stroke={C.label} strokeWidth={3} opacity={0.7} />
  </g>
);

const V143Platform: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const sec = (s: number) => Math.round(s * 30);
  const peakF = wordF(film, 'l3', 'Platform') + 4;
  const sweep = easeInOut(toward(frame, peakF, 0.45));
  const glint = cl(1 - Math.abs(frame - peakF) / 12);
  const glow = cl(1 - Math.abs(frame - peakF) / 16);
  const planF = wordF(film, 'l3', 'convert') + 3;
  const builtF = wordF(film, 'l3', 'already') + 3;
  const planP = backOut(cl((frame - planF + 5) / 6));
  const builtP = backOut(cl((frame - builtF + 5) / 6));
  const tilt = mix(40, -10, easeInOut(t));
  const sx = mix(140, 720, sweep);
  const bob = Math.sin(frame / 14) * 4;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(0,${tilt})`}>
        <Sea frame={frame} top={WL} />
        {/* legs below the waterline, as built steel */}
        {[250, 330, 470, 550].map((x) => (
          <line key={x} x1={x} y1={WL} x2={x + (x < 400 ? -30 : 30)} y2={1300} stroke={C.steel} strokeWidth={14} opacity={0.55} />
        ))}
        <Topsides sweepX={sx} glint={glint} glow={glow} />
        {/* planned floating unit beside it, white dashed outline only, riding the swell */}
        <g transform={`translate(0,${bob})`}>
          <path d={`M 690 ${WL - 70} L 1060 ${WL - 70} L 1060 ${WL + 20} L 702 ${WL + 20} Q 680 ${WL - 25} 690 ${WL - 70} Z`} fill="none"
            stroke={C.white} strokeWidth={4} strokeDasharray="14 9" />
          {[770, 850, 930].map((x) => (
            <ellipse key={x} cx={x} cy={WL - 94} rx={34} ry={24} fill="none" stroke={C.white} strokeWidth={4} strokeDasharray="9 7" />
          ))}
        </g>
      </g>
      {/* tags inside x 160 to 860 */}
      <g opacity={cl((frame - builtF + 5) / 3)} transform={`translate(160,330) scale(${mix(0.7, 1, cl(builtP))}) translate(-160,-330)`}>
        <rect x={160} y={276} width={230} height={78} rx={8} fill={C.room} stroke={C.steel} strokeWidth={4} />
        <Lbl x={275} y={335} text="BUILT" anchor="middle" />
        <line x1={275} y1={354} x2={300} y2={455} stroke={C.steel} strokeWidth={4} />
      </g>
      <g opacity={cl((frame - planF + 5) / 3)} transform={`translate(860,560) scale(${mix(0.7, 1, cl(planP))}) translate(-860,-560)`}>
        <rect x={570} y={506} width={290} height={78} rx={8} fill={C.room} stroke={C.white} strokeWidth={4} strokeDasharray="12 7" />
        <Lbl x={715} y={565} text="PLANNED" anchor="middle" />
        <line x1={760} y1={584} x2={800} y2={650} stroke={C.white} strokeWidth={4} strokeDasharray="8 6" />
      </g>
    </svg>
  );
};
export default V143Platform;
