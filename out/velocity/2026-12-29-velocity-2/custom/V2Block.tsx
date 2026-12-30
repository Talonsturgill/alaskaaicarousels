import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, lerp, rnd, wf} from './V2Kit';
import {House, Illo, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1b: rows of lit homes on the hill; one 1 MW block drops into its slot on "megawatt" and its glow runs out
//      along the lines through every row; SITKA DRAFT ORDINANCE, FINDING B seats on "Sitka's".
const BX = 540, BY = 700; // in scene px; the scene is drawn 150 px lower // block centre when seated

const V2Block: React.FC<Props> = ({film, shot, frame}) => {
  const mF = wf(film, 'l1', 'megawatt');
  const drop = landK(frame, mF, 0.35, EASE.accel);
  const after = (frame - mF) / 30;
  const squash = after >= 0 ? 1 - 0.08 * Math.exp(-after * 10) * Math.cos(after * 40) : 1;
  // seen from overhead, the block drops toward its slot: big and near, then seated. It never crosses the labels.
  const near = 1 + 0.3 * (1 - drop);
  const glow = fromK(frame, mF, 1.1, EASE.inOut);
  const cam = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const camY = lerp(-30, 10, cam) + 150;
  const walls = [C.wall1, C.wall2, C.wall3, C.wall4, C.wall5];
  // rows: far (top) to near (bottom); each row's houses get the glow as it passes
  const rows = [
    {y: 760, s: 0.42, n: 9}, {y: 860, s: 0.55, n: 7}, {y: 985, s: 0.72, n: 6}, {y: 1140, s: 0.92, n: 5}, {y: 1330, s: 1.15, n: 4}, {y: 1560, s: 1.4, n: 4}, {y: 1800, s: 1.6, n: 3},
  ];
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v2b-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#141B33" />
          <stop offset="0.6" stopColor="#3A3A66" />
          <stop offset="1" stopColor="#B77A6C" />
        </linearGradient>
        <radialGradient id="v2b-glow" cx={BX} cy={BY} r="900" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor={C.warm} stopOpacity={0.35 * glow} />
          <stop offset="1" stopColor={C.warm} stopOpacity={0} />
        </radialGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={1920} fill="#1A2030" />
      <g transform={`translate(0 ${camY})`}>
        <rect x={0} y={-260} width={1080} height={960} fill="url(#v2b-sky)" />
        <path d="M0 560 L140 430 L260 500 L400 380 L540 470 L700 360 L860 480 L1080 400 L1080 760 L0 760 Z" fill={C.mtn2} />
        <path d={`M0 700 ${Array.from({length: 28}).map((_, i) => `L${i * 40 + 20} ${640 + (i % 3) * 14} L${i * 40 + 40} ${680 + (i % 2) * 10}`).join(' ')} L1080 700 L1080 1920 L0 1920 Z`} fill="#1E2A2C" />
        <rect x={0} y={1920 / 2} width={1080} height={1000} fill="url(#v2b-glow)" />
        {/* the lines from the block fan out down the hill; a pulse runs along each */}
        {rows.map((rw, ri) => {
          const tx = 540 + (ri % 2 ? -1 : 1) * 30;
          const k = clamp01(glow * 1.5 - ri * 0.14);
          return (
            <g key={ri}>
              <path d={`M${BX} ${BY + 80} Q ${tx} ${(BY + rw.y) / 2} ${tx} ${rw.y - 30}`} stroke={k > 0.02 ? C.gold : '#3A4050'} strokeWidth={3 + ri} fill="none" opacity={0.35 + 0.65 * k} />
              <path d={`M0 ${rw.y - 30} L1080 ${rw.y - 30}`} stroke={k > 0.02 ? C.gold : '#3A4050'} strokeWidth={2 + ri * 0.8} opacity={0.25 + 0.6 * k} strokeDasharray={k > 0.02 ? undefined : '6 6'} />
            </g>
          );
        })}
        {rows.map((rw, ri) => {
          const span = 1080 + 200;
          const gap = span / rw.n;
          const hw = 150 * rw.s, hh = 120 * rw.s;
          return Array.from({length: rw.n}).map((_, i) => {
            const x = -100 + gap * i + (ri % 2) * gap * 0.5 + (rnd(ri * 20 + i) - 0.5) * 20;
            const k = clamp01(glow * 1.5 - ri * 0.14 - Math.abs(x - 540) / 2600);
            const flash = Math.exp(-Math.pow((glow * 1.5 - ri * 0.14 - 0.25) * 5, 2));
            return <House key={`${ri}-${i}`} x={x} y={rw.y - hh} w={hw} h={hh} wall={walls[(ri * 3 + i) % 5]} lit={Math.min(1, 0.72 + 0.28 * k + 0.25 * flash)} seed={ri * 20 + i} door={ri > 2} />;
          });
        })}
        {/* the 1 MW block: a pad-mounted power block with its own number, dropping into its slot */}
        <ellipse cx={BX} cy={BY + 92} rx={190 * (0.4 + 0.6 * drop)} ry={26} fill="#000" opacity={0.35 * drop} />
        <rect x={BX - 200} y={BY + 70} width={400} height={30} fill="#3A3F4A" stroke="#0B0F16" strokeWidth={3} />
        <g opacity={drop > 0 ? 1 : 0} transform={`translate(${BX} ${BY - 15}) scale(${near}) translate(${-BX} ${-(BY - 15)}) translate(${BX} ${BY + 80}) scale(${1 / squash} ${squash}) translate(${-BX} ${-(BY + 80)})`}>
          <rect x={BX - 170} y={BY - 110} width={340} height={190} rx={12} fill="#5F7F69" stroke="#0B0F16" strokeWidth={4} />
          <rect x={BX - 150} y={BY - 92} width={300} height={154} rx={8} fill="#4C6B56" />
          {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={BX - 150 + i * 52} y={BY - 128} width={30} height={22} rx={4} fill="#8A949E" stroke="#0B0F16" strokeWidth={2.5} />)}
          <text x={BX} y={BY + 24} textAnchor="middle" fontFamily={SANS} fontSize={104} fontWeight={900} fill={glow > 0.02 ? C.warm : '#E9E2D0'}>1 MW</text>
          <rect x={BX - 170} y={BY - 110} width={340} height={190} rx={12} fill={C.warm} opacity={0.18 * Math.exp(-Math.max(0, after) * 3) * (after >= 0 ? 1 : 0)} />
        </g>
      </g>
      <Illo />
      <Tag x={150} y={560} text="100 TO 300" size={104} color={C.gold} />
      <Tag x={150} y={648} text="HOMES" size={64} color={C.snow} />
      <Tag x={150} y={1028} text="SITKA DRAFT LAW" size={52} color={C.snow} />
      <Tag x={150} y={1096} text="DATA CENTER PAUSE" size={52} color={C.gold} />

    </svg>
  );
};
export default V2Block;
