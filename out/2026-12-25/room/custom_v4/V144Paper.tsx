import React from 'react';
import {W, H, FPS, clamp01, lerp, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {GOLD, HALO, MONOF, SERIFF, RT, fr, ez, dec, Captions, Tag} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const INK = '#13201B', PAPER = '#EEF1EE', SUB = '#3B4A44';
// Real title, Crossref record (C01), whole.
const TITLE = ['A Seismic Deployment in', 'Central Alaska to', 'Investigate Permafrost', 'Habitat Dynamics Using', 'Geometric Phase Sensing'];
const UAF = [1, 3]; // Whitney and Huettmann, 2nd and 4th in the Crossref author order (C06); no likeness

// a plain author figure: head, shoulders, no face detail beyond two dots
const Person: React.FC<{x: number; y: number; s: number; color: string; eyes: string}> = ({x, y, s, color, eyes}) => (
  <g transform={`translate(${x} ${y}) scale(${s})`}>
    <path d="M-62,150 C-62,62 -40,44 0,44 C40,44 62,62 62,150 Z" fill={color} />
    <circle cx={0} cy={0} r={36} fill={color} />
    <circle cx={-12} cy={-4} r={5} fill={eyes} />
    <circle cx={12} cy={-4} r={5} fill={eyes} />
  </g>
);

const V144Paper: React.FC<Props> = ({shot, frame}) => {
  const enter = dec(frame, shot.from / FPS, 0.4);
  const under = ez(frame, RT['l2:paper'] - 0.1, 0.55);
  const two = settle(clamp01((frame - fr(RT['l2:two']) + fr(0.15)) / fr(0.35)));
  const uaf = settle(clamp01((frame - fr(RT['l2:scientists']) + 2) / fr(0.3)));
  return (
    <>
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
      <rect width={W} height={H} fill="#0F1A16" />
      {/* a desk-light pool behind the page */}
      <ellipse cx={540} cy={740} rx={620} ry={540} fill="#1C2C25" />
      <g transform={`translate(0 ${lerp(50, 0, enter)}) rotate(${lerp(-2.5, -1, enter)} 540 740)`}>
        <rect x={118} y={366} width={860} height={770} rx={6} fill="#000" opacity={0.35} />
        <rect x={110} y={356} width={860} height={770} rx={6} fill={PAPER} />
        <rect x={110} y={356} width={860} height={12} fill={GOLD} />
        <text x={150} y={424} fill={SUB} fontFamily={MONOF} fontSize={48}>JOURNAL OF VIBRATION</text>
        <text x={150} y={476} fill={SUB} fontFamily={MONOF} fontSize={48}>AND ACOUSTICS</text>
        <line x1={150} y1={498} x2={890} y2={498} stroke="#AEB8B4" strokeWidth={3} />
        {TITLE.map((l, i) => (
          <g key={i}>
            <rect x={146} y={552 + i * 55 + 8} width={lerp(0, l.length * 26.5, clamp01(under * 5 - i))} height={8} fill={GOLD} />
            <text x={150} y={552 + i * 55} fill={INK} fontFamily={SERIFF} fontSize={50} fontWeight={700}>{l}</text>
          </g>
        ))}
        <text x={150} y={840} fill={SUB} fontFamily={MONOF} fontSize={48}>Online December 20th</text>
        <line x1={150} y1={862} x2={890} y2={862} stroke="#AEB8B4" strokeWidth={3} />
        {Array.from({length: 11}, (_, i) => {
          const lit = UAF.includes(i);
          const up = lit ? two : 0;
          return <Person key={i} x={180 + i * 70} y={902 - 16 * up} s={0.42 + 0.06 * up} color={lit && up > 0.05 ? GOLD : '#6F7E78'} eyes={INK} />;
        })}
        <text x={150} y={1036} fill={INK} fontFamily={MONOF} fontSize={48} fontWeight={700}>11 AUTHORS</text>
        <g opacity={Math.min(1, uaf)}>
          <rect x={560} y={992} width={300} height={60} rx={8} fill={GOLD} />
          <text x={710} y={1036} textAnchor="middle" fill={INK} fontFamily={MONOF} fontSize={48} fontWeight={700}>2 AT UAF</text>
          <text x={150} y={1100} fill={INK} fontFamily={SERIFF} fontSize={48} fontStyle="italic" fontWeight={600}>(University of Alaska Fairbanks)</text>
        </g>
      </g>
      <rect width={W} height={H} fill={HALO} opacity={0} />
    </svg>
    <Tag />
    <Captions frame={frame} />
    </>
  );
};
export default V144Paper;
