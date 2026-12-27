import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AK_GEO_PATH, akHeight} from '../../lib/akgeo';
import {Board, Card, Chip, Frame, at, ramp, lerp, camT, AMBER, PAPER, TEAL, INK} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-b: Alaska drawn from the house geography, then the example report lands on it. No place is
// pinned: the paper names none, so the card says so.
const MX = 120, MY = 420, MW = 840;
export const LIFT_X = 375, LIFT_Y = 350, LIFT_W = 330, LIFT_H = 250;
const V1Coast: React.FC<Props> = ({film, shot, frame: f}) => {
  const ak = at(film, 'l3', 'Alaska');
  const ashore = at(film, 'l3', 'ashore');
  const draw = EASE.inOut(clamp01((f - shot.from) / Math.max(1, ak - shot.from)));
  const fill = ramp(f, ak - sec(0.1), 0.35);
  const land = ramp(f, ashore - sec(0.35), 0.35, EASE.decel);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const zoom = lerp(1.0, 1.06, EASE.inOut(t));
  const s = MW / 1000;
  const shimmer = 0.5 + 0.5 * Math.sin(f / 6);
  const cx = 330, cy = 480;
  // the report lifts off the map into the next frame, where the method takes it apart
  const lift = ramp(f, shot.from + shot.dur - sec(0.5), 0.5, EASE.inOut);
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#10273a" v={9} />
      <g transform={camT(zoom, 540, 650)}>
        <g transform={`translate(${MX}, ${MY}) scale(${s})`}>
          <path d={AK_GEO_PATH} fill={TEAL} fillOpacity={0.22 * fill} stroke={TEAL} strokeOpacity={0.25 + 0.25 * shimmer * fill} strokeWidth={6 / s} strokeLinejoin="round" />
          <path d={AK_GEO_PATH} fill="none" stroke={PAPER} strokeWidth={3.2 / s} pathLength={1} strokeDasharray="1 1" strokeDashoffset={1 - draw} />
        </g>
        {lift <= 0 && (
          <g opacity={land} transform={`translate(0, ${lerp(-260, 0, land)})`}>
            <Card x={cx} y={cy} w={330} h={250} p={0} f={f} glow={land > 0.98 ? 0.8 : 0} glowColor={AMBER} />
          </g>
        )}
      </g>
      {lift > 0 && (
        <Card x={lerp(540 + (cx - 540) * zoom, LIFT_X, lift)} y={lerp(650 + (cy - 650) * zoom, LIFT_Y, lift)} w={lerp(330 * zoom, LIFT_W, lift)} h={lerp(250 * zoom, LIFT_H, lift)} p={0} f={f} glow={0.8} glowColor={AMBER} />
      )}
      <Chip x={495} y={MY + akHeight(MW) + 60} text="SITE NOT NAMED" k={ramp(f, ashore - sec(0.05), 0.25)} anchor="middle" color={AMBER} fg={INK} />
    </Frame>
  );
};
export default V1Coast;
