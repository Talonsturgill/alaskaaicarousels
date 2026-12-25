// s5a: the builders' move. Sealed bids drop into the solicitation's slot; the third lands on "bid" and the
// slot's lamp lights. The slot carries the record number the words do not say.
import React from 'react';
import {W, H, clamp01} from '../core';
import type {Cam, FilmData, NShot} from '../core';
import type {RScene} from '../World';
import {C, MONO, SANS, at, prog, push, tag, bgOf, sweep} from './V2Common';

type Props = {film: FilmData; shot: NShot; frame: number; cam: Cam; scene: RScene};

const Env: React.FC<{x: number; y: number; rot: number}> = ({x, y, rot}) => (
  <g transform={`translate(${x} ${y}) rotate(${rot})`}>
    <rect x={-150} y={-95} width={300} height={190} rx={8} fill="#f3efe4" stroke="#2b2b2b" strokeWidth={4} />
    <path d="M -150 -95 L 0 10 L 150 -95" fill="none" stroke="#8d877a" strokeWidth={4} />
    <text x={0} y={70} textAnchor="middle" fill="#8a2a1e" fontFamily={SANS} fontWeight={800} fontSize={64}>BID</text>
  </g>
);

const V2Bid: React.FC<Props> = ({film, shot, frame}) => {
  const fBuild = at(film, 'l5', 'builders');
  const fJob = at(film, 'l5', 'job');
  const fBid = at(film, 'l5', 'bid');
  const drops = [fBuild, fJob, fBid].map((f) => prog(frame, f, 0.35, -0.3));
  const lamp = clamp01((frame - fBid) / 4);
  const s = push(frame, shot.from, shot.dur, 0.04);
  const ox = 510, oy = 760;
  const slotY = 880;
  return (
    <div style={bgOf('#4d2229', '#1a0c0f')}>
      <svg width={W} height={H} style={{position: 'absolute', left: 0, top: 0}}>
        <g transform={`translate(${ox} ${oy}) scale(${s}) translate(${-ox} ${-oy})`}>
          {/* the bid box */}
          <rect x={170} y={slotY} width={680} height={200} rx={16} fill="#1d2b3b" stroke="#3d5a7a" strokeWidth={5} />
          <rect x={300} y={slotY - 6} width={420} height={18} rx={8} fill="#050a10" />
          <circle cx={800} cy={slotY + 60} r={22} fill={lamp > 0.5 ? C.scada : '#2a3a2a'} />
          <defs><clipPath id="v2slot"><rect x={0} y={0} width={W} height={slotY} /></clipPath></defs>
          <g clipPath="url(#v2slot)">
            {drops.map((d, i) => {
              const x = 510 + (i - 1) * 60;
              const y = 560 + d * (slotY - 560 + 110);
              return d < 1 ? <Env key={i} x={x} y={y} rot={(i - 1) * 8 * (1 - d)} /> : null;
            })}
          </g>
          <text x={510} y={slotY + 150} textAnchor="middle" fill={C.dim} fontFamily={MONO} fontSize={64}>W911KB27RWP09</text>
        </g>
        {sweep(frame)}
        {tag()}
      </svg>
    </div>
  );
};
export default V2Bid;
