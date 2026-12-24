import React from 'react';
import {EASE, H, W, clamp01, lerp, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {SERIF, MONO} from '../props/props';
import {CounterLight, IllTag} from './V3Pod';

// 2026-12-23-velocity-3. The CLEAR+ member card on a dark counter. s1a: the $219 tag snaps on
// "nineteen" and PER YEAR prints on "year". s5b (payoff): the $219 tag is struck on "less" and the
// $125 tag lands on "five" and holds; the card sits where frame 0 left it, so the film loops.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const at = (film: FilmData, line: string, word: string) => resolveAt({line, word}, film.timing);
const PAPER = '#f4efe3';
const INK = '#1d2733';
const RED = '#c0392b';
const GREEN = '#1f8a5b';

const Tag: React.FC<{x: number; y: number; rot: number; s: number; price: string; per: number; color: string}> =
  ({x, y, rot, s, price, per, color}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
    <path d="M -150 -100 L 120 -100 L 180 0 L 120 100 L -150 100 Z" fill={PAPER} stroke="#bfb6a2" strokeWidth={3} />
    <circle cx={140} cy={0} r={13} fill="#2a323d" stroke="#d9d2c0" strokeWidth={5} />
    <text x={-30} y={22} textAnchor="middle" fontFamily={SERIF} fontWeight={700} fontSize={104} fill={color}>{price}</text>
    <text x={-30} y={78} textAnchor="middle" fontFamily={MONO} fontSize={48} fill={INK} opacity={per}>PER YEAR</text>
  </g>
);

const V3Card: React.FC<Props> = ({film, shot, frame}) => {
  const payoff = shot.shot_id === 's5b';
  const t19 = at(film, 'l1', 'nineteen');
  const tYear = at(film, 'l1', 'year');
  const spin = payoff ? 1 : EASE.decel(clamp01(frame / sec(0.7)));
  const cardRot = lerp(-12, -4, spin);
  const cardX = lerp(470, 540, spin);
  const cardY = lerp(610, 640, spin);
  const snap = payoff ? 1 : EASE.decel(clamp01((frame - t19) / sec(0.2)));
  const tagS = payoff ? 1 : lerp(1.5, 1, snap);
  const per = payoff ? 1 : EASE.standard(clamp01((frame - tYear) / sec(0.25)));
  let strike = 0;
  let drop = 0;
  if (payoff) {
    const tLess = at(film, 'l5', 'less');
    const tFive = at(film, 'l5', 'five');
    strike = EASE.standard(clamp01((frame - tLess) / sec(0.3)));
    drop = EASE.decel(clamp01((frame - (tFive - sec(0.12))) / sec(0.3)));
  }
  const creep = payoff ? 1.02 : lerp(1.0, 1.03, EASE.inOut(clamp01(frame / sec(2.3))));
  const breath = Math.sin(frame / 13) * 1.2;
  const glint = ((frame % 150) / 150) * 1400 - 300;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden',
      background: 'radial-gradient(ellipse at 45% 38%, #364152 0%, #20272f 48%, #11151a 100%)'}}>
      <CounterLight frame={frame} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="v3card" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stopColor="#2d6fd6" />
            <stop offset="1" stopColor="#173e86" />
          </linearGradient>
          <clipPath id="v3clip"><rect x={-320} y={-200} width={640} height={400} rx={28} /></clipPath>
        </defs>
        <g transform={`translate(540 700) scale(${creep}) translate(-540 -700)`}>
          <ellipse cx={540} cy={1010} rx={420} ry={40} fill="#000" opacity={0.35} />
          <g transform={`translate(${cardX} ${cardY + breath}) rotate(${cardRot})`}>
            <rect x={-320} y={-200} width={640} height={400} rx={28} fill="url(#v3card)" />
            <g clipPath="url(#v3clip)">
              <rect x={glint - 640} y={-260} width={90} height={520} fill="#fff" opacity={0.08} transform="skewX(-20)" />
            </g>
            <text x={-260} y={-110} fontFamily={SERIF} fontWeight={700} fontSize={84} fill="#fff">CLEAR+</text>
            <text x={-260} y={-50} fontFamily={MONO} fontSize={48} fill="#cfe0ff">MEMBER</text>
            <rect x={-260} y={40} width={110} height={84} rx={12} fill="#d9b45a" />
            <rect x={-120} y={70} width={300} height={16} rx={8} fill="#9fbaf0" opacity={0.7} />
            <rect x={-120} y={104} width={200} height={16} rx={8} fill="#9fbaf0" opacity={0.5} />
          </g>
          {snap > 0 && (
            <g opacity={snap}>
              <Tag x={712} y={530} rot={8} s={tagS} price="$219" per={per} color={INK} />
              {strike > 0 && (
                <line x1={592} y1={500} x2={592 + 230 * strike} y2={560 + 20 * strike} stroke={RED} strokeWidth={14} strokeLinecap="round" />
              )}
            </g>
          )}
          {drop > 0 && (
            <g opacity={clamp01(drop * 2)}>
              <Tag x={400} y={lerp(620, 900, drop)} rot={lerp(-14, -5, drop)} s={1.08} price="$125" per={1} color={GREEN} />
            </g>
          )}
        </g>
      </svg>
      <IllTag />
    </div>
  );
};
export default V3Card;
