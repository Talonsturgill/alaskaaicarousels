// s3b: the call's new pieces snap into the base grid schematic: battery storage drops in on "battery",
// the microgrid loop closes on "microgrid", the SCADA screen takes control on "SCADA".
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, at, pop, prog, push} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

// loop path through the four nodes
const LOOP = 'M 230 560 L 850 560 L 850 960 L 230 960 Z';
const LOOP_LEN = 2 * (620 + 400);

const Node: React.FC<{x: number; y: number; w: number; h: number; color: string; label: string; dashed?: boolean; o?: number; sub?: string}> =
  ({x, y, w, h, color, label, dashed, o = 1, sub}) => (
    <g opacity={o}>
      <rect x={x - w / 2} y={y - h / 2} width={w} height={h} rx={14} fill="#0b1520" stroke={color} strokeWidth={6}
        strokeDasharray={dashed ? '18 12' : undefined} />
      <text x={x} y={y + (sub ? -4 : 16)} textAnchor="middle" fill={color} fontFamily={MONO} fontSize={46}>{label}</text>
      {sub ? <text x={x} y={y + 46} textAnchor="middle" fill={color} fontFamily={MONO} fontSize={34} opacity={0.8}>{sub}</text> : null}
    </g>
  );

const V2Grid: React.FC<Props> = ({film, shot, frame}) => {
  const fBat = at(film, shot.line_id, 'battery');
  const fSto = at(film, shot.line_id, 'storage');
  const fMic = at(film, shot.line_id, 'microgrid');
  const fSca = at(film, shot.line_id, 'scada');
  const bat = pop(prog(frame, fBat, 0.45, -0.1));
  const inv = prog(frame, fSto, 0.3, 0);
  const ring = prog(frame, fMic, 0.55, -0.15);
  const sc = prog(frame, fSca, 0.3, -0.05);
  const s = push(frame, shot.from, shot.dur, 0.04);
  const ox = 540, oy = 760;
  const pulse = (frame * 0.025) % 1;
  return (
    <div style={{position: 'absolute', inset: 0, background: `radial-gradient(circle at 50% 45%, ${C.bg1}, ${C.bg0})`}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        {/* blueprint grid */}
        {Array.from({length: 19}, (_, i) => (
          <line key={`g${i}`} x1={i * 60} y1={300} x2={i * 60} y2={1110} stroke={C.grid} strokeWidth={1.5} />
        ))}
        {Array.from({length: 14}, (_, i) => (
          <line key={`h${i}`} x1={0} y1={300 + i * 60} x2={W} y2={300 + i * 60} stroke={C.grid} strokeWidth={1.5} />
        ))}
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* the microgrid loop traces closed */}
          <path d={LOOP} fill="none" stroke="#24384f" strokeWidth={10} />
          <path d={LOOP} fill="none" stroke={C.ink} strokeWidth={10} strokeLinejoin="round"
            strokeDasharray={`${LOOP_LEN * ring} ${LOOP_LEN}`} />
          {ring > 0.99 && [0, 0.25, 0.5, 0.75].map((k, i) => {
            const u = (pulse + k) % 1;
            const d = u * LOOP_LEN;
            let x = 230, y = 560;
            if (d < 620) { x = 230 + d; } else if (d < 1020) { x = 850; y = 560 + (d - 620); }
            else if (d < 1640) { x = 850 - (d - 1020); y = 960; } else { y = 960 - (d - 1640); }
            return <circle key={i} cx={x} cy={y} r={11} fill={C.ink} />;
          })}
          <text x={850} y={1080} textAnchor="middle" fill={C.ink} fontFamily={MONO} fontSize={46} opacity={ring}>MICROGRID</text>
          {/* existing coal plant and the planned reactor */}
          <Node x={230} y={560} w={300} h={130} color={C.coal} label="COAL CHPP" sub="EXISTING" />
          <Node x={850} y={560} w={300} h={130} color={C.reactor} label="REACTOR" sub="PLANNED" dashed />
          {/* battery drops in */}
          <g transform={`translate(0 ${(1 - bat) * -520})`} opacity={clamp01(bat * 3)}>
            <Node x={230} y={960} w={300} h={130} color={C.battery} label="BATTERY" sub="STORAGE" />
          </g>
          {/* inverter building attached to the battery */}
          <g opacity={inv}>
            <line x1={380} y1={960} x2={470} y2={960} stroke={C.battery} strokeWidth={6} />
            <rect x={450} y={900} width={190} height={120} rx={10} fill="#0b1520" stroke={C.battery} strokeWidth={4} />
            <text x={545} y={950} textAnchor="middle" fill={C.battery} fontFamily={MONO} fontSize={34}>INVERTER</text>
            <text x={545} y={988} textAnchor="middle" fill={C.battery} fontFamily={MONO} fontSize={34}>BUILDING</text>
          </g>
          {/* SCADA screen */}
          <g transform={`translate(540 760) scale(${0.6 + 0.4 * sc})`} opacity={clamp01(sc * 2)}>
            <rect x={-130} y={-80} width={260} height={160} rx={12} fill="#0b1520" stroke={C.scada} strokeWidth={6} />
            <text x={0} y={-12} textAnchor="middle" fill={C.scada} fontFamily={MONO} fontSize={48}>SCADA</text>
            <polyline points="-90,40 -50,10 -10,32 30,-4 70,22 95,8" fill="none" stroke={C.scada} strokeWidth={5} />
          </g>
          {sc > 0.5 && [[230, 560], [850, 560], [230, 960], [850, 960]].map(([x, y], i) => (
            <line key={i} x1={540} y1={760} x2={x} y2={y} stroke={C.scada} strokeWidth={4} strokeDasharray="10 14"
              strokeDashoffset={-frame * 3} opacity={0.8} />
          ))}
        </g>
      </svg>
    </div>
  );
};
export default V2Grid;
