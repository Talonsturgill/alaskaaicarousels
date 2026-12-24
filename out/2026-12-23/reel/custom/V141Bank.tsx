import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BANK_MACRO, BANK_WIDE, CONTACT} from './V141Bank_img';
import {ABYSS, GOLD, ICE, LABEL, RUST, SNOW, plane, planeCss, ramp, wf} from './V141Util';
import {Block, Ink, Tag} from './V141Common';

// No.141 r2, scene "bank" (s1-a, s4-a, s5-c, s6-b, s6-c). Procedural bank drawn to scale: BANK_WIDE
// is 600 m on 1600 px, BANK_MACRO 90 m on 1400 px, both centred on the gold 30 m cell, sand (left)
// meeting a fractured bedrock ridge (right). Plane units are BANK_MACRO px (15.56 px a metre).
// The error haze sits on a matched grid of 30 m cells: about 6 in 100 sand cells carry a light haze
// and about 22 in 100 rock cells a heavier one, from frame 0. Only the rock haze deepens, in s5-c.
// s1-a and the settled s6-c are one framing: the cell centred at (520, 935), about 360 px across.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const MPX = 1400 / 90; // macro px per metre
const WS = (600 * MPX) / 1600; // wide px to plane units
const C = 700; // the cell centre in plane units
const HALF = 15 * MPX; // half a 30 m cell
const CELL = 2 * HALF;
const WIDE_OFF = C - 800 * WS; // where BANK_WIDE's top-left sits in plane units

const contactX = (yPlane: number) => {
  const yw = (yPlane - WIDE_OFF) / WS;
  let best = CONTACT[0];
  for (const r of CONTACT) if (Math.abs(r[0] - yw) < Math.abs(best[0] - yw)) best = r;
  return WIDE_OFF + best[1] * WS;
};

const hash = (a: number, b: number, s: number) => {
  const v = Math.sin(a * 127.1 + b * 311.7 + s * 74.7) * 43758.5453;
  return v - Math.floor(v);
};

// the matched haze grid: 30 m cells around the gold cell (0, 0), never the gold cell itself
type HCell = {x: number; y: number; rock: boolean; grains: {x: number; y: number; p: number}[]};
const HAZE: HCell[] = [];
for (let j = -9; j <= 9; j++) {
  for (let i = -9; i <= 9; i++) {
    if (i === 0 && j === 0) continue;
    const x = C + i * CELL, y = C + j * CELL;
    const rock = x > contactX(y);
    if (hash(i, j, 3) >= (rock ? 0.22 : 0.06)) continue;
    const n = rock ? 9 : 5;
    const grains = Array.from({length: n}, (_, g) => ({
      x: x + (hash(i, j, 10 + g) - 0.5) * CELL * 0.9,
      y: y + (hash(i, j, 40 + g) - 0.5) * CELL * 0.9,
      p: hash(i, j, 70 + g) * 6.28,
    }));
    HAZE.push({x, y, rock, grains});
  }
}

type V = {ox: number; oy: number; sx: number; sy: number; s: number; tilt: number; persp: number; rot?: number};
const P = 4000;
const HOME: V = {ox: C, oy: C, sx: 520, sy: 995, s: 0.6, tilt: 22, persp: P}; // cell about 280 px, its top near y 865

const view = (id: string, t: number, settle: number): V => {
  if (id === 's1-a') { const k = EASE.standard(t); return {...HOME, s: lerp(0.6, 0.625, k)}; }
  if (id === 's4-a') { const k = EASE.inOut(t); return {ox: C, oy: C, sx: 390, sy: lerp(640, 600, k), s: lerp(0.3, 0.33, k), tilt: lerp(42, 60, k), persp: P, rot: 90}; }
  if (id === 's5-c') { const k = EASE.decel(t); return {ox: C, oy: C, sx: 540, sy: lerp(660, 640, k), s: lerp(0.27, 0.24, k), tilt: lerp(48, 34, k), persp: P}; }
  if (id === 's6-b') { const k = EASE.standard(t); return {ox: C, oy: C, sx: 540, sy: 965, s: lerp(0.72, 0.74, k), tilt: 18, persp: P}; }
  // s6-c: pulls back from the insert and settles on frame 0's framing
  const k = EASE.decel(settle);
  return {ox: C, oy: C, sx: lerp(540, HOME.sx, k), sy: lerp(965, HOME.sy, k), s: lerp(0.74, HOME.s, k), tilt: lerp(18, HOME.tilt, k), persp: P};
};

