import React from 'react';
import {EASE, H, W, clamp01, resolveAt, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import {World, screenOf} from '../World';
import type {RScene} from '../World';
import {SETS} from '../sets/sets';
import {SERIF} from '../props/props';

// 2026-12-23-velocity-3, s1b, s3a, s4a. The South Terminal checkpoint at Anchorage: a glass curtain
// wall over the ramp with the Chugach behind it, a terrazzo floor, the queue stanchions, and the
// CLEAR pod drawn in world space (x 680 on the floor) so it moves with the camera. The screen idles
// blue, runs its scan after "prove" and goes green on "check". This file also registers the two
// sets this edition draws in (v3airport, v3panel) and the 56 px ILLUSTRATION tag every shot carries.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// Set coordinates are the wall layer's own: the actors' feet meet it at about y 290, the frame's top
// reaches about y -1000 on a wide and y -600 on a medium (measured on a debug grid). Everything is drawn
// in that one layer, behind the actors.
const FEET = 290;
const airport = ({f}: {f: number; angle: string; args: any; uid: string}) => {
  const mull = Array.from({length: 13}, (_, i) => -560 + i * 220);
  const blink = (i: number) => (Math.floor((f + i * 11) / 18) % 3 === 0 ? 1 : 0.35);
  return [
    {id: 'terminal', z: 0.8, node: (
      <g>
        <defs>
          <linearGradient id="v3sky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#1b2b4a" />
            <stop offset="0.5" stopColor="#4a5f86" />
            <stop offset="0.82" stopColor="#d99a6c" />
            <stop offset="1" stopColor="#e9c08f" />
          </linearGradient>
        </defs>
        <rect x={-900} y={-760} width={2900} height={680} fill="url(#v3sky)" />
        {/* the Chugach front range, snow on the ridges */}
        <path d="M -900 -120 L -620 -300 L -460 -220 L -260 -380 L -80 -250 L 100 -420 L 270 -270 L 440 -400 L 620 -260 L 800 -430 L 980 -280 L 1180 -380 L 1500 -240 L 2000 -300 L 2000 -60 L -900 -60 Z" fill="#46597a" />
        <path d="M -260 -380 L -190 -335 L -220 -320 L -140 -300 L -330 -335 Z M 100 -420 L 160 -375 L 120 -365 L 200 -340 L 40 -380 Z M 440 -400 L 500 -355 L 460 -350 L 530 -325 L 390 -360 Z M 800 -430 L 870 -385 L 830 -375 L 900 -350 L 750 -390 Z" fill="#e7edf5" opacity={0.85} />
        <rect x={-900} y={-90} width={2900} height={90} fill="#2c3646" />
        {/* a parked jet's tail and the jet bridge on the ramp */}
        <path d="M -40 -90 L 0 -250 L 50 -250 L 66 -90 Z" fill="#dfe4ea" />
        <path d="M 0 -250 L 50 -250 L 55 -205 L 5 -205 Z" fill="#2f5f9e" />
        <rect x={80} y={-150} width={340} height={46} fill="#7c8796" />
        <rect x={390} y={-165} width={56} height={90} fill="#6b7584" />
        {Array.from({length: 14}, (_, i) => <circle key={i} cx={-700 + i * 190} cy={-40} r={5} fill="#ffd27a" opacity={blink(i)} />)}
        {/* glass tint, mullions, transoms and reflections */}
        <rect x={-900} y={-760} width={2900} height={760} fill="#9fc3e0" opacity={0.1} />
        {mull.map((x) => <rect key={x} x={x - 9} y={-760} width={18} height={760} fill="#2a3442" />)}
        <rect x={-900} y={-520} width={2900} height={12} fill="#2a3442" />
        {mull.map((x, i) => <path key={i} d={`M ${x + 40} -740 L ${x + 90} -740 L ${x + 30} -20 L ${x - 20} -20 Z`} fill="#fff" opacity={0.05} />)}
        {/* the ceiling with its recessed lights */}
        <rect x={-900} y={-1600} width={2900} height={840} fill="#3a4350" />
        <rect x={-900} y={-780} width={2900} height={24} fill="#202833" />
        {Array.from({length: 13}, (_, i) => <ellipse key={i} cx={-700 + i * 220} cy={-830} rx={56} ry={12} fill="#fff6dc" opacity={0.85} />)}
        <g transform="translate(-360 40)">{/* a hanging wayfinding sign with pictograms only: a walking traveler and an arrow */}
        <rect x={420} y={-756} width={8} height={60} fill="#202833" />
        <rect x={812} y={-756} width={8} height={60} fill="#202833" />
        <rect x={380} y={-700} width={480} height={110} rx={10} fill="#1d2733" stroke="#f2c14e" strokeWidth={4} />
        <circle cx={470} cy={-672} r={12} fill="#f2c14e" />
        <path d="M 470 -658 L 462 -628 L 446 -604 M 466 -638 L 486 -604 M 468 -652 L 448 -638 M 470 -652 L 492 -642" stroke="#f2c14e" strokeWidth={9} strokeLinecap="round" fill="none" />
        <path d="M 560 -645 L 780 -645 M 740 -678 L 784 -645 L 740 -612" stroke="#f2c14e" strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>
        {/* the low wall under the glass */}
        <rect x={-900} y={0} width={2900} height={FEET - 40} fill="#c3c9d1" />
        <rect x={-900} y={0} width={2900} height={14} fill="#8d96a2" />
        {Array.from({length: 15}, (_, i) => <rect key={i} x={-800 + i * 200} y={14} width={4} height={FEET - 54} fill="#aab2bc" />)}
        {/* the terrazzo floor the travelers stand on */}
        <rect x={-900} y={FEET - 40} width={2900} height={1600} fill="#b8bdc4" />
        {Array.from({length: 20}, (_, i) => <line key={i} x1={540 + (i - 10) * 110} y1={FEET - 40} x2={540 + (i - 10) * 380} y2={FEET + 1200} stroke="#a3a9b1" strokeWidth={3} />)}
        {Array.from({length: 7}, (_, i) => <line key={i} x1={-900} y1={FEET + i * i * 30} x2={2000} y2={FEET + i * i * 30} stroke="#a3a9b1" strokeWidth={3} />)}
        {Array.from({length: 160}, (_, i) => <circle key={i} cx={-500 + ((i * 397) % 2100)} cy={FEET - 30 + ((i * 211) % 1100)} r={3} fill={i % 3 ? '#8f959d' : '#e4e7ea'} />)}
        <rect x={-900} y={FEET - 40} width={2900} height={110} fill="#9fc3e0" opacity={0.16} />
        {/* travelers crossing the far side of the hall with roll-aboards, no faces, no lettering */}
        {[0, 1, 2, 3, 4].map((i) => {
          const sp = [2.6, -3.4, 2.1, -2.8, 3.1][i];
          const span = 2600;
          const x = -900 + ((((f * sp + i * 640) % span) + span) % span);
          const s = [0.55, 0.5, 0.6, 0.48, 0.52][i];
          const by = 230;
          const step = Math.sin(f / 4 + i) * 14;
          const c = ['#4b5a6e', '#6a5a52', '#3f4f63', '#5b6b5e', '#56506b'][i];
          const d = sp > 0 ? 1 : -1;
          return (
            <g key={'w' + i} transform={`translate(${x} ${by}) scale(${s * d} ${s})`} opacity={0.8}>
              <rect x={-38} y={-430} width={76} height={230} rx={30} fill={c} />
              <circle cx={0} cy={-480} r={40} fill="#3a3f48" />
              <path d={`M -20 -205 L ${-20 - step} 0 M 20 -205 L ${20 + step} 0`} stroke="#2a2f38" strokeWidth={26} strokeLinecap="round" />
              <rect x={-150} y={-150} width={80} height={140} rx={12} fill="#2f3b4c" />
              <path d="M -70 -150 L -40 -260" stroke="#2f3b4c" strokeWidth={8} />
              <circle cx={-130} cy={0} r={10} fill="#222" /><circle cx={-90} cy={0} r={10} fill="#222" />
            </g>
          );
        })}
      </g>)},
  ];
};

const panel = ({f}: {f: number; angle: string; args: any; uid: string}) => [
  {id: 'panel', z: 0.8, node: (
    <g>
      <defs>
        <radialGradient id="v3panel" cx="0.5" cy="0.4" r="0.7">
          <stop offset="0" stopColor="#1e3150" />
          <stop offset="1" stopColor="#0b121d" />
        </radialGradient>
      </defs>
      <rect x={-800} y={-400} width={2700} height={2800} fill="url(#v3panel)" />
      {Array.from({length: 30}, (_, i) => <rect key={i} x={-600 + i * 80} y={-400} width={1} height={2800} fill="#3b5a86" opacity={0.25} />)}
      {Array.from({length: 40}, (_, i) => <rect key={i} x={-800} y={-400 + i * 80} width={2700} height={1} fill="#3b5a86" opacity={0.25} />)}
      <rect x={-800} y={-400} width={2700} height={2800} fill="#7fb0ff" opacity={0.02 + 0.015 * Math.sin(f / 9)} />
    </g>)},
];

(SETS as any).v3airport = airport;
(SETS as any).v3panel = panel;

export const inSet = (scene: RScene, set: string): RScene => ({...scene, spec: {...scene.spec, set}} as RScene);

// The house tag at 56 px (the kit's own chip draws 20 px, under the 48 px floor), right edge at x 900.
export const IllTag: React.FC = () => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, zIndex: 60}}>
    <rect x={480} y={222} width={420} height={78} rx={12} fill="#0A1418" opacity={0.8} />
    <text x={880} y={280} textAnchor="end" fontFamily="'JetBrains Mono', monospace" fontWeight={700} fontSize={56} fill="#F2A93B">ILLUSTRATION</text>
  </svg>
);


