import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Sheet, TextBars, at, camT, lerp, ramp, GOLD, INK, SERIF, MONO} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-b: the enrolled bill. A page turns away to the hub section; a gold pen underlines the law's own
// words "a research innovation hub" (C10 verbatim) on "hubs", then SEC. 7211 tabs out on "farm bill".
const V2Bill: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const zoom = lerp(1.0, 1.12, EASE.inOut(t));
  const turn = ramp(f, shot.from, 0.35, EASE.accel);
  const hubs = at(film, 'l1', 'hubs');
  const pen = ramp(f, hubs - sec(0.35), 0.4, EASE.inOut);
  const tab = ramp(f, at(film, 'l1', 'farm', 2) - sec(0.12), 0.3, EASE.decel);
  const px = 110, py = 300, pw = 860, ph = 800;
  const lx0 = 170, lx1 = 905, ly = 742;
  const nibX = lerp(lx0, lx1, pen);
  return (
    <Frame>
      <Desk f={f} tint="#1f2c33" seed={1} />
      <g transform={camT(zoom, 540, ly)}>
        <Sheet x={px + 14} y={py + 12} w={pw} h={ph} rot={2.2} />
        <Sheet x={px} y={py} w={pw} h={ph} rot={-1.4}>
          <text x={px + 60} y={py + 80} fontFamily={SERIF} fontSize={27} fill={INK} letterSpacing={1}>FARM, FOOD, AND NATIONAL SECURITY ACT OF 2026</text>
          <line x1={px + 60} y1={py + 104} x2={px + pw - 60} y2={py + 104} stroke={INK} strokeWidth={2} opacity={0.5} />
          <TextBars x={px + 60} y={py + 150} w={pw - 120} n={7} gap={36} seed={3} />
          <text x={px + 60} y={ly - 64} fontFamily={SERIF} fontSize={50} fill={INK}>eligible to host or co-host</text>
          <text x={px + 60} y={ly} fontFamily={SERIF} fontSize={50} fontWeight={700} fill={INK}>a research innovation hub</text>
          <TextBars x={px + 60} y={ly + 50} w={pw - 120} n={6} gap={36} seed={5} />
        </Sheet>
        {/* the gold underline and the pen nib that draws it */}
        <g transform={`rotate(-1.4, ${px + pw / 2}, ${py + ph / 2})`}>
          <line x1={lx0} y1={ly + 16} x2={nibX} y2={ly + 16} stroke={GOLD} strokeWidth={9} strokeLinecap="round" />
          {pen > 0 && pen < 1 && (
            <g transform={`translate(${nibX}, ${ly + 14}) rotate(-35)`}>
              <rect x={-9} y={-120} width={18} height={100} rx={6} fill="#2b3a44" />
              <path d="M-9 -20 L9 -20 L0 6 Z" fill={GOLD} />
            </g>
          )}
        </g>
        {/* a page turning away at the cut, off to the left */}
        {turn < 1 && (
          <g transform={`translate(${-900 * turn}, ${-60 * turn}) rotate(${-18 * turn}, ${px}, ${py + ph})`} opacity={1 - turn * 0.4}>
            <Sheet x={px} y={py} w={pw} h={ph} rot={-1.4}>
              <TextBars x={px + 60} y={py + 120} w={pw - 120} n={17} gap={36} seed={9} />
            </Sheet>
          </g>
        )}
      </g>
      <g transform={`translate(${(1 - tab) * 260}, 0)`} opacity={tab}>
        <rect x={770} y={400} width={300} height={78} rx={12} fill={GOLD} />
        <text x={920} y={454} fontFamily={MONO} fontSize={42} fontWeight={800} fill={INK} textAnchor="middle" letterSpacing={2}>SEC. 7211</text>
      </g>
    </Frame>
  );
};
export default V2Bill;
