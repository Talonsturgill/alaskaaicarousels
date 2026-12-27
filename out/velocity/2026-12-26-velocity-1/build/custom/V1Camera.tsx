import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Chip, Frame, Photo, Reticle, at, ramp, lerp, AMBER, PAPER, TEAL, INK} from './V1Parts';
import {LIFT_X, LIFT_Y, LIFT_W, LIFT_H} from './V1Coast';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4-a: method one, CAMERA. The report lifted off the map comes apart into its written notes and
// its photo; both stay in view while the AI frame fuses them on "fuses" into one row built from
// slices of each, part words, part picture.
const V1Camera: React.FC<Props> = ({film, shot, frame: f}) => {
  const fu = at(film, 'l4', 'fuses');
  const split = ramp(f, at(film, 'l4', 'method') - sec(0.25), 0.4, EASE.inOut);
  const flow = clamp01((f - fu + sec(0.1)) / sec(1.2));
  const head = ramp(f, at(film, 'l4', 'images') - sec(0.12), 0.25);
  const lock = ramp(f, fu - sec(0.1), 0.25, EASE.decel);
  const N = 12;
  // the notes half goes left, the photo half right; both hold in view through the fuse
  const nx = lerp(LIFT_X, 130, split), px = lerp(LIFT_X, 590, split);
  const cy = lerp(LIFT_Y, 430, split);
  const cw = lerp(LIFT_W, 360, split), ch = lerp(LIFT_H, 250, split);
  const pulse = 0.6 + 0.4 * Math.sin(f / 5);
  const rowY = 890, rowH = 150, rowX = 150, cellW = 780 / N;
  const notes = (x: number, y: number, w: number, h: number) => (
    <g>
      <rect x={x + 6} y={y + 10} width={w} height={h} rx={12} fill="#000" opacity={0.35} />
      <rect x={x} y={y} width={w} height={h} rx={12} fill={PAPER} stroke={TEAL} strokeWidth={6} strokeOpacity={flow > 0 ? pulse : 0} />
      {[0.85, 0.7, 0.9, 0.6, 0.75].map((b, i) => <rect key={i} x={x + w * 0.07} y={y + h * 0.13 + i * h * 0.16} width={w * 0.86 * b} height={h * 0.07} rx={4} fill={TEAL} opacity={0.85} />)}
    </g>
  );
  const photo = (x: number, y: number, w: number, h: number) => (
    <g>
      <rect x={x + 6} y={y + 10} width={w} height={h} rx={12} fill="#000" opacity={0.35} />
      <rect x={x} y={y} width={w} height={h} rx={12} fill={PAPER} stroke={AMBER} strokeWidth={6} strokeOpacity={flow > 0 ? pulse : 0} />
      <Photo x={x + 16} y={y + 16} w={w - 32} h={h - 32} p={0} f={f} />
    </g>
  );
  // streams: small tiles travel from each card down into the row
  const streams = [];
  if (flow > 0 && flow < 1) {
    for (let i = 0; i < 10; i++) {
      const k = clamp01(flow * 1.6 - i * 0.06);
      if (k <= 0 || k >= 1) continue;
      const fromText = i % 2 === 0;
      const sx = fromText ? nx + cw / 2 : px + cw / 2;
      const tx = rowX + cellW * (i + 1) + cellW / 2;
      const x = lerp(sx, tx, EASE.inOut(k));
      const y = lerp(cy + ch, rowY + rowH / 2, EASE.inOut(k));
      streams.push(<rect key={i} x={x - 14} y={y - 14} width={28} height={28} rx={5} fill={fromText ? TEAL : AMBER} opacity={0.9} />);
    }
  }
  return (
    <Frame film={film} f={f}>
      <Board f={f} tint="#132632" v={5} />
      {split < 0.02 ? (
        <Card x={LIFT_X} y={LIFT_Y} w={LIFT_W} h={LIFT_H} p={0} f={f} glow={0.8} glowColor={AMBER} />
      ) : (
        <g>
          {notes(nx, cy, cw, ch)}
          {photo(px, cy, cw, ch)}
        </g>
      )}
      <Chip x={nx + cw / 2} y={cy + ch + 24} text="TEXT" k={split} anchor="middle" color={TEAL} />
      <Chip x={px + cw / 2} y={cy + ch + 24} text="IMAGE" k={split} anchor="middle" color={AMBER} />
      {streams}
      {Array.from({length: N}, (_, i) => {
        const k = clamp01(flow * (N + 2) - i - 1);
        if (k <= 0) return null;
        const x = rowX + i * cellW + 4, w = cellW - 8;
        const isPic = i % 3 !== 1;
        const yy = rowY + (1 - k) * 40;
        return isPic ? (
          <g key={i} opacity={k}>
            <clipPath id={`cam${i}`}><rect x={x} y={yy} width={w} height={rowH} rx={6} /></clipPath>
            <g clipPath={`url(#cam${i})`}><Photo x={rowX} y={yy} w={780} h={rowH} p={0} f={f} /></g>
          </g>
        ) : (
          <g key={i} opacity={k}>
            <rect x={x} y={yy} width={w} height={rowH} rx={6} fill={PAPER} />
            {[0.2, 0.42, 0.64].map((v, j) => <rect key={j} x={x + 8} y={yy + rowH * v} width={w - 16} height={rowH * 0.1} rx={3} fill={TEAL} />)}
          </g>
        );
      })}
      <Reticle x={rowX} y={rowY} w={780} h={rowH} f={f} lock={lock} />
      <Chip x={540} y={334} text="CAMERA" k={head} anchor="middle" color={TEAL} fg={INK} />
    </Frame>
  );
};
export default V1Camera;
