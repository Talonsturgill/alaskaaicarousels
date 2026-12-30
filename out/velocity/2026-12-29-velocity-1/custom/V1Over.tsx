import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, Bulb, Wire, Tile, Label, Arm, armPts, wf, landK, fromK, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2: straight down on the table. The planner's hand sets a block at site after site from "every" to
// "tried", then every block shows its risk falling on "cut". Sites are illustrative, never a count.
const P: [number, number][] = [[130, 520], [230, 560], [330, 590], [430, 600], [530, 595], [630, 580], [730, 565],
  [830, 570], [930, 600]];
const SP: [number, number][] = [[330, 440], [630, 440], [830, 450], [430, 740], [730, 720]];
const SPI = [2, 5, 7, 3, 6];
const SITES = [1, 4, 6, 8, 10, 12, 0, 3];
const V1Over: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const ev = wf(film, 'l2', 'every');
  const tr = wf(film, 'l2', 'tried');
  const cut = wf(film, 'l2', 'cut');
  const all: [number, number][] = [...P, ...SP];
  const butF = wf(film, 'l3', 'But');
  const gone = EASE.standard(clamp01((f - butF) / sec(0.25)));
  const scope = fromK(f, wf(film, 'l2', 'blackout'), 0.3) * (1 - gone);
  const n = SITES.length;
  const t = (i: number) => ev + ((tr - ev) * i) / (n - 1);
  let hand: [number, number] = [540, 1400];
  for (let i = 0; i < n; i++) {
    const [x, y] = all[SITES[i]];
    const k = EASE.inOut(clamp01((f - (t(i) - sec(0.25))) / sec(0.25)));
    if (f >= t(i) - sec(0.25)) hand = [x + 30, y + 70 - 20 * k];
  }
  const away = EASE.standard(clamp01((f - tr - sec(0.2)) / sec(0.5)));
  const bx0 = 540 + 0.35 * (hand[0] - 540);
  hand = [hand[0] + (bx0 + 250 - hand[0]) * away, hand[1] + (1230 - hand[1]) * away];
  // the planner seen from straight above: head, shoulders and a jointed arm reaching across the table
  const bx = 540 + 0.35 * (hand[0] - 540), by = 1440;
  // lifting the hand back off the table foreshortens the arm toward the camera
  const AR = armPts(bx + 190, by - 40, hand[0], hand[1] + 30, 470 - 330 * away, 460 - 320 * away, -1);
  const AL = armPts(bx - 200, by - 30, bx - 250, by - 190, 100, 100, 1);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill="#b08a5e" />
        {[0, 1, 2, 3, 4, 5, 6, 7].map((i) => <path key={i} d={`M-20 ${200 + i * 200} Q540 ${170 + i * 200} 1100 ${210 + i * 200}`} stroke={C.tableEdge} strokeWidth={4} fill="none" opacity={0.4} />)}
        {SP.map(([x, y], k) => <Wire key={'s' + k} x1={P[SPI[k]][0]} y1={P[SPI[k]][1]} x2={x} y2={y} f={f} w={9} />)}
        {P.slice(1).map((p, i) => <Wire key={i} x1={P[i][0]} y1={P[i][1]} x2={p[0]} y2={p[1]} f={f} w={11} />)}
        {all.map(([x, y], i) => <Bulb key={i} x={x} y={y} r={20 + 4 * landK(f, cut, 0.3)} f={f} seed={i * 1.3} on={1} />)}
        {SITES.map((si, i) => {
          if (f < t(i)) return null;
          const [x, y] = all[si];
          const k = landK(f, t(i), 0.18);
          const arrow = landK(f, cut + sec(0.04 * i), 0.3);
          return (
            <g key={'t' + i}>
              <g transform={`translate(${x} ${y - 46}) scale(${1.35 - 0.35 * k})`}><Tile x={0} y={0} s={0.8} f={f} /></g>
              {arrow > 0 ? <path d={`M${x + 40} ${y - 100 + 40 * arrow} l18 0 l0 40 l16 0 l-25 32 l-25 -32 l16 0 z`} fill={C.green} opacity={arrow} /> : null}
            </g>
          );
        })}
        <g>
          <Arm sx={AL.sx} sy={AL.sy} ex={AL.ex} ey={AL.ey} hx={AL.hx} hy={AL.hy} w={88} />
          <ellipse cx={bx} cy={by + 40} rx={260} ry={110} fill="#7d4b3a" />
          <Arm sx={AR.sx} sy={AR.sy} ex={AR.ex} ey={AR.ey} hx={AR.hx} hy={AR.hy} w={88} />
          <circle cx={bx} cy={by - 10} r={122} fill={C.hair} />
          <path d={`M${bx - 70} ${by - 90} Q${bx} ${by - 30} ${bx + 80} ${by - 80}`} stroke="#2a1d16" strokeWidth={6} fill="none" opacity={0.6} />
        </g>
        <rect x={0} y={0} width={1080} height={1920} fill="#0b0f1a" opacity={0.45 * gone} />
        <Label x={150} y={1000} text="ON THE MODEL GRID" k={scope} fs={60} />
      <Tag />
      </svg>
    </div>
  );
};
export default V1Over;
