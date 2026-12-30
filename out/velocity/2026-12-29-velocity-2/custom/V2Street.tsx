import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, fromK, landK, lerp, rnd, wf} from './V2Kit';
import {House, Illo, Person, RESIDENT, Tag} from './V2Parts';
import type {Pose} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1a: frame 0. Her porch on a Sitka street at dusk; she flips the porch switch on "homes", her lamp, windows and heat
//      pump come on and the glow runs along the hillside homes; 100 TO 300 / HOMES seats on "three", HEAT, LIGHT,
//      POWER on "can".
// s5b: the same framing for the loop. FINAL READING seats on "final"; holding a notice card she writes JAN. 12 from
//      "January", the 12 finished on "twelfth", then her hand comes away and the street holds.
const PX = 800, PY = 1560, PS = 1.38;  // her feet and scale: about 990 px tall, head at y 565
const SW = {x: 604, y: 1000};          // porch switch
const LAMP = {x: 604, y: 860};
const CARD = {x: 270, y: 860, w: 420, h: 200};
const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});
const ROOF = 680, WALL = 750;

const Back: React.FC<{frame: number; wave: number}> = ({frame, wave}) => {
  const walls = [C.wall1, C.wall2, C.wall3, C.wall4, C.wall5];
  return (
    <g>
      <defs>
        <linearGradient id="v2st-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#121A31" />
          <stop offset="0.45" stopColor="#2C335D" />
          <stop offset="0.75" stopColor="#7A5A78" />
          <stop offset="1" stopColor="#D08A6C" />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={WALL} fill="url(#v2st-sky)" />
      {Array.from({length: 50}).map((_, i) => (
        <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 9) * 420} r={1.2 + rnd(i + 3) * 1.6} fill="#fff" opacity={0.25 + 0.35 * Math.abs(Math.sin(frame / 20 + i))} />
      ))}
      <path d="M0 560 L120 430 L230 500 L360 360 L500 520 L640 400 L790 520 L920 410 L1080 500 L1080 760 L0 760 Z" fill={C.mtn2} />
      <path d="M335 388 L360 360 L388 392 L372 398 L360 384 L348 400 Z M615 428 L640 400 L668 432 L652 438 L640 424 L628 440 Z M895 438 L920 410 L948 442 L932 448 L920 434 L908 450 Z" fill="#DCE4EE" opacity={0.85} />
      <path d={`M0 640 ${Array.from({length: 28}).map((_, i) => `L${i * 40 + 20} ${590 + (i % 3) * 16} L${i * 40 + 40} ${620 + (i % 2) * 10}`).join(' ')} L1080 640 L1080 760 L0 760 Z`} fill={C.forest2} />
      {/* the hillside homes the glow runs along */}
      {Array.from({length: 9}).map((_, i) => {
        const x = 20 + i * 120 + (rnd(i) - 0.5) * 30, y = 612 + (i % 2) * 18;
        const k = clamp01(wave * 1.8 - (8 - i) * 0.1);
        return <House key={i} x={x} y={y} w={84} h={58} wall={walls[i % 5]} lit={lerp(0.45, 1, k)} seed={i + 40} door={false} />;
      })}
    </g>
  );
};

