import React from 'react';
import {EASE, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, fromK, lerp, rnd, wf} from './V2Kit';
import {Illo, Tag} from './V2Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s2b: far across dark water, tower cranes swing and windowless data center halls rise one after another
//      (the centre hall tops out on "building"); NO SITKA PROJECT NAMED seats on "draft". No place is named.
const HALLS = [
  {x: 40, w: 220, h: 300, word: 'growth'}, {x: 330, w: 260, h: 360, word: 'building'}, {x: 660, w: 240, h: 320, word: 'data'},
  {x: 970, w: 230, h: 300, word: 'centers'}, {x: 1270, w: 250, h: 340, word: 'says'},
];
const BASE = 1100;

const V2Build: React.FC<Props> = ({film, shot, frame}) => {
  const dF = wf(film, 'l2', 'draft');
  const k = EASE.inOut(clamp01((frame - shot.from) / Math.max(1, shot.dur)));
  const camX = lerp(0, -420, k);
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
          // the tower crane beside each hall slews its jib and lowers the last roof unit as the hall tops out
          const cx = h.x + h.w + 34;
          const mastTop = BASE - 600 - (i % 3) * 50;
          const slew = lerp(0.95, 0.12, EASE.inOut(clamp01((frame - (tw - 34)) / 26))) + Math.sin(frame / 25 + i) * 0.04;
          const jl = 220 * Math.cos(slew);
          const crane = i % 2 === 0;
          const hookX = cx - jl * 0.85;
          const hookY = done ? lerp(top - 30, mastTop + 60, fromK(frame, tw, 0.7)) : top - 30;
          return (
            <g key={i}>
              {crane ? <g>
              <rect x={cx - 11} y={mastTop} width={22} height={BASE - 20 - mastTop} fill="#E3A63A" stroke="#0B0F16" strokeWidth={2} />
              {Array.from({length: 15}).map((_, j) => <line key={j} x1={cx - 11} y1={mastTop + j * 42} x2={cx + 11} y2={mastTop + 22 + j * 42} stroke="#7A5A1E" strokeWidth={3} />)}
              <rect x={cx - jl} y={mastTop - 8} width={jl + 90} height={16} fill="#E3A63A" stroke="#0B0F16" strokeWidth={2} />
              <path d={`M${cx} ${mastTop - 50} L${cx - jl} ${mastTop - 8} M${cx} ${mastTop - 50} L${cx + 90} ${mastTop - 8}`} stroke="#7A5A1E" strokeWidth={3} />
              <rect x={cx - 6} y={mastTop - 54} width={12} height={46} fill="#E3A63A" />
              <rect x={cx + 54} y={mastTop + 8} width={40} height={34} fill="#6C7688" stroke="#0B0F16" strokeWidth={2} />
              <rect x={cx - 26} y={mastTop + 8} width={34} height={30} fill="#BFD3E0" stroke="#0B0F16" strokeWidth={2} />
              <line x1={hookX} y1={mastTop + 8} x2={hookX} y2={hookY} stroke="#11151C" strokeWidth={3} />
              {!done ? <rect x={hookX - 34} y={hookY} width={68} height={26} fill="#8A97A8" stroke="#0B0F16" strokeWidth={2} /> : <path d={`M${hookX - 8} ${hookY} q 8 16 16 0`} stroke="#11151C" strokeWidth={3} fill="none" />}
              </g> : null}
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
              {crane ? <rect x={cx - 10} y={BASE + 6} width={20} height={300} fill="#E3A63A" opacity={0.1} /> : null}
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
      <Illo />
      <g opacity={n} transform={`translate(0 ${(1 - n) * 14})`}>
        <Tag x={150} y={560} text="NO SITKA PROJECT NAMED" size={54} color={C.gold} />
      </g>
    </svg>
  );
};
export default V2Build;
