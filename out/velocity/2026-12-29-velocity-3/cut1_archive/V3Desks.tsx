import React from 'react';
import {EASE} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, wf} from './V3Kit';
import {Forecaster, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2a: the six sit California's later test at their desks, the grey ETAS baseline at the end desk.
// The wall calendar flips from 2018 to 2019 TO 2026 on "later"; the pencils go down on "quakes".
const XS = [150, 268, 386, 504, 622, 740];

const Desk: React.FC<{x: number; y: number; w?: number; scribble: number; id: string}> = ({x, y, w = 104, scribble, id}) => (
  <g>
    <rect x={x - w / 2} y={y} width={w} height={14} fill="#6B5233" />
    <line x1={x - w / 2 + 10} y1={y + 14} x2={x - w / 2 + 10} y2={y + 110} stroke="#4A3922" strokeWidth={8} />
    <line x1={x + w / 2 - 10} y1={y + 14} x2={x + w / 2 - 10} y2={y + 110} stroke="#4A3922" strokeWidth={8} />
    <rect x={x - 30} y={y - 8} width={60} height={10} fill={C.paper} />
    <clipPath id={`sc-${id}`}><rect x={x - 28} y={y - 8} width={56 * scribble} height={10} /></clipPath>
    <line x1={x - 26} y1={y - 3} x2={x + 26} y2={y - 3} stroke={C.ink} strokeWidth={3} clipPath={`url(#sc-${id})`} />
  </g>
);

const V3Desks: React.FC<Props> = ({film, shot, frame}) => {
  const lF = wf(film, 'l2', 'later');
  const qF = wf(film, 'l2', 'quakes');
  const flip = landK(frame, lF, 0.35, EASE.inOut);
  const write = fromK(frame, qF, 0.5);
  const deskY = 900;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id="s2a" warm />
        <g transform={push(frame, shot.from, shot.dur, 0.04, 540, 760)}>
          {/* floor */}
          <path d="M0 1010 L1080 1010 L1080 1920 L0 1920 Z" fill="#3A2C1C" />
          <path d="M0 1010 L1080 1010" stroke={C.sand} strokeWidth={3} opacity={0.6} />
          <text x={540} y={1150} textAnchor="middle" fontFamily={SANS} fontSize={60} fontWeight={800} fill={C.sand} opacity={0.75} letterSpacing={12}>CALIFORNIA</text>
          {/* wall calendar */}
          <g transform="translate(540 470)">
            <rect x={-370} y={-110} width={740} height={220} rx={12} fill={C.paper} stroke={C.ink} strokeWidth={4} />
            <rect x={-370} y={-110} width={740} height={50} rx={12} fill={C.red} />
            <circle cx={-220} cy={-110} r={10} fill={C.ink} />
            <circle cx={220} cy={-110} r={10} fill={C.ink} />
            <g transform={`scale(1 ${Math.abs(1 - 2 * flip)})`}>
              <text x={0} y={60} textAnchor="middle" fontFamily={SANS} fontSize={flip < 0.5 ? 110 : 96} fontWeight={800} fill={C.ink}>
                {flip < 0.5 ? '2018' : '2019 TO 2026'}
              </text>
            </g>
          </g>
          {XS.map((x, i) => (
            <g key={i}>
              <Forecaster id={`d${i}`} x={x - 8} y={deskY + 62} s={0.95} nn={i >= 4} seated card={0} head={8 + 8 * write} bob={Math.sin(frame / 8 + i) * 1.5} />
              <Desk x={x} y={deskY} scribble={write * (0.7 + 0.05 * i)} id={`k${i}`} />
            </g>
          ))}
          {/* the baseline: a plain grey forecaster, no learning, at the end desk */}
          <Forecaster id="base" x={892} y={deskY + 62} s={0.95} seated tone="#8C969E" head={4} bob={Math.sin(frame / 10) * 1.5} />
          <Desk x={900} y={deskY} scribble={write * 0.9} id="kb" />
          <Tag x={900} y={760} text="ETAS" size={52} anchor="middle" color="#C9D1D7" />
        </g>
      </svg>
    </div>
  );
};
export default V3Desks;
