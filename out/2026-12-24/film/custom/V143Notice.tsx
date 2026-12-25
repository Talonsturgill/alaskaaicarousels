// FERC's scoping notice, retyped as a document (APPLY-1). Rows at 56 px inside x 140 to 880.
// s2-a: FEDERAL ENERGY / REGULATORY COMMISSION lights on "FERC" + 0.1, OPEN FOR COMMENTS strikes on
// "scoping" + 0.2 with a 6 percent punch, the Cook Inlet locator lifts off at full size in 0.2 s from the
// cut (never shrunk, never over the heading), COOK INLET, ALASKA lights on "Cook". s2-b: insert lower on the sheet, COOK INLET, LNG, LLC lights 0.1 s after the
// cut, PLANNED IMPORT PROJECT on "import", the camera tilts down to the date row on "notice", the underline
// runs on "sixteenth" + 0.13.
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Caustics} from './V143Room';
import {Locator} from './V143Mooring';
import {C, MONO_F, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const ROWS: {key: string; text: string; y: number}[] = [
  {key: 'ferc1', text: 'FEDERAL ENERGY', y: 340},
  {key: 'ferc2', text: 'REGULATORY COMMISSION', y: 404},
  {key: 'notice', text: 'NOTICE OF SCOPING', y: 500},
  {key: 'cook', text: 'COOK INLET, ALASKA', y: 566},
  {key: 'app', text: 'COOK INLET LNG, LLC', y: 1320},
  {key: 'docket', text: 'DOCKET NO. PF26-11-000', y: 1386},
  {key: 'proj', text: 'PLANNED IMPORT PROJECT', y: 1452},
];
const DATE_Y = 1900;
const PAPER = {x: 120, y: 260, w: 780, h: 1800};

const V143Notice: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = (frame - shot.from) / Math.max(1, shot.dur);
  const sec = (s: number) => Math.round(s * 30);
  const fercF = wordF(film, 'l2', 'FERC') + 3;
  const stampF = wordF(film, 'l2', 'scoping') + 6;
  const cookF = wordF(film, 'l2', 'Cook') + 4;
  const importF = wordF(film, 'l2', 'import') + 4;
  const noticeF = wordF(film, 'l2', 'notice') + 3;
  const ulF = wordF(film, 'l2', 'sixteenth') + 4;
  // judge look-2 A7: the stamp accelerates down and strikes ON stampF (the sfx frame), no early overshoot
  const stamp = id === 's2-a' ? Math.pow(cl((frame - stampF + 5) / 5), 2) : 1;
  const stampOp = id === 's2-a' ? cl((frame - stampF + 5) / 3) : 1;
  const punch = id === 's2-a' ? 0.06 * Math.max(0, 1 - Math.abs(frame - stampF) / 7) : 0;
  const ul = id === 's2-b' ? easeInOut(toward(frame, ulF, 0.35)) : 0;
  const lit = (key: string): number => {
    if (key === 'ferc1' || key === 'ferc2') return id === 's2-a' ? easeOut(after(frame, fercF - 3, 0.15)) : 0.35;
    if (key === 'cook') return id === 's2-a' ? easeOut(after(frame, cookF - 3, 0.15)) * (1 - easeOut(after(frame, sec(6.7), 0.2))) : 0;
    if (key === 'app') return id === 's2-b' ? easeOut(after(frame, shot.from + 3 - 3, 0.15)) : 0;
    if (key === 'proj') return id === 's2-b' ? easeOut(after(frame, importF - 3, 0.15)) : 0;
    return 0;
  };
  // camera: s2-a the top of the sheet with a slow push; s2-b lower on the sheet, tilting down to the date row
  let oy = 0;
  let z = 1.0;
  if (id === 's2-a') z = mix(1.0, 1.0, t) + punch;
  if (id === 's2-b') oy = mix(960, 1340, easeInOut(toward(frame, noticeF + sec(0.4), 0.9)));
  // the row lights print in during s2-a's first beat
  const printP = (i: number) => (id === 's2-a' ? easeOut(after(frame, shot.from + i * 2, 0.2)) : 1);
  // locator (judge look-2 T5): it never shrinks, so COOK INLET stays 56 px; it lifts off its s1 place
  // and fades out in 0.2 s from the cut, gone before NOTICE OF SCOPING prints (row 2 at the cut + 4 frames)
  const lift = id === 's2-a' ? easeOut(after(frame, shot.from, 0.2)) : 1;
  const locOp = id === 's2-a' ? 1 - lift : 0;
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v143desk" cx="50%" cy="40%" r="75%">
          <stop offset="0%" stopColor={C.pool} />
          <stop offset="100%" stopColor={C.room} />
        </radialGradient>
        <linearGradient id="v143paper" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor={C.snow} />
          <stop offset="100%" stopColor={C.white} />
        </linearGradient>
        <clipPath id="v143win"><rect x={0} y={150} width={W} height={1070} /></clipPath>
      </defs>
      <rect width={W} height={H} fill="url(#v143desk)" />
      <Caustics frame={frame} x={0} y={120} w={W} h={1800} n={22} op={0.22} amp={20} color="#4E6B78" />
      <g clipPath="url(#v143win)">
        <g transform={`translate(510,640) scale(${z}) translate(-510,${-640 - oy})`}>
          <rect x={PAPER.x + 14} y={PAPER.y + 18} width={PAPER.w} height={PAPER.h} fill="#000" opacity={0.45} />
          <rect x={PAPER.x} y={PAPER.y} width={PAPER.w} height={PAPER.h} fill="url(#v143paper)" />
          {ROWS.map((r, i) => {
            const l = lit(r.key);
            const p = printP(i);
            return (
              <g key={r.key} opacity={p}>
                {l > 0 && <rect x={140} y={r.y - 50} width={740 * l} height={64} rx={6} fill={C.key} />}
                <text x={510} y={r.y} fill={C.ink} fontFamily={MONO_F} fontSize={56} fontWeight={700} textAnchor="middle">{r.text}</text>
              </g>
            );
          })}
          <line x1={150} y1={610} x2={870} y2={610} stroke={C.ink} strokeWidth={3} />
          {Array.from({length: 8}, (_, i) => (
            <rect key={`b${i}`} x={160} y={650 + i * 36} width={i === 7 ? 380 : 700} height={12} rx={6} fill={C.ink} opacity={0.25} />
          ))}
          {Array.from({length: 9}, (_, i) => (
            <rect key={`c${i}`} x={160} y={1510 + i * 36} width={i === 8 ? 300 : 700} height={12} rx={6} fill={C.ink} opacity={0.25} />
          ))}
          <text x={150} y={DATE_Y} fill={C.ink} fontFamily={MONO_F} fontSize={56} fontWeight={700}>DATED DECEMBER 16TH</text>
          <line x1={146} y1={DATE_Y + 18} x2={146 + 650 * ul} y2={DATE_Y + 18} stroke={C.ink} strokeWidth={9} strokeLinecap="round" />
          {/* OPEN FOR COMMENTS, ink stamp on the body text */}
          <g opacity={stampOp} transform={`translate(500,800) rotate(-7) scale(${mix(1.5, 1, cl(stamp))})`}>
            <rect x={-300} y={-96} width={600} height={176} rx={10} fill={C.snow} fillOpacity={0.85} stroke={C.ink} strokeWidth={8} />
            <text x={0} y={-20} fill={C.ink} fontFamily={MONO_F} fontSize={64} fontWeight={800} textAnchor="middle">OPEN FOR</text>
            <text x={0} y={52} fill={C.ink} fontFamily={MONO_F} fontSize={64} fontWeight={800} textAnchor="middle">COMMENTS</text>
          </g>
        </g>
      </g>
      {id === 's2-a' && locOp > 0.01 && (
        <Locator x={540} y={262 - 260 * lift} w={340} h={240} op={locOp} s={1} />
      )}
    </svg>
  );
};
export default V143Notice;
