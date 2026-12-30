import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, Model, wf, fromK, landK, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4: the score ruler. Five markers, one per method, drop and land together near 0.61 on "land".
// 0.61 lands on "six", chance at 0.5 on "chance".
const X0 = 150, X1 = 840;
const xs = (v: number) => X0 + ((v - 0.5) / 0.5) * (X1 - X0);
const VALS = [0.598, 0.607, 0.612, 0.618, 0.624];
const COLS = ['#47c9bd', '#f2b84b', '#9b84f0', '#6fd08c', '#e88aa8'];
const V1Score: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const land = wf(film, 'l4', 'land');
  const six = wf(film, 'l4', 'six');
  const ch = wf(film, 'l4', 'chance');
  const lab = fromK(f, six, 0.25);
  const chk = fromK(f, ch, 0.25);
  const y = 820;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill="#1a1f33" />
        <rect x={0} y={1000} width={1080} height={920} fill="#232a44" />
        <text x={150} y={420} fontFamily={SANS} fontSize={56} fontWeight={800} fill="#c9d2e6">PREDICTION SCORE</text>
        <text x={150} y={478} fontFamily={SANS} fontSize={40} fontWeight={700} fill="#8f98b0">AUROC</text>
        <text x={895} y={y + 96} textAnchor="end" fontFamily={SANS} fontSize={56} fontWeight={900} fill="#e9e3d2">1.0</text>
        <text x={895} y={y + 146} textAnchor="end" fontFamily={SANS} fontSize={40} fontWeight={800} fill="#e9e3d2">PERFECT</text>
        <rect x={X0} y={y} width={X1 - X0} height={26} rx={6} fill="#e9e3d2" />
        {Array.from({length: 11}).map((_, i) => <rect key={i} x={xs(0.5 + i * 0.05) - 2} y={y - (i % 2 ? 16 : 30)} width={4} height={i % 2 ? 16 : 30} fill="#e9e3d2" />)}
        {VALS.map((v, i) => {
          const t0 = land - sec(0.35) + sec(0.03 * i);
          const k = EASE.accel(clamp01((f - t0) / sec(0.35)));
          const bounce = f > t0 + sec(0.35) ? Math.abs(Math.sin((f - t0 - sec(0.35)) / 30 * 9)) * 18 * Math.exp(-(f - t0 - sec(0.35)) / 30 * 5) : 0;
          const yy = 560 + (y - 34 - 560) * k - bounce;
          const OFF = [[-92, 0], [0, 0], [92, 0], [-46, -86], [46, -86]];
          const lx = xs(0.61) + OFF[i][0], ly = yy + OFF[i][1];
          return f >= t0 ? (
            <g key={i} transform={`translate(${lx} ${ly - 14 - (f >= land + sec(0.6) ? 6 * Math.abs(Math.sin(f / 5 + i * 1.3)) : 0)}) scale(1.5)`}>
              <rect x={-30} y={-28} width={60} height={56} rx={14} fill="#4a5872" stroke={COLS[i]} strokeWidth={5} />
              <circle cx={0} cy={0} r={14} fill="#101624" />
              <circle cx={4 * Math.sin(f / 7 + i)} cy={0} r={7} fill={COLS[i]} />
              <line x1={0} y1={-28} x2={0} y2={-42} stroke="#5e6b80" strokeWidth={4} />
              <circle cx={0} cy={-46} r={6} fill={COLS[i]} />
            </g>) : null;
        })}
        <g opacity={lab} transform={`translate(0 ${(1 - lab) * 16})`}>
          <line x1={xs(0.61)} y1={y + 40} x2={xs(0.61)} y2={y + 120} stroke={C.bulb} strokeWidth={6} />
          <text x={xs(0.61) - 70} y={y + 240} fontFamily={SANS} fontSize={130} fontWeight={900} fill={C.bulb}>0.61</text>
        </g>
        <g opacity={chk}>
          <rect x={xs(0.5) - 6} y={y - 220} width={12} height={220} fill="#9aa3b8" />
          <text x={xs(0.5) - 5} y={y - 240} fontFamily={SANS} fontSize={52} fontWeight={800} fill="#c9d2e6">CHANCE 0.5</text>
        </g>
      <Tag />
      </svg>
    </div>
  );
};
export default V1Score;
