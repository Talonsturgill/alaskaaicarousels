// s3b: the call's new pieces on the base grid schematic (illustrative). The battery drops in on "storage"
// beside its inverter building, the microgrid loop closes around plant, reactor and battery on "microgrid",
// the SCADA screen takes the loop on "SCADA".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, pop, prog, push, tag, bgOf, sweep} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const LOOP = 'M 280 520 L 740 520 L 740 900 L 280 900 Z';
const LOOP_LEN = 2 * (460 + 380);

const Node: React.FC<{x: number; y: number; w: number; color: string; label: string; dashed?: boolean; o?: number; dy?: number}> =
  ({x, y, w, color, label, dashed, o = 1, dy = 0}) => (
    <g opacity={o} transform={`translate(0 ${dy})`}>
      <rect x={x - w / 2} y={y - 55} width={w} height={110} rx={14} fill="#0b1520" stroke={color} strokeWidth={6}
        strokeDasharray={dashed ? '18 12' : undefined} />
      <text x={x} y={y + 22} textAnchor="middle" fill={color} fontFamily={MONO} fontSize={64}>{label}</text>
    </g>
  );

const V2Grid: React.FC<Props> = ({film, shot, frame}) => {
  const fSto = at(film, 'l3', 'storage');
  const fMic = at(film, 'l3', 'microgrid');
  const fSca = at(film, 'l3', 'scada');
  const bat = pop(prog(frame, fSto, 0.4, -0.12));
  const ring = prog(frame, fMic, 0.5, -0.2);
  const sc = prog(frame, fSca, 0.3, -0.05);
  const s = push(frame, shot.from, shot.dur, 0.04);
  const ox = 510, oy = 720;
  const pulse = (frame * 0.02) % 1;
  return (
    <div style={bgOf('#1a4f86', '#0a2240')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {Array.from({length: 9}, (_, i) => (
            <line key={`v${i}`} x1={130 + i * 95} y1={380} x2={130 + i * 95} y2={1080} stroke={C.grid} strokeWidth={1.5} />
          ))}
          <path d={LOOP} fill="none" stroke={C.battery} strokeWidth={10} strokeDasharray={`${LOOP_LEN * ring} ${LOOP_LEN}`} />
          {ring >= 1 ? (
            <circle r={14} fill={C.battery}
              cx={pulse < 0.27 ? 280 + 460 * (pulse / 0.27) : pulse < 0.5 ? 740 : pulse < 0.77 ? 740 - 460 * ((pulse - 0.5) / 0.27) : 280}
              cy={pulse < 0.27 ? 520 : pulse < 0.5 ? 520 + 380 * ((pulse - 0.27) / 0.23) : pulse < 0.77 ? 900 : 900 - 380 * ((pulse - 0.77) / 0.23)} />
          ) : null}
          <Node x={280} y={520} w={300} color={C.coal} label="COAL" />
          <Node x={740} y={520} w={300} color={C.reactor} label="SMR" dashed />
          <Node x={280} y={900} w={300} color={C.battery} label="BATTERY" o={clamp01(bat * 1.4)} dy={(1 - bat) * -120} />
          <g opacity={clamp01(bat * 1.4)}>
            <rect x={180} y={968} width={200} height={44} fill="#24323f" stroke={C.battery} strokeWidth={3} />
          </g>
          <Node x={740} y={900} w={300} color={C.scada} label="SCADA" o={sc} />
        </g>
        {sweep(frame)}
        {tag()}
        <text x={120} y={430} fill={C.battery} fontFamily={MONO} fontSize={64} opacity={ring}>MICROGRID</text>
        <text x={120} y={1105} fill={C.dim} fontFamily={MONO} fontSize={64} opacity={bat}>+ INVERTER BLDG</text>
      </svg>
    </div>
  );
};
export default V2Grid;
