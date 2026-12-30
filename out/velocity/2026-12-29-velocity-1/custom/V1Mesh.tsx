import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, Model, Planner, Arm, armPts, wf, landK, fromK, pulse, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s5a and s5b: a separate card with a meshed 800-bus grid (drawn as a small illustrative mesh, never the
// table's chain). s5a: the planner sets the card down on "separate", the mesh lights on "grid".
// s5b: the graph model reads the mesh on "learned", one outage's cost swells on "bad", 0.94 lands on "nine".
const COLS = 6, ROWS = 5;
const node = (i: number, j: number, ox: number, oy: number, sx: number, sy: number): [number, number] =>
  [ox + i * sx + (j % 2) * sx * 0.35 + Math.sin(i * 2.1 + j) * 8, oy + j * sy + Math.cos(i + j * 1.7) * 8];

const Mesh: React.FC<{f: number; ox: number; oy: number; sx: number; sy: number; lit: number; sweep: number; hot: number}> = ({f, ox, oy, sx, sy, lit, sweep, hot}) => {
  const els: React.ReactNode[] = [];
  for (let j = 0; j < ROWS; j++) for (let i = 0; i < COLS; i++) {
    const a = node(i, j, ox, oy, sx, sy);
    const on = lit * (sweep >= 1 ? 1 : clamp01(sweep * (COLS + 2) - i));
    const nb: [number, number][] = [[i + 1, j], [i, j + 1], [i + 1, j + 1]];
    nb.forEach(([ii, jj], k) => {
      if (ii >= COLS || jj >= ROWS || (k === 2 && (i + j) % 2)) return;
      const b = node(ii, jj, ox, oy, sx, sy);
      els.push(<line key={`e${i}-${j}-${k}`} x1={a[0]} y1={a[1]} x2={b[0]} y2={b[1]} stroke={C.violet} strokeWidth={4} opacity={0.35 + 0.5 * on} />);
    });
  }
  for (let j = 0; j < ROWS; j++) for (let i = 0; i < COLS; i++) {
    const a = node(i, j, ox, oy, sx, sy);
    const on = lit * (sweep >= 1 ? 1 : clamp01(sweep * (COLS + 2) - i));
    els.push(<circle key={`n${i}-${j}`} cx={a[0]} cy={a[1]} r={11 + 4 * on * pulse(f, i * 3 + j)} fill={on > 0.3 ? '#d9ccff' : '#5d5680'} />);
  }
  if (hot > 0) {
    const c = node(2, 2, ox, oy, sx, sy);
    els.push(<circle key="hot" cx={c[0]} cy={c[1]} r={20 + 120 * hot} fill={C.red} opacity={0.38} />);
    els.push(<circle key="hot2" cx={c[0]} cy={c[1]} r={18 + 10 * hot} fill={C.red} />);
  }
  return <g>{els}</g>;
};

const V1Mesh: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const wide = shot.shot_id === 's5a';
  const sep = wf(film, 'l5', 'separate');
  const grid = wf(film, 'l5', 'grid');
  if (wide) {
    // the planner slides the separate card across his table from his own side; it lands on "separate"
    const drop = EASE.inOut(clamp01((f - shot.from) / Math.max(1, sep - shot.from)));
    const lit = landK(f, grid, 0.3);
    const head = fromK(f, grid, 0.25);
    const dx = -520 * (1 - drop);
    const back = EASE.standard(clamp01((f - grid - sec(0.4)) / sec(0.5)));
    const hxT = Math.max(230, Math.min(380, 330 + dx + 40));
    const A = armPts(290, 520, hxT + (300 - hxT) * back, 720 + (600 - 720) * back, 110, 103, -1);
    return (
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
        <svg width={1080} height={1920}>
          <rect x={0} y={0} width={1080} height={1920} fill="#1e1a33" />
          <rect x={0} y={0} width={1080} height={640} fill="#2a2446" />
          <Planner x={220} y={700} s={1.2} f={f} look={1} hideR armL={[-15, -25]} />
          <rect x={0} y={640} width={1080} height={1280} fill="#4a3b5e" />
          <g transform={`translate(${dx} 0)`}>
            <rect x={330} y={700} width={640} height={400} rx={14} fill="#15122a" stroke={C.violet} strokeWidth={5} />
            <Mesh f={f} ox={380} oy={760} sx={100} sy={72} lit={lit} sweep={lit} hot={0} />
          </g>
          <Arm sx={A.sx} sy={A.sy} ex={A.ex} ey={A.ey} hx={A.hx} hy={A.hy} w={41} />
          <g opacity={head} transform={`translate(0 ${(1 - head) * 14})`}>
            <rect x={330} y={420} width={570} height={150} rx={10} fill={C.violet} />
            <text x={615} y={484} textAnchor="middle" fontFamily={SANS} fontSize={54} fontWeight={900} fill="#15122a">SEPARATE</text>
            <text x={615} y={548} textAnchor="middle" fontFamily={SANS} fontSize={54} fontWeight={900} fill="#15122a">800-BUS GRID</text>
          </g>
        <Tag />
          </svg>
      </div>
    );
  }
  const learned = wf(film, 'l5', 'learned');
  const bad = wf(film, 'l5', 'bad');
  const nine = wf(film, 'l5', 'nine');
  const reach = EASE.standard(clamp01((f - (learned - sec(0.25))) / sec(0.3)));
  const sweep = clamp01((f - learned) / sec(0.7));
  const hot = landK(f, bad, 0.4);
  const score = fromK(f, nine, 0.25);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill="#1e1a33" />
        <rect x={0} y={1060} width={1080} height={860} fill="#4a3b5e" />
        <rect x={390} y={320} width={510} height={780} rx={14} fill="#15122a" stroke={C.violet} strokeWidth={5} />
        <rect x={390} y={320} width={510} height={150} rx={14} fill={C.violet} />
        <text x={645} y={384} textAnchor="middle" fontFamily={SANS} fontSize={54} fontWeight={900} fill="#15122a">SEPARATE</text>
        <text x={645} y={446} textAnchor="middle" fontFamily={SANS} fontSize={54} fontWeight={900} fill="#15122a">800-BUS GRID</text>
        <Mesh f={f} ox={430} oy={540} sx={80} sy={78} lit={1} sweep={sweep} hot={hot} />
        <g opacity={score} transform={`translate(0 ${(1 - score) * 16})`}>
          <text x={645} y={1060} textAnchor="middle" fontFamily={SANS} fontSize={140} fontWeight={900} fill="#d9ccff">0.94</text>
        </g>
        <Model x={250} y={1060} s={1.3} f={f} color={C.violet} plate="GRAPH MODEL" lens={reach}
          armL={[-15, -20]} armR={[40 + 85 * reach, 30 - 40 * reach]} />
      <Tag />
      </svg>
    </div>
  );
};
export default V1Mesh;
