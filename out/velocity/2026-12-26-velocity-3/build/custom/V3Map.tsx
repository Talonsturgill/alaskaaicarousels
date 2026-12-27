import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {AlaskaOutline, akProject} from '../../lib/akgeo';
import {Desk, Frame, at, ramp, lerp, camT, GOLD, PAPER, NAVY, DIM, MONO} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Map of width 740 at (140, 530), so every label box stays inside x 120 to 900 even at the 1.03 push and the
// MATANUSKA VALLEY box sits above the outline's north coast (y 530).
// Points from assets/geo/ak-gazetteer.json (USGS GNIS) through akProject.
const MX = 140, MY = 530, MW = 740;
const PLACES = [
  {name: 'GLOBAL', town: 'ANCHORAGE', lon: -149.9002778, lat: 61.2180556, lx: 300, ly: 980, d: 0},
  {name: 'MATANUSKA VALLEY', town: 'PALMER', lon: -149.1127778, lat: 61.5997222, lx: 560, ly: 372, d: 0.18},
  {name: 'TONGASS', town: 'KETCHIKAN', lon: -131.6461111, lat: 55.3422222, lx: 735, ly: 980, d: 0.36},
];

// s5-a: Alaska traced from the house geography; three pins drop on "Alaska", one after another.
const V3Map: React.FC<Props> = ({film, shot, frame: f}) => {
  const hit = at(film, 'l5', 'Alaska');
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  const land = ramp(f, shot.from - sec(0.1), 0.35);
  return (
    <Frame>
      <Desk f={f} tint="#0e3c60" />
      <g transform={camT(lerp(1.0, 1.03, EASE.inOut(t)), 510, 720)}>
        <AlaskaOutline x={MX} y={MY} w={MW} fill="#2c3d6b" stroke={PAPER} strokeWidth={3} shadow={8} shadowColor="#050914" opacity={0.4 + 0.6 * land} />
        {PLACES.map((p, i) => {
          const [px, py] = akProject(p.lon, p.lat, {x: MX, y: MY, w: MW});
          const k = EASE.decel(clamp01((f - (hit + sec(p.d) - sec(0.25))) / sec(0.25)));
          const lk = ramp(f, hit + sec(p.d) + sec(0.1), 0.25);
          if (k <= 0) return null;
          const top = p.ly < py;
          const bw = Math.max(p.name.length, p.town.length) * 48 * 0.61 + 36;
          const bh = 124;
          const bx = Math.min(Math.max(p.lx - bw / 2, 136), 884 - bw);
          const by = top ? p.ly : p.ly - 20;
          return (
            <g key={i}>
              <line x1={px} y1={py} x2={lerp(px, p.lx, lk)} y2={lerp(py, top ? by + bh : by, lk)} stroke={GOLD} strokeWidth={4} opacity={lk} />
              <circle cx={px} cy={py} r={lerp(40, 12, k)} fill={GOLD} opacity={k} />
              <circle cx={px} cy={py} r={12 + 16 * (0.5 + 0.5 * Math.sin(f / 5 + i))} fill="none" stroke={GOLD} strokeWidth={3} opacity={0.5 * k} />
              <g opacity={lk}>
                <rect x={bx} y={by} width={bw} height={bh} rx={10} fill={NAVY} stroke={GOLD} strokeWidth={3} />
                <text x={bx + bw / 2} y={by + 52} fontFamily={MONO} fontSize={48} fontWeight={700} fill={PAPER} textAnchor="middle">{p.name}</text>
                <text x={bx + bw / 2} y={by + 106} fontFamily={MONO} fontSize={48} fontWeight={700} fill={DIM} textAnchor="middle">{p.town}</text>
              </g>
            </g>
          );
        })}
      </g>
    </Frame>
  );
};
export default V3Map;
