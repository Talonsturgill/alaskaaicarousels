import React from 'react';
import {C, MONO, SAFE, SANS} from './V2Kit';

/** A label: real type, 48 px or larger, on a dark plate, shifted so every letter stays inside the safe box. */
export const Tag: React.FC<{x: number; y: number; text: string; size?: number; o?: number; color?: string; anchor?: 'start' | 'middle'; mono?: boolean; plate?: boolean; weight?: number; dy?: number}> = ({
  x, y, text, size = 52, o = 1, color = C.snow, anchor = 'start', mono = false, plate = true, weight = 800, dy = 0,
}) => {
  if (o <= 0.001) return null;
  let wdt = text.length * size * 0.6;
  const room = SAFE.x1 - SAFE.x0 - size * 0.64 - 6;
  if (wdt > room) { size = Math.max(48, size * room / wdt); wdt = text.length * size * 0.6; }
  let tx = anchor === 'middle' ? x - wdt / 2 : x;
  const pad = size * 0.32;
  tx = Math.max(SAFE.x0 + pad + 2, Math.min(tx, SAFE.x1 - pad - 2 - wdt));
  return (
    <g opacity={o} transform={dy ? `translate(0 ${dy})` : undefined}>
      {plate ? <rect x={tx - pad} y={y - size * 0.95} width={wdt + 2 * pad} height={size * 1.28} rx={10} fill="#0A111C" opacity={0.86} /> : null}
      <text x={tx} y={y} textLength={wdt} lengthAdjust="spacingAndGlyphs" fontFamily={mono ? MONO : SANS} fontSize={size} fontWeight={weight} fill={color}>
        {text}
      </text>
    </g>
  );
};

/** A rubber stamp print: the words are fitted to the border's inner width, so no letter prints past it. */
export const Stamp: React.FC<{cx: number; cy: number; rot: number; w: number; h: number; text: string; size: number; o: number; s: number; color?: string}> = ({
  cx, cy, rot, w, h, text, size, o, s, color = C.red,
}) => (
  <g opacity={o} transform={`translate(${cx} ${cy}) rotate(${rot}) scale(${s})`}>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={10} fill="none" stroke={color} strokeWidth={8} />
    <rect x={-w / 2 + 10} y={-h / 2 + 10} width={w - 20} height={h - 20} rx={6} fill="none" stroke={color} strokeWidth={3} opacity={0.8} />
    <text x={-w / 2 + w * 0.12} y={size * 0.36} textLength={w * 0.76} lengthAdjust="spacingAndGlyphs" fontFamily={SANS} fontSize={size} fontWeight={900} fill={color}>
      {text}
    </text>
  </g>
);

// ---------- people ----------
export type Look = {skin: string; hair: string; coat: string; coat2: string; pants: string; style: 'bun' | 'short' | 'bob'; glasses?: boolean; beard?: boolean; lanyard?: boolean};
export const RESIDENT: Look = {skin: '#B9825E', hair: '#231A16', coat: '#B8433A', coat2: '#8E2F29', pants: '#2C3442', style: 'bun'};
export const CLERK: Look = {skin: '#E2B48F', hair: '#8D8D93', coat: '#C99A3A', coat2: '#9C7426', pants: '#3A3F4D', style: 'bob', glasses: true, lanyard: true};
export const MEMBER: Look = {skin: '#8A5A3C', hair: '#1C1513', coat: '#2F3E5C', coat2: '#223049', pants: '#262B36', style: 'short', beard: true};

type V = {x: number; y: number};
const ik = (s: V, t: V, l1: number, l2: number, bend: number) => {
  const dx = t.x - s.x, dy = t.y - s.y;
  let d = Math.hypot(dx, dy);
  d = Math.max(Math.abs(l1 - l2) + 2, Math.min(d, l1 + l2 - 2));
  const a = Math.atan2(dy, dx);
  const b = Math.acos(Math.max(-1, Math.min(1, (l1 * l1 + d * d - l2 * l2) / (2 * l1 * d))));
  const ea = a + bend * b;
  const e = {x: s.x + l1 * Math.cos(ea), y: s.y + l1 * Math.sin(ea)};
  const w = {x: s.x + d * Math.cos(a), y: s.y + d * Math.sin(a)};
  return {e, w};
};
const quad = (p: V, q: V, w1: number, w2: number) => {
  const dx = q.x - p.x, dy = q.y - p.y, L = Math.hypot(dx, dy) || 1;
  const nx = -dy / L, ny = dx / L;
  return `M${p.x + nx * w1 / 2} ${p.y + ny * w1 / 2} L${q.x + nx * w2 / 2} ${q.y + ny * w2 / 2} L${q.x - nx * w2 / 2} ${q.y - ny * w2 / 2} L${p.x - nx * w1 / 2} ${p.y - ny * w1 / 2} Z`;
};

