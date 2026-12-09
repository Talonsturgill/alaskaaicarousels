// =============================================================================
// Sets: a place built in depth layers, so a camera move separates them (playbook M6, three or
// more layers). Each set answers for three looks at the same room: the front wall, the reverse
// wall (the camera turned around on the same staging) and the overhead (the desk top from above).
//
// A layer is drawn in world px at its depth z (actor plane 1.0, far wall under 1, foreground over
// 1). `clip` cuts a far layer to a hole in a nearer one (the view through a window).
// =============================================================================

import React from 'react';
import {INK, tones} from '../../lib/lighting';
import {clamp01, h01} from '../core';

export interface SetLayer { id: string; z: number; node: React.ReactNode; clip?: {z: number; d: string}; front?: boolean }
export interface SetCtx { f: number; angle: string; args: Record<string, any>; uid: string }
export type SetFn = (c: SetCtx) => SetLayer[];

const T = (f: number) => f / 30;

// ------------------------------------------------------------------ outside: Gastineau Channel at dusk

const Gull: React.FC<{x: number; y: number; s: number; ph: number}> = ({x, y, s, ph}) => {
  const k = Math.sin(ph);
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      <path d={`M-22,${-8 * k} Q-10,${-14 * k - 4} 0,0 Q10,${-14 * k - 4} 22,${-8 * k}`} stroke="#1d2433" strokeWidth={4} fill="none" strokeLinecap="round" />
    </g>
  );
};

const Outside: React.FC<{f: number; x0: number; x1: number; y0: number; y1: number; flip?: boolean}> = ({f, x0, x1, y0, y1, flip}) => {
  const t = T(f);
  const W = x1 - x0, Hh = y1 - y0;
  const water = y0 + Hh * 0.58;
  const ferryX = x0 + ((W * 0.15 + t * 7) % (W * 1.2)) * (flip ? -1 : 1) + (flip ? W : 0);
  return (
    <g>
      <defs>
        <linearGradient id="kit_sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#1d2d48" />
          <stop offset="55%" stopColor="#47608a" />
          <stop offset="85%" stopColor="#d9946a" />
          <stop offset="100%" stopColor="#f0b27a" />
        </linearGradient>
        <linearGradient id="kit_water" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#3b5371" />
          <stop offset="100%" stopColor="#1a2638" />
        </linearGradient>
      </defs>
      <rect x={x0} y={y0} width={W} height={water - y0} fill="url(#kit_sky)" />
      {/* far range, snow on the ridges */}
      <path d={`M${x0},${water - 70} L${x0 + W * 0.12},${water - 170} L${x0 + W * 0.22},${water - 120} L${x0 + W * 0.36},${water - 250} L${x0 + W * 0.5},${water - 140} L${x0 + W * 0.63},${water - 210} L${x0 + W * 0.78},${water - 110} L${x0 + W * 0.9},${water - 190} L${x1},${water - 90} L${x1},${water} L${x0},${water} Z`} fill="#56688a" />
      <path d={`M${x0 + W * 0.36},${water - 250} L${x0 + W * 0.31},${water - 200} L${x0 + W * 0.35},${water - 208} L${x0 + W * 0.39},${water - 196} L${x0 + W * 0.43},${water - 205} Z`} fill="#e8eef6" opacity={0.85} />
      <path d={`M${x0 + W * 0.63},${water - 210} L${x0 + W * 0.59},${water - 172} L${x0 + W * 0.63},${water - 180} L${x0 + W * 0.67},${water - 168} Z`} fill="#e8eef6" opacity={0.8} />
      {/* near ridge with spruce, darker */}
      <path d={`M${x0},${water - 30} Q${x0 + W * 0.2},${water - 95} ${x0 + W * 0.42},${water - 40} T${x1},${water - 50} L${x1},${water} L${x0},${water} Z`} fill="#2b3a52" />
      {Array.from({length: 22}, (_, i) => {
        const x = x0 + (i / 22) * W + h01(i, 5) * 20;
        const h = 22 + h01(i, 6) * 26;
        const yb = water - 32 - Math.sin((i / 22) * Math.PI * 1.7) * 30;
        return <path key={i} d={`M${x},${yb - h} L${x - 8},${yb} L${x + 8},${yb} Z`} fill="#1e2a3d" />;
      })}
      <rect x={x0} y={water} width={W} height={y1 - water} fill="url(#kit_water)" />
      {Array.from({length: 14}, (_, i) => {
        const y = water + 10 + i * 14;
        const sh = (t * 18 * (1 + h01(i, 2))) % 80;
        return <line key={i} x1={x0 + h01(i, 3) * W - sh} y1={y} x2={x0 + h01(i, 3) * W - sh + 30 + h01(i, 4) * 50} y2={y} stroke="#f0b27a" strokeWidth={2} opacity={0.25} />;
      })}
      {/* the ferry crossing, lights on */}
      <g transform={`translate(${ferryX},${water + 6}) scale(${flip ? -1 : 1},1)`}>
        <path d="M-60,0 L60,0 L48,16 L-52,16 Z" fill="#e9e4da" stroke={INK} strokeWidth={2} />
        <rect x={-34} y={-14} width={56} height={14} fill="#e9e4da" stroke={INK} strokeWidth={2} />
        <rect x={-10} y={-26} width={14} height={12} fill="#1d4f91" stroke={INK} strokeWidth={2} />
        {[-28, -18, -8, 2, 12].map((x) => <rect key={x} x={x} y={-10} width={6} height={5} fill="#ffd98a" />)}
        <line x1={-52} y1={24} x2={48} y2={24} stroke="#ffd98a" strokeWidth={2} opacity={0.35} />
      </g>
      {[0, 1, 2].map((i) => {
        const gx = x0 + ((t * (26 + i * 9) + i * 160) % (W + 200)) - 100;
        const gy = y0 + Hh * (0.22 + i * 0.08) + Math.sin(t * 1.3 + i) * 10;
        return <Gull key={i} x={flip ? x1 - (gx - x0) : gx} y={gy} s={0.9 - i * 0.15} ph={t * (7 + i) + i * 2} />;
      })}
    </g>
  );
};

