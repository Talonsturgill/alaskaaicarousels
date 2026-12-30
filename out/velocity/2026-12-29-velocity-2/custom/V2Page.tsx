import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, SERIF, fromK, landK, lerp, push, wf} from './V2Kit';
import {House, Illo, Person, RESIDENT} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2a: at her kitchen table she holds the draft up by its lower corners: its purpose sentence, quoted (claim C06).
//      Her highlighter, already moving at the cut, finishes "intelligence (AI)" on "AI", then rises one line and runs
//      across "machine learning", landing on "learning". Her hands work from below the lines, so no word is covered.
const PX = 540, PY = 1500, PS = 1.5;
const PG = {x: 170, y: 700, w: 740, h: 440};
const FS = 60;
const LN = [
  {t: 'The development of', y: 840},
  {t: 'machine learning and', y: 912},
  {t: 'artificial', y: 984},
  {t: 'intelligence (AI)', y: 1056},
];
const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});
const cw = FS * 0.5; // serif advance per character, set exactly with textLength

const V2Page: React.FC<Props> = ({film, shot, frame}) => {
  const aF = wf(film, 'l2', 'AI');
  const lF = wf(film, 'l2', 'learning');
  const x0 = PG.x + 44;
  // stroke 1: under "intelligence (AI)", landing on "AI"
  const s1 = landK(frame, aF, 0.3, EASE.inOut);
  const s1x1 = x0 + 'intelligence (AI)'.length * cw;
  // stroke 2: "machine learning", landing on "learning"
  const s2 = landK(frame, lF, 0.45, EASE.inOut);
  const s2x1 = x0 + 'machine learning'.length * cw;
  const back = fromK(frame, lF + 4, 0.45, EASE.inOut);
  let tip: {x: number; y: number};
  if (frame < aF) tip = {x: lerp(x0 + 200, s1x1, s1), y: LN[3].y + 14};
  else if (frame < lF - 14) {
    const k = clamp01((frame - aF) / Math.max(1, lF - 14 - aF));
    tip = {x: lerp(s1x1, x0, EASE.inOut(k)), y: lerp(LN[3].y + 14, LN[1].y + 14, EASE.inOut(k))};
  } else tip = {x: lerp(x0, s2x1, s2), y: LN[1].y + 14};
  tip = {x: lerp(tip.x, PG.x + 90, back), y: lerp(tip.y, PG.y + PG.h - 20, back)};
  const wrist = {x: tip.x - 28 * PS, y: tip.y - 66 * PS};
  const pose = {
    left: {to: toFig(wrist.x, wrist.y), hand: 'grip' as const, item: 'highlighter' as const, bend: -1},
    right: {to: toFig(PG.x + PG.w - 40, PG.y + PG.h - 10), hand: 'grip' as const, bend: 1},
    lookX: lerp(-0.6, 0.0, back), lookY: 1, smile: 0.15, brow: lerp(0.2, 0.7, s2),
  };
  const tilt = Math.sin(frame / 40) * 0.5;
  const hl = (y: number, xa: number, xb: number) => <rect x={xa - 4} y={y - FS * 0.8} width={Math.max(0, xb - xa + 8)} height={FS * 1.0} fill={C.hi} opacity={0.8} />;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v2p-lamp" cx="540" cy="560" r="1000" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#FFD28A" stopOpacity={0.42} />
          <stop offset="1" stopColor="#FFD28A" stopOpacity={0} />
        </radialGradient>
      </defs>
      <g transform={push(frame, shot.from, shot.dur, 0.03, 540, 900)}>
        <rect x={0} y={0} width={1080} height={1920} fill="#1F3A41" />
        {Array.from({length: 14}).map((_, i) => <rect key={i} x={i * 80} y={0} width={4} height={1300} fill="#000" opacity={0.08} />)}
        {/* the kitchen window: the hillside homes outside, still lit */}
        <rect x={730} y={420} width={320} height={300} fill="#2E3560" stroke="#E9E1D2" strokeWidth={12} />
        <rect x={736} y={590} width={308} height={124} fill="#1E2A2C" />
        {Array.from({length: 6}).map((_, i) => <House key={i} x={744 + i * 50} y={628 + (i % 2) * 22} w={40} h={30} wall={[C.wall1, C.wall2, C.wall3][i % 3]} lit={1} seed={i + 300} door={false} />)}
        <path d="M890 420 L890 720 M730 570 L1050 570" stroke="#E9E1D2" strokeWidth={8} />
        <rect x={40} y={560} width={250} height={14} fill={C.wood2} />
        <rect x={64} y={494} width={46} height={66} rx={6} fill="#C9A45C" />
        <rect x={126} y={510} width={60} height={50} rx={6} fill="#6E8FA0" />
        <circle cx={232} cy={536} r={24} fill="#3F6B4A" />
        <line x1={540} y1={0} x2={540} y2={300} stroke="#111" strokeWidth={4} />
        <path d="M470 340 L610 340 L580 300 L500 300 Z" fill="#2B2B2B" />
        <ellipse cx={540} cy={342} rx={70} ry={10} fill="#FFE3A3" />
        <rect x={0} y={0} width={1080} height={1920} fill="url(#v2p-lamp)" />
        <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res-p" legs={false} />
        {/* the table */}
        <rect x={-40} y={1180} width={1160} height={760} fill="#6E4A31" />
        {Array.from({length: 7}).map((_, i) => <line key={i} x1={-40} y1={1260 + i * 110} x2={1120} y2={1260 + i * 110} stroke="#4E321F" strokeWidth={4} />)}
        <rect x={-40} y={1174} width={1160} height={14} fill="#8A6142" />
        <g>
          <ellipse cx={900} cy={1420} rx={80} ry={22} fill="#000" opacity={0.3} />
          <rect x={840} y={1300} width={120} height={120} rx={14} fill="#3E7C8A" stroke="#0B0F16" strokeWidth={3} />
          <path d="M960 1326 q 46 0 46 36 q 0 36 -46 36" stroke="#3E7C8A" strokeWidth={16} fill="none" />
          {[0, 1].map((i) => {
            const t = ((frame / 40 + i * 0.5) % 1);
            return <path key={i} d={`M${880 + i * 34} ${1290 - t * 80} q 14 -16 0 -32`} stroke="#fff" strokeWidth={4} fill="none" opacity={0.35 * (1 - t)} />;
          })}
          <rect x={120} y={1330} width={300} height={200} rx={4} fill="#E9E2D3" transform="rotate(-8 270 1430)" />
          <rect x={150} y={1360} width={220} height={10} fill="#B8C0C8" transform="rotate(-8 270 1430)" />
          <rect x={150} y={1390} width={180} height={10} fill="#B8C0C8" transform="rotate(-8 270 1430)" />
          <rect x={560} y={1560} width={260} height={40} rx={20} fill="#2A2A30" transform="rotate(6 690 1580)" />
        </g>
        {/* the page in her hands: the ordinance's own sentence */}
        <g transform={`rotate(${tilt} ${PG.x + PG.w / 2} ${PG.y + PG.h / 2})`}>
          <rect x={PG.x + 8} y={PG.y + 12} width={PG.w} height={PG.h} fill="#000" opacity={0.3} />
          <rect x={PG.x} y={PG.y} width={PG.w} height={PG.h} fill={C.paper} stroke="#B8AE98" strokeWidth={2} />
          <text x={x0} y={PG.y + 66} fontFamily={SANS} fontSize={50} fontWeight={800} fill={C.paperInk} textLength={17 * 30} lengthAdjust="spacingAndGlyphs">ORDINANCE 2026-32</text>
          <line x1={x0} y1={PG.y + 90} x2={PG.x + PG.w - 44} y2={PG.y + 90} stroke="#B8AE98" strokeWidth={3} />
          {frame >= aF - 9 ? hl(LN[3].y, x0, lerp(x0, s1x1, frame >= aF ? 1 : s1)) : null}
          {s2 > 0 ? hl(LN[1].y, x0, lerp(x0, s2x1, s2)) : null}
          {LN.map((l, i) => (
            <text key={i} x={x0} y={l.y} fontFamily={SERIF} fontSize={FS} textLength={l.t.length * cw} lengthAdjust="spacingAndGlyphs"
              fill={i >= 2 ? '#B3261E' : C.paperInk} fontWeight={i >= 2 ? 800 : 400}>{l.t}</text>
          ))}
        </g>
        <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res-p2" handsOnly />
      </g>
      <Illo />
    </svg>
  );
};
export default V2Page;