export type Item = 'none' | 'stamp' | 'marker' | 'highlighter' | 'page';
export type Arm = {to: V; hand?: 'open' | 'grip' | 'point' | 'flat'; item?: Item; bend?: number; elbow?: 'low' | 'hang'; tip?: number};

/** Elbow solve. 'low' takes the two-bone answer whose elbow hangs lower (a real elbow points down, never up past the
 *  shoulder); 'hang' lets the upper arm hang at the side and foreshortens the forearm toward a near target, the way
 *  a forearm reaches forward onto a counter. `tip` aims the fingertip (that far past the wrist) at `to`. */
const solveArm = (sh: V, arm: Arm, side: 1 | -1) => {
  const L1 = 150, L2 = 138;
  const one = (t: V) => {
    if (!arm.elbow) return ik(sh, t, L1, L2, (arm.bend ?? 1) * side);
    const A = ik(sh, t, L1, L2, 1), B = ik(sh, t, L1, L2, -1);
    const r = A.e.y >= B.e.y ? A : B;
    if (arm.elbow === 'low') return r;
    const d = Math.hypot(t.x - sh.x, t.y - sh.y);
    const k = Math.max(0, Math.min(1, (d / (L1 + L2) - 0.5) / 0.35));
    const ang = Math.PI / 2 - side * 0.22;
    let ex = sh.x + L1 * Math.cos(ang) * (1 - k) + r.e.x * k - sh.x * k;
    let ey = sh.y + L1 * Math.sin(ang) * (1 - k) + r.e.y * k - sh.y * k;
    const L = Math.hypot(ex - sh.x, ey - sh.y) || 1;
    ex = sh.x + ((ex - sh.x) * L1) / L; ey = sh.y + ((ey - sh.y) * L1) / L;
    let wx = t.x, wy = t.y;
    const fl = Math.hypot(wx - ex, wy - ey);
    if (fl > L2) { wx = ex + ((wx - ex) * L2) / fl; wy = ey + ((wy - ey) * L2) / fl; }
    return {e: {x: ex, y: ey}, w: {x: wx, y: wy}};
  };
  let r = one(arm.to);
  if (arm.tip) {
    for (let i = 0; i < 8; i++) {
      const th = Math.atan2(r.w.y - r.e.y, r.w.x - r.e.x);
      r = one({x: arm.to.x - arm.tip * Math.cos(th), y: arm.to.y - arm.tip * Math.sin(th)});
    }
  }
  return r;
};

/** Arm drawn from a shoulder to a wrist target with a two-bone solve. One silhouette: an outline pass under a fill
 *  pass, so the sleeve reads as one tapered shape with a rounded elbow, a cuff and a hand with a thumb and fingers. */
