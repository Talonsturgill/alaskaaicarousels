import React from 'react';
import {EASE, H, W, clamp01, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World, screenOf} from '../World';
import type {RScene} from '../World';
import {MONO, SERIF} from '../props/props';

// 2026-12-23-velocity-3, s1b, s3a, s4a. The office set as the South Terminal checkpoint with a CLEAR
// pod drawn in world space (x 750 on the floor, y 0, z 1) so it moves with the camera. The screen idles blue,
// runs its scan after "prove" and goes green on "check".

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const V3Pod: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const [x0, y0] = screenOf([750, 0], 1, cam, shot.angle);
  const [x1] = screenOf([850, 0], 1, cam, shot.angle);
  const k = Math.abs(x1 - x0) / 100;
  const tProve = resolveAt({line: 'l3', word: 'prove'}, film.timing);
  const tCheck = resolveAt({line: 'l4', word: 'check'}, film.timing);
  const run = clamp01((frame - tProve) / sec(0.3));
  const ok = EASE.decel(clamp01((frame - tCheck) / sec(0.25)));
  const scan = ((frame - tProve) % 24) / 24;
  const glow = 0.6 + 0.25 * Math.sin(frame / 6);
  const screen = ok > 0.5 ? '#2fbf7a' : run > 0 ? '#5fc4ff' : '#3a78c8';
  return (
    <>
      <World sc={scene} f={frame} cam={cam} angle={shot.angle} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, zIndex: 40}}>
        {/* the security line behind the pod: stanchions and a belt, so the checkpoint reads */}
        {[0, 1, 2, 3].map((i) => {
          const [sx, sy] = screenOf([900 + i * 120, 0], 1, cam, shot.angle);
          return (
            <g key={i}>
              <rect x={sx - 6 * k} y={sy - 200 * k} width={12 * k} height={200 * k} fill="#8a96a3" />
              <ellipse cx={sx} cy={sy} rx={30 * k} ry={8 * k} fill="#5d6772" />
            </g>
          );
        })}
        {(() => {
          const [ax, ay] = screenOf([900, -180], 1, cam, shot.angle);
          const [bx] = screenOf([1260, -180], 1, cam, shot.angle);
          return <rect x={Math.min(ax, bx)} y={ay} width={Math.abs(bx - ax)} height={10 * k} fill="#2f4f86" opacity={0.85} />;
        })()}
        <g transform={`translate(${x0} ${y0}) scale(${k})`}>
          <ellipse cx={0} cy={0} rx={130} ry={18} fill="#000" opacity={0.3} />
          <rect x={-75} y={-560} width={150} height={560} rx={26} fill="#e9edf2" stroke="#b8c1cc" strokeWidth={4} />
          <rect x={-58} y={-520} width={116} height={190} rx={14} fill={screen} opacity={glow + 0.15} />
          {run > 0 && ok < 0.5 && <rect x={-58} y={-520 + scan * 186} width={116} height={4} fill="#fff" opacity={0.8} />}
          {ok > 0.5 && <path d="M -30 -425 L -8 -400 L 34 -450" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" />}
          <circle cx={0} cy={-300} r={14} fill="#1d2733" />
          <text x={0} y={-220} textAnchor="middle" fontFamily={SERIF} fontWeight={700} fontSize={36} fill="#173e86">CLEAR+</text>
          <rect x={-60} y={-180} width={120} height={14} rx={7} fill="#9aa6b3" />
        </g>
        {(() => {
          const [lx, ly] = screenOf([880, -640], 1, cam, shot.angle);
          if (lx - 160 * k < 0 || lx + 160 * k > W) return null;
          return (
            <g transform={`translate(${lx} ${ly}) scale(${k})`}>
              <rect x={-150} y={-46} width={300} height={70} rx={10} fill="#1d2733" opacity={0.85} />
              <text x={0} y={6} textAnchor="middle" fontFamily={MONO} fontSize={44} fill="#e8eef5">TSA NEXT</text>
            </g>
          );
        })()}
      </svg>
    </>
  );
};
export default V3Pod;
