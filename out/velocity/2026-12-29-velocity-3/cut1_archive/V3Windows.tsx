import React from 'react';
import {EASE} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, fromK, landK, push, wf} from './V3Kit';
import {Forecaster, Room, Tag} from './V3Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s4a: a board of 7 day forecast windows, each with a lamp for the forecast's odds. Two windows hold
//      a quake (red rings). On "lower" the lamps of the quiet windows turn down; the windows' rule
//      seats on "false". The quake windows' lamps stay where they were.
// s4b: the author at the board's edge taps a quake window on "came"; its lamp twitches and does not rise.
const COLS = 4, ROWS = 3, TW = 180, TH = 160, GX = 24, GY = 26, X0 = 132, Y0 = 380;
const QUAKE = new Set([2, 9]);

const Tile: React.FC<{x: number; y: number; quake: boolean; lamp: number; frame: number; i: number; w?: number; h?: number}> = ({x, y, quake, lamp, frame, i, w = TW, h = TH}) => {
  const flick = 0.04 * Math.sin(frame / 4 + i * 1.7);
  const a = Math.max(0, Math.min(1, lamp + flick));
  const sc = w / TW;
  return (
    <g transform={`translate(${x} ${y}) scale(${sc})`}>
      <rect x={0} y={0} width={TW} height={TH} rx={12} fill="#0F1E2B" stroke={C.line} strokeWidth={3} />
      {Array.from({length: 7}).map((_, d) => (
        <rect key={d} x={14 + d * 22.5} y={16} width={17} height={17} rx={3} fill={C.line} />
      ))}
      <circle cx={TW / 2} cy={98} r={40} fill={C.gold} opacity={0.12 + 0.88 * a} />
      <circle cx={TW / 2} cy={98} r={56} fill={C.gold} opacity={0.18 * a} />
      {quake ? (
        <g transform={`translate(${TW - 34} 48)`}>
          {[0, 1, 2].map((k) => {
            const t = ((frame / 30 + k * 0.4) % 1.2) / 1.2;
            return <circle key={k} r={6 + 18 * t} fill="none" stroke={C.red} strokeWidth={3} opacity={1 - t} />;
          })}
          <circle r={7} fill={C.red} />
        </g>
      ) : null}
    </g>
  );
};

const V3Windows: React.FC<Props> = ({film, shot, frame}) => {
  const author = shot.shot_id === 's4b';
  const lF = wf(film, 'l4', 'lower');
  const down = landK(frame, lF, 0.45, EASE.inOut);
  const lampOf = (i: number) => (QUAKE.has(i) ? 0.62 : 0.7 - 0.55 * down);
  if (!author) {
    const fF = wf(film, 'l4', 'false');
    const r = fromK(frame, fF, 0.3);
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
        <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
          <Room frame={frame} id="s4a" />
          <g transform={push(frame, shot.from, shot.dur, 0.04, 540, 640)}>
            {Array.from({length: COLS * ROWS}).map((_, i) => (
              <Tile key={i} i={i} frame={frame} quake={QUAKE.has(i)} lamp={lampOf(i)}
                x={X0 + (i % COLS) * (TW + GX)} y={Y0 + Math.floor(i / COLS) * (TH + GY)} />
            ))}
          </g>
          <g opacity={r} transform={`translate(0 ${(1 - r) * 18})`}>
            <Tag x={540} y={1040} text="M4 OR MORE, 7 DAYS, 25 KM" size={52} anchor="middle" />
          </g>
          <Tag x={540} y={1150} text="371 OF 7,181 HAD ONE" size={52} anchor="middle" color={C.dim} plate={false} weight={600} />
        </svg>
      </div>
    );
  }
  // s4b: close on two windows, the author beside them.
  const cF = wf(film, 'l4', 'came');
  const nF = wf(film, 'l4', 'quakes');
  const tap = landK(frame, cF, 0.3);
  const back = fromK(frame, cF, 0.35);
  const twitch = frame >= cF ? 0.12 * Math.exp(-(frame - cF) / 6) * Math.cos((frame - cF) / 1.6) : 0;
  const n = fromK(frame, nF, 0.3);
  const reach = tap * (1 - back);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', left: 0, top: 0}}>
        <Room frame={frame} id="s4b" warm />
        <g transform={push(frame, shot.from, shot.dur, 0.035, 420, 700)}>
          <Tile i={2} frame={frame} quake lamp={0.62 + twitch} x={130} y={430} w={400} h={356} />
          <Tile i={5} frame={frame} quake={false} lamp={0.15} x={130} y={830} w={260} h={231} />
          {/* the author: faces the board and reaches to tap the quake window */}
          <g transform="translate(1600 0) scale(-1 1)">
            <Forecaster id="auth" x={790} y={1200} s={2.1} tone="#C8B79A" noCard point={0.35 + 0.65 * reach} head={8 + 6 * reach} bob={Math.sin(frame / 10) * 2} />
          </g>
        </g>
        <g opacity={n}>
          <Tag x={150} y={400} text="AN M4 FOLLOWED" size={52} color={C.red} />
        </g>
      </svg>
    </div>
  );
};
export default V3Windows;
