import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AlaskaMap, Desk, Frame, HubRing, fbk, GOLD, PAPER, INK, TEAL, DIM} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Wordless Pinterest art: the payoff map, a gold map pin whose tip sits exactly on Fairbanks (gazetteer,
// akProject), and the unlit hub ring in a framed inset off the map, so it marks no ground.
const V2Pin: React.FC<Props> = ({frame: f}) => {
  const [fx, fy] = fbk();
  return (
    <Frame>
      <Desk f={f} />
      <AlaskaMap f={f} draw={1} />
      <circle cx={fx} cy={fy} r={40} fill="none" stroke={TEAL} strokeWidth={3} opacity={0.4} />
      <circle cx={fx} cy={fy} r={11} fill={PAPER} stroke={INK} strokeWidth={3} />
      <g transform={`translate(${fx}, ${fy})`}>
        <ellipse cx={0} cy={3} rx={22} ry={7} fill="#000" opacity={0.4} />
        <path d="M0 0 C-14 -30 -40 -52 -40 -86 A40 40 0 1 1 40 -86 C40 -52 14 -30 0 0 Z" fill={GOLD} />
        <circle cx={0} cy={-86} r={15} fill={INK} />
      </g>
      <rect x={780} y={290} width={200} height={160} rx={14} fill="#08121a" fillOpacity={0.9} stroke={DIM} strokeWidth={3} strokeDasharray="10 8" />
      <HubRing cx={880} cy={370} r={52} trace={1} f={f} />
    </Frame>
  );
};
export default V2Pin;
