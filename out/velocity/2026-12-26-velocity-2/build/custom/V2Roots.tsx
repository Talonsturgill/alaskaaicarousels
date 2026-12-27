import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Chip, Desk, Frame, Marker, at, lerp, ramp, rnd, GOLD, PAPER, TEAL, DIM, MONO, INK} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-b: a timeline as ground. The UAF marker walks in at today's end; on "roots" it drives a gold
// root under the ground back to the 1862 node (UAF's own account, C16). Labels on their own words.
const GY = 760;
const X62 = 170, XNOW = 900;

function rootPath(k: number) {
  // an organic root from XNOW back to X62 under the ground, drawn to fraction k
  const pts: [number, number][] = [];
  const n = 40;
  for (let i = 0; i <= n; i++) {
    const u = i / n;
    const x = lerp(XNOW, X62, u);
    const y = GY + 60 + Math.sin(u * Math.PI) * 70 + Math.sin(u * 17) * 10;
    pts.push([x, y]);
  }
  const m = Math.max(1, Math.round(n * k));
  return 'M' + XNOW + ' ' + GY + ' ' + pts.slice(0, m + 1).map(([x, y]) => `L${x.toFixed(1)} ${y.toFixed(1)}`).join(' ');
}

const V2Roots: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const roots = at(film, 'l2', 'roots');
  const rk = ramp(f, roots - sec(0.45), 0.6, EASE.inOut);
  const dx = lerp(-40, 70, EASE.inOut(clamp01((f - (roots - sec(0.6))) / sec(1.4))));
  const walk = EASE.decel(clamp01((f - shot.from) / sec(0.8)));
  const mx = lerp(1150, XNOW, walk);
  const morrill = ramp(f, at(film, 'l2', 'land') - sec(0.12), 0.3);
  const lsg = ramp(f, at(film, 'l2', 'UAF') - sec(0.12), 0.3);
  const own = ramp(f, at(film, 'l2', 'year') - sec(0.12), 0.3);
  const glow = rk >= 1 ? 0.6 + 0.4 * Math.sin(f / 4) : 0;
  const ticks = [];
  for (let i = 1; i < 16; i++) {
    const x = lerp(X62, XNOW, i / 16);
    ticks.push(<line key={i} x1={x} y1={GY - 12} x2={x} y2={GY + 12} stroke={PAPER} strokeOpacity={0.35} strokeWidth={3} />);
  }
  // little side rootlets that grow behind the main root
  const lets = [];
  for (let i = 1; i < 8; i++) {
    const u = i / 8;
    if (rk < u) continue;
    const x = lerp(XNOW, X62, u);
    const y = GY + 60 + Math.sin(u * Math.PI) * 70 + Math.sin(u * 17) * 10;
    const g = clamp01((rk - u) * 6);
    const ang = (rnd(i) - 0.5) * 1.4 + Math.PI / 2;
    lets.push(<line key={i} x1={x} y1={y} x2={x + Math.cos(ang) * 50 * g} y2={y + Math.sin(ang) * 50 * g} stroke={GOLD} strokeWidth={4} strokeLinecap="round" opacity={0.7} />);
  }
  return (
    <Frame>
      <Desk f={f} tint="#1a2a22" seed={2} />
      <g transform={`translate(${dx}, 0)`}>
        {/* soil below the timeline */}
        <rect x={-200} y={GY} width={1500} height={420} fill="#2a2219" opacity={0.75} />
        {Array.from({length: 26}).map((_, i) => (
          <circle key={i} cx={(rnd(i + 40) * 1400 - 150)} cy={GY + 40 + rnd(i + 80) * 360} r={3 + rnd(i) * 5} fill="#4a3c2c" />
        ))}
        <line x1={X62 - 60} y1={GY} x2={XNOW + 140} y2={GY} stroke={PAPER} strokeWidth={6} />
        {ticks}
        {/* the 1862 node */}
        <circle cx={X62} cy={GY} r={30 + glow * 10} fill={GOLD} opacity={0.18 + 0.3 * glow} />
        <circle cx={X62} cy={GY} r={20} fill={rk >= 1 ? GOLD : DIM} stroke={PAPER} strokeWidth={4} />
        <text x={X62} y={GY - 44} fontFamily={MONO} fontSize={44} fontWeight={800} fill={PAPER} textAnchor="middle">1862</text>
        {/* today's node: the farm bill */}
        <rect x={XNOW - 26} y={GY - 26} width={52} height={52} rx={6} fill={PAPER} stroke={TEAL} strokeWidth={4} />
        <text x={XNOW - 10} y={GY + 200} fontFamily={MONO} fontSize={34} fontWeight={700} fill={TEAL} textAnchor="middle">FARM BILL</text>
        <path d={rootPath(rk)} fill="none" stroke={GOLD} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
        {lets}
        <Marker x={mx} y={GY - 34} k={1} s={1} glow={rk > 0 && rk < 1 ? 1 : 0} />
        <Chip x={X62 - 40} y={GY - 230} text="MORRILL ACT, 1862" k={morrill} color={GOLD} size={38} />
      </g>
      <Chip x={540} y={400} text="LAND, SEA AND SPACE GRANT" k={lsg} color={PAPER} size={36} anchor="middle" />
      <Chip x={540} y={1010} text="UAF'S OWN ACCOUNT" k={own} color={PAPER} size={32} anchor="middle" outline />
    </Frame>
  );
};
export default V2Roots;
