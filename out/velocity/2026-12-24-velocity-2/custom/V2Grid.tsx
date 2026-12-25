// s3b: the call's new pieces on the base grid schematic (illustrative). The battery drops in on "storage"
// with its inverter building, the microgrid loop closes around plant, reactor and battery on "microgrid",
// the SCADA screen takes the loop on "SCADA" and its plain expansion (C34, the record's own words) opens under it.
// Round 3: every label on a solid dark plate, light text (T5); the inverter building is drawn, not a grey block.
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, pop, prog, push, tag, bgOf, sweep, plate, PLATE} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const T = 440, B = 660, L = 280, R = 740;
const LOOP = `M ${L} ${T} L ${R} ${T} L ${R} ${B} L ${L} ${B} Z`;
const LOOP_LEN = 2 * ((R - L) + (B - T));

const Node: React.FC<{x: number; y: number; w: number; color: string; label: string; dashed?: boolean; o?: number; dy?: number}> =
  ({x, y, w, color, label, dashed, o = 1, dy = 0}) => (
    <g opacity={o} transform={`translate(0 ${dy})`}>
      <rect x={x - w / 2} y={y - 50} width={w} height={100} rx={14} fill={PLATE} stroke={color} strokeWidth={6}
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
  const sc = prog(frame, fSca, 0.3, -0.1);
  const s = push(frame, shot.from, shot.dur, 0.04);
  const ox = 510, oy = 600;
  const pulse = (frame * 0.02) % 1;
  const per = 2 * (R - L) + 2 * (B - T);
  const d = pulse * per;
  const px = d < R - L ? L + d : d < R - L + B - T ? R : d < 2 * (R - L) + B - T ? R - (d - (R - L) - (B - T)) : L;
  const py = d < R - L ? T : d < R - L + B - T ? T + (d - (R - L)) : d < 2 * (R - L) + B - T ? B : B - (d - 2 * (R - L) - (B - T));
  const bo = clamp01(bat * 1.4);
  return (
    <div style={bgOf('#1a4f86', '#0a2240')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {sweep(frame)}
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {Array.from({length: 9}, (_, i) => (
            <line key={`v${i}`} x1={130 + i * 95} y1={380} x2={130 + i * 95} y2={1080} stroke={C.grid} strokeWidth={1.5} />
          ))}
          <path d={LOOP} fill="none" stroke={C.battery} strokeWidth={10} strokeDasharray={`${LOOP_LEN * ring} ${LOOP_LEN}`} />
          {ring >= 1 ? <circle r={14} fill={C.battery} cx={px} cy={py} /> : null}
          <Node x={L} y={T} w={300} color={C.coal} label="COAL" />
          <Node x={R} y={T} w={300} color={C.reactor} label="SMR" dashed />
          <Node x={L} y={B} w={300} color={C.battery} label="BATTERY" o={bo} dy={(1 - bat) * -120} />
          {/* the inverter building beside the battery: a small shed, AC wave in, DC bar out */}
          <g opacity={bo}>
            <line x1={190} y1={710} x2={190} y2={748} stroke={C.battery} strokeWidth={6} />
            <path d="M 130 770 L 190 735 L 250 770 Z" fill="#3c4f63" stroke="#c9d6e2" strokeWidth={3} />
            <rect x={136} y={770} width={108} height={58} fill="#2b3a4a" stroke="#c9d6e2" strokeWidth={3} />
            <path d="M 148 792 q 9 -12 18 0 t 18 0" fill="none" stroke={C.scada} strokeWidth={4} />
            <line x1={200} y1={792} x2={232} y2={792} stroke={C.battery} strokeWidth={4} />
            <line x1={200} y1={804} x2={232} y2={804} stroke={C.battery} strokeWidth={4} strokeDasharray="7 5" />
          </g>
          <Node x={R} y={B} w={300} color={C.scada} label="SCADA" o={sc} />
          <line x1={880} y1={710} x2={880} y2={860} stroke={C.scada} strokeWidth={5} opacity={sc} />
        </g>
        {tag()}
        {plate('mg', 510, 575, 'MICROGRID', 64, {anchor: 'middle', fill: C.battery, opacity: ring})}
        {plate('inv', 272, 812, '+ INVERTER BLDG', 64, {fill: '#e8eef5', opacity: bat})}
        {/* SCADA, spelled out as the record spells it (C34) */}
        <g opacity={sc} transform={`translate(0 ${(1 - sc) * 24})`}>
          <rect x={120} y={860} width={780} height={236} rx={12} fill={PLATE} stroke={C.scada} strokeWidth={3} />
          <text x={140} y={925} fill={C.scada} fontFamily={MONO} fontSize={64}>SUPERVISORY CONTROL</text>
          <text x={140} y={1000} fill={C.scada} fontFamily={MONO} fontSize={64}>AND DATA</text>
          <text x={140} y={1075} fill={C.scada} fontFamily={MONO} fontSize={64}>ACQUISITION</text>
        </g>
      </svg>
    </div>
  );
};
export default V2Grid;
