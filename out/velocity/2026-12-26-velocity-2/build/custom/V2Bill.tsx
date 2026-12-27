import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Sheet, Tag, TextBars, at, camT, lerp, ramp, GOLD, INK, SERIF, MONO} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1-b: the enrolled bill, drawn (tagged ILLUSTRATION). A page turns away to the hub section; a gold pen
// underlines the law's own words "innovation hub" (C10 verbatim) on "hubs", then the section number
// SEC. 7211 lights gold on "farm bill". Every word 56 px or more after the push, inside x 120 to 900.
const V2Bill: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const ly = 820;
  const zoom = lerp(1.0, 1.1, EASE.inOut(t));
  const turn = ramp(f, shot.from, 0.35, EASE.accel);
  const hubs = at(film, 'l1', 'hubs');
  const pen = ramp(f, hubs - sec(0.35), 0.4, EASE.inOut);
  const tab = ramp(f, at(film, 'l1', 'farm', 2) - sec(0.12), 0.3, EASE.decel);
  const px = 120, py = 430, pw = 840, ph = 680;
  const tx = 190;
  const lx0 = tx, lx1 = tx + 430;
  const nibX = lerp(lx0, lx1, pen);
  return (
    <Frame>
      <Desk f={f} tint="#1f2c33" seed={1} />
      <g transform={camT(zoom, 540, ly)}>
        <Sheet x={px + 14} y={py + 12} w={pw} h={ph} rot={1.6} />
        <Sheet x={px} y={py} w={pw} h={ph} rot={-1}>
          <rect x={tx - 14} y={py + 38} width={330} height={78} rx={10} fill={GOLD} opacity={0.15 + 0.85 * tab} />
          <text x={tx} y={py + 98} fontFamily={MONO} fontSize={52} fontWeight={800} fill={INK} letterSpacing={2}>SEC. 7211</text>
          <TextBars x={tx} y={py + 150} w={pw - 150} n={2} gap={36} seed={3} />
          <text x={tx} y={ly - 140} fontFamily={SERIF} fontSize={54} fill={INK}>eligible to host</text>
          <text x={tx} y={ly - 70} fontFamily={SERIF} fontSize={54} fill={INK}>or co-host a research</text>
          <text x={tx} y={ly} fontFamily={SERIF} fontSize={54} fontWeight={700} fill={INK}>innovation hub</text>
          <TextBars x={tx} y={ly + 60} w={pw - 150} n={5} gap={36} seed={5} />
        </Sheet>
        <g transform={`rotate(-1, ${px + pw / 2}, ${py + ph / 2})`}>
          <line x1={lx0} y1={ly + 18} x2={nibX} y2={ly + 18} stroke={GOLD} strokeWidth={9} strokeLinecap="round" />
          {pen > 0 && pen < 1 && (
            <g transform={`translate(${nibX}, ${ly + 16}) rotate(-35)`}>
              <rect x={-9} y={-120} width={18} height={100} rx={6} fill="#2b3a44" />
              <path d="M-9 -20 L9 -20 L0 6 Z" fill={GOLD} />
            </g>
          )}
        </g>
        {turn < 1 && (
          <g transform={`translate(${-900 * turn}, ${-60 * turn}) rotate(${-18 * turn}, ${px}, ${py + ph})`} opacity={1 - turn * 0.4}>
            <Sheet x={px} y={py} w={pw} h={ph} rot={-1}>
              <TextBars x={tx} y={py + 90} w={pw - 150} n={15} gap={36} seed={9} />
            </Sheet>
          </g>
        )}
      </g>
      <Tag />
    </Frame>
  );
};
export default V2Bill;
