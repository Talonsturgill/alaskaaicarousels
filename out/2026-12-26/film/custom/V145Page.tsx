import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BODY, C, DISP, Defs, MONOF, Plotter, Room, at, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const PAPER = '#E9E6DC';
const TXT = '#22272B';

const Bars: React.FC<{x: number; y: number; w: number; n: number; gap: number; seed: number}> = ({x, y, w, n, gap, seed}) => (
  <g>
    {Array.from({length: n}).map((_, i) => {
      const ww = w * (0.72 + 0.28 * Math.abs(Math.sin(seed * 7.1 + i * 2.3)));
      return <rect key={i} x={x} y={y + i * gap} width={i === n - 1 ? ww * 0.5 : ww} height={gap * 0.32} rx={3} fill="#B9B6AC" />;
    })}
  </g>
);

// s1c: Interior's own page. A plotter carriage rides its rail and lays a gold highlight along one printed line,
// finishing on "says": the number is the agency's own, not an outside estimate. The words are not reprinted.
const V145Page: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tS = at(film, 'l1', 'says');
  const sw = EASE.inOut(clamp01((f - shot.from) / Math.max(1, tS - shot.from)));
  const x0 = 200;
  const x1 = 860;
  const cx = x0 + (x1 - x0) * sw;
  const lineY = 720;
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <Room floor="desk" f={f} />
      <g transform={`translate(540 760) rotate(${-3 + 1.0 * k}) scale(${1.0 + 0.04 * k}) translate(-540 -760)`}>
        <rect x={110} y={250} width={860} height={1180} fill={PAPER} filter="url(#v145shadow)" />
        <rect x={110} y={250} width={860} height={1180} fill="none" stroke="#CFCBBF" strokeWidth={2} />
        <text x={190} y={326} fontFamily={BODY} fontWeight={800} fontSize={50} letterSpacing={2} fill="#2E3338">DEPARTMENT OF</text>
        <text x={190} y={386} fontFamily={BODY} fontWeight={800} fontSize={50} letterSpacing={2} fill="#2E3338">THE INTERIOR</text>
        <rect x={190} y={410} width={700} height={4} fill={TXT} />
        <Bars x={190} y={450} w={700} n={5} gap={52} seed={1} />
        {/* the highlighted line */}
        <rect x={x0} y={lineY - 7} width={660} height={14} rx={3} fill="#8E8A7E" />
        <rect x={x0 - 8} y={lineY - 22} width={Math.max(0, cx - x0 + 8)} height={44} rx={4} fill={C.gold} opacity={0.62} />
        <Bars x={190} y={800} w={700} n={8} gap={52} seed={2} />
        <Plotter y={lineY - 120} x0={130} x1={950} cx={cx} drop={98} pen={C.gold} />
      </g>
    </svg>
  );
};
export default V145Page;
