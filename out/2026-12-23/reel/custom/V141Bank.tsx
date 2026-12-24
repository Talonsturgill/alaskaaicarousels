import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BANK_MACRO, BANK_WIDE, CONTACT} from './V141Bank_img';
import {ABYSS, GOLD, ICE, SNOW, plane, planeCss, ramp, wf} from './V141Util';
import {Ink, Tag} from './V141Common';
import V141GulfRelief from './V141GulfRelief';

// No.141, scene "bank" (s3-b, s4-a, s5-b, s5-c, s6-b, s6-c). Procedural bank drawn to scale: BANK_WIDE
// is 600 m on 1600 px, BANK_MACRO 90 m on 1400 px, both centred on the gold 30 m cell, sand meeting a
// fractured bedrock ridge, lit by the deck's az 315 key. Plane units are BANK_MACRO px (15.56 px a
// metre); BANK_WIDE sits under it at 5.833 times its own size, so the two always agree.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const MPX = 1400 / 90; // macro px per metre
const WS = (600 * MPX) / 1600; // wide px to plane units
const C = 700; // the cell centre in plane units
const HALF = 15 * MPX; // half a 30 m cell
const WIDE_OFF = C - 800 * WS; // where BANK_WIDE's top-left sits in plane units

const contactX = (yPlane: number) => {
  const yw = (yPlane - WIDE_OFF) / WS;
  let best = CONTACT[0];
  for (const r of CONTACT) if (Math.abs(r[0] - yw) < Math.abs(best[0] - yw)) best = r;
  return WIDE_OFF + best[1] * WS;
};

// rust error haze blobs in plane units: thin on the sand, thick on the rock
const BLOBS = Array.from({length: 46}, (_, i) => {
  const a = Math.sin(i * 12.9898) * 43758.5453, b = Math.sin(i * 78.233) * 43758.5453, c = Math.sin(i * 39.425) * 43758.5453;
  const u = a - Math.floor(a), v = b - Math.floor(b), w = c - Math.floor(c);
  const y = C + (v - 0.5) * 3600;
  const x = C + (u - 0.5) * 3600;
  const rock = x > contactX(y);
  return {x, y, r: (rock ? 260 : 170) + w * 220, op: rock ? 0.55 + 0.25 * w : 0.18 + 0.12 * w, rock, tx: contactX(y) + 180 + w * 900};
});

type V = {ox: number; oy: number; sx: number; sy: number; s: number; tilt: number; persp: number};

const view = (id: string, t: number): V => {
  const P = 4000;
  if (id === 's3-b') { const k = EASE.inOut(t); return {ox: C, oy: C, sx: 540, sy: lerp(640, 700, k), s: lerp(0.22, 0.25, k), tilt: lerp(18, 58, k), persp: P}; }
  if (id === 's4-a') { const k = EASE.standard(t); return {ox: C, oy: C, sx: 540, sy: 700, s: lerp(0.3, 0.36, k), tilt: 56, persp: P}; }
  if (id === 's5-b') { const k = EASE.inOut(t); return {ox: lerp(C - 900, C - 250, k), oy: C, sx: 540, sy: 680, s: 0.55, tilt: 52, persp: P}; }
  if (id === 's5-c') { const k = EASE.decel(t); return {ox: lerp(C - 150, C, k), oy: C, sx: 540, sy: 700, s: lerp(0.4, 0.25, k), tilt: lerp(52, 56, k), persp: P}; }
  if (id === 's6-b') { const k = EASE.standard(t); return {ox: C, oy: C, sx: 540, sy: 640, s: lerp(1.12, 1.16, k), tilt: 22, persp: P}; }
  const k = EASE.inOut(clamp01(t * 1.6));
  return {ox: C, oy: C, sx: 540, sy: lerp(640, 620, k), s: lerp(1.16, 0.62, k), tilt: lerp(22, 40, k), persp: P};
};

