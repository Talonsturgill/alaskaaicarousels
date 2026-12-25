// Overhead study model: the white floating unit moored beside the steel platform, up to 30 anchors.
// Shots s1-a (anchors land, count reaches thirty), s1-c (the spread ring closes), s6-a (anchors turn
// to phantom, only planned), s6-b (the gold comment window, frame 0's framing for the loop).
import React from 'react';
import {H, W} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {RoomLight} from './V143Room';
import {C, MONO_F, SANS, after, backOut, cl, easeInOut, easeOut, mix, toward, wordF} from './V143Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const CX = 540;
const CY = 615;
const R = 330;
const N = 30;
// Six groups of five, a schematic spread (the notice gives no layout).
const ANCHORS = Array.from({length: N}, (_, i) => {
  const g = Math.floor(i / 5);
  const k = (i % 5) - 2;
  const a = ((g * 60 + 30 + k * 7) * Math.PI) / 180;
  return {x: CX + R * Math.cos(a), y: CY + R * Math.sin(a), a};
});
// Drop order: groups interleaved so the last four land around the ring.
const ORDER = [0, 10, 20, 5, 15, 25, 1, 11, 21, 6, 16, 26, 2, 12, 22, 7, 17, 27, 3, 13, 23, 8, 18, 28, 4, 14, 24, 9, 19, 29];

const Anchor: React.FC<{x: number; y: number; a: number; s: number; drop: number; phantom: number}> = ({x, y, a, s, drop, phantom}) => {
  const lift = (1 - drop) * 26;
  const sc = s * (1 + (1 - drop) * 0.8);
  const op = cl(drop * 3);
  const deg = (a * 180) / Math.PI;
  const shape = 'M 14 -15 L 20 -4 L 20 4 L 14 15 L -2 9 L -2 -9 Z';
  return (
    <g opacity={op}>
      <g transform={`translate(${x + 3 + lift * 0.6},${y + 4 + lift}) rotate(${deg}) scale(${sc})`} opacity={0.45 * (1 - phantom)}>
        <path d={shape} fill="#000" />
      </g>
      <g transform={`translate(${x},${y}) rotate(${deg}) scale(${sc})`}>
        <path d={shape} fill={C.white} fillOpacity={1 - phantom} stroke={phantom > 0 ? C.white : C.whiteShade}
          strokeWidth={phantom > 0 ? 2.4 : 1} strokeDasharray={phantom > 0.05 ? '4 3' : undefined} />
        <line x1={-2} y1={0} x2={-24} y2={0} stroke={C.white} strokeWidth={4} opacity={1 - phantom * 0.5} />
        <line x1={-24} y1={-5} x2={-24} y2={5} stroke={C.white} strokeWidth={3} opacity={1 - phantom * 0.5} />
      </g>
    </g>
  );
};

