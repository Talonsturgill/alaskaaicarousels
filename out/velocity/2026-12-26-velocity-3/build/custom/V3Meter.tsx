import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, Chip, at, ramp, lerp, camT, GOLD, PAPER, NAVY, DIM, PALE, SERIF, MONO, METER, OPEN_FILL} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// The ceiling: dashed line, UP TO and the $25,000 figure. Drawn the same at frame 0 and at the loop end.
export const Ceiling: React.FC<{k: number; flash?: number}> = ({k, flash = 0}) => (
  <g opacity={k}>
    <text x={366} y={410} fontFamily={MONO} fontSize={52} fontWeight={700} fill={PALE} textAnchor="end" letterSpacing={4}>UP TO</text>
    <text x={390} y={414} fontFamily={SERIF} fontSize={112} fontWeight={700} fill={GOLD} textAnchor="start">$25,000</text>
    <line x1={170} y1={METER.top} x2={910} y2={METER.top} stroke={GOLD} strokeWidth={6 + flash * 6} strokeDasharray="26 14" />
    {flash > 0 && <rect x={170} y={METER.top - 40} width={740} height={80} fill={GOLD} opacity={0.25 * flash} />}
  </g>
);

// One gold column with a moving liquid top.
export const Column: React.FC<{cx: number; w: number; fill: number; f: number; top?: number; bottom?: number; op?: number}> =
  ({cx, w, fill, f, top = METER.top, bottom = METER.bottom, op = 1}) => {
  const y = bottom - clamp01(fill) * (bottom - top);
  const x0 = cx - w / 2;
  const pts: string[] = [];
  for (let i = 0; i <= 12; i++) {
    const xx = x0 + (w * i) / 12;
    pts.push(`${xx},${y + Math.sin(f / 4 + i * 0.9) * 5}`);
  }
  return (
    <g opacity={op}>
      <rect x={x0 - 8} y={top - 8} width={w + 16} height={bottom - top + 16} rx={14} fill="none" stroke={PAPER} strokeOpacity={0.35} strokeWidth={4} />
      <polygon points={`${x0},${bottom} ${pts.join(' ')} ${x0 + w},${bottom}`} fill={GOLD} />
      <rect x={x0 + 14} y={y + 10} width={16} height={Math.max(0, bottom - y - 20)} rx={8} fill="#fff" opacity={0.25} />
    </g>
  );
};

// s1-a: the gold column, already rising at frame 0, tops out on the $25,000 ceiling on "thousand".
const V3Meter: React.FC<Props> = ({film, shot, frame: f}) => {
  const lock = at(film, 'l1', 'thousand');
  const rise = EASE.inOut(clamp01(f / Math.max(1, lock)));
  const fill = lerp(OPEN_FILL, 1, rise);
  const flash = f >= lock ? Math.max(0, 1 - (f - lock) / sec(0.5)) : 0;
  const lab = ramp(f, at(film, 'l1', 'dollars') - sec(0.12), 0.25);
  const t = clamp01((f - shot.from) / Math.max(1, shot.dur));
  return (
    <Frame>
      <Desk f={f} />
      <g transform={camT(lerp(1.0, 1.05, EASE.inOut(t)), 540, 420)}>
        <Ceiling k={1} flash={flash} />
        <Column cx={540} w={METER.w} fill={fill} f={f} />
      </g>
      <Chip x={540} y={1044} text="MAXIMUM PER GRANT" k={lab} color={PAPER} fg={NAVY} />
    </Frame>
  );
};
export default V3Meter;
