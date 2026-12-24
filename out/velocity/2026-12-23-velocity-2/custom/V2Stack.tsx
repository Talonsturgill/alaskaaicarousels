import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';

// 2026-12-23-velocity-2. The twenty page reply stack (opening insert, s1a) and the payoff (s5b).
// Frame 0 already reads: a solid red 20 on the stack and the stake, the State of Alaska seeking
// lawyers to defend it in court. The stack squares up and the 20 punches on "pages". In the payoff
// the deadline card lands on the same stack, so the last frame loops to frame 0.
// Every letter is 52 px or more and inside x 120 to 900 and y 240 to 1248 (T4); captions own y 1130 to 1234.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#f3efe6';
const EDGE = '#c9c1b0';
const INK = '#1f2a36';
const RED = '#c0392b';
const AMBER = '#f2c14e';

const at = (film: FilmData, line: string, word: string) => resolveAt({line, word}, film.timing);

const Sheet: React.FC<{x: number; y: number; rot: number; top?: boolean}> = ({x, y, rot, top}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot} 165 220)`}>
    <rect x={0} y={0} width={330} height={440} rx={6} fill={PAPER} stroke={EDGE} strokeWidth={2} />
    {top &&
      Array.from({length: 10}).map((_, i) => (
        <rect key={i} x={36} y={74 + i * 34} width={i % 4 === 3 ? 150 : 258} height={9} rx={4.5} fill="#d8d1c2" />
      ))}
  </g>
);

const V2Stack: React.FC<Props> = ({film, shot, frame}) => {
  const payoff = shot.shot_id === 's5b';
  const tPages = at(film, 'l1', 'pages');
  // the top sheets fan from frame 0 and square up on "pages"
  const riffle = payoff ? 0 : 1 - EASE.decel(clamp01(frame / Math.max(1, tPages)));
  const punch = payoff ? 0 : Math.max(0, 1 - Math.abs(frame - tPages) / sec(0.2));
  const stampScale = 1 + 0.14 * EASE.decel(punch);
  const breath = Math.sin(frame / 11) * 1.4 + Math.sin(frame / 5.3) * 0.6;
  const creep = payoff ? 1 : lerp(1.0, 1.025, EASE.inOut(clamp01(frame / sec(2.0))));

  let card = 0;
  let timeOn = 0;
  if (payoff) {
    const tJan = at(film, 'l5', 'January');
    const tTwo = at(film, 'l5', 'two');
    card = EASE.decel(clamp01((frame - (tJan - sec(0.18))) / sec(0.32)));
    timeOn = EASE.decel(clamp01((frame - tTwo) / sec(0.22)));
  }
  // the card slides in from the right at its own height, never across the heading above it
  const cardY = 0;
  const cardX = lerp(620, 0, card);
  const cardRot = lerp(-9, -2, card);
  const labels = 1 - card;

  const sheets = 20;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 38% 42%, #3a4250 0%, #232a35 45%, #141920 100%)'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <radialGradient id="v2lamp" cx="0.35" cy="0.4" r="0.6">
            <stop offset="0" stopColor="#fff3d6" stopOpacity={0.16} />
            <stop offset="1" stopColor="#fff3d6" stopOpacity={0} />
          </radialGradient>
        </defs>
        <rect x={0} y={1290} width={W} height={630} fill="#10141a" />
        <rect x={0} y={1286} width={W} height={6} fill="#4a5262" opacity={0.6} />
        <rect x={0} y={0} width={W} height={1300} fill="url(#v2lamp)" />
        {/* the tag and the stake, readable from frame 0 */}
        <rect x={120} y={244} width={420} height={70} rx={12} fill="#0d1117" opacity={0.9} />
        <text x={330} y={298} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={52}
          fill={AMBER} letterSpacing={2}>ILLUSTRATION</text>
        <text x={130} y={386} fontFamily={MONO} fontWeight={700} fontSize={52} fill={AMBER} letterSpacing={3}>STATE OF ALASKA</text>
        <text x={130} y={460} fontFamily={SERIF} fontWeight={800} fontSize={62} fill={PAPER}>seeks lawyers to</text>
        <text x={130} y={530} fontFamily={SERIF} fontWeight={800} fontSize={62} fill={PAPER}>defend it in court</text>
        <g transform={`translate(320 860) scale(${creep}) translate(-320 -860)`}>
          {/* twenty sheets, edges stepping down */}
          {Array.from({length: sheets}).map((_, i) => {
            const k = sheets - 1 - i;
            const fan = k < 6 ? riffle * (6 - k) * 2.6 : 0;
            const lift = k === 0 ? breath : 0;
            return (
              <Sheet key={i} x={140 + k * 1.8 - fan * 1.6} y={620 + k * 3.6 + fan * 1.2 - lift}
                rot={-3 - fan * 0.9 + (k === 0 ? breath * 0.2 : 0)} top={k === 0} />
            );
          })}
          {/* the 20, solid from frame 0, punched on "pages" */}
          <g transform={`translate(305 840) rotate(-8) scale(${stampScale})`}>
            <text x={0} y={70} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={230}
              fill={RED} stroke="#7d1f16" strokeWidth={3}>20</text>
          </g>
        </g>
        {/* the right column: what the 20 means, gone when the deadline card lands */}
        <g opacity={labels}>
          <text x={530} y={740} fontFamily={MONO} fontWeight={700} fontSize={56} fill={PAPER}>PAGE CAP</text>
          <text x={530} y={812} fontFamily={MONO} fontWeight={700} fontSize={56} fill={PAPER}>PER FIRM</text>
          <line x1={530} x2={880} y1={852} y2={852} stroke="#5d6676" strokeWidth={3} />
          <text x={530} y={926} fontFamily={MONO} fontSize={52} fill="#c3cad6">EXCLUDING</text>
          <text x={530} y={992} fontFamily={MONO} fontSize={52} fill="#c3cad6">ATTACHMENTS</text>
        </g>
        {payoff && (
          <g transform={`translate(${510 + cardX} ${575 + cardY}) rotate(${cardRot} 190 270)`} opacity={card > 0 ? 1 : 0}>
            <rect x={8} y={12} width={380} height={540} rx={14} fill="#000" opacity={0.35} />
            <rect x={0} y={0} width={380} height={540} rx={14} fill={PAPER} />
            <rect x={0} y={0} width={380} height={104} rx={14} fill={RED} />
            <rect x={0} y={70} width={380} height={34} fill={RED} />
            <text x={190} y={72} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={56}
              fill={PAPER} letterSpacing={3}>JANUARY</text>
            <text x={190} y={300} textAnchor="middle" fontFamily={SERIF} fontWeight={800} fontSize={190}
              fill={INK}>12</text>
            <text x={190} y={384} textAnchor="middle" fontFamily={MONO} fontWeight={700} fontSize={56}
              fill={INK} letterSpacing={3}>2027</text>
            <rect x={14} y={426} width={352} height={84} rx={10} fill={AMBER} opacity={timeOn} />
            <text x={190} y={488} textAnchor="middle" fontFamily={MONO} fontWeight={800} fontSize={52}
              fill={INK}>2 P.M. AKST</text>
          </g>
        )}
      </svg>
    </div>
  );
};
export default V2Stack;