const ArmG: React.FC<{sh: V; arm: Arm; look: Look; side: 1 | -1; id: string; grip?: boolean}> = ({sh, arm, look, side, id, grip = false}) => {
  const {e, w} = solveArm(sh, arm, side);
  const th = (Math.atan2(w.y - e.y, w.x - e.x) * 180) / Math.PI;
  const hand = arm.hand || 'open';
  const item = arm.item || 'none';
  const sk = look.skin;
  const out = '#0B0F16';
  const shape = (pad: number, fill: string) => (
    <g fill={fill}>
      <path d={quad(sh, e, 66 + pad, 50 + pad)} />
      <circle cx={sh.x} cy={sh.y} r={(70 + pad) / 2} />
      <circle cx={e.x} cy={e.y} r={(50 + pad) / 2} />
      <path d={quad(e, w, 50 + pad, 40 + pad)} />
    </g>
  );
  const handShape = (pad: number, fill: string) => {
    if (hand === 'grip') {
      return (
        <g fill={fill}>
          <rect x={6 - pad / 2} y={-24 - pad / 2} width={46 + pad} height={48 + pad} rx={20} />
          <ellipse cx={22} cy={-24 * side} rx={16 + pad / 2} ry={10 + pad / 2} transform={`rotate(${-25 * side} 22 ${-24 * side})`} />
        </g>
      );
    }
    if (hand === 'point') {
      return (
        <g fill={fill}>
          <rect x={6 - pad / 2} y={-22 - pad / 2} width={40 + pad} height={44 + pad} rx={18} />
          <rect x={36 - pad / 2} y={-9 - pad / 2} width={42 + pad} height={17 + pad} rx={8.5 + pad / 2} />
          <ellipse cx={20} cy={-22 * side} rx={14 + pad / 2} ry={9 + pad / 2} />
        </g>
      );
    }
    return (
      <g fill={fill}>
        <rect x={6 - pad / 2} y={-24 - pad / 2} width={58 + pad} height={48 + pad} rx={20} />
        <ellipse cx={20} cy={-26 * side} rx={17 + pad / 2} ry={10 + pad / 2} transform={`rotate(${-35 * side} 20 ${-26 * side})`} />
      </g>
    );
  };
  if (grip) {
    return (
      <g transform={`translate(${w.x} ${w.y}) rotate(${th})`}>
        {handShape(6, out)}
        {handShape(0, sk)}
        <path d="M40 -10 L50 -10 M40 2 L50 2 M40 14 L50 14" stroke={out} strokeWidth={2.2} opacity={0.5} />
      </g>
    );
  }
  return (
    <g>
      {shape(7, out)}
      <g transform={`translate(${w.x} ${w.y}) rotate(${th})`}>{handShape(6, out)}</g>
      {shape(0, look.coat)}
      <path d={quad({x: lerpV(sh.x, e.x, 0.15), y: lerpV(sh.y, e.y, 0.15)}, e, 10, 8)} fill="#fff" opacity={0.12} />
      <g transform={`translate(${w.x} ${w.y}) rotate(${th})`}>
        {handShape(0, sk)}
        {hand === 'open' ? <path d="M40 -8 L62 -8 M40 4 L62 4" stroke={out} strokeWidth={2.2} opacity={0.5} /> : null}
        {hand === 'grip' ? <path d="M40 -10 L50 -10 M40 2 L50 2 M40 14 L50 14" stroke={out} strokeWidth={2.2} opacity={0.5} /> : null}
        <rect x={-10} y={-23} width={16} height={46} rx={6} fill={look.coat2} />
      </g>
      {item === 'stamp' ? (
        <g transform={`translate(${w.x + 26} ${w.y})`}>
          <rect x={-12} y={-74} width={24} height={60} rx={8} fill={C.wood} stroke={out} strokeWidth={2.5} />
          <ellipse cx={0} cy={-80} rx={22} ry={16} fill={C.wood2} stroke={out} strokeWidth={2.5} />
          <rect x={-54} y={22} width={108} height={26} rx={4} fill={C.wood2} stroke={out} strokeWidth={2.5} />
          <rect x={-50} y={48} width={100} height={14} rx={2} fill={C.red} stroke={out} strokeWidth={2} />
          <rect x={-10} y={10} width={20} height={14} fill={C.wood} />
        </g>
      ) : null}
      {item === 'marker' || item === 'highlighter' ? (
        <g transform={`translate(${w.x + 28} ${w.y})`}>
          <rect x={-9} y={-40} width={18} height={92} rx={6} fill={item === 'marker' ? '#C8322A' : C.hi} stroke={out} strokeWidth={2.5} />
          <path d={item === 'marker' ? 'M-6 52 L6 52 L2 66 L-2 66 Z' : 'M-8 52 L8 52 L8 60 L-8 68 Z'} fill={item === 'marker' ? '#7A1C18' : '#D4B800'} stroke={out} strokeWidth={2} />
        </g>
      ) : null}
    </g>
  );
};
const lerpV = (a: number, b: number, k: number) => a + (b - a) * k;

export type Pose = {left?: Arm; right?: Arm; lookX?: number; lookY?: number; smile?: number; lean?: number; blink?: boolean; brow?: number; mouthOpen?: number};

/** A person drawn for this story, feet at (x, y), 720 px tall at s = 1. Arms reach for points given in the
 *  figure's own px (origin at the feet, y up negative); hands carry the stressed action. */
