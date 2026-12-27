import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH} from '../../lib/akgeo';
import {C, Defs, Honesty, Room, at, useV145Fonts} from './V145Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5a: the Arctic coast as code (AK_GEO_PATH, akProject geometry), zero labels.
// The coast traces west to east into "Arctic"; the offshore shelf band fills on "OCS".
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
      <Room />
      <g transform={`translate(540 640) scale(${1 + 0.06 * EASE.inOut(k)}) translate(-540 -640)`}>
        <g clipPath="url(#v145crop)">
          <rect x={x0} y={250} width={x1 - x0} height={760} fill="#0D1C26" />
          {ripples}
          <g clipPath="url(#v145band)">
            <path d={AK_GEO_PATH} transform={`translate(${TX} ${TY}) scale(${S})`} fill="none" stroke="url(#v145hatch)" strokeWidth={110 / S} strokeLinejoin="round" />
          </g>
          <path d={AK_GEO_PATH} transform={`translate(${TX} ${TY}) scale(${S})`} fill={C.steel} stroke="none" />
          <g clipPath="url(#v145trace)">
            <path d={AK_GEO_PATH} transform={`translate(${TX} ${TY}) scale(${S})`} fill="none" stroke={C.snow} strokeWidth={4 / S} strokeLinejoin="round" />
          </g>
        </g>
        <rect x={x0} y={250} width={x1 - x0} height={760} rx={16} fill="none" stroke="#56636E" strokeWidth={3} />
      </g>
      <Honesty y={1062} />
    </svg>
  );
};
export default V145Coast;
