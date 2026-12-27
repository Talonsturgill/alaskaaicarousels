import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Desk, Frame, TextBars, at, camT, lerp, ramp, GOLD, INK, PAPER, MONO, SERIF} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s3-a: the law's hub focus areas as a fan of cards. The others stay unnamed and dim; on "one" the
// DIGITAL AGRICULTURE card lifts out of the fan (C11: one focus area among several).
const N = 6, PICK = 3;
const V2Focus: React.FC<Props> = ({film, shot, frame: f}) => {
  const t = clamp01((f - shot.from) / shot.dur);
  const fan = EASE.decel(clamp01((f - shot.from) / sec(0.5)));
  const one = at(film, 'l3', 'one');
  const lift = ramp(f, one - sec(0.3), 0.35, EASE.decel);
  const zoom = lerp(1.0, 1.08, EASE.inOut(t));
  const cw = 300, ch = 420, cx = 540, cy = 1000;
  const cards = [];
  for (let i = 0; i < N; i++) {
    if (i === PICK) continue;
    const a = lerp(-38, 38, i / (N - 1)) * fan;
    cards.push(
      <g key={i} transform={`rotate(${a}, ${cx}, ${cy + 520})`} opacity={1 - lift * 0.45}>
        <rect x={cx - cw / 2 + 6} y={cy - ch + 10} width={cw} height={ch} rx={16} fill="#000" opacity={0.35} />
        <rect x={cx - cw / 2} y={cy - ch} width={cw} height={ch} rx={16} fill="#d9d2c2" />
        <rect x={cx - cw / 2 + 28} y={cy - ch + 30} width={120} height={22} rx={6} fill="#b4ab98" />
        <TextBars x={cx - cw / 2 + 28} y={cy - ch + 90} w={cw - 56} n={5} gap={34} seed={i + 2} color="#c2b9a6" />
      </g>,
    );
  }
  const a0 = lerp(-38, 38, PICK / (N - 1)) * fan;
  const pa = lerp(a0, 0, lift);
  const py = lerp(0, -110, lift);
  const ps = lerp(1, 1.25, lift);
  return (
    <Frame>
      <Desk f={f} tint="#24301f" seed={3} />
      <text x={540} y={345} fontFamily={MONO} fontSize={38} fontWeight={700} fill={PAPER} opacity={0.85} textAnchor="middle" letterSpacing={3}>SEC. 7211 HUB FOCUS AREAS</text>
      <g transform={camT(zoom, 540, 760)}>
        {cards}
        <g transform={`translate(0, ${py}) rotate(${pa}, ${cx}, ${cy + 520}) translate(${cx}, ${cy - ch / 2}) scale(${ps}) translate(${-cx}, ${-(cy - ch / 2)})`}>
          {lift > 0 && <rect x={cx - cw / 2 - 12} y={cy - ch - 12} width={cw + 24} height={ch + 24} rx={22} fill="none" stroke={GOLD} strokeWidth={7} opacity={lift} />}
          <rect x={cx - cw / 2 + 6} y={cy - ch + 10} width={cw} height={ch} rx={16} fill="#000" opacity={0.35} />
          <rect x={cx - cw / 2} y={cy - ch} width={cw} height={ch} rx={16} fill={PAPER} />
          <text x={cx} y={cy - ch + 92} fontFamily={SERIF} fontSize={40} fontWeight={700} fill={INK} textAnchor="middle">DIGITAL</text>
          <text x={cx} y={cy - ch + 140} fontFamily={SERIF} fontSize={40} fontWeight={700} fill={INK} textAnchor="middle">AGRICULTURE</text>
          <line x1={cx - 100} y1={cy - ch + 168} x2={cx + 100} y2={cy - ch + 168} stroke={GOLD} strokeWidth={5} />
          <TextBars x={cx - cw / 2 + 30} y={cy - ch + 200} w={cw - 60} n={5} gap={34} seed={8} />
        </g>
      </g>
    </Frame>
  );
};
export default V2Focus;
