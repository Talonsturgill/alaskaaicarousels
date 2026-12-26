import React from 'react';
import {W, H, clamp01, lerp, sec, settle} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AlaskaOutline, akProject} from '../../lib/akgeo';
import {BG, GOLD, PALE, DIM, MONOF, at, fadeIn, noisePath} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
// Fairbanks from assets/geo/ak-gazetteer.json (GNIS 1401958)
const FAI = {lon: -147.7163889, lat: 64.8377778};
const MX = 90, MY = 500, MW = 900;

const V144Map: React.FC<Props> = ({film, shot, frame}) => {
  const [px, py] = akProject(FAI.lon, FAI.lat, {x: MX, y: MY, w: MW});
  const hit = at(film, 'l1', 'Fairbanks-area');
  const d = clamp01((frame - hit + sec(0.15)) / sec(0.3));
  const drop = settle(d);
  const pinY = lerp(py - 300, py, Math.min(1, drop));
  const perma = shot.shot_id === 's1a' ? fadeIn(frame, at(film, 'l1', 'permafrost')) : 0;
  const date = shot.shot_id === 's5b' ? fadeIn(frame, at(film, 'l5', 'September'), 0.2) : 0;
  const dateS = shot.shot_id === 's5b' ? settle(clamp01((frame - at(film, 'l5', 'September') + 2) / sec(0.35))) : 0;
  const rings = [0, 1, 2].map((i) => ((frame / sec(1.8)) + i / 3) % 1);
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <text x={90} y={420} fill={PALE} fontFamily={MONOF} fontSize={48} opacity={0.85}>INTERIOR ALASKA</text>
      <AlaskaOutline x={MX} y={MY} w={MW} fill="#24352E" stroke={PALE} strokeWidth={3} shadow={0} />
      {d > 0 && rings.map((u, i) => (
        <circle key={i} cx={px} cy={py} r={lerp(14, 150, u)} fill="none" stroke={GOLD} strokeWidth={4} opacity={(1 - u) * 0.8 * Math.min(1, d * 2)} />
      ))}
      <g transform={`translate(${px} ${pinY})`} opacity={Math.min(1, d * 3)}>
        <path d="M0,0 C-26,-40 -30,-56 -30,-70 A30,30 0 1 1 30,-70 C30,-56 26,-40 0,0 Z" fill={GOLD} />
        <circle cx={0} cy={-70} r={11} fill={BG} />
      </g>
      <text x={Math.min(px, 1000 - 220)} y={py - 130} textAnchor="middle" fill={GOLD} fontFamily={MONOF} fontSize={50} opacity={Math.min(1, d * 3)}>NEAR FAIRBANKS</text>
      <g opacity={perma}>
        <rect x={90} y={1030} width={420} height={80} rx={10} fill={GOLD} />
        <text x={300} y={1086} textAnchor="middle" fill={BG} fontFamily={MONOF} fontSize={52} fontWeight={700}>PERMAFROST</text>
      </g>
      <g opacity={date} transform={`translate(540 1060) scale(${lerp(0.8, 1, Math.min(1, dateS))}) translate(-540 -1060)`}>
        <rect x={190} y={1010} width={700} height={100} rx={12} fill={GOLD} />
        <text x={540} y={1080} textAnchor="middle" fill={BG} fontFamily={MONOF} fontSize={64} fontWeight={700}>SEPTEMBER 2027</text>
      </g>
      <path d={noisePath(90, 990, 360 - 0, 0, frame)} stroke={DIM} strokeWidth={0} fill="none" />
    </svg>
  );
};
export default V144Map;
