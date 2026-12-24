import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

// 2026-12-23-velocity-2. The twenty page reply stack (opening insert, s1a) and the payoff
// (s5b): the deadline card lands beside the same stack, so the last frame loops to frame 0.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#f3efe6';
const EDGE = '#c9c1b0';
const INK = '#1f2a36';
const RED = '#c0392b';
const AMBER = '#e0a93b';

const at = (film: FilmData, line: string, word: string) => resolveAt({line, word}, film.timing);

const Sheet: React.FC<{x: number; y: number; rot: number; top?: boolean}> = ({x, y, rot, top}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot} 220 290)`}>
    <rect x={0} y={0} width={440} height={580} rx={6} fill={PAPER} stroke={EDGE} strokeWidth={2} />
    {top &&
      Array.from({length: 13}).map((_, i) => (
        <rect key={i} x={48} y={96 + i * 34} width={i % 4 === 3 ? 210 : 344} height={10} rx={5} fill="#d8d1c2" />
      ))}
    {top && <rect x={48} y={48} width={180} height={18} rx={9} fill="#b9b09c" />}
  </g>
);

const V2Stack: React.FC<Props> = ({film, shot, frame}) => {
  const payoff = shot.shot_id === 's5b';
  const tPages = at(film, 'l1', 'pages');
  // Riffle: the top sheets fan out from frame 0 and square up on "pages".
  const riffle = payoff ? 0 : 1 - EASE.decel(clamp01(frame / Math.max(1, tPages)));
  const stamp = payoff ? 1 : EASE.decel(clamp01((frame - tPages) / sec(0.25)));
  const stampScale = payoff ? 1 : lerp(1.25, 1, stamp);
  // A slow draft lifts the top sheet's corner, so the held frame keeps living.
  const breath = Math.sin(frame / 11) * 1.6 + Math.sin(frame / 5.3) * 0.7;
  const creep = payoff ? 1 : lerp(1.0, 1.04, EASE.inOut(clamp01(frame / sec(2.1))));

  let card = 0;
  let timeOn = 0;
  if (payoff) {
    const tJan = at(film, 'l5', 'January');
    const tTwo = at(film, 'l5', 'two');
    card = EASE.decel(clamp01((frame - (tJan - sec(0.18))) / sec(0.32)));
    timeOn = EASE.decel(clamp01((frame - tTwo) / sec(0.22)));
  }
  const cardY = lerp(-520, 0, card);
  const cardRot = lerp(-9, -2.5, card);

  const sheets = 20;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 38% 38%, #3a4250 0%, #232a35 45%, #141920 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <radialGradient id="v2lamp" cx="0.35" cy="0.35" r="0.6">
            <stop offset="0" stopColor="#fff3d6" stopOpacity={0.18} />
            <stop offset="1" stopColor="#fff3d6" stopOpacity={0} />
          </radialGradient>
        </defs>
        {/* desk edge */}
        <rect x={0} y={1290} width={W} height={630} fill="#10141a" />
        <rect x={0} y={1286} width={W} height={6} fill="#4a5262" opacity={0.6} />
        <g transform={`translate(${W / 2} ${700}) scale(${creep}) translate(${-W / 2} ${-700})`}>
          <rect x={0} y={0} width={W} height={1300} fill="url(#v2lamp)" />
          {/* the stack: twenty sheets, edges stepping down */}
          {Array.from({length: sheets}).map((_, i) => {
            const k = sheets - 1 - i; // 0 is the top sheet
            const fan = k < 6 ? riffle * (6 - k) * 7 : 0;
            const lift = k === 0 ? breath : 0;
            return (
              <Sheet key={i} x={120 + k * 2.2 + fan * 2.4} y={300 + k * 4.2 - fan * 1.5 - lift}
                rot={-3 + fan * 0.9 + (k === 0 ? breath * 0.25 : 0)} top={k === 0} />
            );
          })}
          {/* the 20 on the top sheet: a ghost at frame 0, stamped solid on "pages" */}
          <g transform={`translate(340 520) rotate(-8) scale(${stampScale})`}>
            <text x={0} y={70} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={250}
              fill={stamp > 0 ? RED : 'none'} fillOpacity={stamp} stroke={RED} strokeOpacity={0.35 + 0.65 * stamp}
              strokeWidth={4}>20</text>
          </g>
          <text x={340} y={1040} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={50}
            fill={PAPER} letterSpacing={4}>PAGE LIMIT</text>
          <text x={340} y={1086} textAnchor="middle" fontFamily={MONO} fontSize={30}
            fill="#aab3c2" letterSpacing={2} opacity={payoff ? 0 : 1}>EXCLUDING ATTACHMENTS</text>
          {/* the deadline card lands beside the stack */}
          {payoff && (
            <g transform={`translate(640 ${560 + cardY}) rotate(${cardRot} 170 230)`} opacity={card > 0 ? 1 : 0}>
              <rect x={6} y={10} width={340} height={470} rx={14} fill="#000" opacity={0.35} />
              <rect x={0} y={0} width={340} height={470} rx={14} fill={PAPER} />
              <rect x={0} y={0} width={340} height={96} rx={14} fill={RED} />
              <rect x={0} y={60} width={340} height={36} fill={RED} />
              <text x={170} y={66} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48}
                fill={PAPER} letterSpacing={3}>JANUARY</text>
              <text x={170} y={290} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={190}
                fill={INK}>12</text>
              <text x={170} y={364} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48}
                fill={INK} letterSpacing={3}>2027</text>
              <rect x={24} y={394} width={292} height={60} rx={8} fill={AMBER} opacity={timeOn} />
              <text x={170} y={440} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={48}
                fill={INK} opacity={0.25 + 0.75 * timeOn}>2 P.M. AKST</text>
            </g>
          )}
        </g>
      </svg>
    </div>
  );
};
export default V2Stack;
