import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Frame, Tag, at, lerp, ramp, GOLD, INK, PAPER, SERIF, MONO} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-a: extreme close on the law's eligibility sentence (C10 verbatim), the list cut with an ellipsis,
// and a gold highlighter sweeping "1862 Institutions" on "1862". Type 58 px and up, inside x 120 to 900.
const V2Text: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const dx = lerp(16, -16, EASE.inOut(t));
  const hit = at(film, 'l2', '1862');
  const hl = ramp(f, hit - sec(0.3), 0.42, EASE.inOut);
  const x0 = 168;
  const rows = [
    {y: 540, s: 'Institutions eligible'},
    {y: 620, s: 'to host or co-host a'},
    {y: 700, s: 'research innovation hub'},
    {y: 780, s: 'established under this'},
    {y: 860, s: 'section include'},
    {y: 930, s: '...'},
  ];
  const hy = 1040;
  const hw = 680;
  return (
    <Frame edge={false}>
      <rect x={0} y={0} width={1080} height={1920} fill={PAPER} />
      <defs>
        <linearGradient id="v2sheen" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0" />
          <stop offset="0.5" stopColor="#ffffff" stopOpacity="0.35" />
          <stop offset="1" stopColor="#ffffff" stopOpacity="0" />
        </linearGradient>
      </defs>
      <rect x={lerp(-700, 1100, t)} y={0} width={600} height={1920} fill="url(#v2sheen)" />
      <g transform={`translate(${dx}, 0) rotate(-1.5, 540, 780)`}>
        <text x={x0} y={440} fontFamily={MONO} fontSize={52} fontWeight={700} fill={INK} opacity={0.8} letterSpacing={3}>SEC. 7211</text>
        {rows.map((r, i) => (
          <text key={i} x={x0} y={r.y} fontFamily={SERIF} fontSize={60} fill={INK} opacity={0.78}>{r.s}</text>
        ))}
        <rect x={x0 - 14} y={hy - 66} width={hw * hl} height={88} rx={8} fill={GOLD} opacity={0.75} />
        <text x={x0} y={hy} fontFamily={SERIF} fontSize={74} fontWeight={700} fill={INK}>1862 Institutions</text>
        <text x={x0} y={hy + 90} fontFamily={SERIF} fontSize={60} fill={INK} opacity={0.6}>...</text>
      </g>
      <Tag />
    </Frame>
  );
};
export default V2Text;
