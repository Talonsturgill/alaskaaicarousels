import React from 'react';
import {EASE, H, W, clamp01, lerp} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {ICE, wf} from './V141Util';
import {Tag} from './V141Common';

// No.141, scene "plotter" (s2-b). The plotter screen from the deckhand's eyes: a sonar fan sweeps
// down from the hull icon on "sonar" and the bottom fills in behind it, sand, mud and rock.

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const X0 = 90, Y0 = 230, SW = 900, SH = 860; // screen rect
const HX = 540, HY = 330; // hull icon

// seabed profile under the hull (screen px), sand on the left, mud in the dip, rock rising right
const prof = (x: number) => 860 + 40 * Math.sin(x / 95) + 18 * Math.sin(x / 31 + 1) - Math.max(0, x - 640) * 0.55 + 10 * Math.sin(x / 9) * (x > 640 ? 1 : 0);
const kind = (x: number) => (x < 380 ? 'sand' : x < 600 ? 'mud' : 'rock');
const COL: Record<string, string> = {sand: '#CDB98E', mud: '#7F7A66', rock: '#4A4C57'};

const V141Plotter: React.FC<Props> = ({film, shot, frame}) => {
  const fs = wf(film, 'l2', 'sonar');
  const t = clamp01((frame - shot.from) / Math.max(1, shot.dur));
  // the fan sweeps from left to right across the bottom, starting as the shot opens on "sonar"
  const sw = EASE.inOut(clamp01((frame - Math.max(shot.from, fs) + 2) / Math.max(8, shot.dur - 4)));
  const ang = lerp(-52, 52, sw); // degrees off vertical
  const reachX = HX + Math.tan((ang * Math.PI) / 180) * (900 - HY);
  const spread = 9;
  const a0 = ((ang - spread) * Math.PI) / 180, a1 = ((ang + spread) * Math.PI) / 180;
  const L = 900;
  const fan = `M ${HX} ${HY} L ${HX + Math.sin(a0) * L} ${HY + Math.cos(a0) * L} L ${HX + Math.sin(a1) * L} ${HY + Math.cos(a1) * L} Z`;
  // filled bottom up to the fan's reach
  const cols: React.ReactNode[] = [];
  for (let x = X0; x < X0 + SW; x += 6) {
    if (x > reachX) break;
    const y = prof(x);
    cols.push(<rect key={x} x={x} y={y} width={6.5} height={Y0 + SH - y} fill={COL[kind(x)]} opacity={0.92} />);
  }
  const line = Array.from({length: 151}, (_, i) => X0 + (i * SW) / 150).filter((x) => x <= reachX).map((x, i) => `${i ? 'L' : 'M'} ${x} ${prof(x)}`).join(' ');
  const z = lerp(1.0, 1.03, t);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: W, height: H, overflow: 'hidden', background: '#05090F'}}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <defs>
          <linearGradient id="v141water" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#0B2C40" />
            <stop offset="1" stopColor="#020A12" />
          </linearGradient>
          <linearGradient id="v141fan" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={ICE} stopOpacity="0.75" />
            <stop offset="1" stopColor={ICE} stopOpacity="0.05" />
          </linearGradient>
          <clipPath id="v141plot"><rect x={X0} y={Y0} width={SW} height={SH} rx={14} /></clipPath>
        </defs>
        <g transform={`translate(540 660) scale(${z}) translate(-540 -660)`}>
          <rect x={X0 - 40} y={Y0 - 40} width={SW + 80} height={SH + 80} rx={36} fill="#0E141B" stroke="#2A3644" strokeWidth={4} />
          <g clipPath="url(#v141plot)">
            <rect x={X0} y={Y0} width={SW} height={SH} fill="url(#v141water)" />
            {Array.from({length: 8}, (_, i) => (
              <line key={i} x1={X0} x2={X0 + SW} y1={Y0 + 100 + i * 100} y2={Y0 + 100 + i * 100} stroke={ICE} strokeOpacity={0.12} />
            ))}
            {cols}
            <path d={line} fill="none" stroke="#F4F8FF" strokeOpacity={0.8} strokeWidth={3} />
            <path d={fan} fill="url(#v141fan)" />
            <rect x={X0} y={HY - 60} width={SW} height={2} fill={ICE} opacity={0.35} />
            {/* hull icon */}
            <path d={`M ${HX - 70} ${HY - 34} L ${HX + 70} ${HY - 34} L ${HX + 48} ${HY} L ${HX - 48} ${HY} Z`} fill="#F4F8FF" opacity={0.9} />
            <rect x={HX - 18} y={HY - 62} width={36} height={28} fill="#F4F8FF" opacity={0.9} />
          </g>
        </g>
        <Tag text="ILLUSTRATION" />
      </svg>
    </div>
  );
};
export default V141Plotter;