const V143Mooring: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const from = shot.from;
  const t = (frame - from) / Math.max(1, shot.dur);
  // Camera per shot. s6-b holds exactly frame 0's framing so the loop closes.
  let z = 1.0;
  if (id === 's1-a') z = mix(1.0, 1.04, easeInOut(t));
  if (id === 's1-c') z = mix(0.96, 0.9, easeInOut(t));
  if (id === 's6-a') z = mix(1.06, 1.1, easeInOut(t));
  if (id === 's6-b') z = 1.0;

  // Anchors placed: s1-a lands the last four, the thirtieth on "thirty".
  const thirty = wordF(film, 'l1', 'thirty');
  const landF = (rank: number) => thirty + Math.round((rank - (N - 1)) * 0.12 * 30) + 3;
  const drops = ORDER.map((_, rank) => (id === 's1-a' ? cl((frame - (landF(rank) - 10)) / 10) : 1));

  // Phantom: anchors become drawn-not-built on "planned" (s6-a), and stay phantom on s6-b.
  let phantom = 0;
  if (id === 's6-a') phantom = easeOut(toward(frame, wordF(film, 'l6', 'planned') + 4, 0.45));
  if (id === 's6-b') phantom = 1;

  // Ring: s1-c traces the spread and closes on "acres".
  const ringP = id === 's1-c' ? easeInOut(toward(frame, wordF(film, 'l1', 'acres') + 3, 1.15)) : id === 's6-a' ? 1 : 0;
  const ringR = R + 30;
  const circ = 2 * Math.PI * ringR;

  // Gold comment window on s6-b: rule draws on "comments", the date reads on "January".
  const comF = wordF(film, 'l6', 'comments');
  const janF = wordF(film, 'l6', 'January');
  const goldRule = id === 's6-b' ? easeOut(toward(frame, comF + 4, 0.35)) : 0;
  const goldDate = id === 's6-b' ? easeOut(toward(frame, janF + 3, 0.4)) : 0;

  const lineOp = 0.55 * (1 - phantom * 0.4);
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v143pool" cx="50%" cy="45%" r="60%">
          <stop offset="0%" stopColor={C.pool} />
          <stop offset="55%" stopColor={C.slate} />
          <stop offset="100%" stopColor={C.room} />
        </radialGradient>
        <linearGradient id="v143hull" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor={C.snow} />
          <stop offset="100%" stopColor={C.whiteShade} />
        </linearGradient>
        <linearGradient id="v143steel" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stopColor="#A7B0B7" />
          <stop offset="100%" stopColor={C.steelDark} />
        </linearGradient>
      </defs>
      <rect width={W} height={H} fill={C.room} />
      <g transform={`translate(${CX},${CY}) scale(${z}) translate(${-CX},${-CY})`}>
        {/* slate plinth with the lit pool, resin water top */}
        <rect x={60} y={150} width={960} height={930} rx={18} fill="url(#v143pool)" />
        <rect x={60} y={1080} width={960} height={36} fill={C.cut} />
        {Array.from({length: 22}, (_, i) => (
          <path key={i} d={`M ${90 + i * 44} 260 q 12 4 24 0`} stroke={C.resin} strokeWidth={2} opacity={0.18} fill="none"
            transform={`translate(0,${(i % 5) * 170 + ((frame * 0.3 + i * 13) % 40)})`} />
        ))}
        {/* spread ring, layout schematic */}
        {ringP > 0 && (
          <circle cx={CX} cy={CY} r={ringR} fill={C.white} fillOpacity={0.05 * ringP} stroke={C.white} strokeWidth={3}
            strokeDasharray={`${circ * ringP} ${circ}`} transform={`rotate(-90 ${CX} ${CY})`} opacity={0.85} />
        )}
        {ringP >= 1 && id === 's1-c' && (
          <text x={CX} y={CY - ringR - 24} fill={C.snow} fontFamily={MONO_F} fontSize={48} fontWeight={600} textAnchor="middle"
            opacity={easeOut(after(frame, wordF(film, 'l1', 'acres') + 3, 0.25))}>ABOUT 250 ACRES</text>
        )}
        {/* mooring lines from the hull ends */}
        {ANCHORS.map((p, i) => {
          const rank = ORDER.indexOf(i);
          const fx = p.x < CX ? CX - 150 : CX + 150;
          const d = drops[rank];
          if (d <= 0) return null;
          return (
            <line key={`m${i}`} x1={fx} y1={CY} x2={mix(fx, p.x, d)} y2={mix(CY, p.y, d)} stroke={C.white} strokeWidth={2}
              opacity={lineOp} strokeDasharray={phantom > 0.05 ? '7 6' : undefined} />
          );
        })}
        {/* steel platform, already built */}
        <g transform={`translate(${CX + 236},${CY - 8})`}>
          <rect x={-44} y={-44} width={96} height={96} fill="#000" opacity={0.4} transform="translate(8,10)" />
          <rect x={-48} y={-48} width={96} height={96} fill="url(#v143steel)" stroke={C.steelDark} strokeWidth={3} />
          <rect x={-30} y={-30} width={40} height={34} fill={C.steelDark} />
          <rect x={14} y={-26} width={22} height={52} fill={C.weather} opacity={0.8} />
          <circle cx={-12} cy={26} r={14} fill="none" stroke={C.key} strokeWidth={3} opacity={0.6} />
          {[[-48, -48], [48, -48], [-48, 48], [48, 48]].map(([x, y], i) => (
            <circle key={i} cx={x} cy={y} r={9} fill={C.steelDark} stroke="#2A3036" strokeWidth={2} />
          ))}
        </g>
        {/* white floating unit, study model */}
        <g transform={`translate(${CX - 40},${CY})`}>
          <path d="M -170 -44 L 150 -44 Q 196 0 150 44 L -170 44 Q -184 0 -170 -44 Z" fill="#000" opacity={0.45} transform="translate(9,12)" />
          <path d="M -170 -44 L 150 -44 Q 196 0 150 44 L -170 44 Q -184 0 -170 -44 Z" fill="url(#v143hull)" stroke={C.whiteShade} strokeWidth={2} />
          {[-110, -50, 10, 70].map((x) => (
            <ellipse key={x} cx={x} cy={0} rx={26} ry={26} fill={C.white} stroke={C.whiteShade} strokeWidth={2} />
          ))}
          {Array.from({length: 9}, (_, i) => (
            <line key={i} x1={-160 + i * 36} y1={-44} x2={-160 + i * 36} y2={44} stroke={C.whiteShade} strokeWidth={1} opacity={0.5} />
          ))}
          <rect x={-176} y={-30} width={22} height={60} fill={C.whiteShade} />
        </g>
        {ORDER.map((i, rank) => (
          <Anchor key={`a${i}`} x={ANCHORS[i].x} y={ANCHORS[i].y} a={ANCHORS[i].a} s={1.25} drop={drops[rank]} phantom={phantom} />
        ))}
      </g>
      {/* honesty tag, room air */}
      <text x={540} y={1060} fill={C.label} fontFamily={MONO_F} fontSize={36} textAnchor="middle" opacity={0.85}
        style={{display: id === 's6-b' ? 'none' : undefined}}>STUDY MODEL, LAYOUT SCHEMATIC</text>
      {id === 's6-b' && (
        <g>
          <rect x={540 - 400 * goldRule} y={1042} width={800 * goldRule} height={6} fill={C.gold} />
          <text x={540} y={1028} fill={C.gold} fontFamily={SANS} fontSize={56} fontWeight={700} textAnchor="middle"
            letterSpacing={2} opacity={goldRule}>COMMENTS CLOSE</text>
          <g opacity={goldDate} transform={`translate(0,${(1 - goldDate) * 14})`}>
            <text x={540} y={1102} fill={C.gold} fontFamily={MONO_F} fontSize={46} fontWeight={600} textAnchor="middle">JANUARY 15TH, 5 P.M. EASTERN</text>
          </g>
        </g>
      )}
    </svg>
    <RoomLight frame={frame} top={1150} />
    </>
  );
};
export default V143Mooring;
