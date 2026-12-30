// Engraved figures, fish and props for deck Reel No.148. Rim-lit ink silhouettes drawn in the plates' silver,
// so the people who are billed act inside the same printed world as the charts.
import React from 'react';
import {C} from './V148Kit';

export type Pose = {
  lean?: number;      // degrees, the upper body leans from the hip, + toward facing
  head?: number;      // degrees of head tilt, + looks up
  turn?: number;      // 0..1 head turned toward camera (shows a sliver of face light)
  rS?: number; rE?: number;   // far arm: shoulder and elbow, degrees. 0 hangs down, + swings forward and up
  lS?: number; lE?: number;   // near arm
  sit?: number;       // 0 standing, 1 seated on a crate
  walk?: number;      // walk phase in radians (0 = feet together)
  stance?: number;    // 0 feet together, 1 a wide working stance
  kneel?: number;     // 0..1 near knee drops toward the deck (crouch to work low)
  breath?: number;    // film frame, for a slow breath in the chest and shoulders
  item?: 'clipboard' | 'envelope' | 'page' | 'tablet' | 'none';
  itemOpen?: number;  // envelope flap 0..1
  cap?: boolean;      // watch cap with a brim
  hardhat?: boolean;  // a deck hard hat
  vest?: string;      // a work vest over the coat (observers)
  tie?: boolean;      // lanyard (agency)
  coat?: string;      // body ink
  watch?: boolean;    // a wristwatch on the near wrist, face toward the viewer
};

const rad = (d: number) => (d * Math.PI) / 180;
const arm = (sx: number, sy: number, a: number, e: number, l1 = 84, l2 = 80) => {
  const ex = sx + l1 * Math.sin(rad(a)), ey = sy + l1 * Math.cos(rad(a));
  const hx = ex + l2 * Math.sin(rad(a + e)), hy = ey + l2 * Math.cos(rad(a + e));
  return {ex, ey, hx, hy, ang: a + e};
};

/** A figure whose feet sit at (x, y). s scales it (430 px tall at 1), face 1 looks right, -1 left.
 *  The legs plant; the upper body leans from the hip, so a seated or bending figure keeps its weight. */
