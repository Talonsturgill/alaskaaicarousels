import React from 'react';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AlaskaMap, Desk, Frame, HubRing, camT, fbk, GOLD, PAPER, INK, TEAL} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Wordless Pinterest art: the payoff map, Fairbanks point, the unlit hub ring, a blank gold marker.
const V2Pin: React.FC<Props> = ({frame: f}) => {
  const [fx, fy] = fbk();
  const rx = fx + 188, ry = fy + 30, rr = 66;
  const mx = rx - rr - 40, my = ry + 6;
  return (
    <Frame>
      <Desk f={f} />
      <g transform={camT(1.22, (fx + rx) / 2, fy)}>
        <AlaskaMap f={f} draw={1} />
        <circle cx={fx} cy={fy} r={40} fill="none" stroke={TEAL} strokeWidth={3} opacity={0.4} />
        <circle cx={fx} cy={fy} r={11} fill={PAPER} stroke={INK} strokeWidth={3} />
        <HubRing cx={rx} cy={ry} r={rr} trace={1} f={f} />
        <g transform={`translate(${mx}, ${my}) scale(0.8)`}>
          <ellipse cx={0} cy={4} rx={30} ry={9} fill="#000" opacity={0.35} />
          <path d="M0 0 L-22 -40 L22 -40 Z" fill={GOLD} />
          <rect x={-78} y={-128} width={156} height={92} rx={16} fill={GOLD} />
        </g>
      </g>
    </Frame>
  );
};
export default V2Pin;
