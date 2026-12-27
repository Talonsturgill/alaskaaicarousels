import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH} from '../../lib/akgeo';
import {C, Defs, Honesty, Room, at, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5a: the Arctic coast as code (AK_GEO_PATH, akProject geometry), zero labels.
// A plotter gantry traces the coast west to east into "Arctic"; a soft offshore tint with no edge rises on "OCS".
const MAP_W = 2600; // map drawn at width 2600, origin (TX, TY)
const TX = -955;
const TY = 480;
const S = MAP_W / 1000;

const V145Coast: React.FC<Props> = ({film, shot, frame}) => {
  useV145Fonts();
  const f = frame;
  const k = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const tA = at(film, 'l5', 'Arctic');
  const tO = at(film, 'l5', 'OCS');
  const trace = EASE.inOut(clamp01((f - shot.from) / Math.max(1, tA - shot.from)));
  const band = EASE.inOut(clamp01((f - (tO - sec(0.45))) / sec(0.45)));
  const x0 = 150;
  const x1 = 910;
  const ripples: React.ReactNode[] = [];
  for (let i = 0; i < 9; i++) {
    const y = 300 + i * 34;
    const off = ((f * (1.2 + i * 0.1)) % 200) - 100;
    ripples.push(<path key={i} d={`M${x0 + off} ${y} q60 -8 120 0 t120 0 t120 0 t120 0 t120 0 t120 0 t120 0`} stroke="#2C4352" strokeWidth={3} fill="none" opacity={0.6} />);
  }
  return (
    <svg width={1080} height={1920} viewBox="0 0 1080 1920" style={{position: 'absolute', left: 0, top: 0}}>
      <Defs />
      <clipPath id="v145crop"><rect x={x0} y={250} width={x1 - x0} height={760} rx={16} /></clipPath>
      <clipPath id="v145trace"><rect x={x0} y={250} width={(x1 - x0) * trace} height={760} /></clipPath>
      <clipPath id="v145band"><rect x={x0} y={250} width={(x1 - x0) * band} height={760} /></clipPath>
      <defs>
        <linearGradient id="v145offshore" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#5A93B0" stopOpacity={0.55} />
          <stop offset="1" stopColor="#5A93B0" stopOpacity={0} />
        </linearGradient>
      </defs>
      <Room floor="desk" f={f} />
      <g transform={`translate(540 640) scale(${1 + 0.06 * EASE.inOut(k)}) translate(-540 -640)`}>
        <g clipPath="url(#v145crop)">
          <rect x={x0} y={250} width={x1 - x0} height={760} fill="#0D1C26" />
          {ripples}
          <rect x={x0} y={250} width={x1 - x0} height={420} fill="url(#v145offshore)" opacity={band} />
          <path d={AK_GEO_PATH} transform={`translate(${TX} ${TY}) scale(${S})`} fill={C.steel} stroke="none" />
          <g clipPath="url(#v145trace)">
            <path d={AK_GEO_PATH} transform={`translate(${TX} ${TY}) scale(${S})`} fill="none" stroke={C.snow} strokeWidth={4 / S} strokeLinejoin="round" />
          </g>
        </g>
        <rect x={x0} y={250} width={x1 - x0} height={760} rx={16} fill="none" stroke="#56636E" strokeWidth={3} />
        {/* the plotter gantry that draws the coast, riding the trace front */}
        <g opacity={trace < 1 ? 1 : 1 - clamp01((f - tA) / sec(0.4))}>
          <rect x={x0 + (x1 - x0) * trace - 14} y={230} width={28} height={800} rx={8} fill="url(#v145bezel)" filter="url(#v145shadow)" />
          <rect x={x0 + (x1 - x0) * trace - 40} y={520} width={80} height={90} rx={10} fill="#5E6B75" stroke="#8C99A3" strokeWidth={3} />
          <circle cx={x0 + (x1 - x0) * trace} cy={565} r={9} fill={C.snow} />
        </g>
      </g>
      <Honesty y={1062} />
    </svg>
  );
};
export default V145Coast;