// ------------------------------------------------------------------ the office

const WALL = '#d8b98e';
const Panels: React.FC<{x0: number; x1: number; y0: number; y1: number; hole?: string}> = ({x0, x1, y0, y1, hole}) => {
  const t = tones(WALL);
  return (
    <g>
      <path d={`M${x0},${y0} H${x1} V${y1} H${x0} Z ${hole || ''}`} fillRule="evenodd" fill={WALL} />
      {Array.from({length: Math.ceil((x1 - x0) / 90)}, (_, i) => (
        <line key={i} x1={x0 + i * 90} y1={y0} x2={x0 + i * 90} y2={y1} stroke={t.shade} strokeWidth={3} opacity={0.35} />
      ))}
      {Array.from({length: 40}, (_, i) => (
        <path key={`g${i}`} d={`M${x0 + h01(i, 1) * (x1 - x0)},${y0 + h01(i, 2) * (y1 - y0)} q20,30 6,70`} stroke={t.core} strokeWidth={2} fill="none" opacity={0.25} />
      ))}
    </g>
  );
};

const Binder: React.FC<{x: number; y: number; w: number; h: number; c: string; lean?: number}> = ({x, y, w, h, c, lean = 0}) => {
  const t = tones(c);
  return (
    <g transform={`translate(${x},${y}) rotate(${lean})`}>
      <rect x={0} y={-h} width={w} height={h} fill={t.base} stroke={INK} strokeWidth={3} />
      <rect x={w * 0.62} y={-h} width={w * 0.38} height={h} fill={t.shade} opacity={0.6} />
      <rect x={w * 0.18} y={-h * 0.78} width={w * 0.64} height={h * 0.16} fill="#efe6d2" stroke={INK} strokeWidth={1.5} />
    </g>
  );
};

const ClockFace: React.FC<{f: number; r: number}> = ({f, r}) => {
  const t = f / 30;
  const sec = Math.floor(t);
  const u = clamp01((t - sec) * 6);
  const tick = 1 - Math.exp(-u * 5) * Math.cos(u * 7);
  const sAng = (sec + tick) * 6 + 140;
  return (
    <g>
      <circle cx={4} cy={6} r={r + 6} fill={INK} opacity={0.2} />
      <circle r={r + 6} fill="#3a4250" stroke={INK} strokeWidth={4} />
      <circle r={r} fill="#f4efe4" stroke={INK} strokeWidth={2} />
      {Array.from({length: 12}, (_, i) => <line key={i} x1={0} y1={-r + 5} x2={0} y2={-r + (i % 3 ? 11 : 16)} stroke={INK} strokeWidth={i % 3 ? 2 : 4} transform={`rotate(${i * 30})`} />)}
      <line x1={0} y1={6} x2={0} y2={-r * 0.5} stroke={INK} strokeWidth={6} strokeLinecap="round" transform={`rotate(${122 + t * 0.008})`} />
      <line x1={0} y1={8} x2={0} y2={-r * 0.78} stroke={INK} strokeWidth={4} strokeLinecap="round" transform={`rotate(${282 + t * 0.1})`} />
      <line x1={0} y1={12} x2={0} y2={-r * 0.86} stroke="#c0392b" strokeWidth={2} transform={`rotate(${sAng})`} />
      <circle r={4} fill="#c0392b" />
    </g>
  );
};