const V141Bank: React.FC<Props> = ({film, shot, frame}) => {
  const id = shot.shot_id;
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const settle = clamp01((frame - shot.from) / 12);
  const o = view(id, t, settle);
  const f12 = wf(film, 'l1', '12');
  const fEven = wf(film, 'l4', 'evenly');
  const fCarry = wf(film, 'l5', 'carries');
  const fMore = wf(film, 'l5', 'more');
  const fPrint = wf(film, 'l6', 'print');
  const f94 = wf(film, 'l6', '94');
  const f78 = Math.max(wf(film, 'l6', '78'), id === 's6-c' ? shot.from + 14 : 0);

  // ping ring (plane units from the cell centre): already out of the cell at frame 0 in s1-a and
  // sweeping the haze on "12"; one sweep across the bank on "evenly" in s4-a
  let ringR = -1, ringOp = 0;
  if (id === 's1-a') { ringR = 300 + frame * 60; ringOp = clamp01(1 - (ringR - 400) / 3600); }
  if (id === 's4-a') { ringR = (frame - (fEven - 14)) * 210; ringOp = ringR > 0 ? clamp01(1 - ringR / 7000) : 0; }
  const lightAt = (x: number, y: number) => {
    if (ringR <= 0) return 0;
    const d = Math.hypot(x - C, y - C);
    return Math.exp(-(((d - ringR) / 260) ** 2));
  };
  // only the rock haze deepens, from "carries" to "more"
  const deep = id === 's5-c' ? EASE.inOut(clamp01((frame - fCarry) / Math.max(4, fMore - fCarry))) : 0;

  const macro = id === 's6-b' || id === 's6-c' || id === 's1-a';
  const corner = (dx: number, dy: number) => plane(C + dx * HALF, C + dy * HALF, o);
  const tl = corner(-1, -1), tr = corner(1, -1), br = corner(1, 1), bl = corner(-1, 1);
  const sandInk = id === 's6-b' ? ramp(frame, fPrint - 1, 9) : id === 's6-c' ? 1 : 0;
  const rockInk = id === 's6-c' ? ramp(frame, f78 - 6, 7) : 0;
  const sag = Math.sin((o.tilt * Math.PI) / 180);
  const breathe = id === 's6-c' ? 0.5 + 0.5 * Math.sin((frame - f78) / 11) : 0;

  const grains: React.ReactNode[] = [];
  HAZE.forEach((c, ci) => {
    c.grains.forEach((g, gi) => {
      const dx = Math.sin(frame / 23 + g.p) * 10, dy = Math.cos(frame / 29 + g.p) * 10; // drift
      const q = plane(g.x + dx, g.y + dy, o);
      if (q.x < -20 || q.x > W + 20 || q.y < -20 || q.y > H + 20) return;
      const lit = lightAt(g.x, g.y);
      const base = c.rock ? 0.55 + 0.3 * deep : 0.4;
      const r = Math.max(1.4, (c.rock ? 4.2 : 3.4) * o.s * q.k * 2.2);
      grains.push(<circle key={`${ci}_${gi}`} cx={q.x} cy={q.y} r={r * (1 + 0.6 * lit)} fill={lit > 0.25 ? SNOW : '#E8A27E'} opacity={Math.min(1, base + 0.6 * lit)} />);
    });
  });

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: ABYSS}}>
      <div style={{...planeCss(o), width: 1400, height: 1400}}>
        <img src={BANK_WIDE} style={{position: 'absolute', left: WIDE_OFF, top: WIDE_OFF, width: 1600 * WS, height: 1600 * WS}} />
        {(macro || o.s > 0.45) && (
          <img src={BANK_MACRO} style={{position: 'absolute', left: 0, top: 0, width: 1400, height: 1400,
            WebkitMaskImage: 'radial-gradient(ellipse at 50% 50%, black 55%, transparent 71%)'}} />
        )}
        {/* the error haze on its matched cells: light on sand, heavier on rock */}
        {HAZE.map((c, i) => {
          const op = c.rock ? 0.5 + 0.35 * deep : 0.22;
          const r = CELL * (c.rock ? 0.85 + 0.25 * deep : 0.75);
          return (
            <div key={i} style={{position: 'absolute', left: c.x - r, top: c.y - r, width: r * 2, height: r * 2, borderRadius: '50%',
              background: `radial-gradient(circle, rgba(200,84,44,${op}) 0%, rgba(200,84,44,${op * 0.55}) 42%, rgba(200,84,44,0) 72%)`}} />
          );
        })}
        {ringR > 0 && ringOp > 0 && (
          <div style={{position: 'absolute', left: C - ringR, top: C - ringR, width: ringR * 2, height: ringR * 2, borderRadius: '50%',
            border: `${Math.max(6, 10 / o.s)}px solid rgba(90,200,240,${0.8 * ringOp})`, boxSizing: 'border-box'}} />
        )}
      </div>
      {/* water and depth fog toward the far edge */}
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
        background: `linear-gradient(180deg, rgba(2,10,18,${Math.min(1, 1.3 * sag)}) 0%, rgba(6,25,42,${0.8 * sag}) 20%, rgba(6,25,42,${0.25 * sag}) 42%, rgba(6,25,42,0) 60%, rgba(2,10,18,0.3) 100%)`}} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {grains}
        {/* the gold 30 m cell, on the boundary */}
        <polygon points={`${tl.x},${tl.y} ${tr.x},${tr.y} ${br.x},${br.y} ${bl.x},${bl.y}`} fill={GOLD} fillOpacity={macro ? 0.06 : 0.18}
          stroke={GOLD} strokeWidth={(macro ? 5 : 4) + 2 * breathe} />
        {sandInk > 0 && <line x1={tl.x} y1={tl.y} x2={lerp(tl.x, bl.x, sandInk)} y2={lerp(tl.y, bl.y, sandInk)} stroke={ICE} strokeWidth={10} strokeLinecap="round" />}
        {rockInk > 0 && <line x1={tr.x} y1={tr.y} x2={lerp(tr.x, br.x, rockInk)} y2={lerp(tr.y, br.y, rockInk)} stroke={ICE} strokeWidth={10} strokeLinecap="round" />}
        {id === 's1-a' && (
          <g>
            <Ink text="ABOUT 12%" x={510} y={462} f={frame} by={0} dur={0} size={96} anchor="middle" accent={RUST} />
            <Ink text="ERROR" x={510} y={576} f={frame} by={0} dur={0} size={96} anchor="middle" />
            <Ink text="WHOLE MAP" x={510} y={662} f={frame} by={0} dur={0} size={48} anchor="middle" color={LABEL} />
          </g>
        )}
        {id === 's6-b' && (
          <g>
            <Block lines={[{text: 'NOAA FISHERIES,', size: 48, color: LABEL}, {text: 'AGARWAL ET AL.', size: 48, color: LABEL}]} x={150} top={340} f={frame} by={shot.from} dur={0} />
            <Block lines={[{text: 'SAND AND MUD,', size: 50}, {text: 'ABOUT 94%', size: 94}, {text: 'PRECISE', size: 94}]} x={150} top={466} f={frame} by={f94} dur={8} />
            {sandInk > 0.6 && (
              <line x1={190} y1={724} x2={(tl.x + bl.x) / 2 - 8} y2={(tl.y + bl.y) / 2} stroke={ICE} strokeWidth={3} opacity={0.8 * clamp01((sandInk - 0.6) / 0.4)} />
            )}
          </g>
        )}
        {id === 's6-c' && (
          <g>
            <Block lines={[{text: 'SAND AND MUD,', size: 50}, {text: 'ABOUT 94%', size: 94}, {text: 'PRECISE', size: 94}]} x={150} top={340} f={frame} by={shot.from} dur={0} />
            <line x1={190} y1={598} x2={(tl.x + bl.x) / 2 - 8} y2={(tl.y + bl.y) / 2} stroke={ICE} strokeWidth={3} opacity={0.8} />
            <Block lines={[{text: 'BEDROCK,', size: 50}, {text: 'ABOUT 78%', size: 94}, {text: 'PRECISE', size: 94}]} x={870} top={604} f={frame} by={f78} dur={6} anchor="end" />
            {rockInk > 0.6 && (
              <line x1={860} y1={862} x2={(tr.x + br.x) / 2 + 8} y2={(tr.y + br.y) / 2} stroke={ICE} strokeWidth={3} opacity={0.8 * clamp01((rockInk - 0.6) / 0.4)} />
            )}
          </g>
        )}
        <Tag text="ILLUSTRATION, TO SCALE" />
      </svg>
    </div>
  );
};
export default V141Bank;