export const Fig: React.FC<{x: number; y: number; s?: number; face?: 1 | -1; pose: Pose; id: string}> = ({x, y, s = 1, face = 1, pose, id}) => {
  const {lean = 0, head = 0, turn = 0, rS = 8, rE = 10, lS = -6, lE = 8, sit = 0, walk = 0, stance = 0.3, kneel = 0,
    item = 'none', itemOpen = 0, cap = false, hardhat = false, tie = false, vest, watch = false} = pose;
  const ink = pose.coat || '#0E1A27';
  const br = pose.breath !== undefined ? Math.sin(pose.breath / 22) : 0;
  const hipY = -200 + sit * 92 + kneel * 60;
  const shY = hipY - 140 - br * 2;
  const sw = Math.sin(walk) * 24;
  const st = stance * 26;
  // legs: hip -> knee -> ankle. Standing knees flex a little; seated thighs run forward and shins drop.
  const hipF = {x: 12, y: hipY + 24}, hipB = {x: -12, y: hipY + 24};
  const kneeF = sit > 0.5
    ? {x: 96, y: hipY + 6}
    : {x: 10 + st + sw + 8 * kneel, y: hipY + 108 + 40 * kneel};
  const kneeB = sit > 0.5
    ? {x: 82, y: hipY + 14}
    : {x: -8 - st - sw - 30 * kneel, y: hipY + 104 + 70 * kneel};
  const footF = sit > 0.5 ? {x: 104, y: 0} : {x: 14 + st * 1.4 + sw * 1.4 + 30 * kneel, y: 0};
  const footB = sit > 0.5 ? {x: 70, y: 0} : {x: -14 - st * 1.4 - sw * 1.4 - 40 * kneel, y: kneel > 0.5 ? -6 : 0};
  const far = arm(22, shY + 16, rS, rE);
  const near = arm(-18, shY + 16, lS, lE);
  const hx = 6, hy = shY - 56;
  const torso = `M-50 ${shY + 22} Q-52 ${shY - 4} -26 ${shY - 10} L30 ${shY - 10} Q58 ${shY - 4} 56 ${shY + 22} L50 ${hipY + 30} Q4 ${hipY + 42} -46 ${hipY + 30} Z`;
  const leg = (h: {x: number; y: number}, k: {x: number; y: number}, f: {x: number; y: number}, w: number, col: string, key: string) => (
    <g key={key}>
      <polyline points={`${h.x},${h.y} ${k.x},${k.y} ${f.x},${f.y - 12}`} stroke={col} strokeWidth={32 + w} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <path d={`M${f.x - 16 - w / 2} ${f.y - 22 - w / 2} L${f.x + 12} ${f.y - 22 - w / 2} Q${f.x + 34 + w / 2} ${f.y - 18} ${f.x + 36 + w / 2} ${f.y + w / 2} L${f.x - 16 - w / 2} ${f.y + w / 2} Z`} fill={col} />
    </g>
  );
  const armG = (sx: number, a: ReturnType<typeof arm>, w: number, col: string) => (
    <g>
      <polyline points={`${sx},${shY + 16} ${a.ex},${a.ey} ${a.hx},${a.hy}`} stroke={col} strokeWidth={26 + w} strokeLinecap="round" strokeLinejoin="round" fill="none" />
      <circle cx={a.hx + 4 * Math.sin(rad(a.ang))} cy={a.hy + 4 * Math.cos(rad(a.ang))} r={15 + w / 2} fill={col} />
    </g>
  );
  const headG = (w: number, col: string, lit: boolean) => (
    <g transform={`rotate(${-head} ${hx} ${shY - 8})`}>
      <rect x={hx - 10 - w / 2} y={shY - 30} width={20 + w} height={30} fill={col} />
      <ellipse cx={hx} cy={hy} rx={30 + w / 2} ry={35 + w / 2} fill={col} />
      {/* nose and chin give the head a direction */}
      <path d={`M${hx + 27} ${hy - 6} l${11 + w / 2} 11 l-${10 + w / 2} 5 Z`} fill={col} />
      <path d={`M${hx + 14} ${hy + 30} q14 -2 ${14 + w / 2} -14`} stroke={col} strokeWidth={8 + w} fill="none" />
      {cap ? <path d={`M${hx - 32 - w / 2} ${hy - 8} Q${hx - 4} ${hy - 60 - w / 2} ${hx + 30 + w / 2} ${hy - 12} L${hx + 58 + w / 2} ${hy - 8} L${hx + 28} ${hy - 2} Z`} fill={col} /> : null}
      {hardhat ? <path d={`M${hx - 38 - w / 2} ${hy - 6} Q${hx - 2} ${hy - 70 - w / 2} ${hx + 36 + w / 2} ${hy - 6} L${hx + 46 + w / 2} ${hy - 2} L${hx - 46 - w / 2} ${hy - 2} Z`} fill={lit ? '#E9B83A' : col} /> : null}
      {lit && turn > 0 ? <path d={`M${hx + 22} ${hy - 22} Q${hx + 34} ${hy} ${hx + 20} ${hy + 26}`} stroke={C.lip} strokeWidth={3} opacity={0.5 * turn} fill="none" /> : null}
    </g>
  );
  const itemG = () => {
    const ix = far.hx, iy = far.hy;
    if (item === 'clipboard') {
      return (
        <g transform={`rotate(${-far.ang * 0.3} ${ix} ${iy})`}>
          <rect x={ix - 6} y={iy - 74} width={66} height={88} rx={4} fill="#5B4A36" stroke={C.lip} strokeWidth={2} />
          <rect x={ix} y={iy - 66} width={54} height={72} fill={C.paper} />
          {[0, 1, 2, 3].map((i) => <line key={i} x1={ix + 6} y1={iy - 54 + i * 14} x2={ix + 46} y2={iy - 54 + i * 14} stroke="#7d8a93" strokeWidth={2} />)}
        </g>
      );
    }
    if (item === 'tablet') {
      return (
        <g transform={`rotate(${-far.ang * 0.25} ${ix} ${iy})`}>
          <rect x={ix - 4} y={iy - 62} width={74} height={56} rx={5} fill="#1D2B36" stroke={C.lip} strokeWidth={2} />
          <rect x={ix + 3} y={iy - 55} width={60} height={42} fill="#9FB8C6" opacity={0.85} />
        </g>
      );
    }
    if (item === 'envelope') {
      return (
        <g>
          <rect x={ix - 8} y={iy - 50} width={96} height={62} fill={C.paper} stroke={C.lip} strokeWidth={2} />
          <path d={`M${ix - 8} ${iy - 50} L${ix + 40} ${iy - 50 + 34 * (1 - itemOpen) - 30 * itemOpen} L${ix + 88} ${iy - 50}`} fill="none" stroke="#8b979f" strokeWidth={2.5} />
        </g>
      );
    }
    if (item === 'page') {
      return <rect x={ix - 10} y={iy - 100} width={80} height={108} fill={C.paper} stroke={C.lip} strokeWidth={2} />;
    }
    return null;
  };
  const upper = (w: number, col: string, lit: boolean) => (
    <g>
      <path d={torso} fill={col} stroke={col} strokeWidth={w} strokeLinejoin="round" />
      {headG(w, col, lit)}
    </g>
  );
  return (
    <g transform={`translate(${x} ${y}) scale(${face * s} ${s})`} id={id}>
      {/* rim pass in the plates' silver, then the ink body: back leg and far arm first, near limbs last */}
      {leg(hipB, kneeB, footB, 6, C.silver, 'lbr')}
      {leg(hipF, kneeF, footF, 6, C.silver, 'lfr')}
      <g transform={`rotate(${lean} 0 ${hipY})`}>
        {armG(22, far, 6, C.silver)}
        {upper(6, C.silver, false)}
        {armG(-18, near, 6, C.silver)}
      </g>
      {leg(hipB, kneeB, footB, 0, '#0A141F', 'lb')}
      {leg(hipF, kneeF, footF, 0, ink, 'lf')}
      <g transform={`rotate(${lean} 0 ${hipY})`}>
        {armG(22, far, 0, '#0A141F')}
        {upper(0, ink, true)}
        {vest ? <path d={`M-44 ${shY + 18} L-20 ${shY - 6} L-6 ${shY + 60} L18 ${shY - 6} L46 ${shY + 18} L44 ${hipY + 24} L-40 ${hipY + 24} Z`} fill={vest} opacity={0.92} /> : null}
        {vest ? <line x1={-42} y1={shY + 92} x2={46} y2={shY + 92} stroke={C.snow} strokeWidth={6} opacity={0.85} /> : null}
        <path d={`M50 ${shY + 8} L54 ${hipY + 34}`} stroke={C.lip} strokeWidth={2} opacity={0.6} />
        {watch ? armG(-18, near, 6, C.silver) : null}
        {armG(-18, near, 0, ink)}
        {tie ? <line x1={4} y1={shY - 2} x2={4} y2={shY + 78} stroke={C.gold} strokeWidth={4} /> : null}
        {tie ? <rect x={-8} y={shY + 76} width={24} height={30} fill={C.paper} /> : null}
        {watch ? (() => {
          const wx = near.ex + (near.hx - near.ex) * 0.72, wy = near.ey + (near.hy - near.ey) * 0.72;
          return (
            <g>
              <circle cx={wx} cy={wy} r={19} fill={C.paper} stroke={C.gold} strokeWidth={5} />
              <line x1={wx} y1={wy} x2={wx} y2={wy - 12} stroke={C.ink} strokeWidth={3} strokeLinecap="round" />
              <line x1={wx} y1={wy} x2={wx + 9} y2={wy + 4} stroke={C.ink} strokeWidth={3} strokeLinecap="round" />
            </g>
          );
        })() : null}
        {itemG()}
      </g>
    </g>
  );
};

