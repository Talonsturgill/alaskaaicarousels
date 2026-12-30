import React from 'react';
import {EASE, clamp01, sec} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, SANS, Bulb, Wire, Tile, TableTop, Planner, Arm, House, armPts, wf, landK, fromK, Tag} from './V1Kit';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// s1b: close on the dark stretch of the model grid. The planner's hand sets a power block on one bus on
// "add", the dark bulbs beside it come back on one by one, and the blackout risk bar dips on "drop".
const NODES: [number, number][] = [[60, 760], [250, 730], [450, 712], [650, 712], [850, 730], [1040, 760]];
const V1Hand: React.FC<Props> = ({film, shot, frame}) => {
  const f = frame;
  const add = wf(film, 'l1', 'add');
  const drop = wf(film, 'l1', 'shifts');
  const reach = EASE.inOut(clamp01((f - shot.from) / Math.max(1, add - shot.from)));
  const lift = EASE.standard(clamp01((f - add - sec(0.35)) / sec(0.6)));
  const tx = 450, ty = 650;
  // the planner leans in from behind the table: shoulder, elbow and hand are his, never an arm from off frame
  const PX = 300, PY = 560, PS = 1.6;
  const shx = PX + 58 * PS, shy = PY - 150 * PS;
  const hx = 540 + (tx + 20 - 540) * reach + lift * 150, hy = 470 + (ty - 40 - 470) * reach - lift * 150;
  const A = armPts(shx, shy, hx, hy, 170, 165, -1);
  const placed = f >= add;
  const relight = (i: number) => (i === 0 || i === 5) ? 1 : landK(f, add + sec(0.12 * Math.abs(i - 2)), 0.25);
  const bar = 1 - 0.32 * landK(f, drop, 0.35);
  const squash = placed ? 1 + 0.12 * (1 - landK(f, add, 0.2)) : 1;
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'hidden'}}>
      <svg width={1080} height={1920}>
        <rect x={0} y={0} width={1080} height={1920} fill={C.night} />
        <rect x={0} y={0} width={1080} height={420} fill={C.wall} />
        <Planner x={PX} y={PY} s={PS} f={f} look={1} hideR armL={[-15, -25]} brow={2 * (1 - relight(3))} />
        <TableTop y={420} />
        <Wire x1={650} y1={712} x2={700} y2={575} f={f} w={10} on={relight(3)} />
        <Wire x1={850} y1={730} x2={905} y2={590} f={f} w={10} on={relight(4)} />
        <House x={700} y={585} s={1.5} on={relight(3)} />
        <House x={905} y={600} s={1.5} on={relight(4)} />
        {NODES.slice(1).map((p, i) => <Wire key={i} x1={NODES[i][0]} y1={NODES[i][1]} x2={p[0]} y2={p[1]} f={f} w={16} on={Math.min(relight(i), relight(i + 1))} />)}
        {NODES.map(([x, y], i) => <Bulb key={i} x={x} y={y} r={36} f={f} seed={i + 7} on={relight(i)} />)}
        {placed ? <g transform={`translate(${tx} ${ty}) scale(${2.2 * squash} ${2.2 / squash})`}><Tile x={0} y={0} f={f} /></g> : null}
        <g>
          {!placed ? <g transform={`translate(${A.hx - 20} ${A.hy + 40}) scale(2.2)`}><Tile x={0} y={0} f={f} /></g> : null}
          <Arm sx={A.sx} sy={A.sy} ex={A.ex} ey={A.ey} hx={A.hx} hy={A.hy} w={54} grip={placed ? 0 : 1} />
        </g>
        <g>
          <rect x={150} y={900} width={780} height={190} rx={12} fill="rgba(14,20,34,0.85)" />
          <text x={180} y={968} fontFamily={SANS} fontSize={52} fontWeight={800} fill={C.paper}>BLACKOUT RISK</text>
          <rect x={180} y={1000} width={720} height={56} rx={8} fill="#2c3448" />
          <rect x={180} y={1000} width={720 * bar} height={56} rx={8} fill={C.red} />
        </g>
      <Tag />
      </svg>
    </div>
  );
};
export default V1Hand;