const Plant: React.FC<{x: number; y: number; s: number; f: number}> = ({x, y, s, f}) => {
  const sway = Math.sin(f / 30 * 0.9) * 1.5;
  return (
    <g transform={`translate(${x},${y}) scale(${s})`}>
      {Array.from({length: 9}, (_, i) => {
        const a = -70 + i * 17 + sway * (i % 2 ? 1 : -1);
        const L = 150 + h01(i, 3) * 90;
        const c = tones(i % 2 ? '#3f7a4a' : '#356b40');
        return (
          <g key={i} transform={`rotate(${a})`}>
            <path d={`M0,0 C-30,${-L * 0.4} -26,${-L * 0.85} 0,${-L} C26,${-L * 0.85} 30,${-L * 0.4} 0,0 Z`} fill={c.base} stroke={INK} strokeWidth={4} />
            <path d={`M0,-6 L0,${-L + 10}`} stroke={c.shade} strokeWidth={3} />
          </g>
        );
      })}
      <path d="M-70,0 L70,0 L56,150 L-56,150 Z" fill="#b85c38" stroke={INK} strokeWidth={5} />
      <rect x={-76} y={-12} width={152} height={22} rx={6} fill="#9b4a2c" stroke={INK} strokeWidth={5} />
    </g>
  );
};

const DeskCorner: React.FC<{x: number; y: number; flip?: boolean}> = ({x, y, flip}) => {
  const t = tones('#8a5a3a');
  return (
    <g transform={`translate(${x},${y}) scale(${flip ? -1 : 1},1)`}>
      <path d="M0,0 L760,-30 L760,60 L-20,70 Z" fill={t.key} stroke={INK} strokeWidth={5} />
      <path d="M-20,70 L760,60 L760,420 L-20,420 Z" fill={t.core} stroke={INK} strokeWidth={5} />
      <path d="M-20,70 L760,60 L760,84 L-20,94 Z" fill={t.shade} opacity={0.6} />
      {Array.from({length: 6}, (_, i) => <path key={i} d={`M${20 + i * 120},${-4 - i * 4} q60,6 110,-2`} stroke={t.base} strokeWidth={3} fill="none" opacity={0.7} />)}
      {/* papers on the desk */}
      <path d="M90,12 L300,0 L312,40 L96,54 Z" fill="#efe8da" stroke={INK} strokeWidth={3} />
      <path d="M120,24 L270,16 M124,36 L250,30" stroke={INK} strokeWidth={2} opacity={0.4} />
    </g>
  );
};

const Easel: React.FC<{x: number; y0: number; y1: number; w: number; floor: number; back?: boolean}> = ({x, y0, y1, w, floor, back}) => {
  const wood = tones('#9a6a42');
  return (
    <g>
      <line x1={x - w * 0.36} y1={y1} x2={x - w * 0.46} y2={floor} stroke={INK} strokeWidth={22} strokeLinecap="round" />
      <line x1={x - w * 0.36} y1={y1} x2={x - w * 0.46} y2={floor} stroke={wood.base} strokeWidth={14} strokeLinecap="round" />
      <line x1={x + w * 0.36} y1={y1} x2={x + w * 0.46} y2={floor} stroke={INK} strokeWidth={22} strokeLinecap="round" />
      <line x1={x + w * 0.36} y1={y1} x2={x + w * 0.46} y2={floor} stroke={wood.base} strokeWidth={14} strokeLinecap="round" />
      <line x1={x} y1={y1 - 40} x2={x + (back ? -1 : 1) * 70} y2={floor - 10} stroke={INK} strokeWidth={18} strokeLinecap="round" />
      <line x1={x} y1={y1 - 40} x2={x + (back ? -1 : 1) * 70} y2={floor - 10} stroke={wood.core} strokeWidth={10} strokeLinecap="round" />
      <rect x={x - w / 2 - 6} y={y0 - 6} width={w + 12} height={y1 - y0 + 12} rx={8} fill={wood.core} stroke={INK} strokeWidth={5} />
      <rect x={x - w / 2 + 8} y={y0 + 8} width={w - 16} height={y1 - y0 - 16} fill={back ? '#8b6a48' : '#b88d5a'} stroke={INK} strokeWidth={3} />
      {back ? (
        <g>
          <line x1={x - w / 2 + 8} y1={(y0 + y1) / 2} x2={x + w / 2 - 8} y2={(y0 + y1) / 2} stroke={wood.shade} strokeWidth={16} />
          <line x1={x} y1={y0 + 8} x2={x} y2={y1 - 8} stroke={wood.shade} strokeWidth={12} />
        </g>
      ) : (
        Array.from({length: 60}, (_, i) => <circle key={i} cx={x - w / 2 + 14 + h01(i, 1) * (w - 28)} cy={y0 + 14 + h01(i, 2) * (y1 - y0 - 28)} r={1.6} fill="#7a5a35" opacity={0.5} />)
      )}
      <rect x={x - w / 2 - 14} y={y1 - 4} width={w + 28} height={18} rx={4} fill={wood.base} stroke={INK} strokeWidth={4} />
    </g>
  );
};

