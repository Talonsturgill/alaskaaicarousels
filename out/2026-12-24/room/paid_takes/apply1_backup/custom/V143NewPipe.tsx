// The new onshore line, still white paper. s5-a: ground section, the existing steel stops short and the
// white pipe draws long, whole on "miles". s5-b: the end of one white 12-inch joint, the caliper locks on
// "inch", then PLANNED is stamped on "built".
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {C, MONO_F, SANS, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const GY = 640;

const Section: React.FC<{film: FilmData; frame: number; t: number}> = ({film, frame, t}) => {
  const milesF = wordF(film, 'l5', 'miles');
  const drawF = wordF(film, 'l5', 'seven', 2) + 4;
  const draw = easeInOut(toward(frame, drawF, 1.1));
  const lab = easeOut(after(frame, milesF, 0.25));
  const x0 = 250;
  const x1 = mix(x0, 1000, draw);
  const px = mix(0, -24, easeInOut(t));
  return (
    <g transform={`translate(${px},0)`}>
      <defs>
        <pattern id="v143strata" width="30" height="30" patternUnits="userSpaceOnUse">
          <rect width="30" height="30" fill={C.soil2} />
          <circle cx="8" cy="10" r="2.5" fill={C.soil1} />
          <circle cx="22" cy="22" r="3" fill={C.soil1} />
        </pattern>
      </defs>
      <rect x={60} y={GY} width={1000} height={440} fill="url(#v143strata)" />
      <rect x={60} y={GY + 170} width={1000} height={70} fill={C.soil1} opacity={0.8} />
      <rect x={60} y={GY + 330} width={1000} height={110} fill={C.soil1} opacity={0.6} />
      <line x1={60} y1={GY} x2={1060} y2={GY} stroke={C.label} strokeWidth={3} />
      {Array.from({length: 14}, (_, i) => (
        <path key={i} d={`M ${90 + i * 70} ${GY} l 8 -22 l 6 22`} stroke="#4B5A52" strokeWidth={3} fill="none" opacity={0.7} />
      ))}
      {/* existing steel, short */}
      {[0, 1, 2].map((k) => (
        <line key={k} x1={60} y1={GY + 60 + k * 16} x2={x0} y2={GY + 60 + k * 16} stroke={C.steel} strokeWidth={9} />
      ))}
      <line x1={x0} y1={GY + 40} x2={x0} y2={GY + 130} stroke={C.label} strokeWidth={2} strokeDasharray="6 5" />
      {/* the new line, white, drawn long */}
      <rect x={x0} y={GY + 84} width={x1 - x0} height={22} rx={4} fill={C.white} />
      <rect x={x0} y={GY + 84} width={x1 - x0} height={6} fill={C.snow} />
      {draw > 0 && draw < 1 && <circle cx={x1} cy={GY + 95} r={18} fill={C.snow} opacity={0.5} />}
      <g opacity={lab}>
        <line x1={x0} y1={GY - 70} x2={1000} y2={GY - 70} stroke={C.white} strokeWidth={3} />
        <line x1={x0} y1={GY - 88} x2={x0} y2={GY - 52} stroke={C.white} strokeWidth={3} />
        <line x1={1000} y1={GY - 88} x2={1000} y2={GY - 52} stroke={C.white} strokeWidth={3} />
        <text x={(x0 + 1000) / 2} y={GY - 96} fill={C.snow} fontFamily={MONO_F} fontSize={52} fontWeight={700} textAnchor="middle">7.7 MI, NEW</text>
      </g>
      <text x={150} y={GY - 22} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle">STEEL</text>
    </g>
  );
};

const JointEnd: React.FC<{film: FilmData; frame: number; t: number}> = ({film, frame, t}) => {
  const inchF = wordF(film, 'l5', 'inch') + 2;
  const cal = easeOut(toward(frame, inchF, 0.4));
  const builtF = wordF(film, 'l5', 'built') + 3;
  const st = backOut(toward(frame, builtF, 0.22));
  const stOp = cl((frame - (builtF - 7)) / 4);
  const rot = mix(-10, 14, t);
  const cx = 540;
  const cy = 660;
  const R = 250;
  const gap = mix(140, 0, cal);
  return (
    <g>
      <defs>
        <radialGradient id="v143bore" cx="45%" cy="40%" r="60%">
          <stop offset="0%" stopColor="#0E1720" />
          <stop offset="100%" stopColor={C.room} />
        </radialGradient>
        <linearGradient id="v143wall" gradientTransform={`rotate(${rot + 40})`}>
          <stop offset="0%" stopColor={C.snow} />
          <stop offset="100%" stopColor={C.whiteShade} />
        </linearGradient>
      </defs>
      <ellipse cx={cx + 30} cy={cy + R + 40} rx={R} ry={30} fill="#000" opacity={0.5} />
      <circle cx={cx} cy={cy} r={R} fill="url(#v143wall)" />
      <circle cx={cx} cy={cy} r={R - 34} fill="url(#v143bore)" />
      <circle cx={cx} cy={cy} r={R - 6} fill="none" stroke={C.key} strokeWidth={4} opacity={0.5}
        strokeDasharray={`${R * 1.2} ${R * 5}`} transform={`rotate(${rot * 4 - 120} ${cx} ${cy})`} />
      {/* caliper */}
      <g opacity={0.95}>
        <line x1={cx - R - gap} y1={cy - R - 60} x2={cx - R - gap} y2={cy + 40} stroke={C.snow} strokeWidth={5} />
        <line x1={cx + R + gap} y1={cy - R - 60} x2={cx + R + gap} y2={cy + 40} stroke={C.snow} strokeWidth={5} />
        <line x1={cx - R - gap} y1={cy - R - 40} x2={cx + R + gap} y2={cy - R - 40} stroke={C.snow} strokeWidth={4} />
        <text x={cx} y={cy - R - 62} fill={C.snow} fontFamily={MONO_F} fontSize={56} fontWeight={700} textAnchor="middle" opacity={cal}>12 IN</text>
      </g>
      <g opacity={stOp} transform={`translate(${cx},${cy + 10}) rotate(-8) scale(${mix(1.5, 1, cl(st))})`}>
        <rect x={-190} y={-52} width={380} height={104} rx={10} fill="none" stroke={C.white} strokeWidth={6} strokeDasharray="14 8" />
        <text x={0} y={24} fill={C.white} fontFamily={SANS} fontSize={68} fontWeight={900} textAnchor="middle" letterSpacing={4}>PLANNED</text>
      </g>
    </g>
  );
};

const V143NewPipe: React.FC<Props> = ({film, shot, frame}) => {
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect width={W} height={H} fill={C.room} />
      <rect x={0} y={0} width={W} height={1300} fill={C.wall} opacity={0.5} />
      {shot.shot_id === 's5-a' ? <Section film={film} frame={frame} t={t} /> : <JointEnd film={film} frame={frame} t={t} />}
      <text x={540} y={1100} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle" opacity={0.8}>
        {shot.shot_id === 's5-a' ? 'ROUTE NOT DRAWN, LENGTH ONLY' : 'PIPE JOINT, TYPE SHOWN'}
      </text>
    </svg>
    <RoomLight frame={frame} top={1150} />
    </>
  );
};
export default V143NewPipe;
