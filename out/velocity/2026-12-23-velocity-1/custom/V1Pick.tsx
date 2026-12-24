import React from 'react';
import {EASE, FPS, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World, screenOf, target} from '../World';
import type {RScene} from '../World';
import {Tag, ws} from './V1Card';

// 2026-12-23-velocity-1, round 2, s5a. E2 camera reveal: the shot opens close on a table heaped with
// statewide entries, then the camera pulls back and over to the governor's office official on
// "governor's". He lifts ONE card on "pick", and the Alaska outline draws on the wall on "statewide".

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Entry: React.FC<{c: string; r: number}> = ({c, r}) => (
  <g transform={`rotate(${r})`}>
    <rect x={-60} y={-84} width={120} height={168} rx={5} fill="#f4efe4" stroke="#cfc6b3" strokeWidth={2} />
    <rect x={-50} y={-74} width={100} height={92} fill={c} />
    <path d="M-50,18 L-20,-28 L4,-6 L26,-38 L50,-2 L50,18 Z" fill="#e8eef6" />
  </g>
);

const COLORS = ['#2b3f6b', '#1f4a36', '#5a6f98', '#7a3b2e', '#2f5d6b', '#40306b'];

const V1Pick: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const t = frame / FPS;
  const s0 = shot.from / FPS;
  const tg = ws(film, 'l5', "governor's");
  const tp = ws(film, 'l5', 'pick');
  // the reveal: from the heap (lower left, 1.7x) back to the official, peaking on "governor's"
  const rv = EASE.inOut(clamp01((t - (tg - 0.55)) / 0.75));
  const z = lerp(2.6, 1.5, rv);
  const fx = lerp(300, 485, rv), fy = lerp(1215, 790, rv);
  const drift = Math.sin(t * 0.9) * 4;
  const hp = target(scene, 'actor:o.hand', frame, film);
  const hs = hp ? screenOf(hp, 1, cam, shot.angle) : [700, 600];
  const lift = EASE.decel(clamp01((t - (tp - 0.2)) / 0.3));
  const cardX = lerp(420, hs[0], lift), cardY = lerp(1185, hs[1] - 70, lift);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: '#20160f'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H,
        transform: `translate(${540 - fx * z + drift}px, ${700 - fy * z}px) scale(${z})`, transformOrigin: '0 0'}}>
        <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} />
        <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
          {/* the table of entries in the foreground */}
          <rect x={-200} y={1080} width={1480} height={40} fill="#6b4a2f" />
          <rect x={-200} y={1120} width={1480} height={800} fill="#4a3322" />
          {/* statewide entries heaped over the whole table, in front of him, none above the table edge */}
          {Array.from({length: 64}).map((_, i) => {
            const row = Math.floor(i / 8);
            const y = 1190 + row * 66 + ((i * 37) % 30);
            const x = 60 + ((i * 131 + row * 47) % 840);
            const sc = 1 + row * 0.07;
            return (
              <g key={i} transform={`translate(${x} ${y}) scale(${sc})`}>
                <Entry c={COLORS[(i * 5) % COLORS.length]} r={((i * 53) % 50) - 25} />
              </g>
            );
          })}
          <g transform={`translate(${cardX} ${cardY}) scale(${lerp(1, 1.35, lift)})`}>
            <Entry c="#2b3f6b" r={lerp(8, 0, lift)} />
            <path d="M-46,-50 Q0,-74 46,-56" fill="none" stroke="#57d68d" strokeWidth={8} strokeLinecap="round" opacity={0.8} />
          </g>
        </svg>
      </div>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}><Tag x={130} /></svg>
    </div>
  );
};
export default V1Pick;