/** The DOT&PF regional office in Juneau at a winter dusk: the channel through the window, warm
 *  birch panelling, a board on an easel at the actor plane, a desk corner and a plant in front. */
export const office: SetFn = ({f, angle, args}) => {
  const floor = 1330;
  const ex = Number(args.easel_x ?? 740), ey0 = Number(args.easel_y0 ?? 610), ey1 = Number(args.easel_y1 ?? 1280), ew = Number(args.easel_w ?? 500);
  if (angle === 'overhead') {
    const t = tones('#8a5a3a');
    return [{id: 'desktop', z: 1, node: (
      <g>
        <rect x={-600} y={-600} width={2400} height={3200} fill={t.base} />
        {Array.from({length: 40}, (_, i) => <path key={i} d={`M-600,${-600 + i * 80 + h01(i, 1) * 30} q900,${h01(i, 2) * 40 - 20} 2400,${h01(i, 3) * 30}`} stroke={t.core} strokeWidth={4} fill="none" opacity={0.6} />)}
        <circle cx={880} cy={420} r={64} fill="none" stroke={t.shade} strokeWidth={6} opacity={0.4} />
        <g transform="translate(150,1500) rotate(-24)"><rect x={0} y={0} width={260} height={16} rx={6} fill="#2a4f7a" stroke={INK} strokeWidth={3} /><path d="M260,0 L290,8 L260,16 Z" fill="#e8d6b0" stroke={INK} strokeWidth={3} /></g>
      </g>)}];
  }
  const rev = angle === 'reverse';
  // the window: on the left of the front wall, on the right of the reverse wall
  const win = rev ? {x0: 610, x1: 1010, y0: 240, y1: 780} : {x0: 60, x1: 470, y0: 250, y1: 800};
  const hole = `M${win.x0},${win.y0} H${win.x1} V${win.y1} H${win.x0} Z`;
  const t = tones(WALL);
  const layers: SetLayer[] = [];
  layers.push({id: 'outside', z: 0.3, clip: {z: 0.8, d: hole}, node: <Outside f={f} x0={win.x0 - 500} x1={win.x1 + 500} y0={win.y0 - 300} y1={win.y1 + 200} flip={rev} />});
  layers.push({id: 'wall', z: 0.8, node: (
    <g>
      <Panels x0={-900} x1={2000} y0={-700} y1={floor} hole={hole} />
      {/* window frame and mullions */}
      <rect x={win.x0 - 14} y={win.y0 - 14} width={win.x1 - win.x0 + 28} height={win.y1 - win.y0 + 28} fill="none" stroke="#efe6d2" strokeWidth={22} />
      <rect x={win.x0 - 25} y={win.y0 - 25} width={win.x1 - win.x0 + 50} height={win.y1 - win.y0 + 50} fill="none" stroke={INK} strokeWidth={4} />
      <rect x={win.x0 - 3} y={win.y0 - 3} width={win.x1 - win.x0 + 6} height={win.y1 - win.y0 + 6} fill="none" stroke={INK} strokeWidth={4} />
      <line x1={(win.x0 + win.x1) / 2} y1={win.y0} x2={(win.x0 + win.x1) / 2} y2={win.y1} stroke="#efe6d2" strokeWidth={12} />
      <line x1={(win.x0 + win.x1) / 2} y1={win.y0} x2={(win.x0 + win.x1) / 2} y2={win.y1} stroke={INK} strokeWidth={2} opacity={0.5} />
      <line x1={win.x0} y1={win.y0 + (win.y1 - win.y0) * 0.55} x2={win.x1} y2={win.y0 + (win.y1 - win.y0) * 0.55} stroke="#efe6d2" strokeWidth={12} />
      <rect x={win.x0 - 40} y={win.y1 + 14} width={win.x1 - win.x0 + 80} height={22} rx={4} fill="#efe6d2" stroke={INK} strokeWidth={4} />
      {/* glass sheen */}
      <path d={`M${win.x0 + 30},${win.y0 + 20} L${win.x0 + 90},${win.y0 + 20} L${win.x0 + 20},${win.y0 + 160} Z`} fill="#fff" opacity={0.1} />
      {/* baseboard and the cool spill of window light across the wall */}
      <rect x={-900} y={floor - 30} width={2900} height={30} fill={t.shade} stroke={INK} strokeWidth={3} />
      {rev ? (
        <g>
          {/* the door, a coat on a hook, a filing cabinet */}
          <rect x={90} y={560} width={300} height={floor - 560} fill="#7d5536" stroke={INK} strokeWidth={5} />
          <rect x={120} y={600} width={240} height={180} fill="#3e5a7a" stroke={INK} strokeWidth={4} />
          <rect x={120} y={820} width={240} height={440} fill="none" stroke={INK} strokeWidth={3} opacity={0.4} />
          <circle cx={360} cy={960} r={12} fill="#c9a24a" stroke={INK} strokeWidth={3} />
          <text x={240} y={700} textAnchor="middle" fontFamily="'JetBrains Mono', monospace" fontWeight={700} fontSize={22} fill="#e9dcc2">DMIO</text>
          <path d="M450,520 l0,40 M440,540 q10,10 20,0" stroke={INK} strokeWidth={5} fill="none" />
          <path d="M420,556 q30,-14 60,0 l16,230 q-46,16 -92,0 Z" fill="#2e4a6b" stroke={INK} strokeWidth={4} />
          <rect x={760} y={930} width={220} height={floor - 930} fill="#8a96a0" stroke={INK} strokeWidth={5} />
          {[0, 1, 2].map((i) => <g key={i}><rect x={778} y={950 + i * 125} width={184} height={108} fill="#9da9b2" stroke={INK} strokeWidth={3} /><rect x={840} y={990 + i * 125} width={60} height={14} rx={4} fill="#5f6b74" stroke={INK} strokeWidth={2} /></g>)}
        </g>
      ) : (
        <g>
          {/* shelf of binders and the clock over the board */}
          <rect x={560} y={330} width={440} height={16} fill={t.core} stroke={INK} strokeWidth={4} />
          {['#2f6f76', '#b23a3a', '#e3a33b', '#2e4a6b', '#6b4a2b', '#3f7a4a', '#2f6f76', '#8c8a86'].map((c, i) => (
            <Binder key={i} x={580 + i * 46 + (i > 5 ? 10 : 0)} y={330} w={40} h={120 + h01(i, 4) * 40} c={c} lean={i === 7 ? -14 : 0} />
          ))}
          <g transform="translate(330,170)"><ClockFace f={f} r={52} /></g>
        </g>
      )}
    </g>)});
  // the floor and the board share the actor plane, so a hand reaches the notice exactly
  layers.push({id: 'floor', z: 1, node: (
    <g>
      <rect x={-900} y={floor} width={2900} height={1400} fill="#5a6474" />
      {Array.from({length: 18}, (_, i) => <line key={i} x1={540 + (i - 9) * 70} y1={floor} x2={540 + (i - 9) * 260} y2={floor + 900} stroke="#4a5262" strokeWidth={4} />)}
      <path d={rev ? `M1080,${floor} L620,${floor} L380,${floor + 640} L1300,${floor + 640} Z` : `M0,${floor} L470,${floor} L720,${floor + 640} L-200,${floor + 640} Z`} fill="#9fb4cc" opacity={0.14} />
      <Easel x={rev ? 1080 - ex : ex} y0={ey0} y1={ey1} w={ew} floor={floor + 250} back={rev} />
    </g>)});
  layers.push({id: 'front', z: 1.32, front: true, node: (
    <g>
      <DeskCorner x={rev ? 420 : 660} y={1660} flip={rev} />
      <Plant x={rev ? 1010 : 70} y={1700} s={1.15} f={f} />
    </g>)});
  return layers;
};

export const SETS: Record<string, SetFn> = {office};
