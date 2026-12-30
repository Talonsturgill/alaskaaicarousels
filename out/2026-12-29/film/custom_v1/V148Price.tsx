import React from 'react';
import {EASE, clamp01, settle, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, fromK, plate, wf} from './V148Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const drop = (frame: number, at: number) => {
  // arrives over 0.22 s and seats exactly on its word, one small overshoot
  const u = clamp01((frame - (at - sec(0.22))) / sec(0.22));
  return {o: clamp01(u * 2), y: (1 - settle(u)) * -90};
};

const Box: React.FC<{x: number; name: string; price: string; tag: string[]; pk: {o: number; y: number}; tk: number}> = ({x, name, price, tag, pk, tk}) => (
  <g>
    <rect x={x} y={430} width={440} height={520} fill={C.sea} opacity={0.88} />
    <rect x={x} y={430} width={440} height={520} fill="none" stroke={C.silver} strokeWidth={3} />
    <text x={x + 34} y={510} fontFamily={MONO} fontSize={48} fontWeight={700} fill={C.text2} letterSpacing={3}>{name}</text>
    <line x1={x + 34} y1={540} x2={x + 406} y2={540} stroke={C.furn} strokeWidth={1.5} />
    {pk.o > 0 ? (
      <text x={x + 220} y={720 + pk.y} textAnchor="middle" opacity={pk.o} fontFamily={SANS} fontSize={136} fontWeight={800} fill={C.snow} letterSpacing={-3}>{price}</text>
    ) : null}
    {tk > 0 ? (
      <g opacity={tk} transform={`translate(0 ${(1 - tk) * 14})`}>
        {tag.map((t, i) => (
          <text key={t} x={x + 220} y={820 + i * 56} textAnchor="middle" fontFamily={MONO} fontSize={44} fontWeight={600} fill={C.lip} letterSpacing={2}>{t}</text>
        ))}
      </g>
    ) : null}
  </g>
);

const V148Price: React.FC<Props> = ({film, shot, frame}) => {
  const hF = wf(film, 'l2', 'five');
  const sF = wf(film, 'l2', 'three');
  const ph = drop(frame, hF);
  const ps = drop(frame, sF);
  const hg = fromK(frame, wf(film, 'l2', 'gutted'), 0.25);
  const rw = fromK(frame, wf(film, 'l2', 'weight'), 0.25);
  let tx = 0, s = 1;
  if (shot.shot_id === 's2-b') {
    const u = EASE.standard(clamp01((frame - shot.from) / sec(1.0)));
    s = 1 + 0.06 * u;
    tx = -40 * u;
  }
  const enter = shot.shot_id === 's2-a' ? fromK(frame, shot.from, 0.3, EASE.decel) : 1;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, background: C.plate}}>
      {plate('kachemak', frame, {cx: 420, cy: 360, dim: 0.35, key: 'p'})}
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${tx} 0) translate(760 690) scale(${s}) translate(-760 -690)`} opacity={enter}>
          <rect x={60} y={250} width={960} height={110} fill={C.sea} opacity={0.85} />
          <text x={540} y={325} textAnchor="middle" fontFamily={MONO} fontSize={50} fontWeight={700} fill={C.text} letterSpacing={4}>ALASKA-WIDE, 2027</text>
          <Box x={80} name="HALIBUT" price="$9.05" tag={['HEADED AND', 'GUTTED']} pk={ph} tk={hg} />
          <Box x={560} name="SABLEFISH" price="$2.33" tag={['ROUND', 'WEIGHT']} pk={ps} tk={rw} />
        </g>
      </svg>
    </div>
  );
};
export default V148Price;
