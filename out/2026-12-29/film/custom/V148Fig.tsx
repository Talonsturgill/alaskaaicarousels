// Engraved figures, fish and props for deck Reel No.148. Rim-lit ink silhouettes drawn in the plates' silver,
// so the people who are billed act inside the same printed world as the charts.
import React from 'react';
import {C} from './V148Kit';

export type Pose = {
  lean?: number;      // degrees, + leans toward facing
  head?: number;      // degrees of head tilt, + looks up
  rS?: number; rE?: number;   // far (right) arm: shoulder and elbow, degrees. 0 hangs down, + swings forward and up
  lS?: number; lE?: number;   // near (left) arm
  sit?: number;       // 0 standing, 1 seated on a crate
  walk?: number;      // walk phase in radians (0 = feet together)
  item?: 'clipboard' | 'envelope' | 'page' | 'none';
  itemOpen?: number;  // envelope flap 0..1
  cap?: boolean;      // watch cap (dock buyers)
  tie?: boolean;      // lanyard (agency)
  coat?: string;      // body ink
};

const rad = (d: number) => (d * Math.PI) / 180;
const arm = (sx: number, sy: number, a: number, e: number, l1 = 82, l2 = 78) => {
  const ex = sx + l1 * Math.sin(rad(a)), ey = sy + l1 * Math.cos(rad(a));
  const hx = ex + l2 * Math.sin(rad(a + e)), hy = ey + l2 * Math.cos(rad(a + e));
  return {ex, ey, hx, hy, ang: a + e};
};

/** A figure whose feet sit at (x, y). s scales it (420 px tall at 1), face 1 looks right, -1 left. */
export const Fig: React.FC<{x: number; y: number; s?: number; face?: 1 | -1; pose: Pose; id: string}> = ({x, y, s = 1, face = 1, pose, id}) => {
  const {lean = 0, head = 0, rS = 8, rE = 6, lS = -6, lE = 4, sit = 0, walk = 0, item = 'none', itemOpen = 0, cap = false, tie = false} = pose;
  const ink = pose.coat || '#0E1A27';
  const hipY = -190 + sit * 70;
  const shY = hipY - 138;
  // legs: standing, walking, or seated (thighs forward)
  const sw = Math.sin(walk) * 22;
  const kneeF = {x: 8 + sit * 80 + sw, y: hipY + 100 - sit * 95};
  const kneeB = {x: -8 + sit * 70 - sw, y: hipY + 100 - sit * 95};
  const footF = {x: 10 + sit * 84 + sw * 1.4, y: 0};
  const footB = {x: -10 + sit * 74 - sw * 1.4, y: 0};
  const far = arm(20, shY + 12, rS, rE);
  const near = arm(-16, shY + 12, lS, lE);
  const hx = 4, hy = shY - 52;
  const torso = `M-54 ${shY + 14} Q-50 ${shY - 6} -30 ${shY - 8} L34 ${shY - 8} Q56 ${shY - 6} 58 ${shY + 14} L54 ${hipY + 34} Q4 ${hipY + 44} -48 ${hipY + 34} Z`;
  const limbs = (w: number, col: string, key: string) => (
    <g key={key} stroke={col} strokeLinecap="round" strokeLinejoin="round" fill="none">
      <polyline points={`-12,${hipY + 30} ${kneeB.x},${kneeB.y} ${footB.x},${footB.y - 8}`} strokeWidth={30 + w} />
      <polyline points={`12,${hipY + 30} ${kneeF.x},${kneeF.y} ${footF.x},${footF.y - 8}`} strokeWidth={30 + w} />
      <line x1={footB.x - 4} y1={-6} x2={footB.x + 26} y2={-6} strokeWidth={16 + w} />
      <line x1={footF.x - 4} y1={-6} x2={footF.x + 26} y2={-6} strokeWidth={16 + w} />
      <polyline points={`20,${shY + 12} ${far.ex},${far.ey} ${far.hx},${far.hy}`} strokeWidth={24 + w} />
    </g>
  );
  const nearArm = (w: number, col: string) => (
    <polyline points={`-16,${shY + 12} ${near.ex},${near.ey} ${near.hx},${near.hy}`} stroke={col} strokeWidth={25 + w} strokeLinecap="round" strokeLinejoin="round" fill="none" />
  );
  const headG = (w: number, col: string) => (
    <g transform={`rotate(${-head} ${hx} ${shY - 8})`}>
      <rect x={hx - 9 - w / 2} y={shY - 26} width={18 + w} height={26} fill={col} />
      <ellipse cx={hx} cy={hy} rx={31 + w / 2} ry={36 + w / 2} fill={col} />
      {cap ? <path d={`M${hx - 33 - w / 2} ${hy - 6} Q${hx} ${hy - 62 - w / 2} ${hx + 33 + w / 2} ${hy - 6} Z`} fill={col} /> : null}
      <path d={`M${hx + 28} ${hy - 4} l12 10 l-11 4`} fill={col} />
    </g>
  );
  const itemG = () => {
    const ix = far.hx, iy = far.hy;
    if (item === 'clipboard') {
      return (
        <g transform={`rotate(${-far.ang * 0.3} ${ix} ${iy})`}>
          <rect x={ix - 6} y={iy - 70} width={62} height={84} rx={4} fill="#5B4A36" stroke={C.lip} strokeWidth={2} />
          <rect x={ix} y={iy - 62} width={50} height={68} fill={C.paper} />
          {[0, 1, 2, 3].map((i) => <line key={i} x1={ix + 6} y1={iy - 50 + i * 14} x2={ix + 42} y2={iy - 50 + i * 14} stroke="#7d8a93" strokeWidth={2} />)}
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
      return <rect x={ix - 10} y={iy - 96} width={78} height={104} fill={C.paper} stroke={C.lip} strokeWidth={2} />;
    }
    return null;
  };
  return (
    <g transform={`translate(${x} ${y}) scale(${face * s} ${s})`} id={id}>
      <g transform={`rotate(${lean * 0.6} 0 ${hipY})`}>
        {/* rim pass: the silver edge light, then the ink body over it */}
        {limbs(5, C.silver, 'rim')}
        <path d={torso} fill={C.silver} stroke={C.silver} strokeWidth={5} strokeLinejoin="round" />
        {headG(5, C.silver)}
        {nearArm(5, C.silver)}
        {limbs(0, ink, 'ink')}
        <path d={torso} fill={ink} />
        {headG(0, ink)}
        {tie ? <line x1={2} y1={shY + 2} x2={2} y2={shY + 78} stroke={C.gold} strokeWidth={4} /> : null}
        {tie ? <rect x={-10} y={shY + 76} width={24} height={30} fill={C.paper} /> : null}
        {/* lit lip down the leading edge */}
        <path d={`M50 ${shY + 6} L58 ${hipY + 40}`} stroke={C.lip} strokeWidth={2} opacity={0.6} />
        {nearArm(0, ink)}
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
