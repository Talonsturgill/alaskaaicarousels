import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Frame, at, lerp, ramp, GOLD, INK, PAPER, SERIF, MONO} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2-a: extreme close on the law's eligibility sentence (C10 verbatim), the list cut with an ellipsis,
// and a gold highlighter sweeping "1862 Institutions" on "1862".
const V2Text: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const dx = lerp(30, -50, EASE.inOut(t));
  const hit = at(film, 'l2', '1862');
  const hl = ramp(f, hit - sec(0.3), 0.42, EASE.inOut);
  const x0 = 80;
  const rows = [
    {y: 470, s: 'Institutions eligible to host', o: 0.55},
    {y: 570, s: 'or co-host a research', o: 0.55},
    {y: 670, s: 'innovation hub established', o: 0.55},
    {y: 770, s: 'under this section include', o: 0.75},
    {y: 870, s: '...', o: 0.5},
  ];
  const hy = 990;
  const hw = 720;
  return (
    <Frame>
      <rect x={0} y={0} width={1080} height={1920} fill={PAPER} />
      {/* paper fibre: faint moving light across the sheet so the close never freezes */}
      <defs>
        <linearGradient id="v2sheen" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stopColor="#ffffff" stopOpacity="0" />
          <stop offset="0.5" stopColor="#ffffff" stopOpacity="0.35" />
          <stop offset="1" stopColor="#ffffff" stopOpacity="0" />
        </linearGradient>
      </defs>
      <rect x={lerp(-700, 1100, t)} y={0} width={600} height={1920} fill="url(#v2sheen)" />
      <g transform={`translate(${dx}, 0) rotate(-2, 540, 760)`}>
        <text x={x0} y={340} fontFamily={MONO} fontSize={34} fill={INK} opacity={0.5} letterSpacing={3}>SEC. 7211</text>
        {rows.map((r, i) => (
          <text key={i} x={x0} y={r.y} fontFamily={SERIF} fontSize={72} fill={INK} opacity={r.o}>{r.s}</text>
        ))}
        <rect x={x0 - 14} y={hy - 70} width={hw * hl} height={92} rx={8} fill={GOLD} opacity={0.75} />
        <text x={x0} y={hy} fontFamily={SERIF} fontSize={80} fontWeight={700} fill={INK}>1862 Institutions</text>
        <text x={x0} y={hy + 110} fontFamily={SERIF} fontSize={72} fill={INK} opacity={0.35}>...</text>
      </g>
    </Frame>
  );
};
export default V2Text;
