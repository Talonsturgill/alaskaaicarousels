import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, landK, lerp, rnd, wf} from './V2Kit';
import {House, Person, RESIDENT, Tag} from './V2Parts';
import type {Pose} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1a: frame 0. A Sitka street at dusk; the resident flips her porch switch on "homes" and the glow runs up the
//      hillside; 100 TO 300 HOMES seats on "three", HEAT, LIGHT, POWER on "can".
// s5b: the same framing for the loop. FINAL READING seats on "final"; she writes JAN. 12 on her notice from
//      "January" and circles it on "twelfth"; the street holds to the last frame.
const PX = 560, PY = 1236, PS = 1.05; // her feet and scale (about 760 px tall, 40 percent of the frame)
const SW = {x: 372, y: 830};         // porch switch
const LAMP = {x: 372, y: 712};
const CARD = {x: 322, y: 742, w: 476, h: 232}; // the notice card she holds in s5b

const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});

export const StreetBack: React.FC<{frame: number; lit: number; wave: number}> = ({frame, lit, wave}) => {
  // hillside houses: seeded, climbing the ridge behind her house
  const hill = Array.from({length: 22}).map((_, i) => {
    const row = Math.floor(i / 8);
    const col = i % 8;
    const x = 40 + col * 128 + (row % 2) * 60 + (rnd(i) - 0.5) * 30;
    const y = 640 - row * 62 + (rnd(i + 40) - 0.5) * 14;
    const s = 0.55 - row * 0.12;
    return {x, y, s, i, col};
  });
  const walls = [C.wall1, C.wall2, C.wall3, C.wall4, C.wall5];
  return (
    <g>
      <defs>
        <linearGradient id="v2st-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#141B33" />
          <stop offset="0.38" stopColor="#2E3560" />
          <stop offset="0.62" stopColor="#7A5A78" />
          <stop offset="0.8" stopColor="#D48C6E" />
        </linearGradient>
        <linearGradient id="v2st-road" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#262B38" />
          <stop offset="1" stopColor="#11151E" />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={1000} fill="url(#v2st-sky)" />
      {Array.from({length: 40}).map((_, i) => (
        <circle key={i} cx={rnd(i) * 1080} cy={rnd(i + 9) * 380} r={1.2 + rnd(i + 3) * 1.6} fill="#fff" opacity={0.25 + 0.35 * Math.abs(Math.sin(frame / 20 + i))} />
      ))}
      {/* far peaks and spruce ridge */}
      <path d="M0 520 L120 380 L210 460 L330 300 L470 470 L600 340 L760 480 L880 360 L1080 470 L1080 760 L0 760 Z" fill={C.mtn2} />
      <path d="M300 330 L330 300 L362 334 L345 340 L330 326 L316 342 Z M575 368 L600 340 L628 372 L610 376 L598 362 L588 378 Z" fill="#DCE4EE" opacity={0.85} />
      <path d={`M0 640 ${Array.from({length: 28}).map((_, i) => `L${i * 40 + 20} ${560 + (i % 3) * 18 - 40} L${i * 40 + 40} ${600 + (i % 2) * 10}`).join(' ')} L1080 600 L1080 900 L0 900 Z`} fill={C.forest2} />
      {hill.map((h) => {
        const k = clamp01(wave * 1.6 - h.col * 0.09);
        return <House key={h.i} x={h.x} y={h.y} w={150 * h.s} h={110 * h.s} wall={walls[h.i % 5]} lit={lerp(0.55, 1, k) * lit} seed={h.i} door={false} />;
      })}
      {/* street behind her, down the hill to the right */}
      <House x={800} y={760} w={190} h={150} wall={C.wall2} lit={lerp(0.6, 1, clamp01(wave * 1.4 - 0.1))} seed={91} />
      <House x={980} y={790} w={170} h={130} wall={C.wall3} lit={lerp(0.6, 1, clamp01(wave * 1.4 - 0.2))} seed={92} />
      {/* power pole and lines into her house */}
      <rect x={962} y={520} width={14} height={720} fill="#2A2320" />
      <rect x={918} y={548} width={102} height={10} fill="#2A2320" />
      <path d={`M924 552 Q 700 ${600 + Math.sin(frame / 40) * 3} 610 640`} stroke="#0C0C10" strokeWidth={3} fill="none" />
      <path d={`M1014 552 Q 1050 590 1080 600`} stroke="#0C0C10" strokeWidth={3} fill="none" />
      {/* road and wet reflections */}
      <rect x={0} y={1240} width={1080} height={680} fill="url(#v2st-road)" />
      <rect x={0} y={1240} width={1080} height={18} fill="#3B4150" />
      {Array.from({length: 9}).map((_, i) => (
        <rect key={i} x={i * 130 + 30 + ((frame * 0.6) % 20)} y={1560} width={70} height={10} fill="#C9B26A" opacity={0.22} />
      ))}
      <ellipse cx={300} cy={1400} rx={260} ry={40} fill={C.warm} opacity={0.08 + 0.1 * lit} />
      <ellipse cx={760} cy={1460} rx={200} ry={30} fill={C.warm} opacity={0.06 + 0.1 * lit} />
    </g>
  );
};

