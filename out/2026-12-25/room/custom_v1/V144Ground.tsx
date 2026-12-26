import React from 'react';
import {W, H, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {BG, GOLD, PALE, DIM, MONOF, at, prog, fadeIn, noisePath} from './V144Lib';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};
const mix = (a: number[], b: number[], t: number) => `rgb(${a.map((v, i) => Math.round(lerp(v, b[i], t))).join(',')})`;
const ICE = [143, 169, 179], MUD = [110, 88, 58], DEEP = [70, 92, 100];

const V144Ground: React.FC<Props> = ({film, shot, frame}) => {
  const close = shot.shot_id === 's4a';
  const ch = prog(frame, at(film, 'l4', 'changes'), 0.7, 0.05);
  const gr = fadeIn(frame, at(film, 'l4', 'ground'));
  const it = fadeIn(frame, at(film, 'l4', 'itself'));
  const dom = close ? 0 : prog(frame, at(film, 'l4', 'dominate'), 0.6, 0.05);
  const sig = close ? 0 : prog(frame, at(film, 'l4', 'signals'), 0.7, 0.0);
  const obs = close ? 0 : fadeIn(frame, at(film, 'l4', 'observed'));
  const x0 = 120, x1 = 960, ys = 520, y1 = 700, y2 = 1060;
  // thaw front descends through the upper layer on "changes"; its edge ripples so it reads as ground, not a bar
  const front = lerp(ys, y1, close ? ch : 1);
  let edge = `M${x0},${ys} `;
  for (let x = x0; x <= x1; x += 20) edge += `L${x},${(front + Math.sin(x * 0.03 + frame * 0.2) * 8).toFixed(1)} `;
  edge += `L${x1},${ys} Z`;
  const k = close ? lerp(1.22, 1.3, clamp01((frame - shot.from) / shot.dur)) : lerp(1.0, 0.97, clamp01((frame - shot.from) / shot.dur));
  const cy = close ? 640 : 760;
  let wave = '';
  const amp = lerp(0, 120, dom);
  const reach = x1;
  for (let x = x0; x <= reach; x += 6) {
    const v = Math.sin(x * 0.02 + frame * 0.12) * 0.8 + Math.sin(x * 0.07 + frame * 0.3) * 0.2;
    wave += `${x === x0 ? 'M' : 'L'}${x},${(860 + v * amp).toFixed(1)} `;
  }
  return (
    <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, background: BG}}>
      <rect width={W} height={H} fill={BG} />
      <g transform={`translate(${540 - 540 * k} ${cy - cy * k}) scale(${k})`}>
        <path d={noisePath(x0, x1, 440, 8, frame, 0.8)} stroke={DIM} strokeWidth={3} fill="none" />
        <rect x={x0} y={ys} width={x1 - x0} height={y1 - ys} fill={mix(ICE, MUD, 0)} />
        <path d={edge} fill={mix(ICE, MUD, 1)} opacity={close ? 1 : 1} />
        <rect x={x0} y={y1} width={x1 - x0} height={y2 - y1} fill={mix(DEEP, DEEP, 0)} />
        <rect x={x0} y={ys} width={x1 - x0} height={y2 - ys} fill="none" stroke={GOLD} strokeWidth={6} opacity={gr} />
        <line x1={x0} y1={ys} x2={x1} y2={ys} stroke={PALE} strokeWidth={5} />
        {!close && <path d={wave} stroke={GOLD} strokeWidth={lerp(8, 14, sig)} fill="none" strokeLinecap="round" opacity={dom} />}
      </g>
      <text x={150} y={400} opacity={close ? it : 0} fill={PALE} fontFamily={MONOF} fontSize={50}>BELOW THE SURFACE</text>
      <text x={150} y={400} opacity={obs} fill={GOLD} fontFamily={MONOF} fontSize={54}>THE AUTHORS' READING</text>
    </svg>
  );
};
export default V144Ground;