const V141Bank: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const id = shot.shot_id;
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const o = view(id, t);
  const fLoc = wf(film, 'l3', 'locations');
  const fHide = wf(film, 'l4', 'hides');
  const fErr = wf(film, 'l5', 'error');
  const fRock5 = wf(film, 'l5', 'rock');
  const fPrint = wf(film, 'l6', 'print');
  const f94 = wf(film, 'l6', '94');
  const f78 = wf(film, 'l6', '78');
  const fRock6 = wf(film, 'l6', 'rock');

  // the even ice agreement wash: rolls across on l3, peels back on "hides"
  let washFront = 99999, washOp = 0, peel = 0;
  if (id === 's3-b') { washFront = lerp(-3500, 5200, EASE.inOut(clamp01((frame - shot.from) / Math.max(1, fLoc - shot.from)))); washOp = 0.34; }
  if (id === 's4-a') { washOp = 0.34; peel = ramp(frame, fHide - 2, 18, EASE.inOut); }
  // haze: under the wash from s4-a on; lifts off the sand on "error"; pools in the rock on "rock"
  const hazeOn = id === 's4-a' ? peel : id === 's5-b' || id === 's5-c' ? 1 : 0;
  const lift = id === 's5-b' ? ramp(frame, fErr - 2, 16, EASE.inOut) : id === 's5-c' ? 1 : 0;
  const pool = id === 's5-c' ? ramp(frame, fRock5 - 6, 12, EASE.decel) : 0;

  const macro = id === 's6-b' || id === 's6-c';
  const corner = (dx: number, dy: number) => plane(C + dx * HALF, C + dy * HALF, o);
  const tl = corner(-1, -1), tr = corner(1, -1), br = corner(1, 1), bl = corner(-1, 1);
  const sandInk = macro ? ramp(frame, fPrint - 1, 9) : 0;
  const rockInk = id === 's6-c' ? ramp(frame, f78 - 1, 9) : 0;
  const ringK = id === 's6-c' ? ramp(frame, fRock6 - 2, 14, EASE.decel) : 0;
  const cx = (tl.x + tr.x + br.x + bl.x) / 4, cy = (tl.y + tr.y + br.y + bl.y) / 4;
  const cellR = Math.hypot(tr.x - bl.x, tr.y - bl.y) / 2 + 26;
  const sag = Math.sin((o.tilt * Math.PI) / 180);
  // the loop: the last half second settles back into frame 0 (the Gulf, the gold point and ring)
  const end = shot.from + shot.dur;
  const loop = id === 's6-c' ? EASE.inOut(clamp01((frame - (end - 16)) / 15)) : 0;

  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: ABYSS}}>
      <div style={{...planeCss(o), width: 1400, height: 1400}}>
        <img src={BANK_WIDE} style={{position: 'absolute', left: WIDE_OFF, top: WIDE_OFF, width: 1600 * WS, height: 1600 * WS}} />
        {(macro || o.s > 0.45) && (
          <img src={BANK_MACRO} style={{position: 'absolute', left: 0, top: 0, width: 1400, height: 1400,
            WebkitMaskImage: 'radial-gradient(ellipse at 50% 50%, black 55%, transparent 71%)'}} />
        )}
        {/* haze blobs */}
        {hazeOn > 0 && BLOBS.map((b, i) => {
          const sandMove = !b.rock ? lift : 0;
          const x = !b.rock ? lerp(b.x, b.tx, sandMove * 0.35 + pool * 0.65) : b.x;
          const op = b.op * hazeOn * (b.rock ? 1 + 0.5 * pool : 1);
          return (
            <div key={i} style={{position: 'absolute', left: x - b.r, top: b.y - b.r - (sandMove * (1 - pool)) * 260, width: b.r * 2, height: b.r * 2, borderRadius: '50%',
              background: `radial-gradient(circle, rgba(196,84,44,${Math.min(0.85, op)}) 0%, rgba(196,84,44,${Math.min(0.85, op) * 0.5}) 40%, rgba(196,84,44,0) 70%)`}} />
          );
        })}
        {/* ice agreement wash */}
        {washOp > 0 && (
          <div style={{position: 'absolute', left: WIDE_OFF, top: WIDE_OFF, width: 1600 * WS, height: 1600 * WS, transformOrigin: '50% 0%',
            transform: `translateY(${-peel * 2600}px)`, opacity: 1 - peel * 0.9,
            background: `linear-gradient(90deg, rgba(90,200,240,${washOp}) 0px, rgba(90,200,240,${washOp}) ${washFront - WIDE_OFF}px, rgba(90,200,240,0) ${washFront - WIDE_OFF + 400}px)`}} />
        )}
      </div>
      {/* water and depth fog toward the far edge */}
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
        background: `linear-gradient(180deg, rgba(2,10,18,${Math.min(1, 1.3 * sag)}) 0%, rgba(6,25,42,${0.8 * sag}) 22%, rgba(6,25,42,${0.25 * sag}) 45%, rgba(6,25,42,0) 62%, rgba(2,10,18,0.35) 100%)`}} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {/* the gold 30 m cell, on the boundary */}
        <polygon points={`${tl.x},${tl.y} ${tr.x},${tr.y} ${br.x},${br.y} ${bl.x},${bl.y}`} fill={GOLD} fillOpacity={macro ? 0.06 : 0.18}
          stroke={GOLD} strokeWidth={macro ? 5 : 4} />
        {sandInk > 0 && <line x1={tl.x} y1={tl.y} x2={lerp(tl.x, bl.x, sandInk)} y2={lerp(tl.y, bl.y, sandInk)} stroke={ICE} strokeWidth={10} strokeLinecap="round" />}
        {rockInk > 0 && <line x1={tr.x} y1={tr.y} x2={lerp(tr.x, br.x, rockInk)} y2={lerp(tr.y, br.y, rockInk)} stroke={ICE} strokeWidth={10} strokeLinecap="round" />}
        {ringK > 0 && (
          <circle cx={cx} cy={cy} r={lerp(cellR * 3.2, cellR, ringK)} fill="none" stroke={GOLD} strokeWidth={5} opacity={ringK} />
        )}
        {macro && (
          <Ink text="SAND AND MUD 94" x={id === 's6-b' ? Math.max(90, Math.min(tl.x, bl.x) + 10) : 90} y={Math.max(330, Math.min(tl.y, tr.y) - 50)} f={frame}
            at={id === 's6-b' ? f94 : shot.from - 30} size={id === 's6-b' ? 54 : 50} anchor="start" />
        )}
        {id === 's6-c' && (
          <Ink text="BEDROCK 78" x={990} y={Math.min(1060, Math.max(bl.y, br.y) + 96)} f={frame} at={f78} size={50} anchor="end" />
        )}
        <Tag text="ILLUSTRATION, TO SCALE" />
      </svg>
      {loop > 0 && (
        <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, opacity: loop}}>
          <V141GulfRelief film={film} shot={{...shot, shot_id: 's1-a', from: 0, dur: 64} as NShot} frame={0} cam={cam} scene={scene} />
        </div>
      )}
    </div>
  );
};
export default V141Bank;