// Light from the terminal's glass wall falling across the counter: wide soft bands drifting right,
// so the dark counter shots keep breathing and carry the hall's window into the close-ups.
export const CounterLight: React.FC<{frame: number}> = ({frame}) => (
  <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
    {[0, 1, 2, 3].map((i) => {
      const x = -700 + ((frame * 7 + i * 620) % 2480);
      return <path key={i} d={`M ${x} -100 L ${x + 260} -100 L ${x + 760} 2020 L ${x + 500} 2020 Z`} fill="#cfe3ff" opacity={0.085} />;
    })}
  </svg>
);

export const POD_X = 680;

const V3Pod: React.FC<Props> = ({film, shot, frame, cam, scene}) => {
  const [x0, y0] = screenOf([POD_X, 0], 1, cam, shot.angle);
  const [x1] = screenOf([POD_X + 100, 0], 1, cam, shot.angle);
  const k = Math.abs(x1 - x0) / 100;
  const dir = x1 > x0 ? 1 : -1;
  const tProve = resolveAt({line: 'l3', word: 'prove'}, film.timing);
  const tCheck = resolveAt({line: 'l4', word: 'check'}, film.timing);
  const run = clamp01((frame - tProve) / sec(0.3));
  const ok = EASE.decel(clamp01((frame - tCheck) / sec(0.25)));
  const scan = ((((frame - tProve) % 24) + 24) % 24) / 24;
  const glow = 0.6 + 0.25 * Math.sin(frame / 6);
  const screen = ok > 0.5 ? '#2fbf7a' : run > 0 ? '#5fc4ff' : '#3a78c8';
  return (
    <>
      <World sc={inSet(scene, 'v3airport')} f={frame} cam={cam} angle={shot.angle} film={film} />
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0, zIndex: 40}}>
        {/* the queue behind the pod: stanchions and a blue belt, no lettering */}
        {[0, 1, 2, 3].map((i) => {
          const [sx, sy] = screenOf([POD_X + 170 + i * 130, 0], 1, cam, shot.angle);
          const [sx2] = screenOf([POD_X + 300 + i * 130, 0], 1, cam, shot.angle);
          return (
            <g key={i}>
              <rect x={sx - 6 * k} y={sy - 200 * k} width={12 * k} height={200 * k} fill="#8a96a3" />
              <ellipse cx={sx} cy={sy} rx={30 * k} ry={8 * k} fill="#5d6772" />
              {i < 3 && <rect x={Math.min(sx, sx2)} y={sy - 185 * k} width={Math.abs(sx2 - sx)} height={10 * k} fill="#2f4f86" />}
            </g>
          );
        })}
        <g transform={`translate(${x0} ${y0}) scale(${k * dir} ${k})`}>
          <ellipse cx={0} cy={0} rx={130} ry={18} fill="#000" opacity={0.3} />
          <rect x={-75} y={-600} width={150} height={600} rx={26} fill="#e9edf2" stroke="#b8c1cc" strokeWidth={4} />
          <path d="M -75 -530 L -75 -574 Q -75 -600 -49 -600 L 49 -600 Q 75 -600 75 -574 L 75 -530 Z" fill="#173e86" />
          <rect x={-58} y={-505} width={116} height={190} rx={14} fill={screen} opacity={glow + 0.15} />
          {run > 0 && ok < 0.5 && <rect x={-58} y={-505 + scan * 186} width={116} height={4} fill="#fff" opacity={0.8} />}
          {ok > 0.5 && <path d="M -30 -410 L -8 -385 L 34 -435" stroke="#fff" strokeWidth={10} fill="none" strokeLinecap="round" />}
          <circle cx={0} cy={-285} r={14} fill="#1d2733" />
          <rect x={-60} y={-230} width={120} height={14} rx={7} fill="#9aa6b3" />
          <rect x={-48} y={-150} width={96} height={60} rx={8} fill="#cfd6de" />
        </g>
        {/* the logo is drawn upright even on the reverse angle */}
        <text x={x0} y={y0 - 552 * k} textAnchor="middle" fontFamily={SERIF} fontWeight={700} fontSize={34 * k} fill="#ffffff">CLEAR+</text>
      </svg>
      <IllTag />
    </>
  );
};
export default V3Pod;
