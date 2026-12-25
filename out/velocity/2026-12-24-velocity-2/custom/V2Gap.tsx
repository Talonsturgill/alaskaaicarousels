// s4a: the obstacle in frame, and the whole scope it stands for. Side view (illustrative): the planned small
// modular reactor on the left with its line out and its steam pipe; on the right the base side of the call: the
// battery block, its inverter building and the base buildings inside the microgrid loop. Between them, open frozen
// ground. Electricity leaves the reactor on "electricity" and stops at the ground's edge; steam leaves on "steam"
// and stops too; NO PATH marks the break on "would".
// Round 3: dark night field so every label reads (T5), every label on a solid plate, no snow over any letter.
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, at, prog, push, tag, bgOf, plate, PLATE} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const GROUND = 900;
const STOP = 492;   // where the line and the pipe end, the ground's edge
const BREAK = 522;
const LOOP = {cx: 805, cy: GROUND + 4, rx: 250, ry: 40};

const V2Gap: React.FC<Props> = ({film, shot, frame}) => {
  const fEl = at(film, 'l4', 'electricity');
  const fSt = at(film, 'l4', 'steam');
  const fStill = at(film, 'l4', 'would');
  const el = prog(frame, fEl, 0.45, -0.1);
  const st = prog(frame, fSt, 0.45, -0.1);
  const no = prog(frame, fStill, 0.2, 0);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 510, oy = 800;
  const elX = 410 + (STOP - 410) * el;
  const stX = 370 + (STOP - 370) * st;
  const spark = el >= 1 ? 0.5 + 0.5 * Math.sin(frame * 1.3) : 0;
  // microgrid pulse running around the loop on the ground
  const a = (frame * 0.06) % (Math.PI * 2);
  const pdx = LOOP.cx + Math.cos(a) * LOOP.rx, pdy = LOOP.cy + Math.sin(a) * LOOP.ry;
  const front = Math.sin(a) > 0;
  const charge = (frame / 9) % 5;  // battery cells fill one by one
  const loopHalf = (top: boolean) => {
    const {cx, cy, rx, ry} = LOOP;
    return `M ${cx - rx} ${cy} A ${rx} ${ry} 0 0 ${top ? 1 : 0} ${cx + rx} ${cy}`;
  };
  const pulseDot = <circle cx={pdx} cy={pdy} r={11} fill="#d9ffe0" />;
  return (
    <div style={bgOf('#1d3149', '#0b1420')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* frozen ground: a snow crust over dark soil with frost lines */}
          <rect x={-60} y={GROUND} width={1200} height={1200} fill="#2b2219" />
          {Array.from({length: 14}, (_, i) => (
            <line key={`fr${i}`} x1={-40 + (i % 2) * 40 + (i >> 1) * 170} y1={GROUND + 60 + (i % 3) * 70}
              x2={60 + (i % 2) * 40 + (i >> 1) * 170} y2={GROUND + 60 + (i % 3) * 70} stroke="#3e3226" strokeWidth={5} />
          ))}
          <rect x={-60} y={GROUND - 6} width={1200} height={22} fill="#dfe8f0" />
          {/* back half of the microgrid loop */}
          <path d={loopHalf(true)} fill="none" stroke={C.battery} strokeWidth={8} opacity={0.75} />
          {!front ? pulseDot : null}

          {/* planned small modular reactor: containment with its dome, and the turbine hall */}
          <path d={`M 140 ${GROUND - 120} L 140 650 A 65 52 0 0 1 270 650 L 270 ${GROUND - 120} Z`} fill="#20374f"
            stroke={C.reactor} strokeWidth={6} strokeDasharray="18 12" />
          <rect x={120} y={GROUND - 125} width={250} height={125} rx={6} fill="#1a2d42" stroke={C.reactor} strokeWidth={6}
            strokeDasharray="18 12" />
          {/* line out: one pole, the wire leaves on "electricity" */}
          <rect x={404} y={704} width={12} height={GROUND - 704} fill="#8b6b4a" />
          <rect x={378} y={712} width={64} height={9} fill="#8b6b4a" />
          <path d={`M 350 ${GROUND - 125} L 410 716`} stroke={C.reactor} strokeWidth={7} opacity={el > 0 ? 1 : 0.25} />
          <line x1={410} y1={716} x2={elX} y2={722} stroke={C.reactor} strokeWidth={8} strokeLinecap="round" opacity={el > 0 ? 1 : 0} />
          {el >= 1 ? <circle cx={STOP + 4} cy={722} r={10 + 8 * spark} fill={C.reactor} opacity={0.35 + 0.4 * spark} /> : null}
          {/* steam pipe on two supports, the steam leaves on "steam" */}
          <rect x={386} y={872} width={10} height={28} fill="#8a939c" />
          <rect x={460} y={872} width={10} height={28} fill="#8a939c" />
          <line x1={370} y1={858} x2={STOP} y2={858} stroke="#5a6672" strokeWidth={26} strokeLinecap="round" />
          <line x1={370} y1={858} x2={stX} y2={858} stroke={C.steam} strokeWidth={18} strokeLinecap="round"
            strokeDasharray="30 14" strokeDashoffset={-frame * 3} opacity={st > 0 ? 1 : 0} />
          {st >= 1 ? [0, 1, 2].map((i) => {
            const u = ((frame * 0.05) + i / 3) % 1;
            return <circle key={`p${i}`} cx={STOP + 12 + u * 26} cy={850 - u * 70} r={10 + u * 18} fill="#e8eef5" opacity={(1 - u) * 0.6} />;
          }) : null}
          {/* the break: open frozen ground, nothing crosses */}
          <g opacity={no}>
            <line x1={BREAK} y1={640} x2={BREAK} y2={GROUND + 10} stroke="#ff5a4d" strokeWidth={8} strokeDasharray="20 14" />
          </g>

          {/* base side of the call: battery block, inverter building, base buildings */}
          <rect x={585} y={812} width={132} height={GROUND - 812} rx={6} fill="#243629" stroke={C.battery} strokeWidth={5} />
          {[0, 1, 2, 3].map((i) => (
            <rect key={`c${i}`} x={598 + i * 29} y={828} width={20} height={56} rx={3}
              fill={i < charge ? C.battery : '#33503a'} />
          ))}
          <rect x={640} y={803} width={22} height={10} fill={C.battery} />
          <path d={`M 727 836 L 766 806 L 805 836 Z`} fill="#3c4f63" stroke="#c9d6e2" strokeWidth={3} />
          <rect x={732} y={836} width={68} height={GROUND - 836} fill="#2b3a4a" stroke="#c9d6e2" strokeWidth={3} />
          <path d="M 742 860 q 7 -10 14 0 t 14 0" fill="none" stroke={C.scada} strokeWidth={4} />
          <line x1={774} y1={860} x2={792} y2={860} stroke={C.battery} strokeWidth={4} />
          <line x1={774} y1={872} x2={792} y2={872} stroke={C.battery} strokeWidth={4} strokeDasharray="5 4" />
          <rect x={820} y={720} width={104} height={GROUND - 720} fill="#55606b" stroke="#8d99a6" strokeWidth={3} />
          <rect x={934} y={770} width={116} height={GROUND - 770} fill="#4a5560" stroke="#8d99a6" strokeWidth={3} />
          {[0, 1, 2].map((r) => [0, 1].map((c) => (
            <rect key={`w${r}${c}`} x={836 + c * 44} y={744 + r * 46} width={28} height={24} fill="#ffd970" opacity={0.85} />
          )))}
          {[0, 1].map((r) => [0, 1].map((c) => (
            <rect key={`v${r}${c}`} x={952 + c * 50} y={792 + r * 46} width={30} height={24} fill="#ffd970" opacity={0.8} />
          )))}
          {/* front half of the microgrid loop */}
          <path d={loopHalf(false)} fill="none" stroke={C.battery} strokeWidth={8} />
          {front ? pulseDot : null}
        </g>

        {tag()}
        {/* the reactor, named and spelled out (C33) */}
        <g>
          <rect x={104} y={370} width={532} height={160} rx={10} fill={PLATE} />
          <text x={120} y={436} fill={C.reactor} fontFamily={MONO} fontSize={64}>SMALL MODULAR</text>
          <text x={120} y={510} fill={C.reactor} fontFamily={MONO} fontSize={64}>REACTOR</text>
        </g>
        {plate('smr', 245, 868, 'SMR', 72, {anchor: 'middle', mono: false, fill: C.reactor})}
        {plate('mg', 900, 640, 'MICROGRID', 64, {anchor: 'end', fill: C.battery})}
        {plate('pw', 300, 680, 'POWER', 64, {fill: C.reactor, opacity: el})}
        {plate('stm', 300, 990, 'STEAM', 64, {fill: C.steam, opacity: st})}
        {plate('bat', 570, 990, 'BATTERY', 64, {fill: C.battery})}
        {plate('no', BREAK, 1085, 'NO PATH', 80, {anchor: 'middle', mono: false, fill: '#ff6b5e', opacity: no})}
      </svg>
    </div>
  );
};
export default V2Gap;