export const Person: React.FC<{x: number; y: number; s?: number; look: Look; pose: Pose; frame: number; id: string; legs?: boolean; handsOnly?: boolean; gripsOnly?: boolean}> = ({x, y, s = 1, look, pose, frame, id, legs = true, handsOnly = false, gripsOnly = false}) => {
  const out = '#0B0F16';
  const breathe = Math.sin(frame / 22) * 2.5;
  const lean = pose.lean || 0;
  const shY = -548 + breathe;
  const shL = {x: -92, y: shY + 14}, shR = {x: 92, y: shY + 14};
  const left: Arm = pose.left || {to: {x: -120, y: -330}, hand: 'open'};
  const right: Arm = pose.right || {to: {x: 120, y: -330}, hand: 'open'};
  const hx = 0, hy = -650 + breathe;
  const lx = Math.max(-1, Math.min(1, pose.lookX || 0)), ly = Math.max(-1, Math.min(1, pose.lookY || 0));
  const blink = pose.blink ?? (((frame + 40) % 97) < 3);
  const sm = pose.smile ?? 0.4;
  const brow = pose.brow ?? 0;
  const mo = pose.mouthOpen ?? 0;
  const hair = look.hair;
  if (handsOnly || gripsOnly) {
    return (
      <g transform={`translate(${x} ${y}) scale(${s})`}>
        <g transform={`rotate(${lean} 0 -360)`}>
          <ArmG sh={shL} arm={left} look={look} side={-1} id={`${id}-l`} grip={gripsOnly} />
          <ArmG sh={shR} arm={right} look={look} side={1} id={`${id}-r`} grip={gripsOnly} />
        </g>
      </g>
    );
  }
  return (
    <g transform={`translate(${x} ${y}) scale(${s})`}>
      <ellipse cx={0} cy={4} rx={150} ry={20} fill="#000" opacity={0.28} />
      <g transform={`rotate(${lean} 0 -360)`}>
        {legs ? (
          <g>
            <path d={quad({x: -42, y: -370}, {x: -46, y: -30}, 74, 50)} fill={look.pants} stroke={out} strokeWidth={3} />
            <path d={quad({x: 42, y: -370}, {x: 46, y: -30}, 74, 50)} fill={look.pants} stroke={out} strokeWidth={3} />
            <path d="M-86 -6 Q-86 -40 -50 -40 Q-22 -40 -20 -6 Z" fill="#1A1A1E" stroke={out} strokeWidth={3} />
            <path d="M86 -6 Q86 -40 50 -40 Q22 -40 20 -6 Z" fill="#1A1A1E" stroke={out} strokeWidth={3} />
          </g>
        ) : null}
        {/* torso */}
        <path d={`M-96 ${shY + 10} Q-100 ${shY - 18} -60 ${shY - 24} L60 ${shY - 24} Q100 ${shY - 18} 96 ${shY + 10} L88 -360 Q0 -344 -88 -360 Z`} fill={look.coat} stroke={out} strokeWidth={3.5} strokeLinejoin="round" />
        <path d={`M-30 ${shY - 24} L0 ${shY + 40} L30 ${shY - 24} Z`} fill="#E9E1D2" stroke={out} strokeWidth={2.5} />
        <path d={`M0 ${shY + 40} L0 -362`} stroke={look.coat2} strokeWidth={5} />
        <path d={`M-96 ${shY + 10} Q-70 ${shY + 60} -84 -362`} stroke={look.coat2} strokeWidth={4} fill="none" opacity={0.7} />
        <path d={`M96 ${shY + 10} Q70 ${shY + 60} 84 -362`} stroke={look.coat2} strokeWidth={4} fill="none" opacity={0.7} />
        {look.lanyard ? (
          <g>
            <path d={`M-26 ${shY - 22} L-6 ${shY + 120} M26 ${shY - 22} L6 ${shY + 120}`} stroke="#2F6FA8" strokeWidth={6} />
            <rect x={-24} y={shY + 116} width={48} height={64} rx={5} fill="#F2F2EE" stroke={out} strokeWidth={2.5} />
            <rect x={-16} y={shY + 126} width={32} height={20} fill="#9FB5C8" />
          </g>
        ) : null}
        {/* neck and head */}
        <rect x={-20} y={hy + 40} width={40} height={50} rx={10} fill={look.skin} stroke={out} strokeWidth={3} />
        <g>
          {look.style === 'bun' ? <circle cx={8} cy={hy - 74} r={30} fill={hair} stroke={out} strokeWidth={3} /> : null}
          {look.style === 'bob' ? <path d={`M-62 ${hy + 34} Q-74 ${hy - 70} 0 ${hy - 72} Q74 ${hy - 70} 62 ${hy + 34} Z`} fill={hair} stroke={out} strokeWidth={3} /> : null}
          <ellipse cx={-52} cy={hy + 4} rx={11} ry={16} fill={look.skin} stroke={out} strokeWidth={3} />
          <ellipse cx={52} cy={hy + 4} rx={11} ry={16} fill={look.skin} stroke={out} strokeWidth={3} />
          <ellipse cx={hx} cy={hy} rx={52} ry={62} fill={look.skin} stroke={out} strokeWidth={3.5} />
          {look.beard ? <path d={`M-48 ${hy + 6} Q-46 ${hy + 66} 0 ${hy + 68} Q46 ${hy + 66} 48 ${hy + 6} Q30 ${hy + 40} 0 ${hy + 40} Q-30 ${hy + 40} -48 ${hy + 6} Z`} fill={hair} opacity={0.92} /> : null}
          {/* hair cap */}
          {look.style === 'short'
            ? <path d={`M-54 ${hy - 4} Q-60 ${hy - 66} 0 ${hy - 68} Q58 ${hy - 66} 54 ${hy - 4} Q46 ${hy - 40} 10 ${hy - 44} Q-30 ${hy - 46} -54 ${hy - 4} Z`} fill={hair} stroke={out} strokeWidth={3} />
            : <path d={`M-55 ${hy + 2} Q-62 ${hy - 70} 2 ${hy - 70} Q62 ${hy - 68} 55 ${hy + 2} Q50 ${hy - 34} 18 ${hy - 40} Q-8 ${hy - 26} -34 ${hy - 36} Q-50 ${hy - 26} -55 ${hy + 2} Z`} fill={hair} stroke={out} strokeWidth={3} />}
          {/* brows */}
          <path d={`M-32 ${hy - 20 - brow * 6} Q-20 ${hy - 27 - brow * 8} -8 ${hy - 21 - brow * 4}`} stroke={hair === '#8D8D93' ? '#5A5A60' : hair} strokeWidth={6} fill="none" strokeLinecap="round" />
          <path d={`M8 ${hy - 21 - brow * 4} Q20 ${hy - 27 - brow * 8} 32 ${hy - 20 - brow * 6}`} stroke={hair === '#8D8D93' ? '#5A5A60' : hair} strokeWidth={6} fill="none" strokeLinecap="round" />
          {/* eyes */}
          {blink ? (
            <g stroke={out} strokeWidth={4} strokeLinecap="round"><path d={`M-28 ${hy - 4} L-10 ${hy - 4}`} /><path d={`M10 ${hy - 4} L28 ${hy - 4}`} /></g>
          ) : (
            <g>
              <ellipse cx={-19} cy={hy - 4} rx={11} ry={12} fill="#FBF7F0" stroke={out} strokeWidth={2} />
              <ellipse cx={19} cy={hy - 4} rx={11} ry={12} fill="#FBF7F0" stroke={out} strokeWidth={2} />
              <circle cx={-19 + lx * 5} cy={hy - 3 + ly * 5} r={6.5} fill="#2A1B12" />
              <circle cx={19 + lx * 5} cy={hy - 3 + ly * 5} r={6.5} fill="#2A1B12" />
              <circle cx={-17 + lx * 5} cy={hy - 6 + ly * 5} r={2} fill="#fff" />
              <circle cx={21 + lx * 5} cy={hy - 6 + ly * 5} r={2} fill="#fff" />
            </g>
          )}
          {look.glasses ? (
            <g stroke="#2B2B30" strokeWidth={3.5} fill="none"><rect x={-36} y={hy - 18} width={32} height={26} rx={9} /><rect x={4} y={hy - 18} width={32} height={26} rx={9} /><path d={`M-4 ${hy - 6} L4 ${hy - 6}`} /></g>
          ) : null}
          {/* nose, cheeks, mouth */}
          <path d={`M2 ${hy + 2} Q10 ${hy + 18} 0 ${hy + 22}`} stroke={out} strokeWidth={3} fill="none" opacity={0.6} strokeLinecap="round" />
          <circle cx={-30} cy={hy + 20} r={9} fill="#E0705A" opacity={0.25} />
          <circle cx={30} cy={hy + 20} r={9} fill="#E0705A" opacity={0.25} />
          {mo > 0.05
            ? <ellipse cx={0} cy={hy + 36} rx={12} ry={4 + 8 * mo} fill="#5A2320" stroke={out} strokeWidth={2.5} />
            : <path d={`M-16 ${hy + 34} Q0 ${hy + 34 + 12 * sm} 16 ${hy + 34}`} stroke={out} strokeWidth={4} fill="none" strokeLinecap="round" />}
        </g>
        {/* arms last, so hands read over the body */}
        <ArmG sh={shL} arm={left} look={look} side={-1} id={`${id}-l`} />
        <ArmG sh={shR} arm={right} look={look} side={1} id={`${id}-r`} />
      </g>
    </g>
  );
};

