import React from 'react';
import {EASE} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, fromK, landK, push, wf} from './V3Kit';
import {Author, Ground, Illo, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4a: a board of 7 day forecast windows standing on Alaska ground, each with a lamp for the forecast's odds. Two
//      windows hold a quake (red rings). The rule seats on "reads"; on "lower" the author points and the lamps of the
//      quiet windows turn down; NO M4: ODDS DOWN seats on "false". The quake windows' lamps stay where they were.
// s4b: close on one quake window; AN M4 FOLLOWED on "quakes"; the author's pen taps the quake on "came", the lamp
//      twitches and does not rise; NO BETTER ODDS HERE seats after the tap.
const COLS = 3, ROWS = 4, TW = 150, TH = 134, GX = 18, GY = 18, X0 = 130, Y0 = 400;
const QUAKE = new Set([2, 7]);

const Tile: React.FC<{x: number; y: number; quake: boolean; lamp: number; frame: number; i: number; w?: number; dim?: number}> = ({x, y, quake, lamp, frame, i, w = TW, dim = 0}) => {
  const flick = 0.03 * Math.sin(frame / 4 + i * 1.7);
  const a = Math.max(0, Math.min(1, lamp + flick));
  const sc = w / TW;
  return (
    <g transform={`translate(${x} ${y}) scale(${sc})`}>
      <rect x={0} y={0} width={TW} height={TH} rx={12} fill="#0F1E2B" stroke={quake ? '#7A3A30' : C.line} strokeWidth={3} />
      {Array.from({length: 7}).map((_, d) => <rect key={d} x={12 + d * 18.5} y={12} width={14} height={14} rx={3} fill={C.line} />)}
      <circle cx={TW / 2} cy={82} r={34} fill={C.gold} opacity={0.1 + 0.9 * a} />
      <circle cx={TW / 2} cy={82} r={48} fill={C.gold} opacity={0.2 * a} />
      {dim > 0 ? <path d={`M${TW / 2 - 12} ${126 - 6} L${TW / 2 + 12} ${126 - 6} L${TW / 2} ${126 + 6} Z`} fill={C.ice} opacity={dim} /> : null}
      {quake ? (
        <g transform={`translate(${TW - 26} 42)`}>
          {[0, 1, 2].map((k) => {
            const t = ((frame / 30 + k * 0.4) % 1.2) / 1.2;
            return <circle key={k} r={5 + 16 * t} fill="none" stroke={C.red} strokeWidth={3} opacity={1 - t} />;
          })}
          <circle r={6} fill={C.red} />
        </g>
      ) : null}
    </g>
  );
};

const Easel: React.FC<{x0: number; x1: number; y: number}> = ({x0, x1, y}) => (
  <g>
    <line x1={x0 + 40} y1={y} x2={x0 + 20} y2={1050} stroke="#3A4A57" strokeWidth={12} />
    <line x1={x1 - 40} y1={y} x2={x1 - 20} y2={1050} stroke="#3A4A57" strokeWidth={12} />
  </g>
);

const V3Windows: React.FC<Props> = ({film, shot, frame}) => {
  const author = shot.shot_id === 's4b';
  const lF = wf(film, 'l4', 'lower');
  const down = landK(frame, lF, 0.4, EASE.inOut);
  const lampOf = (i: number) => (QUAKE.has(i) ? 0.66 : 0.72 - 0.6 * down);
  if (!author) {
    const rF = wf(film, 'l4', 'reads');
    const fF = wf(film, 'l4', 'false');
    const r = fromK(frame, rF, 0.3);
    const f = fromK(frame, fF, 0.3);
    const point = landK(frame, lF, 0.4, EASE.standard);
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <Room frame={frame} id="s4a" />
          <g transform={push(frame, shot.from, shot.dur, 0.03, 420, 700)}>
            <Ground ak frame={frame} id="s4a" top={1000} />
            <Easel x0={X0} x1={X0 + COLS * (TW + GX) - GX} y={Y0 + ROWS * (TH + GY)} />
            <rect x={X0 - 16} y={Y0 - 16} width={COLS * (TW + GX) - GX + 32} height={ROWS * (TH + GY) - GY + 32} rx={14} fill="#0A1520" stroke={C.line} strokeWidth={3} />
            {Array.from({length: COLS * ROWS}).map((_, i) => (
              <Tile key={i} i={i} frame={frame} quake={QUAKE.has(i)} lamp={lampOf(i)} dim={QUAKE.has(i) ? 0 : down}
                x={X0 + (i % COLS) * (TW + GX)} y={Y0 + Math.floor(i / COLS) * (TH + GY)} />
            ))}
            <Author x={800} y={1062} s={2.3} target={[560, 640]} k={0.15 + 0.85 * point} pen={false} bob={Math.sin(frame / 10) * 2} />
          </g>
          <g opacity={r} transform={`translate(0 ${(1 - r) * 14})`}>
            <Tag x={510} y={362} text="M4 WITHIN 7 DAYS, 25 KM" size={48} anchor="middle" />
          </g>
          <g opacity={f} transform={`translate(0 ${(1 - f) * 14})`}>
            <Tag x={150} y={1086} text="NO M4: ODDS DOWN" size={52} color={C.ice} />
          </g>
          <Illo />
        </svg>
      </div>
    );
  }
  const cF = wf(film, 'l4', 'came');
  const nF = wf(film, 'l4', 'quakes');
  const tap = landK(frame, cF, 0.35, EASE.standard);
  const back = fromK(frame, cF + 4, 0.4);
  const twitch = frame >= cF ? 0.1 * Math.exp(-(frame - cF) / 6) * Math.cos((frame - cF) / 1.6) : 0;
  const n = fromK(frame, nF, 0.3);
  const after = fromK(frame, cF + 9, 0.3);
  const TX = 140, TY = 420, TWB = 440;
  const sc = TWB / TW;
  const ring: [number, number] = [TX + (TW - 26) * sc, TY + 42 * sc];
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id="s4b" />
        <g transform={push(frame, shot.from, shot.dur, 0.03, 420, 700)}>
          <Ground ak frame={frame} id="s4b" top={1040} />
          <Tile i={2} frame={frame} quake lamp={0.66 + twitch} x={TX} y={TY} w={TWB} />
          <Author x={790} y={1090} s={2.7} target={ring} k={0.2 + 0.8 * tap * (1 - 0.5 * back)} bob={Math.sin(frame / 10) * 2} />
        </g>
        <g opacity={n}><Tag x={150} y={382} text="AN M4 FOLLOWED" size={52} color={C.red} /></g>
        <g opacity={after} transform={`translate(0 ${(1 - after) * 14})`}>
          <Tag x={150} y={940} text="NO BETTER ODDS HERE" size={56} color={C.snow} />
        </g>
        <Illo />
      </svg>
    </div>
  );
};
export default V3Windows;
