import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, fromK, lerp, rnd, wf} from './V2Kit';
import {Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2b: far across dark water, tower cranes swing and windowless data center halls rise one after another
//      (the centre hall tops out on "building"); NO SITKA PROJECT NAMED seats on "draft". No place is named.
const HALLS = [
  {x: 60, w: 210, h: 210, word: 'growth'}, {x: 300, w: 250, h: 250, word: 'building'}, {x: 580, w: 230, h: 230, word: 'data'},
  {x: 840, w: 220, h: 220, word: 'centers'}, {x: 1090, w: 240, h: 240, word: 'says'},
];
const BASE = 930;

const V2Build: React.FC<Props> = ({film, shot, frame}) => {
  const dF = wf(film, 'l2', 'draft');
  const k = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const camX = lerp(0, -230, k);
  const n = fromK(frame, dF, 0.35);
  return (
    <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
      <defs>
        <linearGradient id="v2u-sky" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#111A2E" />
          <stop offset="0.55" stopColor="#36406A" />
          <stop offset="1" stopColor="#9C6F7A" />
        </linearGradient>
        <linearGradient id="v2u-sea" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0" stopColor="#2A3550" />
          <stop offset="1" stopColor="#0C1422" />
        </linearGradient>
      </defs>
      <rect x={0} y={0} width={1080} height={BASE} fill="url(#v2u-sky)" />
      <rect x={0} y={BASE} width={1080} height={1920 - BASE} fill="url(#v2u-sea)" />
      <g transform={`translate(${camX} 0)`}>
        <path d={`M-100 ${BASE - 80} L200 ${BASE - 150} L520 ${BASE - 110} L900 ${BASE - 170} L1400 ${BASE - 100} L1400 ${BASE} L-100 ${BASE} Z`} fill="#2A3350" />
        <rect x={-100} y={BASE - 20} width={1500} height={24} fill="#1A2032" />
        {HALLS.map((h, i) => {
          const tw = wf(film, 'l2', h.word);
          const rise = clamp01((frame - (tw - 16)) / 16);
          const r = EASE.decel(rise);
          const hh = h.h * r;
          const top = BASE - 20 - hh;
          const done = rise >= 1;
          // the crane beside each hall swings its jib in and lowers the last roof unit as the hall tops out
          const cx = h.x + h.w + 30;
          const jib = lerp(-0.6, 0.15, EASE.inOut(clamp01((frame - (tw - 30)) / 24))) + Math.sin(frame / 25 + i) * 0.03;
          const jl = 260;
          const jx = cx + Math.cos(Math.PI + jib) * 0 - jl * Math.cos(jib);
          const hookX = cx - jl * 0.8 * Math.cos(jib);
          const hookY = done ? lerp(top - 40, BASE - 480, fromK(frame, tw, 0.6)) : top - 40;
          return (
            <g key={i}>
              {/* crane mast and jib */}
              <rect x={cx - 10} y={BASE - 520} width={20} height={500} fill="#E3A63A" stroke="#0B0F16" strokeWidth={2} />
              {Array.from({length: 12}).map((_, j) => <line key={j} x1={cx - 10} y1={BASE - 520 + j * 42} x2={cx + 10} y2={BASE - 498 + j * 42} stroke="#7A5A1E" strokeWidth={3} />)}
              <line x1={cx + 70} y1={BASE - 520} x2={jx} y2={BASE - 520 - jl * Math.sin(jib) * 0.2} stroke="#E3A63A" strokeWidth={12} strokeLinecap="round" />
              <rect x={cx + 50} y={BASE - 540} width={50} height={30} fill="#6C7688" />
              <line x1={hookX} y1={BASE - 516} x2={hookX} y2={hookY} stroke="#11151C" strokeWidth={3} />
              <rect x={hookX - 30} y={hookY} width={60} height={26} fill={done ? '#11151C' : '#8A97A8'} opacity={done ? 0.0 : 1} />
              {/* the hall: windowless, ribbed, rooftop fans spinning once it is done */}
              {hh > 2 ? (
                <g>
                  <rect x={h.x} y={top} width={h.w} height={hh} fill="#5E6C80" stroke="#0B0F16" strokeWidth={3} />
                  {Array.from({length: Math.floor(h.w / 26)}).map((_, j) => <line key={j} x1={h.x + 13 + j * 26} y1={top + 6} x2={h.x + 13 + j * 26} y2={BASE - 24} stroke="#3F4A5A" strokeWidth={3} />)}
                  <rect x={h.x + h.w * 0.4} y={BASE - 70} width={44} height={50} fill="#2D3440" />
                  {done ? [0, 1, 2].map((j) => (
                    <g key={j}>
                      <rect x={h.x + 20 + j * (h.w - 40) / 3} y={top - 26} width={(h.w - 60) / 3} height={26} fill="#8C98A8" stroke="#0B0F16" strokeWidth={2} />
                      <ellipse cx={h.x + 20 + j * (h.w - 40) / 3 + (h.w - 60) / 6} cy={top - 26} rx={(h.w - 60) / 7 * Math.abs(Math.cos(frame / 3 + j))} ry={4} fill="#2D3440" />
                    </g>
                  )) : null}
                  <rect x={h.x} y={top} width={h.w} height={hh} fill="#FFD58A" opacity={0.25 * Math.exp(-Math.max(0, frame - tw) / 8) * (frame >= tw ? 1 : 0)} />
                </g>
              ) : null}
              {/* reflection */}
              {hh > 2 ? <rect x={h.x} y={BASE + 6} width={h.w} height={hh * 0.8} fill="#5E6C80" opacity={0.18} /> : null}
              <rect x={cx - 10} y={BASE + 6} width={20} height={300} fill="#E3A63A" opacity={0.1} />
            </g>
          );
        })}
      </g>
      {/* water ripples drifting under the shore */}
      {Array.from({length: 26}).map((_, i) => {
        const y = BASE + 40 + (i * 37) % 960;
        const x = ((rnd(i) * 1300 + frame * (1 + rnd(i + 5))) % 1300) - 110;
        return <rect key={i} x={x} y={y} width={60 + rnd(i + 2) * 120} height={4} fill="#9CB0CC" opacity={0.12 + 0.12 * rnd(i + 7)} />;
      })}
      <g opacity={n} transform={`translate(0 ${(1 - n) * 14})`}>
        <Tag x={150} y={420} text="NO SITKA PROJECT NAMED" size={54} color={C.gold} />
      </g>
    </svg>
  );
};
export default V2Build;
