// s4a: overhead site plan (illustrative). Reactor power traces toward the base grid on "power",
// the steam line follows on "steam", and both start flowing on "run".
import React from 'react';
import {W, H} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, prog, push} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// route from reactor site (top right) down to the base grid tie-in (bottom left), along roads
const PTS: [number, number][] = [[840, 480], [840, 640], [520, 640], [520, 900], [240, 900]];
const segLen = (p: [number, number][]) => p.slice(1).reduce((a, q, i) => a + Math.hypot(q[0] - p[i][0], q[1] - p[i][1]), 0);
const pathOf = (p: [number, number][], dx = 0, dy = 0) => p.map((q, i) => `${i ? 'L' : 'M'} ${q[0] + dx} ${q[1] + dy}`).join(' ');
const pointAt = (p: [number, number][], d: number, dx = 0, dy = 0): [number, number] => {
  for (let i = 1; i < p.length; i++) {
    const L = Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]);
    if (d <= L) {
      const u = d / L;
      return [p[i - 1][0] + (p[i][0] - p[i - 1][0]) * u + dx, p[i - 1][1] + (p[i][1] - p[i - 1][1]) * u + dy];
    }
    d -= L;
  }
  const q = p[p.length - 1];
  return [q[0] + dx, q[1] + dy];
};
const LEN = segLen(PTS);

const V2Route: React.FC<Props> = ({film, shot, frame}) => {
  const fPow = at(film, shot.line_id, 'power');
  const fSteam = at(film, shot.line_id, 'steam');
  const fRun = at(film, shot.line_id, 'run');
  const pw = prog(frame, fPow, 0.6, -0.1);
  const st = prog(frame, fSteam, 0.6, -0.1);
  const run = prog(frame, fRun, 0.2, 0);
  const s = push(frame, shot.from, shot.dur, 0.05);
  const ox = 540, oy = 700;
  return (
    <div style={{position: 'absolute', inset: 0, background: '#e4e9ee'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* snow ground, roads, buildings: an illustrative plan, not a survey */}
          <rect x={0} y={300} width={W} height={820} fill="#eef2f5" />
          {[[0, 640, W, 640], [0, 900, W, 900], [520, 300, 520, 1120], [840, 300, 840, 1120], [200, 300, 200, 1120]].map(([a, b, c, d], i) => (
            <line key={i} x1={a} y1={b} x2={c} y2={d} stroke="#c3ccd5" strokeWidth={34} />
          ))}
          {[[260, 360, 200, 200], [580, 700, 200, 150], [260, 700, 200, 150], [580, 960, 200, 130], [880, 700, 160, 150]].map(([x, y, w, h], i) => (
            <rect key={i} x={x} y={y} width={w} height={h} fill="#cfd6dd" stroke="#b3bdc7" strokeWidth={3} />
          ))}
          {/* reactor site */}
          <g transform="translate(840 480)">
            <polygon points="0,-70 61,-35 61,35 0,70 -61,35 -61,-35" fill="#0b1520" stroke={C.reactor} strokeWidth={6} strokeDasharray="16 10" />
            <text x={0} y={14} textAnchor="middle" fill={C.reactor} fontFamily={MONO} fontSize={34}>SMR</text>
          </g>
          <text x={840} y={380} textAnchor="middle" fill="#0b4a5a" fontFamily={MONO} fontSize={44}>REACTOR SITE</text>
          {/* base grid tie-in */}
          <rect x={150} y={850} width={100} height={100} rx={10} fill="#0b1520" stroke={C.coal} strokeWidth={6} />
          <text x={200} y={1010} textAnchor="middle" fill="#6a3a10" fontFamily={MONO} fontSize={44}>BASE GRID</text>
          {/* power line */}
          <path d={pathOf(PTS, -12, -12)} fill="none" stroke={C.reactor} strokeWidth={12} strokeLinejoin="round"
            strokeDasharray={`${LEN * pw} ${LEN * 2}`} />
          {/* steam line */}
          <path d={pathOf(PTS, 12, 12)} fill="none" stroke="#7d8a96" strokeWidth={16} strokeLinejoin="round"
            strokeDasharray={`${LEN * st} ${LEN * 2}`} />
          <path d={pathOf(PTS, 12, 12)} fill="none" stroke="#ffffff" strokeWidth={8} strokeLinejoin="round"
            strokeDasharray={`${LEN * st} ${LEN * 2}`} />
          {/* flow on "run" */}
          {run > 0 && [0, 1, 2, 3, 4, 5].map((i) => {
            const d = ((frame - fRun) * 9 + i * (LEN / 6)) % LEN;
            const [x1, y1] = pointAt(PTS, d, -12, -12);
            const [x2, y2] = pointAt(PTS, (d + LEN / 12) % LEN, 12, 12);
            return (
              <g key={i} opacity={run}>
                <circle cx={x1} cy={y1} r={11} fill="#0c8fb0" />
                <circle cx={x2} cy={y2} r={13} fill="#ffffff" stroke="#7d8a96" strokeWidth={3} />
              </g>
            );
          })}
          {/* legend */}
          <g opacity={pw}>
            <rect x={120} y={1040} width={40} height={12} fill={C.reactor} />
            <text x={172} y={1060} fill="#0b4a5a" fontFamily={MONO} fontSize={44}>POWER</text>
          </g>
          <g opacity={st}>
            <rect x={440} y={1040} width={40} height={14} fill="#ffffff" stroke="#7d8a96" strokeWidth={3} />
            <text x={492} y={1060} fill="#3d4a56" fontFamily={MONO} fontSize={44}>STEAM</text>
          </g>
        </g>
        <text x={80} y={1105} textAnchor="start" fill="#5d6b78" fontFamily={MONO} fontSize={30}>ILLUSTRATIVE LAYOUT</text>
      </svg>
    </div>
  );
};
export default V2Route;
