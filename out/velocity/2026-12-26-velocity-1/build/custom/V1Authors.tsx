import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Chip, Frame, at, ramp, lerp, camT, AMBER, PAPER, INK, DIM, SERIF, MONO} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// An author token: a byline badge (head and shoulders glyph, name bar). No order is implied.
export const Token: React.FC<{x: number; y: number; s: number; color: string; k?: number}> = ({x, y, s, color, k = 1}) => (
  <g transform={`translate(${x}, ${y}) scale(${s})`} opacity={k}>
    <circle r={62} fill={PAPER} />
    <circle cy={-14} r={20} fill={color} />
    <path d="M-34 36 Q0 -2 34 36 Z" fill={color} />
    <circle r={62} fill="none" stroke={color} strokeWidth={6} />
  </g>
);

export const RING = (cx: number, cy: number, r: number) =>
  Array.from({length: 7}, (_, i) => {
    const a = -Math.PI / 2 + (i * 2 * Math.PI) / 7;
    return [cx + Math.cos(a) * r, cy + Math.sin(a) * r];
  });

export const ALASKA_PAIR = [2, 5];

// s2-a: the paper's seven authors as a ring of byline badges; on "two" two of them step out amber.
const V1Authors: React.FC<Props> = ({film, shot, frame: f}) => {
  const two = at(film, 'l2', 'two');
  const step = ramp(f, two - sec(0.12), 0.25, EASE.decel);
  const seven = ramp(f, at(film, 'l2', 'seven') - sec(0.12), 0.25);
  const zoom = lerp(1.02, 1.0, EASE.inOut(clamp01((f - shot.from) / Math.max(1, shot.dur))));
  const RC = 850;
  const pts = RING(540, RC, 178);
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#152a33" v={2} />
      <g transform={camT(zoom, 540, 720)}>
        {['Multimodal and Multiscale', 'Spatiotemporal Semantic', 'Search and Recommendation', 'with AI Foundation Models'].map((t, i) => (
          <text key={i} x={540} y={380 + i * 58} fontFamily={SERIF} fontSize={50} fill={PAPER} textAnchor="middle" opacity={0.92}>{t}</text>
        ))}
        <line x1={240} y1={590} x2={840} y2={590} stroke={DIM} strokeWidth={2} opacity={0.6} />
        {pts.map(([x, y], i) => {
          const isAk = ALASKA_PAIR.includes(i);
          const bob = Math.sin(f / 18 + i * 1.3) * 6;
          const ox = isAk ? lerp(0, (x - 540) * 0.35, step) : 0;
          const oy = isAk ? lerp(0, (y - RC) * 0.35, step) : 0;
          return <Token key={i} x={x + ox} y={y + oy + bob} s={isAk ? lerp(1, 1.18, step) : 1} color={isAk ? (step > 0.05 ? AMBER : DIM) : DIM} />;
        })}
        <g opacity={seven}>
          <text x={540} y={872} fontFamily={MONO} fontSize={120} fontWeight={800} fill={PAPER} textAnchor="middle">7</text>
          <text x={540} y={930} fontFamily={MONO} fontSize={52} fontWeight={700} fill={PAPER} textAnchor="middle" letterSpacing={0}>AUTHORS</text>
        </g>
      </g>
    </Frame>
  );
};
export default V1Authors;
