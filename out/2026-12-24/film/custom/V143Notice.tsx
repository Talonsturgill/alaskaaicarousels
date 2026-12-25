// FERC's scoping notice, retyped as a document close-up. s2-a: the rows print and SCOPING is stamped on
// "scoping". s2-b: insert on the date row, underlined on "sixteenth".
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {C, MONO_F, SANS, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ROWS: {text: string; size: number; weight: number; y: number; font?: string}[] = [
  {text: 'FEDERAL ENERGY REGULATORY COMMISSION', size: 27, weight: 600, y: 300},
  {text: 'COOK INLET LNG, LLC', size: 34, weight: 600, y: 372},
  {text: 'DOCKET NO. PF26-11-000', size: 30, weight: 500, y: 420},
  {text: 'NOTICE OF SCOPING PERIOD', size: 44, weight: 800, y: 512, font: SANS},
  {text: 'PLANNED IMPORT PROJECT', size: 30, weight: 500, y: 562},
  {text: 'COOK INLET, ALASKA', size: 30, weight: 500, y: 606},
];
const DATE_Y = 930;

const V143Notice: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const printStart = film.timing ? wordF(film, 'l2', 'Now') - 12 : 0;
  const stampF = wordF(film, 'l2', 'scoping') + 6;
  const stamp = id === 's2-a' ? backOut(toward(frame, stampF, 0.22)) : 1;
  const stampOp = id === 's2-a' ? cl((frame - (stampF - 7)) / 4) : 1;
  const ulF = wordF(film, 'l2', 'sixteenth') + 4;
  const ul = id === 's2-b' ? easeInOut(toward(frame, ulF, 0.45)) : 0;
  // camera: s2-a whole sheet with a slow push, s2-b insert on the date row
  const z = id === 's2-a' ? mix(1.0, 1.05, easeInOut(t)) : mix(1.85, 1.95, easeInOut(t));
  const fy = id === 's2-a' ? 640 : 960;
  const fx = id === 's2-a' ? 540 : 405;
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v143desk" cx="50%" cy="40%" r="70%">
          <stop offset="0%" stopColor={C.pool} />
          <stop offset="100%" stopColor={C.room} />
        </radialGradient>
        <linearGradient id="v143paper" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor={C.snow} />
          <stop offset="100%" stopColor={C.white} />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill="url(#v143desk)" />
      <g transform={`translate(540,640) scale(${z}) translate(${-fx},${-fy})`}>
        <g transform="rotate(-1.5 540 640)">
          <rect x={150} y={210} width={780} height={880} fill="#000" opacity={0.45} transform="translate(14,18)" />
          <rect x={150} y={210} width={780} height={880} fill="url(#v143paper)" />
          {ROWS.map((r, i) => {
            const p = id === 's2-a' ? easeOut(after(frame, printStart + i * 4, 0.3)) : 1;
            return (
              <text key={i} x={540} y={r.y + (1 - p) * 10} fill={C.ink} opacity={p} fontFamily={r.font || MONO_F} fontSize={r.size}
                fontWeight={r.weight} textAnchor="middle">{r.text}</text>
            );
          })}
          <line x1={210} y1={640} x2={870} y2={640} stroke={C.ink} strokeWidth={2} opacity={0.6} />
          {Array.from({length: 7}, (_, i) => {
            const p = id === 's2-a' ? easeOut(after(frame, printStart + 26 + i * 3, 0.25)) : 1;
            return <rect key={i} x={210} y={676 + i * 30} width={(i === 6 ? 380 : 660) * p} height={10} rx={5} fill={C.ink} opacity={0.22} />;
          })}
          <text x={210} y={DATE_Y} fill={C.ink} fontFamily={MONO_F} fontSize={34} fontWeight={600}>DATED DECEMBER 16TH</text>
          <line x1={206} y1={DATE_Y + 14} x2={206 + 400 * ul} y2={DATE_Y + 14} stroke={C.ink} strokeWidth={6} strokeLinecap="round" />
          {/* SCOPING stamp, ink on paper */}
          <g opacity={stampOp} transform={`translate(470,790) rotate(-9) scale(${mix(1.5, 1, cl(stamp))})`}>
            <rect x={-150} y={-46} width={300} height={92} rx={8} fill="none" stroke={C.ink} strokeWidth={7} />
            <text x={0} y={22} fill={C.ink} fontFamily={SANS} fontSize={60} fontWeight={900} textAnchor="middle" letterSpacing={3}>SCOPING</text>
          </g>
        </g>
      </g>
      <text x={540} y={1100} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle" opacity={0.8}>NOTICE RETYPED, NOT A SCAN</text>
    </svg>
    <RoomLight frame={frame} top={1150} />
    </>
  );
};
export default V143Notice;