/** A halibut seen from above. headed: the head is cut off square (headed and gutted). */
export const Halibut: React.FC<{x: number; y: number; s?: number; rot?: number; headed?: boolean}> = ({x, y, s = 1, rot = 0, headed = true}) => {
  const body = headed
    ? 'M-150 -58 L-150 58 Q-40 92 70 62 Q120 40 140 0 Q120 -40 70 -62 Q-40 -92 -150 -58 Z'
    : 'M-210 0 Q-180 -70 -60 -88 Q60 -96 140 0 Q60 96 -60 88 Q-180 70 -210 0 Z';
  return (
    <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
      <path d="M136 0 L210 -56 Q196 0 210 56 Z" fill="#1C2C3A" stroke={C.lip} strokeWidth={3} strokeLinejoin="round" />
      <path d={body} fill="#22343F" stroke={C.lip} strokeWidth={3} strokeLinejoin="round" />
      {[-40, -10, 20, 50, 80].map((xx) => (
        <path key={xx} d={`M${xx} -60 Q${xx + 14} 0 ${xx} 60`} stroke={C.silver} strokeWidth={1.4} opacity={0.45} fill="none" />
      ))}
      <path d="M-120 0 L120 0" stroke={C.silver} strokeWidth={2} opacity={0.6} />
      {headed ? <path d="M-150 -58 L-150 58" stroke={C.snow} strokeWidth={5} /> : <circle cx={-160} cy={-18} r={7} fill={C.snow} />}
    </g>
  );
};