const HerHouse: React.FC<{frame: number; lit: number; fan: number; ang: number; card0: boolean}> = ({frame, lit, fan, ang, card0}) => (
  <g>
    <path d={`M-40 ${WALL + 4} L30 ${ROOF} L1050 ${ROOF} L1120 ${WALL + 4} Z`} fill={C.roof} stroke="#0B0F16" strokeWidth={3} />
    <rect x={-20} y={WALL} width={1120} height={720} fill="#A8473A" stroke="#0B0F16" strokeWidth={3} />
    {Array.from({length: 17}).map((_, i) => <line key={i} x1={-20} y1={WALL + 42 + i * 42} x2={1100} y2={WALL + 42 + i * 42} stroke="#000" strokeOpacity={0.14} strokeWidth={2.5} />)}
    <rect x={-20} y={WALL} width={1120} height={12} fill="#1E2430" />
    <path d={`M1080 ${ROOF + 10} Q 1010 ${ROOF + 40 + Math.sin(frame / 40) * 3} 980 ${WALL + 30}`} stroke="#0C0C10" strokeWidth={3} fill="none" />
    <ellipse cx={LAMP.x} cy={LAMP.y + 60} rx={320 * (0.3 + 0.7 * lit)} ry={280 * (0.3 + 0.7 * lit)} fill={C.warm} opacity={0.12 * lit} />
    {/* window */}
    <rect x={40} y={810} width={220} height={230} fill="#1B2230" stroke="#EEE5D2" strokeWidth={9} />
    <rect x={49} y={819} width={202} height={212} fill={C.warm} opacity={0.15 + 0.85 * lit} />
    <path d="M150 810 L150 1040 M40 925 L260 925" stroke="#EEE5D2" strokeWidth={7} />
    {/* door behind her */}
    <rect x={760} y={900} width={180} height={560} fill="#2E4A55" stroke="#0B0F16" strokeWidth={3} />
    <rect x={790} y={934} width={120} height={110} fill={C.warm} opacity={0.15 + 0.75 * lit} stroke="#0B0F16" strokeWidth={2} />
    {/* porch lamp and switch */}
    <rect x={LAMP.x - 14} y={LAMP.y - 54} width={28} height={16} fill="#1C1C22" />
    <path d={`M${LAMP.x - 30} ${LAMP.y - 38} L${LAMP.x + 30} ${LAMP.y - 38} L${LAMP.x + 22} ${LAMP.y + 22} L${LAMP.x - 22} ${LAMP.y + 22} Z`} fill={lit > 0.6 ? '#FFE3A3' : '#6A604E'} stroke="#1C1C22" strokeWidth={4} />
    <circle cx={LAMP.x} cy={LAMP.y - 8} r={66} fill={C.warm} opacity={0.38 * lit} />
    <rect x={SW.x - 22} y={SW.y - 34} width={44} height={68} rx={5} fill="#EDE6D8" stroke="#0B0F16" strokeWidth={2.5} />
    <rect x={SW.x - 7} y={SW.y + (lit > 0.6 ? -22 : 2)} width={14} height={20} rx={3} fill="#9A9184" />
    {/* the notice pinned by the door in frame 0 (blank side out) */}
    {card0 ? (
      <g>
        <rect x={CARD.x + 40} y={CARD.y - 30} width={250} height={130} fill={C.paper} stroke="#3B2614" strokeWidth={3} opacity={0} />
      </g>
    ) : null}
    {/* heat pump on its stand */}
    <g>
      <rect x={40} y={1296} width={220} height={136} rx={8} fill="#D9DCDF" stroke="#0B0F16" strokeWidth={3} />
      <circle cx={122} cy={1364} r={52} fill="#2A2F38" stroke="#0B0F16" strokeWidth={3} />
      <g transform={`rotate(${ang} 122 1364)`}>
        {[0, 120, 240].map((a) => <ellipse key={a} cx={122} cy={1338} rx={13} ry={24} fill="#7D8794" transform={`rotate(${a} 122 1364)`} />)}
      </g>
      <circle cx={122} cy={1364} r={9} fill="#B9C0C8" />
      {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={190} y1={1318 + i * 22} x2={244} y2={1318 + i * 22} stroke="#8A9098" strokeWidth={4} />)}
      {fan > 0 ? [0, 1, 2].map((i) => {
        const t = ((frame / 30 + i * 0.33) % 1);
        return <path key={i} d={`M${84 + i * 34} ${1284 - t * 70} q 12 -14 0 -28`} stroke="#FFC98A" strokeWidth={5} fill="none" opacity={0.7 * (1 - t) * fan} />;
      }) : null}
    </g>
    {/* porch, steps and the yard below */}
    <rect x={-20} y={1440} width={1120} height={34} fill="#5B4636" stroke="#0B0F16" strokeWidth={2} />
    <rect x={-20} y={1474} width={1120} height={460} fill="#22301F" />
    <rect x={640} y={1474} width={320} height={60} fill="#4E3C2E" stroke="#0B0F16" strokeWidth={2} />
    <rect x={610} y={1534} width={380} height={60} fill="#46362A" stroke="#0B0F16" strokeWidth={2} />
    <path d="M620 1594 L560 1920 L1060 1920 L1000 1594 Z" fill="#3C4048" />
    {Array.from({length: 14}).map((_, i) => (
      <ellipse key={i} cx={30 + i * 44 + (i % 2) * 10} cy={1520 + (i % 3) * 18} rx={40} ry={30} fill={i % 2 ? '#2E4A2E' : '#36553A'} />
    ))}
    {Array.from({length: 11}).map((_, i) => <rect key={`f${i}`} x={i * 56} y={1640} width={18} height={150} fill="#D9D2C2" opacity={0.85} />)}
    <rect x={0} y={1668} width={600} height={14} fill="#D9D2C2" opacity={0.85} />
    <rect x={0} y={1740} width={600} height={14} fill="#D9D2C2" opacity={0.85} />
    <ellipse cx={780} cy={1800} rx={160} ry={26} fill={C.warm} opacity={0.08 + 0.12 * lit} />
    <rect x={0} y={1820} width={1080} height={100} fill="#262B36" />
  </g>
);

