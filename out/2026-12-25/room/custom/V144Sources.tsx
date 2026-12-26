import React from 'react';
import {W, H, FPS, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GOLD, PALE, HALO, MONOF, RT, ez, monoW, clampX, Captions, Tag, plateBox} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
// Seen from above: the same tundra, the noise source swinging to a new bearing on "shifts".
const CX = 540, CY = 800, R = 380;
const A0 = 215, A1 = 385; // degrees, clockwise through north
const pt = (a: number, r = R) => [CX + r * Math.cos((a * Math.PI) / 180), CY + r * Math.sin((a * Math.PI) / 180)];

const V144Sources: React.FC<Props> = ({shot, frame}) => {
  const t = frame / FPS;
  const sw = ez(frame, RT['l3:shifts'] - 0.1, 0.7); // swings on "shifts" (heard 19.72), just after the cut at 19.44
  const a = lerp(A0, A1, sw);
  const [sx, sy] = pt(a);
  const arcs = [0, 1, 2].map((i) => ((t - shot.from / FPS) / 1.3 + i / 3) % 1);
  const trailN = 24;
  let trail = '';
  for (let i = 0; i <= trailN; i++) {
    const [x, y] = pt(lerp(A0, a, i / trailN), R - 70);
    trail += `${i ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)} `;
  }
  const lw = monoW('NOISE SOURCE', 48);
  const lx = clampX(sx - lw / 2, lw);
  const ly = Math.max(480, Math.min(1090, sy + (sy < CY ? -50 : 90)));
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect width={W} height={H} fill="#26352A" />
      <defs>
        <clipPath id="v144land"><rect x={0} y={352} width={W} height={778} /></clipPath>
        <radialGradient id="v144glow"><stop offset="0" stopColor={GOLD} stopOpacity={0.95} /><stop offset="1" stopColor={GOLD} stopOpacity={0} /></radialGradient>
      </defs>
      <g clipPath="url(#v144land)">
        {Array.from({length: 120}, (_, i) => (
          <circle key={i} cx={(i * 97.3) % 1080} cy={300 + ((i * 53.7) % 830)} r={9 + (i % 4) * 3} fill="#3A4C35" />
        ))}
        {[[220, 980, 70], [860, 470, 52], [380, 420, 40], [900, 1040, 60]].map(([x, y, r], i) => (
          <ellipse key={i} cx={x} cy={y} rx={r} ry={r * 0.6} fill="#4F7F94" opacity={0.85 + 0.1 * Math.sin(frame * 0.2 + i)} />
        ))}
        {Array.from({length: 26}, (_, i) => {
          const x = 30 + ((i * 181) % 1020), y = 330 + ((i * 113) % 780);
          if (Math.hypot(x - CX, y - CY) < 215) return null;
          const r = 22 + (i % 3) * 8;
          let d = '';
          for (let k = 0; k < 16; k++) {
            const rr = k % 2 ? r * 0.45 : r;
            const aa = (k * Math.PI) / 8 + i;
            d += `${k ? 'L' : 'M'}${(x + rr * Math.cos(aa)).toFixed(1)},${(y + rr * Math.sin(aa)).toFixed(1)} `;
          }
          return <g key={i}><ellipse cx={x + 10} cy={y + 10} rx={r} ry={r * 0.8} fill="#141D15" opacity={0.6} /><path d={d + 'Z'} fill="#0F2418" /></g>;
        })}
        {arcs.map((u, i) => (
          <circle key={i} cx={sx} cy={sy} r={lerp(30, 900, u)} fill="none" stroke={GOLD} strokeWidth={7} opacity={(1 - u) * 0.9} />
        ))}
        <circle cx={sx} cy={sy} r={110} fill="url(#v144glow)" />
      </g>
      <circle cx={CX} cy={CY} r={200} fill="none" stroke={PALE} strokeWidth={4} strokeDasharray="14 10" />
      <rect {...plateBox(CX, CY + 16, 'THIS GROUND', 48, 'middle')} rx={8} fill={HALO} opacity={0.94} />
      <text x={CX} y={CY + 16} textAnchor="middle" fill={PALE} fontFamily={MONOF} fontSize={48} fontWeight={700}
        stroke={HALO} strokeWidth={8} paintOrder="stroke">THIS GROUND</text>
      {sw > 0.02 && <path d={trail} stroke={PALE} strokeWidth={8} fill="none" strokeLinecap="round" />}
      {sw > 0.02 && (() => {
        const [ax, ay] = pt(a, R - 70);
        const tang = ((a + 90) * Math.PI) / 180;
        return <path d={`M${ax + 26 * Math.cos(tang)},${ay + 26 * Math.sin(tang)} L${ax + 14 * Math.cos(tang - 2.2)},${ay + 14 * Math.sin(tang - 2.2)} L${ax + 14 * Math.cos(tang + 2.2)},${ay + 14 * Math.sin(tang + 2.2)} Z`} fill={PALE} />;
      })()}
      <rect {...plateBox(lx, ly, 'NOISE SOURCE', 48)} rx={8} fill={HALO} opacity={0.94} />
      <text x={lx} y={ly} fill={GOLD} fontFamily={MONOF} fontSize={48} fontWeight={700} stroke={HALO} strokeWidth={8} paintOrder="stroke">NOISE SOURCE</text>
    </svg>
    <Tag />
    <Captions frame={frame} />
    </>
  );
};
export default V144Sources;