/** Her house front: red siding, lit window, door, porch lamp and switch, heat pump. */
const HerHouse: React.FC<{frame: number; lit: number; fan: number}> = ({frame, lit, fan}) => {
  const ang = fan;
  return (
    <g>
      <rect x={-20} y={600} width={1120} height={640} fill="#A8473A" stroke="#0B0F16" strokeWidth={3} />
      {Array.from({length: 15}).map((_, i) => <line key={i} x1={-20} y1={600 + i * 42} x2={1100} y2={600 + i * 42} stroke="#000" strokeOpacity={0.14} strokeWidth={2.5} />)}
      <path d="M-40 604 L40 500 L1040 500 L1120 604 Z" fill={C.roof} stroke="#0B0F16" strokeWidth={3} />
      <path d="M-40 604 L1120 604" stroke="#1E2430" strokeWidth={10} />
      <path d={`M1080 520 Q 1000 ${560 + Math.sin(frame / 40) * 3} 960 590`} stroke="#0C0C10" strokeWidth={3} fill="none" />
      <ellipse cx={LAMP.x} cy={LAMP.y + 40} rx={300 * (0.4 + 0.6 * lit)} ry={260 * (0.4 + 0.6 * lit)} fill={C.warm} opacity={0.16 * lit} />
      {/* window */}
      <rect x={40} y={690} width={190} height={200} fill="#1B2230" stroke="#EEE5D2" strokeWidth={8} />
      <rect x={48} y={698} width={174} height={184} fill={C.warm} opacity={0.18 + 0.82 * lit} />
      <path d="M135 690 L135 890 M40 790 L230 790" stroke="#EEE5D2" strokeWidth={6} />
      {/* door */}
      <rect x={716} y={840} width={160} height={400} fill="#2E4A55" stroke="#0B0F16" strokeWidth={3} />
      <rect x={742} y={872} width={108} height={96} fill={C.warm} opacity={0.18 + 0.7 * lit} stroke="#0B0F16" strokeWidth={2} />
      <circle cx={856} cy={1056} r={9} fill="#D9B26A" />
      {/* second window */}
      <rect x={930} y={690} width={170} height={200} fill="#1B2230" stroke="#EEE5D2" strokeWidth={8} />
      <rect x={938} y={698} width={160} height={184} fill={C.warm} opacity={0.18 + 0.82 * lit} />
      {/* porch lamp and switch */}
      <rect x={LAMP.x - 14} y={LAMP.y - 50} width={28} height={16} fill="#1C1C22" />
      <path d={`M${LAMP.x - 28} ${LAMP.y - 34} L${LAMP.x + 28} ${LAMP.y - 34} L${LAMP.x + 20} ${LAMP.y + 20} L${LAMP.x - 20} ${LAMP.y + 20} Z`} fill={lit > 0.6 ? '#FFE3A3' : '#6A604E'} stroke="#1C1C22" strokeWidth={4} />
      <circle cx={LAMP.x} cy={LAMP.y - 6} r={70} fill={C.warm} opacity={0.4 * lit} />
      <rect x={SW.x - 20} y={SW.y - 32} width={40} height={64} rx={5} fill="#EDE6D8" stroke="#0B0F16" strokeWidth={2.5} />
      <rect x={SW.x - 7} y={SW.y + (lit > 0.6 ? -20 : 2)} width={14} height={18} rx={3} fill="#9A9184" />
      {/* heat pump on its stand */}
      <g>
        <rect x={30} y={1104} width={200} height={124} rx={8} fill="#D9DCDF" stroke="#0B0F16" strokeWidth={3} />
        <circle cx={104} cy={1166} r={48} fill="#2A2F38" stroke="#0B0F16" strokeWidth={3} />
        <g transform={`rotate(${ang} 104 1166)`}>
          {[0, 120, 240].map((a) => <ellipse key={a} cx={104} cy={1142} rx={12} ry={22} fill="#7D8794" transform={`rotate(${a} 104 1166)`} />)}
        </g>
        <circle cx={104} cy={1166} r={8} fill="#B9C0C8" />
        {[0, 1, 2, 3, 4].map((i) => <line key={i} x1={166} y1={1126 + i * 20} x2={214} y2={1126 + i * 20} stroke="#8A9098" strokeWidth={4} />)}
        {fan > 0 ? [0, 1, 2].map((i) => {
          const t = ((frame / 30 + i * 0.33) % 1);
          return <path key={i} d={`M${64 + i * 30} ${1094 - t * 60} q 10 -12 0 -24`} stroke="#FFC98A" strokeWidth={4} fill="none" opacity={0.6 * (1 - t) * Math.min(1, fan / 200)} />;
        }) : null}
      </g>
      <rect x={-20} y={1226} width={1120} height={22} fill="#5B4636" stroke="#0B0F16" strokeWidth={2} />
    </g>
  );
};