const V2Street: React.FC<Props> = ({film, shot, frame}) => {
  const open = shot.shot_id === 's1a';
  const from = shot.from;
  let lit = 1, wave = 1, fan = 1, ang = frame * 20;
  let pose: Pose;
  let over: React.ReactNode = null;
  let card: React.ReactNode = null;
  if (open) {
    const hF = wf(film, 'l1', 'homes');
    const tF = wf(film, 'l1', 'three');
    const cF = wf(film, 'l1', 'can');
    const k = landK(frame, hF, 0.3);            // her hand reaches the switch ON "homes"
    const on = frame >= hF;
    lit = on ? lerp(0.45, 1, fromK(frame, hF, 0.2)) : 0.45;
    wave = fromK(frame, hF, 1.0, EASE.inOut);
    fan = on ? fromK(frame, hF, 0.6) : 0;
    ang = on ? (frame - hF) * 22 * fan : 0;
    const rest = toFig(PX - 140, PY - 560);
    const sw = toFig(SW.x + 14, SW.y + 2);
    const tap = on ? Math.sin(clamp01((frame - hF) / 5) * Math.PI) * 12 : 0;
    pose = {
      left: {to: {x: lerp(rest.x, sw.x, k), y: lerp(rest.y, sw.y, k) - tap}, hand: k > 0.7 ? 'point' : 'open', bend: -1},
      right: {to: toFig(PX + 130, PY - 540), hand: 'open', bend: -1},
      lookX: lerp(0.2, -1, k), lookY: lerp(-0.1, 0.4, k), smile: lerp(0.25, 0.8, fromK(frame, hF, 0.4)), brow: lerp(0, 0.5, fromK(frame, hF, 0.3)),
    };
    const a = fromK(frame, tF, 0.35);
    const b = fromK(frame, cF, 0.35);
    over = (
      <>
        <g opacity={a} transform={`translate(0 ${(1 - a) * 18})`}>
          <Tag x={150} y={560} text="100 TO 300" size={104} color={C.gold} />
          <Tag x={150} y={648} text="HOMES" size={64} color={C.snow} />
        </g>
        <g opacity={b} transform={`translate(0 ${(1 - b) * 14})`}>
          <Tag x={150} y={760} text="HEAT, LIGHT, POWER" size={56} color={C.snow} />
        </g>
      </>
    );
  } else {
    const fF = wf(film, 'l5', 'final');
    const jF = wf(film, 'l5', 'january');
    const tF = wf(film, 'l5', 'twelfth');
    const end = from + shot.dur;
    const up = fromK(frame, from, 0.5, EASE.inOut);   // the card is still rising into view as the cut lands
    const cy = lerp(CARD.y + 90, CARD.y, up);
    const cx = CARD.x;
    const ty = cy + 150;
    const tx0 = cx + 18, tx1 = cx + CARD.w - 18;
    const wr = clamp01((frame - jF) / Math.max(1, tF - jF));   // writing runs from "January" and ends ON "twelfth"
    const away = fromK(frame, tF + 2, 0.5, EASE.inOut);         // then her hand comes away from the card
    let pen = {x: tx0, y: ty - 40};
    if (frame >= jF) pen = {x: lerp(tx0, tx1, wr), y: ty - 30 + Math.sin(wr * Math.PI * 10) * 16};
    const tipToWrist = (p: {x: number; y: number}) => ({x: p.x - 28 * PS, y: p.y - 66 * PS});
    const wpt = tipToWrist(pen);
    const restW = {x: PX - 50, y: PY - 430};
    const wrist = {x: lerp(wpt.x, restW.x, away), y: lerp(wpt.y, restW.y, away)};
    pose = {
      left: {to: toFig(wrist.x, wrist.y), hand: 'grip', item: 'marker', bend: -1},
      right: {to: toFig(cx + CARD.w + 4, cy + CARD.h * 0.5), hand: 'grip', bend: -1},
      lookX: lerp(-0.6, 0.1, away), lookY: lerp(0.7, 0.1, away), smile: lerp(0.3, 0.75, away),
    };
    const f = fromK(frame, fF, 0.35);
    const fade = 1 - clamp01((frame - (end - 14)) / 12); // the label fades before the loop
    over = (
      <g opacity={f * fade} transform={`translate(0 ${(1 - f) * 14})`}>
        <Tag x={150} y={560} text="FINAL READING" size={96} color={C.gold} />
      </g>
    );
    card = (
      <g>
        <rect x={cx + 8} y={cy + 12} width={CARD.w} height={CARD.h} rx={6} fill="#000" opacity={0.3} />
        <rect x={cx} y={cy} width={CARD.w} height={CARD.h} rx={6} fill={C.paper} stroke="#3B2614" strokeWidth={4} />
        <clipPath id="v2-write"><rect x={cx} y={cy} width={18 + (CARD.w - 36) * wr} height={CARD.h} /></clipPath>
        <text x={tx0} y={ty} textLength={tx1 - tx0} lengthAdjust="spacingAndGlyphs" fontFamily={MONO} fontSize={96} fontWeight={800} fill="#C8322A" clipPath="url(#v2-write)">JAN. 12</text>
        <rect x={tx0} y={ty + 18} width={(tx1 - tx0) * fromK(frame, tF, 0.3)} height={8} rx={4} fill="#C8322A" />
      </g>
    );
  }
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <Back frame={frame} wave={wave} />
      <HerHouse frame={frame} lit={lit} fan={fan} ang={ang} card0={open} />
      <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res" />
      {card}
      {card ? <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res2" handsOnly /> : null}
      <Illo />
      {over}
    </svg>
  );
};
export default V2Street;
