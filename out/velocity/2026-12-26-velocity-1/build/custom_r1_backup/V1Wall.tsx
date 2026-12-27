import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {Board, Card, Chip, Frame, Reticle, WALL, CW, CH, DROP, at, ramp, lerp, camT, TEAL, AMBER} from './V1Parts';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Shared wall renderer: mode 'open' (s1-a, frame 0) or 'web' (s6-a, the payoff and the loop back).
export const WallView: React.FC<{film: FilmData; f: number; mode: 'open' | 'web'; from: number; dur: number}> = ({film, f, mode, from, dur}) => {
  const end = from + dur;
  let dropY = 0;
  let retX = WALL[0].x, retY = WALL[0].y, retLock = 0.35;
  let zoom = 1.0;
  let threads = 0, stamp = 0, leo = 0, journal = 0, fadeOut = 0;
  const d = WALL[DROP];
  if (mode === 'open') {
    const land = at(film, 'l1', 'Arizona');
    const k = EASE.decel(clamp01(f / Math.max(1, land)));
    dropY = lerp(-70, 0, k);
    const lockF = at(film, 'l1', 'Alaska');
    const m = EASE.inOut(clamp01(f / Math.max(1, lockF)));
    retX = lerp(WALL[0].x, d.x, m);
    retY = lerp(WALL[0].y, d.y, m);
    retLock = f >= lockF ? 1 : lerp(0.35, 0.6, m);
    zoom = lerp(1.0, 1.07, EASE.inOut(clamp01((f - from) / Math.max(1, dur))));
    journal = ramp(f, at(film, 'l1', '22nd') - sec(0.12), 0.25);
  } else {
    const tie = at(film, 'l6', 'framework');
    const tail = end - sec(0.9);
    fadeOut = EASE.inOut(clamp01((f - tail) / sec(0.8)));
    threads = ramp(f, from, Math.max(0.2, (tie - from) / 30 - 0.15)) * (1 - fadeOut);
    stamp = ramp(f, tie - sec(0.1), 0.12, EASE.decel) * (1 - fadeOut);
    leo = ramp(f, at(film, 'l6', 'Local') - sec(0.12), 0.25) * (1 - fadeOut);
    dropY = lerp(0, -70, fadeOut);
    retX = lerp(d.x, WALL[0].x, fadeOut);
    retY = lerp(d.y, WALL[0].y, fadeOut);
    retLock = lerp(1, 0.35, fadeOut);
  }
  const links: [number, number][] = [[DROP, 0], [DROP, 2], [DROP, 7], [2, 5], [0, 6]];
  const ctr = (i: number) => [WALL[i].x + CW / 2, WALL[i].y + CH / 2 + (i === DROP ? dropY : 0)];
  return (
    <Frame>
      <Board f={f} />
      <g transform={camT(zoom)}>
        {/* faint extra reports below the square, so the tall frame is never empty */}
        {WALL.slice(0, 3).map((c, i) => (
          <g key={'lo' + i} opacity={0.22}><Card x={c.x} y={1330 + (i % 2) * 30} w={CW} h={CH} p={(i + 3) % 6} f={f} /></g>
        ))}
        {i0Shadow(d, dropY)}
        {WALL.map((c, i) => {
          const bob = i === DROP ? 0 : Math.sin(f / 22 + i * 1.7) * 5;
          return <Card key={i} x={c.x} y={c.y + bob + (i === DROP ? dropY : 0)} w={CW} h={CH} p={c.p} f={f + i * 9} glow={i === DROP ? Math.max(retLock - 0.6, 0) * 2.5 : 0} />;
        })}
        {links.map(([a, b], i) => {
          const [x1, y1] = ctr(a);
          const [x2, y2] = ctr(b);
          const k = clamp01(threads * links.length - i);
          if (k <= 0) return null;
          const pulse = 0.7 + 0.3 * Math.sin(f / 5 + i);
          return <line key={'t' + i} x1={x1} y1={y1} x2={lerp(x1, x2, k)} y2={lerp(y1, y2, k)} stroke={TEAL} strokeWidth={7} strokeLinecap="round" opacity={pulse} />;
        })}
        <Reticle x={retX} y={retY + (retX === d.x ? dropY : 0)} w={CW} h={CH} f={f} lock={retLock} />
        {stamp > 0 && (
          <g transform={`translate(540, 690) rotate(-8) scale(${lerp(1.6, 1, stamp)})`} opacity={stamp}>
            <rect x={-375} y={-62} width={750} height={124} rx={12} fill="rgba(13,27,36,0.82)" stroke={AMBER} strokeWidth={8} />
            <text x={0} y={22} fontFamily="'DejaVu Sans Mono', monospace" fontSize={54} fontWeight={800} fill={AMBER} textAnchor="middle" letterSpacing={3}>RESEARCH FRAMEWORK</text>
          </g>
        )}
      </g>
      <Chip x={540} y={1060} text="ACM JOURNAL PAPER" k={journal * (1 - ramp(f, from + dur - sec(0.4), 0.3))} anchor="middle" />
      <Chip x={540} y={1060} text="TESTED ON LEO NETWORK DATA" k={leo} anchor="middle" size={32} />
    </Frame>
  );
};

const i0Shadow = (d: {x: number; y: number}, dropY: number) =>
  dropY < -2 ? <rect x={d.x + 10} y={d.y + 14} width={CW - 20} height={CH - 10} rx={12} fill="#000" opacity={0.25 * (-dropY / 70)} /> : null;

const V1Wall: React.FC<Props> = ({film, shot, frame}) => <WallView film={film} f={frame} mode="open" from={shot.from} dur={shot.dur} />;
export default V1Wall;
