import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {PLAN_MIX} from './V141Bank_img';
import {ICE, SNOW, wf} from './V141Util';
import {Ink, Tag} from './V141Common';

// No.141 r2, scene "plotter" (s2-b). The plotter from the deckhand's eyes, still in plan view: a
// generic chart, the hull icon heading up the screen on its track. On "sonar" one ping pulses
// straight down under the hull (one ring at the hull, no fan) and a narrow strip of bottom cells
// fills in along the track behind it. FIVE FREQUENCIES sits beside the hull from the cut.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const X0 = 120, Y0 = 360, SW = 840, SH = 760; // screen rect
const HX = 470, HY = 700; // hull icon
const CS = 42; // one cell on the plotter

const V141Plotter: React.FC<Props> = ({film, shot, frame}) => {
  const fs = Math.max(wf(film, 'l2', 'sonar', 0.25), shot.from + 3);
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  const z = lerp(1.0, 1.015, EASE.inOut(t)); // breath
  const ping = clamp01((frame - (fs - 3)) / 12);
  const strip = EASE.decel(clamp01((frame - (fs - 2)) / 12));
  const hullY = HY - 10 * t; // the boat creeps up its track
  const cells: React.ReactNode[] = [];
  const rows = 9;
  for (let r = 0; r < rows; r++) {
    if (r / rows > strip) break;
    for (let c = -1; c <= 0; c++) {
      cells.push(
        <rect key={`${r}_${c}`} x={HX + c * CS} y={hullY + 34 + r * CS} width={CS - 3} height={CS - 3}
          fill={ICE} fillOpacity={0.32 - r * 0.02} stroke={ICE} strokeOpacity={0.85} strokeWidth={2} />,
      );
    }
  }
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: '#05090F'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <clipPath id="v141plot"><rect x={X0} y={Y0} width={SW} height={SH} rx={14} /></clipPath>
        </defs>
        <g transform={`translate(540 740) scale(${z}) translate(-540 -740)`}>
          <rect x={X0 - 30} y={Y0 - 30} width={SW + 60} height={SH + 60} rx={30} fill="#0E141B" stroke="#2A3644" strokeWidth={4} />
          <g clipPath="url(#v141plot)">
            <image href={PLAN_MIX} x={X0 - 80} y={Y0 - 160} width={1000} height={1000} preserveAspectRatio="none" opacity={0.55} />
            <rect x={X0} y={Y0} width={SW} height={SH} fill="#06192A" opacity={0.45} />
            {Array.from({length: 21}, (_, i) => (
              <line key={`v${i}`} x1={X0 + i * CS - 12} y1={Y0} x2={X0 + i * CS - 12} y2={Y0 + SH} stroke={ICE} strokeOpacity={0.12} />
            ))}
            {/* the track behind the hull */}
            <line x1={HX} y1={hullY + 30} x2={HX} y2={Y0 + SH} stroke={SNOW} strokeOpacity={0.5} strokeWidth={3} strokeDasharray="12 10" />
            {cells}
            {/* one ping straight down under the hull */}
            {ping > 0 && ping < 1 && (
              <circle cx={HX} cy={hullY} r={14 + 120 * EASE.decel(ping)} fill="none" stroke={ICE} strokeWidth={5} opacity={1 - ping} />
            )}
            {/* hull icon, plan view, bow up */}
            <path d={`M ${HX} ${hullY - 46} L ${HX + 20} ${hullY - 14} L ${HX + 18} ${hullY + 30} L ${HX - 18} ${hullY + 30} L ${HX - 20} ${hullY - 14} Z`}
              fill={SNOW} opacity={0.95} />
          </g>
        </g>
        <Ink text="FIVE" x={522} y={672} f={frame} by={shot.from} dur={0} size={50} />
        <Ink text="FREQUENCIES" x={522} y={736} f={frame} by={shot.from} dur={0} size={50} />
        <Tag text="ILLUSTRATION" />
      </svg>
    </div>
  );
};
export default V141Plotter;