const V2Street: React.FC<Props> = ({film, shot, frame}) => {
  const open = shot.shot_id === 's1a';
  const from = shot.from;
  let lit = 1, wave = 1, fanSpin = frame * 14;
  let pose: Pose;
  let over: React.ReactNode = null;
  let card: React.ReactNode = null;
  if (open) {
    const hF = wf(film, 'l1', 'homes');
    const tF = wf(film, 'l1', 'three');
    const cF = wf(film, 'l1', 'can');
    const k = landK(frame, hF, 0.3);            // her hand reaches the switch ON "homes"
    const on = frame >= hF ? 1 : 0;
    lit = on ? lerp(0.5, 1, fromK(frame, hF, 0.2)) : 0.5;
    wave = fromK(frame, hF, 1.0, EASE.inOut);
    fanSpin = on ? (frame - hF) * 18 * fromK(frame, hF, 0.6) : 0;
    const rest = toFig(PX - 150, PY - 400);
    const sw = toFig(SW.x + 12, SW.y + 4);
    const tap = frame >= hF ? Math.sin(clamp01((frame - hF) / 5) * Math.PI) * 10 : 0;
    pose = {
      left: {to: {x: lerp(rest.x, sw.x, k), y: lerp(rest.y, sw.y, k) - tap}, hand: k > 0.7 ? 'point' : 'open', bend: -1},
      right: {to: toFig(PX + 150, PY - 390), hand: 'open'},
      lookX: lerp(0.1, -1, k), lookY: -0.2, smile: lerp(0.2, 0.75, fromK(frame, hF, 0.4)), brow: lerp(0, 0.6, fromK(frame, hF, 0.3)),
    };
    const a = fromK(frame, tF, 0.35);
    const b = fromK(frame, cF, 0.35);
    over = (
      <>
        <g opacity={a} transform={`translate(0 ${(1 - a) * 18})`}>
          <Tag x={150} y={400} text="100 TO 300 HOMES" size={96} color={C.gold} />
        </g>
        <g opacity={b} transform={`translate(0 ${(1 - b) * 14})`}>
          <Tag x={150} y={500} text="HEAT, LIGHT, POWER" size={56} color={C.snow} />
        </g>
      </>
    );
  } else {
    const fF = wf(film, 'l5', 'final');
    const jF = wf(film, 'l5', 'january');
    const tF = wf(film, 'l5', 'twelfth');
    const end = from + shot.dur;
    const lift = fromK(frame, from, 0.5, EASE.inOut);   // the card is already rising into view as the cut lands
    const cy = lerp(CARD.y + 120, CARD.y, lift);
    const cx = CARD.x;
    const wr = clamp01((frame - jF) / 16);               // she writes the date from "January"
    const circ = landK(frame, tF, 0.45, EASE.inOut);    // and closes the circle on "twelfth"
    const ty = cy + 150;
    const ccx = cx + CARD.w / 2, ccy = ty - 34;
    let pen: {x: number; y: number};
    if (frame < jF) pen = {x: cx + 40, y: ty - 70};
    else if (frame < jF + 16) pen = {x: lerp(cx + 40, cx + CARD.w - 40, wr), y: ty - 30 + Math.sin(wr * 28) * 14};
    else if (frame < tF - 13) pen = {x: lerp(cx + CARD.w - 40, ccx + 230, clamp01((frame - jF - 16) / 6)), y: ccy};
    else pen = {x: ccx + 230 * Math.cos(circ * Math.PI * 2), y: ccy + 92 * Math.sin(circ * Math.PI * 2)};
    const pf = toFig(pen.x + 6, pen.y - 64);
    pose = {
      left: {to: pf, hand: 'grip', item: 'marker', bend: -1},
      right: {to: toFig(cx + CARD.w + 6, cy + CARD.h * 0.55), hand: 'grip', bend: 1},
      lookX: -0.3, lookY: 0.6, smile: lerp(0.3, 0.6, fromK(frame, tF, 0.4)),
    };
    const f = fromK(frame, fF, 0.35);
    const fade = 1 - clamp01((frame - (end - 14)) / 12); // the label fades before the loop
    over = (
      <g opacity={f * fade} transform={`translate(0 ${(1 - f) * 14})`}>
        <Tag x={150} y={400} text="FINAL READING" size={96} color={C.gold} />
      </g>
    );
    card = (
      <g>
        <rect x={cx + 6} y={cy + 10} width={CARD.w} height={CARD.h} rx={6} fill="#000" opacity={0.3} />
        <rect x={cx} y={cy} width={CARD.w} height={CARD.h} rx={6} fill={C.paper} stroke="#3B2614" strokeWidth={4} />
        {[0, 1].map((i) => <rect key={i} x={cx + 34} y={cy + 30 + i * 24} width={CARD.w - 70 - i * 120} height={10} fill="#9AA3AD" opacity={0.7} />)}
        <clipPath id="v2-write"><rect x={cx} y={cy} width={CARD.w * wr} height={CARD.h} /></clipPath>
        <text x={cx + 38} y={ty} textLength={CARD.w - 76} lengthAdjust="spacingAndGlyphs" fontFamily={MONO} fontSize={100} fontWeight={800} fill="#C8322A" clipPath="url(#v2-write)">JAN. 12</text>
        {circ > 0 ? (
          <ellipse cx={ccx} cy={ccy} rx={226} ry={88} fill="none" stroke="#C8322A" strokeWidth={8} strokeLinecap="round"
            strokeDasharray={`${circ * 1060} 1200`} />
        ) : null}
      </g>
    );
  }
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <StreetBack frame={frame} lit={1} wave={wave} />
      <HerHouse frame={frame} lit={lit} fan={fanSpin} />
      <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res" />
      {card}
      {card ? <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res2" handsOnly /> : null}
      {over}
    </svg>
  );
};
export default V2Street;