/** A whole sablefish (round weight: head, guts and all) seen from above. */
export const Sablefish: React.FC<{x: number; y: number; s?: number; rot?: number}> = ({x, y, s = 1, rot = 0}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M150 0 L205 -34 Q194 0 205 34 Z" fill="#141F28" stroke={C.lip} strokeWidth={2.5} strokeLinejoin="round" />
    <path d="M-190 0 Q-176 -30 -120 -36 Q20 -42 150 -10 L150 10 Q20 42 -120 36 Q-176 30 -190 0 Z" fill="#1A2731" stroke={C.lip} strokeWidth={2.5} strokeLinejoin="round" />
    <path d="M-60 -38 Q-20 -60 30 -40" fill="#141F28" stroke={C.lip} strokeWidth={2} />
    <path d="M50 -32 Q80 -50 110 -24" fill="#141F28" stroke={C.lip} strokeWidth={2} />
    <path d="M-150 -24 Q-138 0 -150 24" stroke={C.silver} strokeWidth={2} fill="none" />
    <circle cx={-168} cy={-8} r={5} fill={C.snow} />
    <path d="M-130 0 L140 0" stroke={C.silver} strokeWidth={1.4} opacity={0.5} />
  </g>
);

/** Night sea and sky behind the dock scenes: a dark gradient with engraved swell lines that roll. */
export const NightSea: React.FC<{frame: number; horizon: number; id: string; top?: string; low?: string; sea?: string; line?: number}> = (
  {frame, horizon, id, top = '#03070C', low = '#0C1824', sea = '#050B12', line = 0.28}) => (
  <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
    <defs>
      <linearGradient id={`${id}-sky`} x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stopColor={top} />
        <stop offset="1" stopColor={low} />
      </linearGradient>
    </defs>
    <rect x={0} y={0} width={1080} height={horizon} fill={`url(#${id}-sky)`} />
    <rect x={0} y={horizon} width={1080} height={1920 - horizon} fill={sea} />
    {Array.from({length: 26}).map((_, i) => {
      const yy = horizon + 8 + i * i * 1.9;
      const ph = frame * 0.05 + i * 0.9;
      const amp = 2 + i * 0.35;
      let d = `M0 ${yy}`;
      for (let xx = 0; xx <= 1080; xx += 60) d += ` L${xx} ${yy + Math.sin(xx / 90 + ph) * amp}`;
      return <path key={i} d={d} stroke={C.silver} strokeWidth={1} opacity={line - i * 0.006} fill="none" />;
    })}
  </svg>
);

const V148Fig: React.FC = () => null;
export default V148Fig;
