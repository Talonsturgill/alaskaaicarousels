import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, SERIF, fromK, landK, lerp, push, rnd, wf} from './V2Kit';
import {House, Person, RESIDENT} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2a: at her kitchen table she holds the draft's purpose sentence up to read (verbatim, claim C06). The
//      words "intelligence (AI)" are set in red; her highlighter runs across "machine learning" and lands on "learning".
const PX = 560, PY = 1400, PS = 1.42;
const PG = {x: 214, y: 600, w: 652, h: 520};
const LINES = ['The development of', 'machine learning and', 'artificial', 'intelligence (AI) have', 'spurred rapid growth', 'and expansion in the'];
const LY0 = 770, LH = 64, FS = 54;
const toFig = (x: number, y: number) => ({x: (x - PX) / PS, y: (y - PY) / PS});

const V2Page: React.FC<Props> = ({film, shot, frame}) => {
  const lF = wf(film, 'l2', 'learning');
  const hk = landK(frame, lF, 0.42, EASE.inOut);  // the sweep ends ON "learning"
  const x0 = PG.x + 40, x1 = PG.x + 40 + 'machine learning'.length * FS * 0.56;
  const hy = LY0 + LH;
  const hx = lerp(x0, x1, hk);
  const after = fromK(frame, lF + 4, 0.5, EASE.inOut);
  const pen = {x: lerp(hx, hx + 40, after), y: lerp(hy - 6, hy - 60, after)};
  const pose = {
    left: {to: toFig(PG.x + 20, PG.y + 300), hand: 'grip' as const, bend: -1},
    right: {to: toFig(pen.x - 4, pen.y - 66), hand: 'grip' as const, item: 'highlighter' as const, bend: 1},
    lookX: lerp(-0.5, 0.3, hk), lookY: 0.8, smile: 0.1, brow: lerp(0.2, 0.7, hk),
  };
  const tilt = Math.sin(frame / 40) * 0.6;
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <radialGradient id="v2p-lamp" cx="540" cy="420" r="900" gradientUnits="userSpaceOnUse">
          <stop offset="0" stopColor="#FFD28A" stopOpacity={0.42} />
          <stop offset="1" stopColor="#FFD28A" stopOpacity={0} />
        </radialGradient>
      </defs>
      <g transform={push(frame, shot.from, shot.dur, 0.035, 540, 760)}>
        <rect x={0} y={0} width={1080} height={1920} fill="#1F3A41" />
        {Array.from({length: 14}).map((_, i) => <rect key={i} x={i * 80} y={0} width={4} height={1200} fill="#000" opacity={0.08} />)}
        {/* the kitchen window: the hillside homes outside, still lit */}
        <rect x={720} y={330} width={330} height={300} fill="#2E3560" stroke="#E9E1D2" strokeWidth={12} />
        <rect x={726} y={500} width={318} height={124} fill="#1E2A2C" />
        {Array.from({length: 6}).map((_, i) => <House key={i} x={736 + i * 52} y={540 + (i % 2) * 22} w={42} h={32} wall={[C.wall1, C.wall2, C.wall3][i % 3]} lit={1} seed={i + 300} door={false} />)}
        <path d="M885 330 L885 630 M720 480 L1050 480" stroke="#E9E1D2" strokeWidth={8} />
        {/* a shelf and pendant lamp */}
        <rect x={60} y={470} width={260} height={14} fill={C.wood2} />
        <rect x={84} y={404} width={46} height={66} rx={6} fill="#C9A45C" />
        <rect x={146} y={420} width={60} height={50} rx={6} fill="#6E8FA0" />
        <circle cx={250} cy={446} r={24} fill="#3F6B4A" />
        <line x1={540} y1={0} x2={540} y2={318} stroke="#111" strokeWidth={4} />
        <path d="M470 360 L610 360 L580 318 L500 318 Z" fill="#2B2B2B" />
        <ellipse cx={540} cy={362} rx={70} ry={10} fill="#FFE3A3" />
        <rect x={0} y={0} width={1080} height={1920} fill="url(#v2p-lamp)" />
        <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res-p" legs={false} />
        {/* the table, seen from her side */}
        <path d="M-40 1120 L1120 1120 L1120 1920 L-40 1920 Z" fill="#6E4A31" />
        {Array.from({length: 7}).map((_, i) => <line key={i} x1={-40} y1={1180 + i * 110} x2={1120} y2={1180 + i * 110} stroke="#4E321F" strokeWidth={4} />)}
        <rect x={-40} y={1114} width={1160} height={14} fill="#8A6142" />
        <g>
          <ellipse cx={880} cy={1250} rx={70} ry={20} fill="#000" opacity={0.3} />
          <rect x={826} y={1150} width={104} height={100} rx={12} fill="#3E7C8A" stroke="#0B0F16" strokeWidth={3} />
          <path d="M930 1172 q 40 0 40 32 q 0 32 -40 32" stroke="#3E7C8A" strokeWidth={14} fill="none" />
          {[0, 1].map((i) => {
            const t = ((frame / 40 + i * 0.5) % 1);
            return <path key={i} d={`M${860 + i * 30} ${1140 - t * 70} q 12 -14 0 -28`} stroke="#fff" strokeWidth={4} fill="none" opacity={0.35 * (1 - t)} />;
          })}
        </g>
        {/* the page in her hands: the ordinance's own sentence, quoted */}
        <g transform={`rotate(${tilt} ${PG.x + PG.w / 2} ${PG.y + PG.h / 2})`}>
          <rect x={PG.x + 8} y={PG.y + 12} width={PG.w} height={PG.h} fill="#000" opacity={0.3} />
          <rect x={PG.x} y={PG.y} width={PG.w} height={PG.h} fill={C.paper} stroke="#B8AE98" strokeWidth={2} />
          <text x={PG.x + 40} y={PG.y + 76} fontFamily={SANS} fontSize={50} fontWeight={800} fill={C.paperInk} textLength={500} lengthAdjust="spacingAndGlyphs">ORDINANCE 2026-32</text>
          <line x1={PG.x + 40} y1={PG.y + 100} x2={PG.x + PG.w - 40} y2={PG.y + 100} stroke="#B8AE98" strokeWidth={3} />
          <rect x={x0 - 6} y={hy - FS * 0.82} width={Math.max(0, hx - x0 + 6)} height={FS * 1.02} fill={C.hi} opacity={0.75} />
          {LINES.map((t, i) => {
            const y = LY0 + i * LH;
            if (t.startsWith('intelligence (AI)')) {
              return (
                <text key={i} x={PG.x + 40} y={y} fontFamily={SERIF} fontSize={FS} fill={C.paperInk}>
                  <tspan fill="#B3261E" fontWeight={800}>intelligence (AI)</tspan><tspan>{t.slice('intelligence (AI)'.length)}</tspan>
                </text>
              );
            }
            if (t === 'artificial') {
              return <text key={i} x={PG.x + 40} y={y} fontFamily={SERIF} fontSize={FS} fill="#B3261E" fontWeight={800}>{t}</text>;
            }
            return <text key={i} x={PG.x + 40} y={y} fontFamily={SERIF} fontSize={FS} fill={C.paperInk}>{t}</text>;
          })}
        </g>
        <Person x={PX} y={PY} s={PS} look={RESIDENT} pose={pose} frame={frame} id="res-p2" handsOnly />
      </g>
    </svg>
  );
};
export default V2Page;