/** A Southeast Alaska house front: pitched roof, siding, windows whose glow is `lit` 0..1. */
export const House: React.FC<{x: number; y: number; w: number; h: number; wall: string; lit: number; seed: number; door?: boolean}> = ({x, y, w, h, wall, lit, seed, door = true}) => {
  const rh = h * 0.42;
  const win = (wx: number, wy: number, ww: number, wh: number, k: string) => (
    <g key={k}>
      <rect x={wx} y={wy} width={ww} height={wh} fill="#1B2230" stroke="#0B0F16" strokeWidth={2} />
      <rect x={wx + 2} y={wy + 2} width={ww - 4} height={wh - 4} fill={C.warm} opacity={0.15 + 0.85 * lit} />
      <path d={`M${wx + ww / 2} ${wy} L${wx + ww / 2} ${wy + wh} M${wx} ${wy + wh / 2} L${wx + ww} ${wy + wh / 2}`} stroke="#3A2A1A" strokeWidth={2} />
    </g>
  );
  const ww = w * 0.22, wh = h * 0.3;
  return (
    <g>
      {lit > 0.05 ? <ellipse cx={x + w / 2} cy={y + h * 0.6} rx={w * 0.9} ry={h * 0.7} fill={C.warm} opacity={0.10 * lit} /> : null}
      <rect x={x} y={y} width={w} height={h} fill={wall} stroke="#0B0F16" strokeWidth={2.5} />
      {Array.from({length: 6}).map((_, i) => <line key={i} x1={x} y1={y + (h / 7) * (i + 1)} x2={x + w} y2={y + (h / 7) * (i + 1)} stroke="#000" strokeOpacity={0.13} strokeWidth={2} />)}
      <path d={`M${x - w * 0.08} ${y + 2} L${x + w / 2} ${y - rh} L${x + w * 1.08} ${y + 2} Z`} fill={C.roof} stroke="#0B0F16" strokeWidth={2.5} />
      <rect x={x + w * 0.66} y={y - rh * 0.78} width={w * 0.1} height={rh * 0.5} fill="#4B4F5C" stroke="#0B0F16" strokeWidth={2} />
      {win(x + w * 0.12, y + h * 0.18, ww, wh, `a${seed}`)}
      {door ? <rect x={x + w * 0.42} y={y + h * 0.45} width={w * 0.18} height={h * 0.55} fill="#3A2A20" stroke="#0B0F16" strokeWidth={2} /> : win(x + w * 0.39, y + h * 0.18, ww, wh, `c${seed}`)}
      {win(x + w * 0.66, y + h * 0.18, ww, wh, `b${seed}`)}
    </g>
  );
};

/** The ILLUSTRATION tag, 48 px, inside the square window and the tall frame's safe box. */
export const Illo: React.FC = () => <Tag x={150} y={436} text="ILLUSTRATION" size={48} color="#C9D2DC" weight={700} mono />;

/** The ILLUSTRATION-style small note set in a plate, below the tag chip. */
export const Note: React.FC<{x: number; y: number; text: string; o?: number}> = ({x, y, text, o = 1}) => (
  <Tag x={x} y={y} text={text} size={48} o={o} color={C.dim} weight={700} />
);

const V2Parts: React.FC = () => null;
export default V2Parts;
