import React from 'react';
import {W, H, FPS, clamp01, lerp, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GOLD, PALE, HALO, MONOF, RT, fr, ez, bump, Captions, Tag, plateBox} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const HOR = 760, SRC = {x: 70, y: 772};

// plain figure, no likeness. arm: 0 down, 1 pointing toward the noise. look: eyes slide toward it.
const Person: React.FC<{x: number; y: number; s: number; color: string; arm: number; look: number; blink: boolean; nod: number; breath: number}> =
  ({x, y, s, color, arm, look, blink, nod, breath}) => (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <g transform={`translate(0 170) scale(1 ${1 + breath}) translate(0 -170)`}>
        <path d="M-66,170 C-66,62 -42,42 0,42 C42,42 66,62 66,170 Z" fill={color} stroke={HALO} strokeWidth={3} />
      </g>
      <g transform={`rotate(${lerp(8, 104, arm)} -50 66)`}>
        <rect x={-62} y={58} width={24} height={104} rx={12} fill={color} stroke={HALO} strokeWidth={2} />
      </g>
      <g transform={`translate(${-14 * look} ${6 * nod}) rotate(${-10 * look})`}>
        <circle cx={0} cy={0} r={38} fill={color} stroke={HALO} strokeWidth={3} />
        {!blink && <circle cx={-13 - 4 * look} cy={-4} r={5} fill={HALO} />}
        {!blink && <circle cx={11 - 4 * look} cy={-4} r={5} fill={HALO} />}
        {blink && <rect x={-20 - 4 * look} y={-5} width={38} height={3} fill={HALO} />}
      </g>
    </g>
  );

const V144Field: React.FC<Props> = ({shot, frame}) => {
  const t = frame / FPS;
  const point = ez(frame, RT['l3:attribute'] - 0.2, 0.4);
  // the second author holds its eyes on the glow from the cut (a moving hold: breath and blinks only), so the label
  // and the hit are the only signal on "zero six radians"
  const look = 1;
  const lab = settle(clamp01((frame - fr(RT['l3:radians']) + 2) / fr(0.35)));
  const breathG = 0.012 * bump(frame, RT['l3:attribute'] + 0.3, 1.2);
  const breathP = 0.012 * bump(frame, shot.from / FPS + 0.4, 1.4);
  // blinks keyed to the line's pauses between phrases, not a timer
  const blinkG = Math.abs(t - 17.43) < 0.05 || Math.abs(t - 18.88) < 0.05;
  const blinkP = Math.abs(t - 17.03) < 0.05 || Math.abs(t - 19.3) < 0.05;
  const arcs = [0, 1, 2, 3].map((i) => ((t - shot.from / FPS) / 1.5 + i / 4) % 1);
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v144fsky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#0E1820" />
          <stop offset="1" stopColor="#34495A" />
        </linearGradient>
        <linearGradient id="v144fgr" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#3D4B36" />
          <stop offset="1" stopColor="#1B241A" />
        </linearGradient>
        <radialGradient id="v144src"><stop offset="0" stopColor={GOLD} stopOpacity={0.9} /><stop offset="1" stopColor={GOLD} stopOpacity={0} /></radialGradient>
      </defs>
      <rect width={W} height={H} fill="url(#v144fsky)" />
      {/* the whole stack sits 110 px lower, clear of the ILLUSTRATION tag (y 250..322) */}
      <g transform="translate(0 110)">
      <rect x={0} y={HOR} width={W} height={H - HOR} fill="url(#v144fgr)" />
      {Array.from({length: 26}, (_, i) => {
        const x = -20 + i * 44 + ((i * 17) % 20);
        const h = 34 + ((i * 29) % 50);
        const sw = 2 * Math.sin(frame * 0.05 + i);
        return <path key={i} d={`M${x + sw},${HOR - h} L${x + 13},${HOR} L${x - 13},${HOR} Z`} fill="#0A1310" />;
      })}
      {/* noise arriving across the tundra from one direction, drawn as ground waves */}
      <circle cx={SRC.x} cy={SRC.y} r={90} fill="url(#v144src)" opacity={0.8 + 0.2 * Math.sin(frame * 0.3)} />
      {arcs.map((u, i) => (
        <ellipse key={i} cx={SRC.x} cy={SRC.y} rx={lerp(40, 1100, u)} ry={lerp(10, 300, u)} fill="none" stroke={GOLD} strokeWidth={6}
          opacity={(1 - u) * 0.85} />
      ))}
      {Array.from({length: 14}, (_, i) => {
        const x = 40 + ((i * 151) % 1000), y = 840 + ((i * 67) % 230), r = 26 + ((i * 13) % 22);
        return <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.45} fill="#4A5A3E" stroke="#222C1E" strokeWidth={3} />;
      })}
      <Person x={545} y={770} s={1.45} color={GOLD} arm={point} look={1} blink={blinkG} nod={0} breath={breathG} />
      <Person x={835} y={782} s={1.38} color={GOLD} arm={0} look={look} blink={blinkP} nod={0} breath={breathP} />
      <rect {...plateBox(690, 690, 'THE AUTHORS', 48, 'middle')} rx={8} fill={HALO} opacity={0.94} />
      <text x={690} y={690} textAnchor="middle" fill={PALE} fontFamily={MONOF} fontSize={48} fontWeight={700}
        stroke={HALO} strokeWidth={8} paintOrder="stroke">THE AUTHORS</text>
      <g opacity={Math.min(1, lab)} transform={`translate(0 ${lerp(-24, 0, Math.min(1, lab))})`}>
        <rect {...plateBox(140, 470, '0.06 RAD', 84)} rx={8} fill={HALO} opacity={0.94} />
        <rect {...plateBox(140, 540, 'FROM NOISE DIRECTION', 48)} rx={8} fill={HALO} opacity={0.94} />
        <text x={140} y={470} fill={GOLD} fontFamily={MONOF} fontSize={84} fontWeight={700} stroke={HALO} strokeWidth={9} paintOrder="stroke">0.06 RAD</text>
        <text x={140} y={540} fill={PALE} fontFamily={MONOF} fontSize={48} fontWeight={600} stroke={HALO} strokeWidth={8} paintOrder="stroke">FROM NOISE DIRECTION</text>
        <path d={`M170,566 Q150,680 ${SRC.x + 30},${SRC.y - 50}`} stroke={PALE} strokeWidth={4} strokeDasharray="10 8" fill="none" />
      </g>
      </g>
    </svg>
    <Tag />
    <Captions frame={frame} />
    </>
  );
};
export default V144Field;
